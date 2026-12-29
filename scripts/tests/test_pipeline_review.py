"""人工审核动作测试：approve/reject/move/force-scope + review/publish 门控。"""
import pytest

import pipeline
from state import StateStore


def _summarized_item(store, arxiv="2401.00001", title="A Self-Improving Agent",
                     source="arxiv", meta=None):
    iid = store.upsert_item({"kind": "paper", "arxiv_id": arxiv, "title": title,
                             "url": f"https://arxiv.org/abs/{arxiv}",
                             "source": source, "meta": meta or {}})
    for st in ("deduped", "classified", "enriched", "summarized"):
        assert store.transition(iid, st)
    return iid


@pytest.fixture()
def no_ledger(monkeypatch):
    monkeypatch.setattr(pipeline.notify, "write_ledger", lambda entries, path=None: None)


def test_review_scope_split(tmp_path, no_ledger):
    store = StateStore(tmp_path / "s.db")
    a = _summarized_item(store, title="A Self-Improving Agent")
    b = _summarized_item(store, arxiv="2401.00002", title="An Agent for Cooking")
    res = pipeline.stage_review(store)
    assert res["in_scope"] == 1 and res["out_of_scope"] == 1
    assert store.get_item(a)["meta"]["scope"]["in_scope"] is True
    assert store.get_item(b)["meta"]["scope"]["in_scope"] is False
    assert store.get_item(a)["state"] == "pending_review"
    store.close()


def test_publish_skips_out_of_scope(tmp_path, no_ledger):
    store = StateStore(tmp_path / "s.db")
    a = _summarized_item(store, title="A Self-Improving Agent")
    b = _summarized_item(store, arxiv="2401.00002", title="An Agent for Cooking")
    pipeline.stage_review(store)
    pipeline.do_approve(store, a, "tester")
    pipeline.do_approve(store, b, "tester")
    ok, skipped = pipeline.scope_mod.publishable(store.items_in_state("approved"))
    assert [i["id"] for i in ok] == [a]
    assert [i["id"] for i in skipped] == [b]
    store.close()


def test_force_scope_override(tmp_path, no_ledger):
    store = StateStore(tmp_path / "s.db")
    c = _summarized_item(store, arxiv="2401.00003", title="An Agent for Cooking")
    pipeline.stage_review(store)
    pipeline.do_approve(store, c, "tester", force_scope=True)
    sc = store.get_item(c)["meta"]["scope"]
    assert sc["override"] is True
    ok, skipped = pipeline.scope_mod.publishable(store.items_in_state("approved"))
    assert [i["id"] for i in ok] == [c] and not skipped
    # 审计留痕
    assert any("force-scope" in (e["detail"] or "") for e in store.events_for(c))
    store.close()


def test_move_chapter(tmp_path):
    store = StateStore(tmp_path / "s.db")
    iid = _summarized_item(store)
    pipeline.do_move(store, iid, "记忆与经验积累", "tester")
    assert store.get_item(iid)["chapter"] == "记忆与经验积累"
    assert any(e["action"] == "review:move" for e in store.events_for(iid))
    store.close()


def test_move_invalid_chapter(tmp_path):
    store = StateStore(tmp_path / "s.db")
    iid = _summarized_item(store)
    with pytest.raises(ValueError):
        pipeline.do_move(store, iid, "不存在的章节", "tester")
    store.close()


def test_move_published_refused(tmp_path):
    store = StateStore(tmp_path / "s.db")
    iid = _summarized_item(store)
    for st in ("pending_review", "approved", "published"):
        assert store.transition(iid, st)
    with pytest.raises(ValueError):
        pipeline.do_move(store, iid, "记忆与经验积累", "tester")
    store.close()


def test_reject_leaves_audit(tmp_path):
    store = StateStore(tmp_path / "s.db")
    iid = _summarized_item(store)
    store.transition(iid, "pending_review")
    pipeline.do_reject(store, iid, "tester", "off-topic")
    assert store.get_item(iid)["state"] == "rejected"
    assert any(e["action"] == "review:reject" for e in store.events_for(iid))
    store.close()
