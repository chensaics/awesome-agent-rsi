"""连接器规范化测试（mock HTTP，无网络）。"""
import connectors.openalex as oa
import connectors.crossref as cr
import connectors.s2 as s2
import connectors.github as gh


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