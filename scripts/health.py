#!/usr/bin/env python3
"""纵向健康指标 + 单一仪表盘（借鉴 adongwanai health.py + Renovate Dependency Dashboard）。

  - data/health-metrics.json: 按 ISO 周累积核心指标（保留最近 52 周），可看趋势。
  - data/health-report.json:  本次完整快照（含待审 Top10、范围外清单、召回摘要）。
  - docs/dashboard.md:        单一入口仪表盘 —— 状态总览 / 待审 Top / 范围外 /
                              失败重试 / 召回反馈 / 周趋势，一眼掌握全局。

纯本地数据（state.db + 已有报告），无需网络。

用法:
    python scripts/health.py            # 生成快照 + 周指标 + dashboard
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from common import ROOT, get_logger, load_json, save_json
from state import StateStore, STATES
import judge as judge_mod

LOG = get_logger("rsi.health")
METRICS = ROOT / "data" / "health-metrics.json"
REPORT = ROOT / "data" / "health-report.json"
DASHBOARD = ROOT / "docs" / "dashboard.md"
RECALL_REPORT = ROOT / "data" / "recall-report.json"
PIPELINE_REPORT = ROOT / "data" / "pipeline-report.json"
KEEP_WEEKS = 52
_CORE_KEYS = ("total", "states", "license_classes", "judge_total", "judge_verified",
              "has_code", "has_dataset", "out_of_scope", "failed")


def _brief(it: dict) -> dict:
    meta = it.get("meta", {}) or {}
    sc = meta.get("scope") or {}
    return {"id": it.get("id", ""), "title": it.get("title", ""),
            "url": it.get("url", ""), "chapter": it.get("chapter", ""),
            "license_class": it.get("license_class", "unknown"),
            "score": judge_mod.effective_score(it),
            "scope_reason": sc.get("reason", "")}


def snapshot(store: StateStore) -> dict:
    items = store.all_items()
    counts = store.counts_by_state()
    lic: dict[str, int] = {}
    judge_total = judge_verified = has_code = has_dataset = out_of_scope = 0
    pending, oos_pending = [], []
    for it in items:
        lc = it.get("license_class") or "unknown"
        lic[lc] = lic.get(lc, 0) + 1
        meta = it.get("meta", {}) or {}
        j = meta.get("judge") or {}
        if j:
            judge_total += 1
            judge_verified += int(bool(j.get("verified")))
        has_code += int(bool(meta.get("has_code")))
        has_dataset += int(bool(meta.get("has_dataset")))
        sc = meta.get("scope")
        if sc and not sc.get("in_scope"):
            out_of_scope += 1
        if it.get("state") == "pending_review":
            pending.append(it)
            if sc and not sc.get("in_scope"):
                oos_pending.append(it)
    pending.sort(key=lambda x: -judge_mod.effective_score(x))
    recall = load_json(RECALL_REPORT) if RECALL_REPORT.exists() else {}
    pipe = load_json(PIPELINE_REPORT) if PIPELINE_REPORT.exists() else {}
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total": len(items), "states": counts, "license_classes": lic,
        "judge_total": judge_total, "judge_verified": judge_verified,
        "has_code": has_code, "has_dataset": has_dataset,
        "out_of_scope": out_of_scope, "failed": counts.get("failed", 0),
        "pending_top": [_brief(i) for i in pending[:10]],
        "out_of_scope_pending": [_brief(i) for i in oos_pending[:10]],
        "recall_summary": recall.get("summary", ""),
        "pipeline_all_ok": pipe.get("all_ok"),
    }


def render_dashboard(snap: dict, weeks: dict) -> str:
    L = ["# 🩺 RSI 流水线仪表盘", "",
         f"> 生成于 {snap['generated_at']}（`python scripts/health.py`）。"
         "单一入口：状态 / 待审 / 范围外 / 失败 / 召回 / 周趋势。", "",
         "## 状态总览", "", "| 状态 | 数量 |", "| --- | --- |"]
    for s in STATES:
        L.append(f"| {s} | {snap['states'].get(s, 0)} |")
    L += ["", f"总计 **{snap['total']}** 条 · 许可证分布: " +
          ", ".join(f"{k}={v}" for k, v in sorted(snap["license_classes"].items())), "",
          f"信号覆盖: judge {snap['judge_verified']}/{snap['judge_total']} verified · "
          f"has_code {snap['has_code']} · has_dataset {snap['has_dataset']} · "
          f"范围外 {snap['out_of_scope']}", ""]
    if snap.get("pipeline_all_ok") is False:
        L += ["⚠️ 最近一次流水线存在失败阶段，详见 `data/pipeline-report.json`。", ""]
    L += ["## 待审 Top 10（按综合分）", ""]
    if snap["pending_top"]:
        for b in snap["pending_top"]:
            L.append(f"- [{b['title']}]({b['url']}) `{b['chapter']}` "
                     f"`{b['license_class']}` ★{b['score']:.2f}")
        L += ["", "批准: `python scripts/pipeline.py review --approve <id> --reviewer 名字`"]
    else:
        L.append("_当前无待审条目。_")
    L += ["", "## 范围外待人工裁决", ""]
    if snap["out_of_scope_pending"]:
        for b in snap["out_of_scope_pending"]:
            L.append(f"- [{b['title']}]({b['url']}) — {b['scope_reason']}")
        L += ["", "确需收录: `review --approve <id> --force-scope`（显式人工越权，留审计）。"]
    else:
        L.append("_无。_")
    L += ["", "## 失败与重试", "",
          f"failed: **{snap['failed']}** 条。`python scripts/pipeline.py retry` 按指数退避重试。", ""]
    if snap.get("recall_summary"):
        L += ["## 召回反馈", "", snap["recall_summary"],
              "（详见 `data/recall-report.json`；建议关键词供人工采纳）", ""]
    recent = sorted(weeks.keys(), reverse=True)[:8]
    if recent:
        L += ["## 周趋势（最近 8 周）", "",
              "| 周 | 总数 | 待审 | 已发布 | 失败 |", "| --- | --- | --- | --- | --- |"]
        for w in sorted(recent):
            m = weeks[w]
            st = m.get("states", {})
            L.append(f"| {w} | {m.get('total', 0)} | {st.get('pending_review', 0)} "
                     f"| {st.get('published', 0)} | {m.get('failed', 0)} |")
        L.append("")
    L += ["## 更多", "",
          "- 每日发现摘要: [docs/radar.md](radar.md)",
          "- 审核台账: `data/review-ledger.json` · 候选 Issue: 仓库 Issues(label=candidate)",
          "- 晋升提案: `python scripts/promote.py`（PR 式，暂存校验，不直改 README）", ""]
    return "\n".join(L)


def run(metrics_path: Path | None = None, report_path: Path | None = None,
        dashboard_path: Path | None = None, store: StateStore | None = None) -> dict:
    metrics_path = metrics_path or METRICS
    report_path = report_path or REPORT
    dashboard_path = dashboard_path or DASHBOARD
    own_store = store is None
    store = store or StateStore()
    snap = snapshot(store)
    if own_store:
        store.close()
    week = datetime.now(timezone.utc).strftime("%G-W%V")
    metrics = load_json(metrics_path) if metrics_path.exists() else {"weeks": {}}
    weeks = metrics.setdefault("weeks", {})
    weeks[week] = {k: snap[k] for k in _CORE_KEYS}
    for old in sorted(weeks.keys(), reverse=True)[KEEP_WEEKS:]:
        del weeks[old]
    save_json(metrics, metrics_path)
    save_json(snap, report_path)
    dashboard_path.parent.mkdir(parents=True, exist_ok=True)
    dashboard_path.write_text(render_dashboard(snap, weeks), encoding="utf-8")
    LOG.info("health: total=%d pending=%d failed=%d week=%s",
             snap["total"], snap["states"].get("pending_review", 0), snap["failed"], week)
    return snap


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.parse_args()
    snap = run()
    print(json.dumps({k: snap[k] for k in
                      ("total", "states", "judge_total", "judge_verified",
                       "out_of_scope", "failed")}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
