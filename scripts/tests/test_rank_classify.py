"""排序 / 分类测试。"""
from rank import relevance_score, quality_score, combined_score, rank
from classify import classify_chapter, classify_tags, classify


def test_relevance_title_weighted():
    t = relevance_score("Recursive Self-Improvement of Agents")
    s = relevance_score("Some paper", "recursive self-improvement")
    assert t > s > 0


def test_relevance_irrelevant_zero():
    assert relevance_score("Cooking recipes") == 0


def test_quality_paper_citations():
    q = quality_score({"citationCount": 200, "venue": "NeurIPS", "authors": ["a"]}, "paper")
    assert 0 < q <= 1


def test_rank_orders_by_score():
    items = [
        {"title": "Cooking", "summary": "", "meta": {}, "kind": "paper", "license_name": "MIT"},
        {"title": "Recursive Self-Improvement", "summary": "", "meta": {"citationCount": 100},
         "kind": "paper", "license_name": "MIT"},
    ]
    out = rank(items)
    assert out[0]["title"].startswith("Recursive")


def test_classify_chapter_safety():
    assert classify_chapter("Reward Hacking in Agents") == "安全、对齐与内省"


def test_classify_chapter_benchmark():
    assert classify_chapter("SWE-bench: A Benchmark") == "基准、数据集与环境"


def test_classify_tags():
    tags = classify_tags("Self-modifying coding agent with memory")
    assert "mechanism:self-modify" in tags
    assert "mechanism:memory" in tags


def test_classify_sets_fields():
    it = classify({"title": "A Survey of Self-Evolving Agents", "summary": ""})
    assert it["chapter"]
    assert isinstance(it["tags"], list)


def test_quality_hf_upvotes_bonus():
    base = {"citationCount": 10}
    assert quality_score({**base, "upvotes": 100}, "paper") > quality_score(base, "paper")
    assert quality_score({**base, "upvotes": 0}, "paper") == quality_score(base, "paper")