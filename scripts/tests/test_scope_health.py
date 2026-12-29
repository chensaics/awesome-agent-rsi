"""发布范围门控 + 健康仪表盘测试（纯本地，无网络）。"""
import json

import health
import scope
from state import StateStore


def _item(**kw):
    base = {"id": "arxiv:2401.00001", "kind": "paper", "title": "Some Title",
            "summary": "", "source": "arxiv", "tags": [], "chapter": "", "meta": {}}
    base.update(kw)
    return base


# -- scope ------------------------------------------------------------------

def test_curated_reference_in_scope():
    assert scope.assess(_item(source="ref:foo"))["in_scope"] is True
    assert scope.assess(_item(source="gap:ref:foo"))["in_scope"] is True


def test_keyword_signal_in_scope():
    res = scope.assess(_item(title="A Self-Improving Agent Framework"))
    assert res["in_scope"] is True
    assert res["reason"] == "keyword-signal"


def test_bare_agent_out_of_scope():
    res = scope.assess(_item(title="An Agent for Cooking"))
    assert res["in_scope"] is False
    assert res["reason"] == "no-rsi-signal"


def test_judge_exclude_overrides_reference():
    it = _item(source="ref:x", meta={"judge": {"verified": True, "verdict": "exclude"}})
    res = scope.assess(it)
    assert res["in_scope"] is False
    assert res["reason"] == "judge-exclude"


def test_judge_include_in_scope():
    it = _item(title="Random Words", meta={"judge": {"verified": True, "verdict": "include"}})
    assert scope.assess(it)["in_scope"] is True


def test_mechanism_tag_in_scope():
    assert scope.assess(_item(tags=["mechanism:self-modify"]))["in_scope"] is True


def test_publishable_gate():
    ok = _item(meta={"scope": {"in_scope": True}})
    oos = _item(meta={"scope": {"in_scope": False}})
    override = _item(meta={"scope": {"in_scope": False, "override": True}})
    legacy = _item(meta={})  # 历史人工批准，无 scope 记录
    passed, skipped = scope.publishable([ok, oos, override, legacy])
    assert skipped == [oos]
    assert len(passed) == 3


# -- health -----------------------------------------------------------------

def _seed_store(tmp_path):
    s = StateStore(tmp_path / "state.db")
    s.upsert_item({"kind": "paper", "arxiv_id": "2401.00001",
                   "title": "Self-Improving Agent", "url": "https://arxiv.org/abs/2401.00001",
                   "license_class": "permissive", "chapter": "自我修改智能体与代码自我改进",
                   "meta": {"has_code": True,
                            "judge": {"verified": True, "verdict": "include", "relevance": 8},
                            "scope": {"in_scope": True, "reason": "keyword-signal"}}})
    s.upsert_item({"kind": "project", "github_repo": "org/x", "title": "org/x",
                   "url": "https://github.com/org/x",
                   "meta": {"scope": {"in_scope": False, "reason": "no-rsi-signal"}}})
    for iid in ("arxiv:2401.00001", "gh:org/x"):
        for st in ("deduped", "classified", "enriched", "summarized", "pending_review"):
            assert s.transition(iid, st)
    return s


def test_snapshot_counts(tmp_path):
    s = _seed_store(tmp_path)
    snap = health.snapshot(s)
    s.close()
    assert snap["total"] == 2
    assert snap["states"]["pending_review"] == 2
    assert snap["has_code"] == 1
    assert snap["judge_verified"] == 1
    assert snap["out_of_scope"] == 1
    assert len(snap["pending_top"]) == 2
    assert len(snap["out_of_scope_pending"]) == 1


def test_run_writes_artifacts(tmp_path):
    s = _seed_store(tmp_path)
    mp, rp, dp = tmp_path / "m.json", tmp_path / "r.json", tmp_path / "dashboard.md"
    snap = health.run(metrics_path=mp, report_path=rp, dashboard_path=dp, store=s)
    s.close()
    assert mp.exists() and rp.exists() and dp.exists()
    weeks = json.loads(mp.read_text(encoding="utf-8"))["weeks"]
    assert len(weeks) == 1
    week = next(iter(weeks.values()))
    assert week["total"] == 2 and week["failed"] == 0
    assert json.loads(rp.read_text(encoding="utf-8"))["total"] == 2
    text = dp.read_text(encoding="utf-8")
    assert "状态总览" in text and "待审 Top 10" in text and "范围外待人工裁决" in text
    assert snap["total"] == 2
