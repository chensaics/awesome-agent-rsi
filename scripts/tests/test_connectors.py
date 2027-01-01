"""连接器规范化测试（mock HTTP，无网络）。"""
import json

import pytest

import connectors.openalex as oa
import connectors.crossref as cr
import connectors.s2 as s2
import connectors.github as gh
import connectors.consensus as consensus


def test_openalex_norm(monkeypatch):
    fake = {"results": [{
        "ids": {"doi": "https://doi.org/10.1234/abc", "openalex": "W1"},
        "title": "Test Paper", "publication_year": 2025,
        "primary_location": {"source": {"display_name": "NeurIPS"}, "landing_page_url": "u"},
        "license": "cc-by", "authorships": [{"author": {"display_name": "Alice"}}],
        "cited_by_count": 10, "open_access": {"is_oa": True, "oa_url": "pdf"},
        "type": "article",
    }]}
    monkeypatch.setattr(oa, "http_json", lambda *a, **k: fake)
    out = oa.search("test")
    assert out[0]["doi"] == "10.1234/abc"
    assert out[0]["year"] == "2025"
    assert out[0]["meta"]["authors"] == ["Alice"]


def test_crossref_norm(monkeypatch):
    fake = {"message": {"items": [{
        "DOI": "10.1234/x", "title": ["T"], "issued": {"date-parts": [[2024]]},
        "container-title": ["J"], "license": [{"URL": "http://lic"}],
        "author": [{"given": "A", "family": "B"}], "URL": "u",
        "is-referenced-by-count": 5, "type": "journal-article",
    }]}}
    monkeypatch.setattr(cr, "http_json", lambda *a, **k: fake)
    out = cr.search("t")
    assert out[0]["doi"] == "10.1234/x"
    assert out[0]["year"] == "2024"
    assert out[0]["meta"]["authors"] == ["A B"]


def test_s2_norm(monkeypatch):
    fake = {"data": [{
        "paperId": "p1", "externalIds": {"ArXiv": "2303.11366", "DOI": "10.1/x"},
        "title": "Reflexion", "year": 2023, "venue": "NeurIPS",
        "citationCount": 100, "openAccessPdf": {"url": "pdf"},
        "authors": [{"name": "Noah"}], "publicationDate": "2023-03-20",
    }]}
    monkeypatch.setattr(s2, "http_json", lambda *a, **k: fake)
    out = s2.search("reflexion")
    assert out[0]["arxiv_id"] == "2303.11366"
    assert out[0]["url"].startswith("https://arxiv.org/abs/")


def test_github_norm_filters_fork(monkeypatch):
    fake = {"items": [
        {"full_name": "a/b", "html_url": "u", "license": {"spdx_id": "MIT"},
         "archived": False, "fork": False, "stargazers_count": 10, "created_at": "2025-01-01"},
        {"full_name": "c/d", "html_url": "u2", "archived": False, "fork": True},
    ]}
    monkeypatch.setattr(gh, "http_json", lambda *a, **k: fake)
    out = gh.search_repos("q")
    assert len(out) == 1
    assert out[0]["github_repo"] == "a/b"
    assert out[0]["license_name"] == "MIT"


def test_openalex_arxiv_doi(monkeypatch):
    """arXiv 预印本 DOI 反推 arxiv_id，与 arxiv 源同键去重。"""
    fake = {"results": [{
        "ids": {"doi": "https://doi.org/10.48550/arXiv.2303.11366"},
        "title": "Reflexion", "publication_year": 2023,
    }]}
    monkeypatch.setattr(oa, "http_json", lambda *a, **k: fake)
    out = oa.search("reflexion")
    assert out[0]["arxiv_id"] == "2303.11366"
    assert out[0]["url"] == "https://arxiv.org/abs/2303.11366"


# ---------------------------------------------------------------------------
# Consensus MCP 连接器
# ---------------------------------------------------------------------------

def _no_rate_limit(monkeypatch):
    monkeypatch.setattr(consensus, "_LIMITER", consensus.RateLimiter(min_interval=0))


def test_consensus_no_token_skips(monkeypatch):
    monkeypatch.delenv("CONSENSUS_ACCESS_TOKEN", raising=False)

    def _fail(*a, **k):
        pytest.fail("无 token 时不应发起网络调用")

    monkeypatch.setattr(consensus, "http_post_json", _fail)
    assert consensus.search("q") == []


def test_parse_sse_or_json_plain():
    assert consensus.parse_sse_or_json('{"result": {}}') == {"result": {}}


def test_parse_sse_or_json_sse():
    body = 'event: message\ndata: {"jsonrpc":"2.0","id":"1","result":{"ok":true}}\n\n'
    msg = consensus.parse_sse_or_json(body, "text/event-stream")
    assert msg["result"] == {"ok": True}


def test_parse_sse_or_json_multiline_data():
    body = ('event: message\ndata: {"jsonrpc":"2.0",\ndata: "result":{"ok":true}}\n\n')
    msg = consensus.parse_sse_or_json(body, "text/event-stream")
    assert msg["result"] == {"ok": True}


def test_parse_sse_or_json_garbage():
    assert consensus.parse_sse_or_json("") is None
    assert consensus.parse_sse_or_json("not json") is None
    assert consensus.parse_sse_or_json("data: {broken", "text/event-stream") is None


def test_consensus_norm_ids():
    # 含 DOI → url 用 doi.org
    n = consensus._norm({"title": "T", "doi": "10.1234/abc", "link": "https://consensus.app/papers/w:a/"})
    assert n["url"] == "https://doi.org/10.1234/abc"
    # link 含 arxiv → 提取 arxiv_id
    n = consensus._norm({"title": "T", "link": "https://arxiv.org/abs/2303.11366"})
    assert n["arxiv_id"] == "2303.11366"
    assert n["url"] == "https://arxiv.org/abs/2303.11366"
    # 仅 consensus link → url 保留，meta 完整
    n = consensus._norm({"title": "T", "link": "https://consensus.app/papers/w:abc/",
                         "id": "w:abc", "citations": "12", "authors": "A, B"})
    assert n["url"] == "https://consensus.app/papers/w:abc/"
    assert n["meta"]["citationCount"] == 12
    assert n["meta"]["consensus_id"] == "w:abc"
    assert n["meta"]["authors"] == ["A", "B"]
    assert n["source"] == "consensus"


def _handshake_responses(papers_payload, papers_is_json=True):
    text = json.dumps(papers_payload) if papers_is_json else papers_payload
    return [
        {"status": 200,
         "headers": {"mcp-session-id": "s1", "content-type": "application/json"},
         "body": json.dumps({"jsonrpc": "2.0", "id": "1",
                             "result": {"protocolVersion": "2025-03-26"}})},
        {"status": 202, "headers": {}, "body": ""},
        {"status": 200, "headers": {"content-type": "text/event-stream"},
         "body": "event: message\ndata: " + json.dumps(
             {"jsonrpc": "2.0", "id": "2",
              "result": {"content": [{"type": "text", "text": text}]}})},
    ]


def test_consensus_search_handshake(monkeypatch):
    monkeypatch.setenv("CONSENSUS_ACCESS_TOKEN", "tok123")
    _no_rate_limit(monkeypatch)
    papers = [{"title": "Self-Improving Agents", "year": 2025, "journal": "NeurIPS",
               "citationCount": 42, "doi": "10.1234/abc", "abstract": "abs",
               "id": "w:abc", "link": "https://consensus.app/papers/w:abc/"}]
    responses = _handshake_responses(papers)
    calls = []

    def fake_post(url, payload, **kw):
        calls.append((payload, kw.get("headers") or {}))
        return responses[len(calls) - 1]

    monkeypatch.setattr(consensus, "http_post_json", fake_post)
    out = consensus.search("q", page_size=3)
    assert len(out) == 1
    assert out[0]["doi"] == "10.1234/abc"
    assert out[0]["url"] == "https://doi.org/10.1234/abc"
    assert out[0]["meta"]["citationCount"] == 42
    assert out[0]["summary"] == "abs"
    # 握手与头传递
    assert calls[0][0]["method"] == "initialize"
    assert calls[0][1]["Authorization"] == "Bearer tok123"
    assert calls[1][0]["method"] == "notifications/initialized"
    assert calls[1][1].get("Mcp-Session-Id") == "s1"
    assert calls[2][0]["method"] == "tools/call"
    assert calls[2][0]["params"] == {"name": "search",
                                     "arguments": {"query": "q", "page_size": 3}}
    assert calls[2][1].get("Mcp-Session-Id") == "s1"


def test_consensus_search_text_records(monkeypatch):
    monkeypatch.setenv("CONSENSUS_ACCESS_TOKEN", "tok123")
    _no_rate_limit(monkeypatch)
    text = ("Title: Some Paper\nYear: 2024\nCitations: 12\n"
            "Link: https://consensus.app/papers/w:abc/\n")
    responses = _handshake_responses(text, papers_is_json=False)
    monkeypatch.setattr(consensus, "http_post_json",
                        lambda *a, **k: responses.pop(0))
    out = consensus.search("q")
    assert len(out) == 1
    assert out[0]["title"] == "Some Paper"
    assert out[0]["year"] == "2024"
    assert out[0]["meta"]["citationCount"] == 12


def test_consensus_init_401_returns_empty(monkeypatch):
    monkeypatch.setenv("CONSENSUS_ACCESS_TOKEN", "bad-token")
    for var in ("CONSENSUS_REFRESH_TOKEN", "CONSENSUS_CLIENT_ID"):
        monkeypatch.delenv(var, raising=False)
    _no_rate_limit(monkeypatch)
    monkeypatch.setattr(consensus, "http_post_json",
                        lambda *a, **k: {"status": 401, "headers": {}, "body": "{}"})
    assert consensus.search("q") == []


def test_records_from_text_multi():
    text = ("Title: Paper One\nYear: 2024\n"
            "Title: Paper Two\nYear: 2025\n")
    records = consensus._records_from_text(text)
    assert len(records) == 2
    assert records[0]["title"] == "Paper One"
    assert records[1]["title"] == "Paper Two"