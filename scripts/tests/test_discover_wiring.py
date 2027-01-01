"""discover 阶段新源接线测试（全 mock，无网络）。"""
import pytest

import pipeline
import connectors.arxiv as arxiv
import connectors.github as gh
import connectors.gitlab as gitlab
import connectors.hf as hf
import connectors.s2 as s2
import connectors.openalex as oa
import connectors.consensus as consensus


def _silence_old_sources(monkeypatch):
    """老源全部置空，隔离出新源行为。"""
    monkeypatch.setattr(pipeline, "get_queries", lambda: {})
    monkeypatch.setattr(pipeline, "get_github_queries", lambda: [])
    monkeypatch.setattr(arxiv, "search_listing", lambda *a, **k: [])
    monkeypatch.setattr(gitlab, "search_projects", lambda *a, **k: [])
    monkeypatch.setattr(hf, "search_datasets", lambda *a, **k: [])
    monkeypatch.setattr(hf, "search_papers", lambda *a, **k: [])
    monkeypatch.setattr(pipeline, "source_enabled", lambda name: True)
    monkeypatch.setattr(pipeline, "get_s2_queries", lambda: ["q"])
    monkeypatch.setattr(pipeline, "get_openalex_queries", lambda: ["q"])
    monkeypatch.setattr(pipeline, "get_consensus_queries", lambda: ["q"])


def _cand(source):
    return {"kind": "paper", "title": f"T-{source}", "url": f"https://x/{source}",
            "source": source, "year": "2025", "meta": {}}


def test_connectors_discover_includes_new_sources(monkeypatch):
    _silence_old_sources(monkeypatch)
    monkeypatch.setattr(s2, "search", lambda *a, **k: [_cand("s2")])
    monkeypatch.setattr(oa, "search", lambda *a, **k: [_cand("openalex")])
    monkeypatch.setattr(consensus, "search", lambda *a, **k: [_cand("consensus")])
    out = pipeline._connectors_discover(offline=False)
    sources = {c["source"] for c in out}
    assert {"s2", "openalex", "consensus"} <= sources


def test_connectors_discover_offline_empty(monkeypatch):
    def _fail(*a, **k):
        pytest.fail("offline 模式不应调用任何连接器")

    _silence_old_sources(monkeypatch)
    monkeypatch.setattr(s2, "search", _fail)
    monkeypatch.setattr(oa, "search", _fail)
    monkeypatch.setattr(consensus, "search", _fail)
    assert pipeline._connectors_discover(offline=True) == []


def test_one_source_failure_isolated(monkeypatch):
    _silence_old_sources(monkeypatch)

    def _boom(*a, **k):
        raise RuntimeError("s2 down")

    monkeypatch.setattr(s2, "search", _boom)
    monkeypatch.setattr(oa, "search", lambda *a, **k: [_cand("openalex")])
    monkeypatch.setattr(consensus, "search", lambda *a, **k: [_cand("consensus")])
    out = pipeline._connectors_discover(offline=False)
    sources = {c["source"] for c in out}
    assert {"openalex", "consensus"} <= sources
    assert "s2" not in sources


def test_source_switch_off(monkeypatch):
    _silence_old_sources(monkeypatch)
    monkeypatch.setattr(pipeline, "source_enabled", lambda name: name != "consensus")
    monkeypatch.setattr(s2, "search", lambda *a, **k: [_cand("s2")])
    monkeypatch.setattr(oa, "search", lambda *a, **k: [_cand("openalex")])

    def _fail(*a, **k):
        pytest.fail("consensus 开关关闭时不应被调用")

    monkeypatch.setattr(consensus, "search", _fail)
    out = pipeline._connectors_discover(offline=False)
    sources = {c["source"] for c in out}
    assert sources == {"s2", "openalex"}
