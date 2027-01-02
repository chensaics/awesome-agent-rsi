#!/usr/bin/env python3
"""把 legacy 子弹式 README 解析为结构化 JSON（双语渲染的单一数据源）。

一次性迁移工具：渲染切换后 data/readme-content.json 本身即中文权威数据源，
发布管线直接改 JSON 再重渲染（见 render_readme.py），不再回读渲染产物。

输出 data/readme-content.json:
  chapters: [{num, title, intro, toc, sections: [{title, entries: [...]}]}]
  entry: {title, url, year, type, openness, strength, desc}
  desc 原样保留（含内联链接与「另见 §x」），渲染时再转义表格管道符。

用法:
    python scripts/parse_readme.py [--input README.md] [--output data/readme-content.json]
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from common import ROOT, save_json

LEGACY_ENTRY_RE = re.compile(
    r"^\s*-\s*\*\*\[(.+?)\]\((https?://[^)]+)\)\*\*\s*"
    r"`(\d{4})`\s*`([^`]+)`\s*`([^`]+)`\s*`([^`]+)`\s*—\s*(.+)$"
)
CHAPTER_RE = re.compile(r"^## (\d+)\.\s+(.+?)\s*$")
SECTION_RE = re.compile(r"^### (.+?)\s*$")
TOC_RE = re.compile(r"^(\d+)\.\s+\[(.+?)\]\(#sec-\d+\)\s*—\s*(.+?)\s*$")


def parse(text: str) -> dict:
    chapters: list[dict] = []
    toc: dict[int, str] = {}
    cur_ch: dict | None = None
    cur_sec: dict | None = None
    intro_lines: list[str] = []
    in_intro = False

    def flush_intro():
        nonlocal in_intro, intro_lines
        if cur_ch is not None and intro_lines:
            cur_ch["intro"] = "\n".join(intro_lines).strip()
        intro_lines = []
        in_intro = False

    for line in text.splitlines():
        mt = TOC_RE.match(line)
        if mt:
            toc[int(mt.group(1))] = re.sub(r"（\d+ 条）$|\s*\(\d+ entr(?:y|ies)\)$", "", mt.group(3).strip())
            continue
        m = CHAPTER_RE.match(line)
        if m:
            flush_intro()
            cur_ch = {"num": int(m.group(1)), "title": m.group(2), "intro": "", "sections": []}
            chapters.append(cur_ch)
            cur_sec = None
            in_intro = True
            continue
        if cur_ch is None:
            continue
        ms = SECTION_RE.match(line)
        if ms:
            flush_intro()
            cur_sec = {"title": ms.group(1), "entries": []}
            cur_ch["sections"].append(cur_sec)
            continue
        me = LEGACY_ENTRY_RE.match(line)
        if me:
            flush_intro()
            if cur_sec is None:
                cur_sec = {"title": "", "entries": []}
                cur_ch["sections"].append(cur_sec)
            title, url, year, etype, openness, strength, desc = me.groups()
            cur_sec["entries"].append({
                "title": title.strip(), "url": url.strip(), "year": year,
                "type": etype.strip(), "openness": openness.strip(),
                "strength": strength.strip(), "desc": desc.strip(),
            })
            continue
        if in_intro and line.strip() and not line.startswith(
                ("#", "<a ", "---", "<!--", "<details", "<summary", "</details", "</summary")):
            intro_lines.append(line.strip())
    flush_intro()
    for c in chapters:
        c["toc"] = toc.get(c["num"], "")
    count = sum(len(s["entries"]) for c in chapters for s in c["sections"])
    return {"chapters": chapters, "count": count}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", type=Path, default=ROOT / "README.md")
    ap.add_argument("--output", type=Path, default=ROOT / "data" / "readme-content.json")
    args = ap.parse_args()
    data = parse(args.input.read_text(encoding="utf-8"))
    save_json(data, args.output)
    print(f"parsed {data['count']} entries in {len(data['chapters'])} chapters → {args.output}")
    for c in data["chapters"]:
        n = sum(len(s["entries"]) for s in c["sections"])
        print(f"  ch{c['num']:>2} {c['title']}: {n} entries, {len(c['sections'])} sections")


if __name__ == "__main__":
    main()
