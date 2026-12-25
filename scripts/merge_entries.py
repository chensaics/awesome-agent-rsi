#!/usr/bin/env python3
"""从参考仓库提取缺失条目的详细信息，生成可插入 README 的格式化条目。

用法：
    python scripts/merge_entries.py [--source Kunlun-Zhu] [--limit 50] [--output new-entries.md]

读取 gap-report.json，从对应参考仓库提取每个缺失条目的完整元数据，
按现有 README 的分类体系归类，输出格式化的 Markdown 条目。
"""
import json
import re
import sys
import yaml
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFS = ROOT / "开源项目参考"
README = ROOT / "README.md"
GAP_REPORT = ROOT / "data/gap-report.json"

# ---- Category mapping: reference repo sections → README chapters ----
# Maps reference repo categories to README chapter indices
SECTION_MAP = {
    # Kunlun-Zhu → README
    "surveys.rsi": "综述与理论方法",
    "surveys.ai-scientist": "自动化 AI 研发与科学发现",
    "surveys.position": "综述与理论方法",
    "surveys.harness": "综述与理论方法",
    "foundations.classic": "综述与理论方法",
    "foundations.theory": "综述与理论方法",
    "rsi.self-play": "训练与蒸馏",
    "rsi.self-training": "训练与蒸馏",
    "rsi.self-reward": "训练与蒸馏",
    "rsi.self-adapt": "自我修改智能体与代码自我改进",
    "rsi.frontier": "开放式探索与进化搜索",
    "rsi.limits": "安全、对齐与内省",
    "ai4ai.scientist": "自动化 AI 研发与科学发现",
    "ai4ai.mle": "自动化 AI 研发与科学发现",
    "ai4ai.ideation": "自动化 AI 研发与科学发现",
    "ai4ai.kernels": "工具创造与环境交互",
    "ai4ai.data": "基准、数据集与环境",
    "ai4ai.architecture": "自动化 AI 研发与科学发现",
    "ai4ai.alignment": "安全、对齐与内省",
    "ai4ai.writing-review": "自动评测与反馈",
    "ai4ai.discovery": "开放式探索与进化搜索",
    "safety.failures": "安全、对齐与内省",
    "safety.frameworks": "安全、对齐与内省",
    "safety.forecasting": "安全、对齐与内省",
    "evaluation.benchmarks": "基准、数据集与环境",
    "evaluation.measurement": "自动评测与反馈",
    "background.refine": "自动评测与反馈",
    # adongwanai → README
    "foundations": "综述与理论方法",
    "evolve_main": "自我修改智能体与代码自我改进",
    "generalize": "综述与理论方法",
    "evidence_selection": "自动评测与反馈",
    "improver": "自我修改智能体与代码自我改进",
    "component": "记忆与经验积累",
    "coevolution": "多智能体协作与共同进化",
    "evaluation": "自动评测与反馈",
    "survey_theory": "综述与理论方法",
    "candidates": "综述与理论方法",
    # Picrew → README
    "Models / Training Research": "自动化 AI 研发与科学发现",
    "Models / Recursive Self-Training": "训练与蒸馏",
    "Harness / Self-Modification": "自我修改智能体与代码自我改进",
    "Harness / Prompt and Workflow Optimization": "提示词与工作流自我改进",
    "Artifacts / Program Evolution": "开放式探索与进化搜索",
    "Artifacts / Learned Skills": "工具创造与环境交互",
    "Essential Readings / Primary Research": "综述与理论方法",
    "Papers / Models": "训练与蒸馏",
    "Papers / Harness": "自我修改智能体与代码自我改进",
    "Papers / Theory and Evaluation": "自动评测与反馈",
}

# Kunlun-Zhu scope → strength mapping
SCOPE_STRENGTH = {
    "core-rsi": "递归",
    "core-ai4ai": "持久",
    "support": "支撑",
    "background": "支撑",
}


def load_kunlun_zhu_data() -> dict:
    """Load all Kunlun-Zhu papers for rich metadata."""
    path = REFS / "Kunlun-Zhu--Awesome-RSI-AI4AI/data/papers.yaml"
    if not path.exists():
        return {}
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    return {e.get("arxiv", ""): e for e in raw if isinstance(e, dict) and e.get("arxiv")}


def load_adongwanai_data() -> dict:
    """Load all adongwanai papers for rich metadata."""
    path = REFS / "adongwanai--follow-rsi/data/papers.yaml"
    if not path.exists():
        return {}
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    return {e.get("arxiv", ""): e for e in raw.get("papers", []) if isinstance(e, dict) and e.get("arxiv")}


def load_picrew_data() -> dict:
    """Load all Picrew entries."""
    path = REFS / "Picrew--awesome-rsi/data/projects.yaml"
    if not path.exists():
        return {}
    raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    by_name = {}
    for e in raw.get("entries", []):
        key = e.get("repo_url", "") or e.get("name", "")
        by_name[key] = e
    return by_name


def map_to_chapter(section: str, source: str) -> str:
    """Map reference repo section to README chapter."""
    key = section.replace("papers.", "").replace("rsi.", "")
    # Try direct match
    for prefix, chapter in SECTION_MAP.items():
        if section == prefix or section.startswith(prefix + ".") or prefix.startswith(section):
            return chapter
    # Fallback by source
    if "survey" in section.lower() or "theory" in section.lower():
        return "综述与理论方法"
    if "benchmark" in section.lower() or "data" in section.lower():
        return "基准、数据集与环境"
    if "safety" in section.lower() or "limit" in section.lower():
        return "安全、对齐与内省"
    if "agent" in section.lower() or "self" in section.lower():
        return "自我修改智能体与代码自我改进"
    return "综述与理论方法"


def format_entry(paper: dict, source: str) -> str:
    """Format a single paper/project entry for README."""
    arxiv_id = paper.get("arxiv_id", "")
    title = paper.get("title", "Untitled")
    year = paper.get("year", "")[:4] or "?"
    section = paper.get("section", "")

    # Determine type and strength
    etype = "论文"
    strength = "持久"
    openness = "❔ 未确认"

    if source == "Kunlun-Zhu":
        kz = paper.get("_kz_data", {})
        scope = kz.get("scope", "")
        strength = SCOPE_STRENGTH.get(scope, "持久")
        if kz.get("code"):
            openness = "✅ 开源" if "github" in str(kz.get("code", "")) else "🔓 部分开源"
        venue = kz.get("venue", "")
        if venue:
            title += f" ({venue})"

    elif source == "adongwanai":
        ad = paper.get("_ad_data", {})
        if ad.get("must_read"):
            strength = "递归" if ad.get("evidence", {}).get("who_edits") == "self" else "持久"
        if ad.get("code"):
            openness = "✅ 开源"

    summary = paper.get("summary", "")[:120] or title[:120]
    mechanism = ""
    if paper.get("_kz_data", {}).get("note"):
        mechanism = paper["_kz_data"]["note"][:80]
    elif paper.get("_kz_data", {}).get("locus"):
        mechanism = f"Locus: {paper['_kz_data']['locus']}"

    # Build URLs
    url = ""
    if arxiv_id:
        url = f"https://arxiv.org/abs/{arxiv_id}"
    elif paper.get("urls"):
        url = paper["urls"][0]

    code_url = ""
    if paper.get("_kz_data", {}).get("code"):
        code_url = paper["_kz_data"]["code"]

    lines = []
    entry_line = f"- **[{title}]({url})** `{year}` `{etype}` `{openness}` `{strength}` — {summary}"
    lines.append(entry_line)

    if mechanism:
        lines[-1] += f" **机制**：{mechanism}。"

    extras = []
    if code_url:
        extras.append(f"[代码]({code_url})")
    if arxiv_id:
        extras.append(f"[论文](https://arxiv.org/abs/{arxiv_id})")
    if extras:
        lines[-1] += " " + " · ".join(extras)

    return "\n".join(lines)


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", help="Filter by source repo name (e.g. Kunlun-Zhu)")
    ap.add_argument("--limit", type=int, default=100, help="Max entries to generate")
    ap.add_argument("--output", type=Path, default=ROOT / "data/new-entries.md")
    ap.add_argument("--min-year", type=int, default=2023, help="Minimum year filter")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    if not GAP_REPORT.exists():
        print("Run scripts/extract_all.py first to generate gap-report.json", file=sys.stderr)
        sys.exit(1)

    report = json.loads(GAP_REPORT.read_text(encoding="utf-8"))
    missing = report["missing_arxiv_papers"]

    # Filter
    if args.source:
        missing = [p for p in missing if p["source"] == args.source]
    missing = [p for p in missing if p.get("year", "0")[:4].isdigit() and int(p["year"][:4]) >= args.min_year]

    # Sort by year desc, then arxiv_id desc
    missing.sort(key=lambda p: (p.get("year", "0"), p.get("arxiv_id", "0")), reverse=True)

    # Load rich metadata
    kz_data = load_kunlun_zhu_data()
    ad_data = load_adongwanai_data()
    picrew_data = load_picrew_data()

    # Attach rich metadata
    for paper in missing:
        aid = paper.get("arxiv_id", "")
        src = paper.get("source", "")
        if src == "Kunlun-Zhu" and aid in kz_data:
            paper["_kz_data"] = kz_data[aid]
        elif src == "adongwanai" and aid in ad_data:
            paper["_ad_data"] = ad_data[aid]

    # Take top N
    selected = missing[:args.limit]

    # Group by chapter
    by_chapter: dict[str, list] = defaultdict(list)
    for paper in selected:
        chapter = map_to_chapter(paper.get("section", ""), paper.get("source", ""))
        by_chapter[chapter].append(paper)

    # Generate output
    output_lines = [
        f"<!-- Auto-generated by scripts/merge_entries.py at {datetime.now(timezone.utc).isoformat()} -->",
        f"<!-- Source: gap-report.json, limit={args.limit}, source_filter={args.source or 'all'} -->",
        f"<!-- Total entries: {len(selected)} -->",
        "",
    ]

    for chapter in sorted(by_chapter.keys()):
        papers = by_chapter[chapter]
        output_lines.append(f"### {chapter} ({len(papers)} 条新增)")
        output_lines.append("")
        for paper in papers:
            output_lines.append(format_entry(paper, paper.get("source", "")))
            output_lines.append("")
        output_lines.append("")

    result = "\n".join(output_lines)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(result, encoding="utf-8")
    print(f"Generated {len(selected)} formatted entries → {args.output}")

    # Summary by chapter
    print("\nEntries by chapter:")
    for chapter, papers in sorted(by_chapter.items()):
        print(f"  {chapter}: {len(papers)}")


if __name__ == "__main__":
    main()