#!/usr/bin/env python3
"""每日雷达摘要 docs/radar.md（借鉴 vicfei radar 的滚动归档思路）。

从 state.db 汇总最近发现/更新的论文与项目，结合 watch-report.json 的仓库动态，
生成人类可读的每日摘要；保留最近 RETENTION_DAYS 天的归档段。

与只建 Issue 相比，radar.md 提供一眼可读的每日全景。纯本地数据，无需网络。

用法:
    python scripts/radar.py                 # 生成/更新 docs/radar.md
    python scripts/radar.py --days 1        # 汇总最近 N 天（默认 1）
    python scripts/radar.py --selftest      # 用内置样例渲染，不读库（CI 冒烟）
"""
from __future__ import annotations

import argparse
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path

from common import ROOT, get_logger, load_json
from state import StateStore

LOG = get_logger("rsi.radar")
RADAR = ROOT / "docs" / "radar.md"
WATCH_REPORT = ROOT / "data" / "watch-report.json"
RETENTION_DAYS = 21
DATE_HDR = re.compile(r"^## (\d{4}-\d{2}-\d{2})\s*$", re.M)


def _recent_items(store: StateStore, days: int) -> list[dict]:
    cutoff = time.time() - days * 86400
    out = []
    for it in store.all_items():
        ts = it.get("updated_at") or it.get("created_at") or 0
        if ts >= cutoff and it.get("state") not in ("rejected", "archived"):
            out.append(it)
    return out


def _fmt_item(it: dict) -> str:
    title = it.get("title", "?")
    url = it.get("url", "")
    year = it.get("year", "") or "?"
    chap = it.get("chapter", "") or "未分类"
    lic = it.get("license_class", "unknown")
    score = it.get("score", 0)
    meta = it.get("meta", {}) or {}
    flags = []
    if meta.get("has_code"):
        flags.append("代码")
    if meta.get("has_dataset"):
        flags.append("数据集")
    if meta.get("oa_pdf") or meta.get("open_access"):
        flags.append("OA")
    j = meta.get("judge") or {}
    if j.get("verified"):
        flags.append(f"judge:{j.get('verdict')}")
    flag_s = (" [" + "/".join(flags) + "]") if flags else ""
    return f"- [{title}]({url}) `{year}` `{chap}` `{lic}` ★{score:.2f}{flag_s}"


def _watch_section() -> list[str]:
    if not WATCH_REPORT.exists():
        return []
    try:
        rep = load_json(WATCH_REPORT)
    except Exception:  # noqa: BLE001
        return []
    lines = []
    for u in rep.get("github_updates", []):
        if not u.get("has_updates"):
            continue
        repo = u.get("repo", "?")
        rel = [r.get("tag") for r in u.get("releases", []) if r.get("tag")]
        ncom = len(u.get("commits", []))
        niss = len(u.get("issues", []))
        parts = []
        if rel:
            parts.append("Release " + ", ".join(rel[:3]))
        if ncom:
            parts.append(f"{ncom} commits")
        if niss:
            parts.append(f"{niss} issues")
        lines.append(f"- **{repo}**: " + " · ".join(parts))
    ref = rep.get("reference_updates", [])
    changed = [r["repo"] for r in ref if r.get("status") == "updated"]
    if changed:
        lines.append(f"- 参考仓库更新: {', '.join(changed[:10])}")
    return lines


def render_today(items: list[dict], watch: list[str], today: str) -> str:
    papers = [i for i in items if i.get("kind") == "paper"]
    projects = [i for i in items if i.get("kind") in ("project", "dataset", "benchmark")]
    papers.sort(key=lambda x: -x.get("score", 0))
    projects.sort(key=lambda x: -x.get("score", 0))
    lines = [f"## {today}", ""]
    lines.append(f"> 新增/更新 {len(items)} 条（论文 {len(papers)} · 项目/数据 {len(projects)}）")
    lines.append("")
    if papers:
        lines.append("### 📄 论文")
        lines += [_fmt_item(i) for i in papers[:40]]
        lines.append("")
    if projects:
        lines.append("### 🛠 项目 / 数据集")
        lines += [_fmt_item(i) for i in projects[:30]]
        lines.append("")
    if watch:
        lines.append("### 🔭 仓库动态")
        lines += watch
        lines.append("")
    if not items and not watch:
        lines.append("_今日无新增。_")
        lines.append("")
    return "\n".join(lines)


def _merge_archive(new_section: str, today: str) -> str:
    """保留最近 RETENTION_DAYS 天的归档段，替换今日段。"""
    header = ("# 📡 RSI 每日雷达\n\n"
              "> 自动生成的每日发现摘要（论文/项目/仓库动态）。"
              f"保留最近 {RETENTION_DAYS} 天。人工收录仍走 candidate Issue 审核。\n\n")
    old = RADAR.read_text(encoding="utf-8") if RADAR.exists() else ""
    # 切分旧归档段
    sections: dict[str, str] = {}
    matches = list(DATE_HDR.finditer(old))
    for idx, m in enumerate(matches):
        start = m.start()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(old)
        sections[m.group(1)] = old[start:end].rstrip() + "\n"
    sections[today] = new_section.rstrip() + "\n"
    # 按日期降序，保留最近 N 天
    keep = sorted(sections.keys(), reverse=True)[:RETENTION_DAYS]
    body = "\n".join(sections[d] for d in keep)
    return header + body


def generate(days: int = 1) -> Path:
    store = StateStore()
    items = _recent_items(store, days)
    store.close()
    watch = _watch_section()
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    section = render_today(items, watch, today)
    RADAR.parent.mkdir(parents=True, exist_ok=True)
    RADAR.write_text(_merge_archive(section, today), encoding="utf-8")
    LOG.info("radar.md updated: %d items, %d watch lines", len(items), len(watch))
    return RADAR


def selftest() -> Path:
    sample = [
        {"kind": "paper", "title": "A Self-Improving Coding Agent", "url": "https://arxiv.org/abs/2601.00001",
         "year": "2026", "chapter": "自我修改智能体与代码自我改进", "license_class": "permissive",
         "score": 0.82, "meta": {"has_code": True, "oa_pdf": "x",
                                 "judge": {"verified": True, "verdict": "include"}}},
        {"kind": "project", "title": "org/self-evolve", "url": "https://github.com/org/self-evolve",
         "year": "2026", "chapter": "开源框架与基础设施", "license_class": "permissive",
         "score": 0.6, "meta": {"has_code": True}},
    ]
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    section = render_today(sample, ["- **org/repo**: Release v1.2 · 3 commits"], today)
    RADAR.parent.mkdir(parents=True, exist_ok=True)
    RADAR.write_text(_merge_archive(section, today), encoding="utf-8")
    return RADAR


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--days", type=int, default=1)
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    path = selftest() if args.selftest else generate(args.days)
    print(f"radar written: {path}")


if __name__ == "__main__":
    main()