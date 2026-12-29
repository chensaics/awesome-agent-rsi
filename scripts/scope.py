#!/usr/bin/env python3
"""发布范围门控（借鉴 adongwanai/follow-rsi 的 scope.py）。

在 review/publish 前显式判定条目是否属于 RSI 收录范围（方向判定 + out_of_scope），
避免「分类了但不该收」的条目混入 candidate Issue 与 README。

判定规则（可复现、零成本，按优先级）:
  1. judge verified 且 verdict=exclude → out_of_scope（LLM 明确排除，仍留人工复核）
  2. 来源为参考仓库/gap（ref:/gap:）→ in_scope（人工策展清单，天然在范围内）
  3. judge verified 且 verdict=include → in_scope
  4. 规则相关性分 >= 2.0（至少一个中等强度 RSI 信号）→ in_scope
  5. 带 mechanism:* 标签 → in_scope
  6. 其余 → out_of_scope（no-rsi-signal）

门控语义:
  - review 阶段: out_of_scope 不建 candidate Issue，但在 ledger 中单列供人工裁决。
  - publish 阶段: out_of_scope 即使 approved 也跳过，除非人工显式
    `review --approve --force-scope`（写入 meta.scope.override=True）。
  - 人工闸门永远优先于机器判定；本模块只提议，不自动拒绝。
"""
from __future__ import annotations

import json

import rank as rank_mod

REL_THRESHOLD = 2.0


def _meta(item: dict) -> dict:
    meta = item.get("meta", {}) or {}
    if isinstance(meta, str):
        try:
            meta = json.loads(meta)
        except Exception:  # noqa: BLE001
            meta = {}
    return meta


def assess(item: dict) -> dict:
    """返回 {in_scope, reason, direction}。direction 用章节表达研究方向。"""
    meta = _meta(item)
    judge = meta.get("judge") or {}
    src = item.get("source", "") or ""
    direction = item.get("chapter", "") or "未分类"

    def out(reason: str) -> dict:
        return {"in_scope": False, "reason": reason, "direction": direction}

    def ok(reason: str) -> dict:
        return {"in_scope": True, "reason": reason, "direction": direction}

    if judge.get("verified") and judge.get("verdict") == "exclude":
        return out("judge-exclude")
    if src.startswith(("ref:", "gap:")):
        return ok("curated-reference")
    if judge.get("verified") and judge.get("verdict") == "include":
        return ok("judge-include")
    rel = item.get("relevance") or rank_mod.relevance_score(
        item.get("title", ""), item.get("summary", ""))
    if rel >= REL_THRESHOLD:
        return ok("keyword-signal")
    if any(str(t).startswith("mechanism:") for t in item.get("tags", []) or []):
        return ok("mechanism-tag")
    return out("no-rsi-signal")


def publishable(items: list[dict]) -> tuple[list[dict], list[dict]]:
    """把 approved 条目分成 (可发布, 范围外跳过)。

    无 scope 记录（历史人工批准）视为可发布；out_of_scope 需 override 才放行。
    """
    ok, skipped = [], []
    for it in items:
        sc = _meta(it).get("scope")
        if sc and not sc.get("in_scope") and not sc.get("override"):
            skipped.append(it)
        else:
            ok.append(it)
    return ok, skipped
