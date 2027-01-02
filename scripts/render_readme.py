#!/usr/bin/env python3
"""从结构化数据渲染双语表格版 README。

数据源（单一事实源）:
  data/readme-content.json   中文权威内容（chapters/sections/entries）
  data/en/meta.json          英文章节标题/引言/小节名/标签映射
  data/en/entries-*.json     英文条目简介（按主链接 URL 键控）
  data/frontmatter.{zh,en}.md  头部/尾部模板（含 {{TOC}} {{CHAPTERS}} {{COUNT}} {{DATE_BADGE}}）

输出:
  README.md        英文（默认）
  README.zh-CN.md  中文

英文简介缺失时回退中文原文并计数告警。--check 只比对不写入（CI 用）。

用法:
    python scripts/render_readme.py [--check]
"""
from __future__ import annotations

import argparse
import glob
import json
from datetime import datetime, timezone
from pathlib import Path

from common import ROOT, get_logger, load_json

LOG = get_logger("rsi.render")
DATA = ROOT / "data"

ZH_HEADERS = ["工作", "年份", "类型", "开源", "强度", "简介"]
EN_HEADERS = ["Work", "Year", "Type", "Openness", "Strength", "Summary"]


def cell(text: str) -> str:
    """表格单元格转义：管道符与换行。"""
    return text.replace("|", "\\|").replace("\r", "").replace("\n", " ").strip()


def load_sources() -> tuple[dict, dict, dict[str, str]]:
    content = load_json(DATA / "readme-content.json")
    meta = load_json(DATA / "en" / "meta.json")
    en_entries: dict[str, str] = {}
    for f in sorted(glob.glob(str(DATA / "en" / "entries-*.json"))):
        en_entries.update(load_json(Path(f)))
    return content, meta, en_entries


def render_table(entries: list[dict], lang: str, meta: dict, en_entries: dict[str, str],
                 fallbacks: list[str]) -> str:
    headers = ZH_HEADERS if lang == "zh" else EN_HEADERS
    lines = ["| " + " | ".join(headers) + " |",
             "| " + " | ".join(["---"] * len(headers)) + " |"]
    labels = meta.get("labels", {})
    for e in entries:
        etype, openness, strength = e["type"], e["openness"], e["strength"]
        if lang == "en":
            etype = labels.get("type", {}).get(etype, etype)
            openness = labels.get("openness", {}).get(openness, openness)
            strength = labels.get("strength", {}).get(strength, strength)
            desc = en_entries.get(e["url"])
            if desc is None:
                desc = e["desc"]
                fallbacks.append(e["url"])
        else:
            desc = e["desc"]
        row = [f"[{cell(e['title'])}]({e['url']})", e["year"], etype, openness, strength, cell(desc)]
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def render_chapters(content: dict, meta: dict, en_entries: dict[str, str],
                    lang: str, fallbacks: list[str]) -> str:
    blocks: list[str] = []
    for ch in content["chapters"]:
        num = ch["num"]
        mch = meta.get("chapters", {}).get(str(num), {})
        if lang == "en":
            title = mch.get("title") or ch["title"]
            intro = mch.get("intro") or ch.get("intro", "")
            en_sections = mch.get("sections", [])
        else:
            title, intro, en_sections = ch["title"], ch.get("intro", ""), []
        parts = [f'<a id="sec-{num}"></a>', "", f"## {num}. {title}", ""]
        if intro:
            parts += [intro, ""]
        n_entries = sum(len(s["entries"]) for s in ch["sections"])
        if n_entries:
            # 只数有标题的小节（第 4/6/9/11/15 章为单个无标题小节）
            n_sec = 0
            for i, sec in enumerate(ch["sections"]):
                t = en_sections[i] if (lang == "en" and i < len(en_sections)) else sec["title"]
                n_sec += bool(t)
            if lang == "zh":
                sec_part = f" · {n_sec} 个小节" if n_sec else ""
                summary = f"<summary>📂 展开条目表（{n_entries} 条{sec_part}）</summary>"
                back = "[⬆ 返回目录](#toc)"
            else:
                ew = "entry" if n_entries == 1 else "entries"
                sec_part = f" · {n_sec} section{'s' if n_sec != 1 else ''}" if n_sec else ""
                summary = f"<summary>📂 Expand entry tables ({n_entries} {ew}{sec_part})</summary>"
                back = "[⬆ Back to Contents](#toc)"
            # </summary> 后的空行是 GitHub 渲染 details 内 markdown 表格的硬要求；
            # 锚点/## 标题/intro 保持在 details 外（CHAPTER_RE 与 #sec-N 深链契约）
            parts += ["<details>", summary, ""]
            for i, sec in enumerate(ch["sections"]):
                sec_title = sec["title"]
                if lang == "en" and i < len(en_sections):
                    sec_title = en_sections[i]
                if sec_title:
                    parts += [f"### {sec_title}", ""]
                parts += [render_table(sec["entries"], lang, meta, en_entries, fallbacks), ""]
            parts += [back, "", "</details>"]
        blocks.append("\n".join(parts).rstrip() + "\n")
    return "\n".join(blocks)


def render_toc(content: dict, meta: dict, lang: str) -> str:
    lines = []
    for ch in content["chapters"]:
        num = ch["num"]
        mch = meta.get("chapters", {}).get(str(num), {})
        title = (mch.get("title") or ch["title"]) if lang == "en" else ch["title"]
        toc = (mch.get("toc") or ch.get("toc", "")) if lang == "en" else ch.get("toc", "")
        suffix = f" — {toc}" if toc else ""
        count = sum(len(s["entries"]) for s in ch["sections"])
        cnt = (f"（{count} 条）" if lang == "zh"
               else f" ({count} {'entry' if count == 1 else 'entries'})")
        lines.append(f"{num}. [{title}](#sec-{num}){suffix}{cnt}")
    return "\n".join(lines)


def render(lang: str, content: dict, meta: dict, en_entries: dict[str, str],
           fallbacks: list[str], date_badge: str) -> str:
    template = (DATA / f"frontmatter.{lang}.md").read_text(encoding="utf-8")
    chapters = render_chapters(content, meta, en_entries, lang, fallbacks)
    toc = render_toc(content, meta, lang)
    out = (template
           .replace("{{DATE_BADGE}}", date_badge)
           .replace("{{COUNT}}", str(content["count"]))
           .replace("{{TOC}}", toc)
           .replace("{{CHAPTERS}}", chapters.rstrip()))
    return out.rstrip() + "\n"


def parse_staged_line(line: str) -> dict | None:
    """把 legacy 子弹式 staged 条目行解析为 entry dict（发布管线用）。"""
    from parse_readme import LEGACY_ENTRY_RE
    m = LEGACY_ENTRY_RE.match(line.strip())
    if not m:
        return None
    title, url, year, etype, openness, strength, desc = m.groups()
    return {"title": title.strip(), "url": url.strip(), "year": year,
            "type": etype.strip(), "openness": openness.strip(),
            "strength": strength.strip(), "desc": desc.strip()}


def insert_entries_into_content(content: dict, by_chapter: dict[str, list[dict]]) -> int:
    """把 {中文章节标题: [entry dict]} 插入结构化内容的对应章节。

    插入到章节最后一个 section，保持年份倒序；章节不存在则跳过。返回插入数。
    """
    inserted = 0
    titles = {c["title"]: c for c in content["chapters"]}
    for chapter, entries in by_chapter.items():
        ch = titles.get(chapter)
        if ch is None or not entries:
            continue
        if not ch["sections"]:
            ch["sections"].append({"title": "", "entries": []})
        sec = ch["sections"][-1]
        for e in entries:
            pos = len(sec["entries"])
            for i, old in enumerate(sec["entries"]):
                try:
                    if int(old["year"]) < int(e["year"]):
                        pos = i
                        break
                except (ValueError, KeyError):
                    continue
            sec["entries"].insert(pos, e)
            inserted += 1
    content["count"] = sum(len(s["entries"]) for c in content["chapters"] for s in c["sections"])
    return inserted


def render_all(check: bool = False) -> dict:
    content, meta, en_entries = load_sources()
    date_badge = datetime.now(timezone.utc).strftime("%Y--%m")
    results = {}
    for lang, filename in (("en", "README.md"), ("zh", "README.zh-CN.md")):
        fallbacks: list[str] = []
        text = render(lang, content, meta, en_entries, fallbacks, date_badge)
        path = ROOT / filename
        if check:
            ok = path.exists() and path.read_text(encoding="utf-8") == text
            results[filename] = {"up_to_date": ok, "fallbacks": len(fallbacks)}
            if not ok:
                LOG.error("%s 与数据源不一致，请运行 python scripts/render_readme.py", filename)
        else:
            path.write_text(text, encoding="utf-8")
            results[filename] = {"bytes": len(text.encode("utf-8")), "fallbacks": len(fallbacks)}
        if fallbacks:
            LOG.warning("%s: %d 条缺英文翻译，回退中文: %s", filename, len(fallbacks),
                        ", ".join(fallbacks[:5]))
    return results


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="只比对渲染结果与磁盘文件，不写入")
    args = ap.parse_args()
    results = render_all(check=args.check)
    print(json.dumps(results, ensure_ascii=False, indent=2))
    if args.check and not all(r["up_to_date"] for r in results.values()):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())