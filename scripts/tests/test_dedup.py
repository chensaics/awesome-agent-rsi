"""统一去重引擎测试。"""
from dedup import DedupEngine, dedup_batch


def _paper(aid, title, year="2025"):
    return {"id": f"arxiv:{aid}", "kind": "paper", "arxiv_id": aid,
            "title": title, "year": year, "url": f"https://arxiv.org/abs/{aid}", "meta": {}}


def test_exact_arxiv_merge():
    existing = [_paper("2303.11366", "Reflexion")]
    eng = DedupEngine(existing)
    r = eng.check(_paper("2303.11366", "Reflexion: something"))
    assert r.action == "merge"
    assert r.confidence == 1.0


def test_version_aware_same_id():
    existing = [_paper("2303.11366", "Reflexion")]
    eng = DedupEngine(existing)
    r = eng.check(_paper("2303.11366", "Reflexion v2"))
    assert r.action == "merge"  # 同 id 不同版本 -> merge 而非 new


def test_new_item():
    existing = [_paper("2303.11366", "Reflexion")]
    eng = DedupEngine(existing)
    r = eng.check(_paper("2401.10020", "Self-Rewarding Language Models"))
    assert r.action == "new"


def test_fuzzy_title_merge():
    existing = [_paper("2303.11366", "Reflexion: Language Agents with Verbal Reinforcement Learning")]
    eng = DedupEngine(existing, fuzzy_threshold=0.9)
    r = eng.check(_paper("2303.99999", "Reflexion: Language Agents with Verbal Reinforcement Learning!"))
    assert r.action == "merge"


def test_batch_self_dedup():
    cands = [_paper("2401.00001", "Same Title"), _paper("2401.00001", "Same Title")]
    res = dedup_batch(cands, [])
    assert res[0].action == "new"
    assert res[1].action == "merge"


def test_github_exact():
    existing = [{"id": "gh:foo/bar", "kind": "project", "github_repo": "foo/bar",
                 "title": "Foo Bar", "year": "2025", "meta": {}}]
    eng = DedupEngine(existing)
    r = eng.check({"kind": "project", "github_repo": "foo/bar", "title": "Foo Bar", "meta": {}})
    assert r.action == "merge"