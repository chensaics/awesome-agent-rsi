#!/usr/bin/env python3
"""相关性检索排序 + 质量评估 + 许可证优先级。

relevance: 与 RSI 主题的关键词/短语命中加权（标题权重 > 摘要）。
quality:   信号加权（被引/venue 分区/代码可得/数据集/OA/近期活跃），归一化 0..1。
license:   越开放越优先（见 common.license_priority）。
最终 score = w_r*relevance + w_q*quality - w_l*license_priority_norm。
"""
from __future__ import annotations

from common import classify_license, license_priority

# 主题短语与权重（标题命中加倍）
RSI_SIGNALS = {
    "recursive self-improvement": 3.0,
    "recursive self improvement": 3.0,
    "self-improving agent": 3.0,
    "self-evolving agent": 3.0,
    "self-evolving": 2.0,
    "self-improving": 2.0,
    "self-improvement": 2.0,
    "self-modifying": 2.5,
    "self-rewarding": 2.0,
    "self-play": 1.5,
    "self-training": 1.5,
    "gödel": 2.5,
    "darwin gödel": 3.0,
    "experience memory": 1.5,
    "reflexion": 1.5,
    "tool creation": 1.5,
    "automated research": 1.5,
    "ai scientist": 1.5,
    "continual learning": 1.0,
    "test-time": 1.0,
    "agent": 0.5,
}

# CCF / 顶会 venue 质量分级 (tier 0=最高, tier 3=一般)
# 对应计算机科学 CCF 分级 + 顶级 AI/ML/NLP/CV 会议/期刊
_VENUE_TIERS: dict[int, list[str]] = {
    0: [  # CCF-A / 顶会顶刊
        "neurips", "nips", "icml", "iclr", "aaai", "ijcai",
        "acl", "emnlp", "naacl", "cvpr", "iccv", "eccv",
        "sigir", "www", "kdd", "sigmod", "vldb", "osdi", "sosp",
        "stoc", "focs", "soda", "crypto", "eurocrypt",
        "nature", "science", "cell", "pnas",
        "jmlr", "tpami", "ai journal", "artificial intelligence",
    ],
    1: [  # CCF-B / 优质会议期刊
        "coling", "eacl", "conll", "tacl",
        "icdm", "cikm", "wsdm", "recsys",
        "icra", "iros", "rss",
        "uai", "aistats", "icaps",
        "tacl", "computational linguistics",
        "icse", "fse", "ase", "issta",
        "mlsys", "fl",
        "arxiv",  # preprint (quality varies, treat as tier-1 baseline for venue)
    ],
    2: [  # CCF-C / workshop 级别
        "workshop", "symposium", "poster",
    ],
}

# venue 名称归一化
_VENUE_NORM: dict[str, int] = {}
for _tier, _names in _VENUE_TIERS.items():
    for _n in _names:
        _VENUE_NORM[_n.lower()] = _tier


def _venue_tier(venue: str) -> int:
    """返回 venue 质量分级 (0=最高 → 3=最低/未知)。"""
    if not venue:
        return 3
    v = venue.lower().strip()
    # 精确匹配
    if v in _VENUE_NORM:
        return _VENUE_NORM[v]
    # 子串匹配（如 "NeurIPS 2025" 匹配 "neurips"）
    for name, tier in _VENUE_NORM.items():
        if name in v:
            return tier
    return 3  # 未知


def _venue_bonus(venue: str) -> float:
    """venue 奖励分 (tier 0→+0.3, tier 1→+0.15, tier 2→+0.05, tier 3→0)。"""
    t = _venue_tier(venue)
    return {0: 0.30, 1: 0.15, 2: 0.05, 3: 0.0}[t]


def relevance_score(title: str, summary: str = "") -> float:
    t = (title or "").lower()
    s = (summary or "").lower()
    score = 0.0
    for phrase, w in RSI_SIGNALS.items():
        if phrase in t:
            score += w * 2.0
        elif phrase in s:
            score += w
    return round(min(score, 20.0), 3)


def quality_score(meta: dict, kind: str = "paper", venue: str = "") -> float:
    """综合质量评分 (0..1)。

    论文: 被引(0.35) + venue(0.30) + OA(0.10) + 代码(0.10) + 数据集(0.08) + 作者(0.07)
    项目: stars(0.50) + 活跃(0.20) + 非归档(0.15) + topics(0.10) + license(0.05)
    """
    m = meta or {}
    sig = 0.0
    if kind == "paper":
        # 被引数: 对数归一化 (0→0, 100→0.5, 1000→0.75, 10000→~1.0)
        cites = m.get("citationCount", m.get("cited_by_count",
                  m.get("is_referenced_by_count", 0))) or 0
        import math
        cite_score = math.log(max(cites, 1) + 1) / math.log(10001)
        sig += cite_score * 0.35

        # venue 质量 (论文可能从 item 级别传入 venue)
        if not venue:
            venue = m.get("venue", m.get("journal_name", "")) or ""
        sig += _venue_bonus(venue)

        # 开放获取
        if m.get("oa_pdf") or m.get("open_access"):
            sig += 0.10
        elif m.get("oa_url"):
            sig += 0.05

        # 代码可得
        if m.get("has_code"):
            sig += 0.10

        # 数据集可得
        if m.get("has_dataset"):
            sig += 0.08

        # 作者（有作者列表 = 更可信）
        authors = m.get("authors", [])
        if authors:
            sig += min(len(authors) / 20.0, 1.0) * 0.07

        # HF Daily Papers 社区热度（upvotes，对数归一化；借鉴 HF 策展信号）
        up = m.get("upvotes", 0) or 0
        if up > 0:
            sig += min(math.log(up + 1) / math.log(1001), 1.0) * 0.05
    else:
        # 项目
        stars = m.get("stars", m.get("stargazers_count", 0)) or 0
        import math
        sig += min(math.log(max(stars, 1)) / math.log(10001), 1.0) * 0.50

        # 近期活跃（有 pushed_at 或 last_activity_at）
        if m.get("pushed_at") or m.get("last_activity_at"):
            sig += 0.20
        elif m.get("updated_at"):
            sig += 0.10

        # 非归档
        if not m.get("archived"):
            sig += 0.15

        # topics 标签
        topics = m.get("topics", [])
        if topics:
            sig += min(len(topics) / 10.0, 1.0) * 0.10

        # 有明确 license
        if m.get("license_name"):
            sig += 0.05

    return round(min(sig, 1.0), 3)


def combined_score(item: dict) -> float:
    rel = item.get("relevance",
                   relevance_score(item.get("title", ""), item.get("summary", "")))
    meta = item.get("meta", {}) or {}
    venue = item.get("venue", "") or meta.get("venue", "")
    qual = item.get("quality", quality_score(meta, item.get("kind", "paper"), venue))
    lp = license_priority(classify_license(item.get("license_name")))
    # license_priority 0..4 → 归一化惩罚 0..0.2
    penalty = (lp / 4.0) * 0.2
    return round(0.55 * (rel / 20.0) + 0.45 * qual - penalty, 4)


def rank(items: list[dict]) -> list[dict]:
    for it in items:
        it["relevance"] = relevance_score(it.get("title", ""), it.get("summary", ""))
        meta = it.get("meta", {}) or {}
        venue = it.get("venue", "") or meta.get("venue", "")
        it["quality"] = quality_score(meta, it.get("kind", "paper"), venue)
        it["license_class"] = classify_license(it.get("license_name"))
        it["score"] = combined_score(it)
    return sorted(items, key=lambda x: -x["score"])