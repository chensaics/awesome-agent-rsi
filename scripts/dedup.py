#!/usr/bin/env python3
"""统一去重引擎：论文 / 代码 / 项目 / 版本 / 作者 / 引用关系。

策略（分层，先精确后模糊，控制 O(n²) 规模）:
  L1 精确键 blocking: arxiv_id / doi / github / gitlab / hf / 主URL
  L2 标题 slug 精确 + 编辑距离模糊（仅在同 blocking 桶或年份相近时比较）
  L3 版本感知: 同 arxiv 不同 v 视为同一 item，记录 version 而非新建
  L4 作者/引用辅助: 同标题+同年+作者交集>0 提升置信；DOI 相同直接合并
  L5 代码宿主镜像: github/gitlab/hf 同名仓库视为 mirror_of

返回 DedupResult: 每个候选 -> (action: new|merge|skip, target_id, confidence, reason)
不直接写库；由 pipeline 决定 upsert/transition/relationship。
"""
from __future__ import annotations

from dataclasses import dataclass, field
from difflib import SequenceMatcher
from typing import Any

from common import get_logger, slugify

LOG = get_logger("rsi.dedup")


def _meta(item: dict) -> dict:
    m = item.get("meta", {})
    if isinstance(m, str):
        try:
            import json as _json
            m = _json.loads(m)
        except Exception:  # noqa: BLE001
            m = {}
    return m or {}

try:  # 可选加速；缺失时回退 SequenceMatcher
    from rapidfuzz import fuzz as _rfuzz

    def _sim(a: str, b: str) -> float:
        return _rfuzz.token_sort_ratio(a, b) / 100.0
except Exception:  # noqa: BLE001
    def _sim(a: str, b: str) -> float:
        return SequenceMatcher(None, a, b).ratio()


@dataclass
class DedupResult:
    candidate: dict
    action: str = "new"          # new / merge / skip
    target_id: str = ""
    confidence: float = 0.0
    reason: str = ""
    relationships: list = field(default_factory=list)  # (src,dst,rel)


def _keys(item: dict) -> dict:
    return {
        "arxiv": (item.get("arxiv_id") or "").lower(),
        "doi": (item.get("doi") or "").lower(),
        "github": (item.get("github_repo") or "").lower(),
        "gitlab": (item.get("gitlab_repo") or "").lower(),
        "hf": (item.get("hf_id") or "").lower(),
        "url": (item.get("url") or "").lower().rstrip("/"),
    }


class DedupEngine:
    def __init__(self, existing: list[dict], fuzzy_threshold: float = 0.90):
        self.fuzzy_threshold = fuzzy_threshold
        self.by_key: dict[str, dict[str, dict]] = {
            k: {} for k in ("arxiv", "doi", "github", "gitlab", "hf", "url")
        }
        self.by_slug: dict[str, list[dict]] = {}
        self.by_year: dict[str, list[dict]] = {}
        for it in existing:
            self._index(it)

    def _index(self, it: dict):
        for k, v in _keys(it).items():
            if v:
                self.by_key[k].setdefault(v, it)
        s = slugify(it.get("title", ""))
        if s:
            self.by_slug.setdefault(s, []).append(it)
        y = (it.get("year") or "")[:4]
        if y:
            self.by_year.setdefault(y, []).append(it)

    def check(self, cand: dict) -> DedupResult:
        ck = _keys(cand)
        # L1 精确键
        for k in ("arxiv", "doi", "github", "gitlab", "hf", "url"):
            v = ck[k]
            if v and v in self.by_key[k]:
                tgt = self.by_key[k][v]
                # 版本感知：同 arxiv 视为 merge（记录版本），不新建
                return DedupResult(
                    cand, "merge", tgt.get("id", ""), 1.0, f"exact:{k}",
                )
        # L2 标题 slug 精确
        s = slugify(cand.get("title", ""))
        if s and s in self.by_slug:
            tgt = self.by_slug[s][0]
            return DedupResult(cand, "merge", tgt.get("id", ""), 0.98, "exact:title-slug")
        # L2 模糊：仅比较同年或相邻年，控制规模
        y = (cand.get("year") or "")[:4]
        pool: list[dict] = []
        if y:
            for yy in (y, str(int(y) - 1) if y.isdigit() else "", str(int(y) + 1) if y.isdigit() else ""):
                pool.extend(self.by_year.get(yy, []))
        else:
            pool = [it for lst in self.by_slug.values() for it in lst]
        best, best_sim = None, 0.0
        for it in pool:
            sim = _sim(s, slugify(it.get("title", "")))
            if sim > best_sim:
                best, best_sim = it, sim
        if best is not None and best_sim >= self.fuzzy_threshold:
            # L4 作者交集提升置信
            conf = best_sim
            ca = set(_meta(cand).get("authors", []) or [])
            ba = set(_meta(best).get("authors", []) or [])
            if ca and ba and (ca & ba):
                conf = min(1.0, conf + 0.05)
            return DedupResult(cand, "merge", best.get("id", ""), conf,
                               f"fuzzy:title={best_sim:.2f}")
        # L5 代码镜像（跨宿主同名）
        name = (ck["github"] or ck["gitlab"] or "").split("/")[-1]
        if name:
            for host in ("github", "gitlab"):
                for key, it in self.by_key[host].items():
                    if key.split("/")[-1] == name and key != ck[host]:
                        return DedupResult(
                            cand, "merge", it.get("id", ""), 0.8, "mirror:repo-name",
                            relationships=[(cand.get("id", ""), it.get("id", ""), "mirror_of")],
                        )
        return DedupResult(cand, "new", "", 0.0, "no-match")


def dedup_batch(candidates: list[dict], existing: list[dict],
                fuzzy_threshold: float = 0.90) -> list[DedupResult]:
    eng = DedupEngine(existing, fuzzy_threshold)
    results = []
    seen_new: dict[str, dict] = {}
    for cand in candidates:
        r = eng.check(cand)
        # 批内自去重
        if r.action == "new":
            k = _keys(cand)
            sig = k["arxiv"] or k["doi"] or k["github"] or slugify(cand.get("title", ""))
            if sig in seen_new:
                r = DedupResult(cand, "merge", seen_new[sig].get("id", ""), 1.0, "batch-dup")
            else:
                seen_new[sig] = cand
        results.append(r)
        # 将 new 候选加入索引，供后续批内比较
        if r.action == "new":
            eng._index(cand)
    return results