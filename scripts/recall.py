#!/usr/bin/env python3
"""召回反馈：对照参考列表检查发现是否漏判，并自动建议新关键词。

借鉴 adongwanai/follow-rsi 的 recall_check.py:
  - 以参考仓库提取的缺失条目(gap-report)为参照集
  - 对每个参照 arXiv ID 判定: never_fetched / excluded / borderline_rejected /
    pending_review / covered
  - 从 never_fetched 的标题里提取高频实词 → 建议新增搜索关键词
  - 纵向指标写入 data/recall-metrics.json（按日期累积）

不改搜索词表（建议供人工采纳）；不下载全文。

用法:
    python scripts/recall.py                 # 生成 data/recall-report.json
    python scripts/recall.py --top 10        # 建议关键词数
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from common import ROOT, get_logger, load_json, save_json, slugify
from state import StateStore

LOG = get_logger("rsi.recall")
GAP_REPORT = ROOT / "data" / "gap-report.json"
REPORT = ROOT / "data" / "recall-report.json"
METRICS = ROOT / "data" / "recall-metrics.json"

STOP = {
    "the", "and", "for", "with", "from", "toward", "towards", "through", "using",
    "agent", "agents", "learning", "language", "model", "models", "large", "self",
    "based", "improving", "recursive", "study", "approach", "method", "framework",
    "via", "into", "that", "this", "these", "those", "are", "can", "will",
}


def _tokens(title: str) -> list[str]:
    return [w for w in re.findall(r"[a-z]{5,}", (title or "").lower()) if w not in STOP]


def _reference_items() -> list[dict]:
    if GAP_REPORT.exists():
        rep = load_json(GAP_REPORT)
        return rep.get("missing_arxiv_papers", [])
    # 回退：实时提取
    import extract_all
    sources = extract_all.extract_all()
    ea, eg = extract_all.get_existing_ids()
    rep = extract_all.cross_reference(sources, ea, eg)
    return rep.get("missing_arxiv_papers", [])


def classify_misses(reference: list[dict], store: StateStore) -> tuple[list, list]:
    misses, pending = [], []
    for ref in reference:
        aid = ref.get("arxiv_id", "")
        if not aid:
            continue
        it = store.find_by_arxiv(aid)
        reason = None
        if it is None:
            reason = "never_fetched"
        else:
            state = it.get("state", "")
            meta = it.get("meta", {}) or {}
            judge = meta.get("judge", {}) if isinstance(meta, dict) else {}
            if state == "rejected":
                reason = ("borderline_rejected"
                          if judge.get("verdict") == "borderline" else "excluded")
            elif state in ("published", "archived"):
                reason = None  # covered
            else:
                pending.append(aid)
        if reason:
            misses.append({"arxiv_id": aid, "title": ref.get("title", ""),
                           "reason": reason, "source": ref.get("source", "")})
    return misses, pending


def suggest_keywords(misses: list[dict], top: int = 8) -> list[str]:
    words = Counter(w for m in misses if m["reason"] == "never_fetched"
                    for w in _tokens(m.get("title", "")))
    return [w for w, _ in words.most_common(top)]


def run(top: int = 8) -> dict:
    store = StateStore()
    reference = _reference_items()
    misses, pending = classify_misses(reference, store)
    store.close()
    counts = dict(Counter(m["reason"] for m in misses))
    suggestions = suggest_keywords(misses, top)
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    report = {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "reference_count": len(reference),
        "missed": len(misses),
        "reasons": counts,
        "pending_review": len(pending),
        "suggested_keywords": suggestions,
        "misses": misses[:200],
        "summary": (f"参照 {len(reference)} 篇，漏判 {len(misses)} 篇"
                    f"（从未抓到 {counts.get('never_fetched', 0)}）→ "
                    f"建议关键词：{'、'.join(suggestions) or '暂无'}"),
    }
    save_json(report, REPORT)
    # 纵向指标
    metrics = load_json(METRICS) if METRICS.exists() else {"days": {}}
    metrics.setdefault("days", {})[today] = {
        "reference": len(reference), "missed": len(misses),
        "never_fetched": counts.get("never_fetched", 0),
        "excluded": counts.get("excluded", 0),
        "borderline_rejected": counts.get("borderline_rejected", 0),
        "pending_review": len(pending),
    }
    save_json(metrics, METRICS)
    LOG.info("%s", report["summary"])
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--top", type=int, default=8)
    args = ap.parse_args()
    rep = run(args.top)
    print(json.dumps({k: rep[k] for k in
                      ("reference_count", "missed", "reasons", "pending_review",
                       "suggested_keywords", "summary")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()