"""状态机 / 审计 / 重试测试（临时 SQLite）。"""
import time
from pathlib import Path

import pytest
from state import StateStore, make_item_id


@pytest.fixture
def store(tmp_path):
    s = StateStore(tmp_path / "t.db")
    yield s
    s.close()


def test_upsert_and_get(store):
    iid = store.upsert_item({"kind": "paper", "arxiv_id": "2303.11366",
                             "title": "Reflexion", "url": "https://arxiv.org/abs/2303.11366"})
    assert iid == "arxiv:2303.11366"
    it = store.get_item(iid)
    assert it["state"] == "discovered"


def test_legal_transition(store):
    iid = store.upsert_item({"kind": "paper", "arxiv_id": "1", "title": "T"})
    assert store.transition(iid, "deduped")
    assert store.transition(iid, "classified")
    assert store.get_item(iid)["state"] == "classified"


def test_illegal_transition(store):
    iid = store.upsert_item({"kind": "paper", "arxiv_id": "1", "title": "T"})
    assert not store.transition(iid, "published")  # discovered->published 非法


def test_failed_retry_backoff(store):
    iid = store.upsert_item({"kind": "paper", "arxiv_id": "1", "title": "T"})
    store.transition(iid, "failed")
    it = store.get_item(iid)
    assert it["retry_count"] == 1
    assert it["next_retry_at"] > time.time()
    assert store.due_for_retry(now=time.time() + 1e9)  # 未来必到期


def test_audit_events(store):
    iid = store.upsert_item({"kind": "paper", "arxiv_id": "1", "title": "T"})
    store.transition(iid, "deduped")
    ev = store.events_for(iid)
    assert any(e["action"] == "create" for e in ev)
    assert any("transition" in e["action"] for e in ev)


def test_review_and_relationship(store):
    a = store.upsert_item({"kind": "paper", "arxiv_id": "1", "title": "P"})
    b = store.upsert_item({"kind": "project", "github_repo": "x/y", "title": "C"})
    store.add_relationship(a, b, "has_code")
    rels = store.relationships_of(a)
    assert rels and rels[0]["rel"] == "has_code"
    store.add_review(a, "alice", "approve", "ok")
    store.transition(a, "deduped")
    store.transition(a, "classified")
    store.transition(a, "enriched")
    store.transition(a, "summarized")
    store.transition(a, "pending_review")
    assert store.transition(a, "approved", actor="human:alice")


def test_counts(store):
    store.upsert_item({"kind": "paper", "arxiv_id": "1", "title": "A"})
    store.upsert_item({"kind": "paper", "arxiv_id": "2", "title": "B"})
    c = store.counts_by_state()
    assert c.get("discovered") == 2