#!/usr/bin/env python3
"""生成 CATALOG.md — 从所有参考仓库提取的完整条目目录。

用法:
    python scripts/generate_catalog.py [--output CATALOG.md]

从 20 个参考仓库提取所有条目，按来源和分类组织，生成完整的补充目录。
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

ARXIV_RE = re.compile(r"(?:arxiv\.org/(?:abs|pdf)/)?((?:\d{4}\.\d{4,5}|[a-z-]+/\d{7})(?:v\d+)?)", re.I)


def norm_arxiv(raw):
    m = ARXIV_RE.search(str(raw))
    return re.sub(r"v\d+$", "", m.group(1)) if m else ""


def load_yaml(path):
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def extract_all_entries():
    """从所有参考仓库提取完整的条目信息。"""
    all_sources = []

    # 1. adongwanai -- Harness Evolution
    data = load_yaml(REFS / "adongwanai--follow-rsi/data/papers.yaml")
    if data:
        papers = data.get("papers", [])
        sections = data.get("meta", {}).get("sections", {})
        entries = []
        for p in papers:
            entries.append({
                "id": p.get("id", ""),
                "title": p.get("title", ""),
                "arxiv": norm_arxiv(p.get("arxiv", "")),
                "year": str(p.get("date", ""))[:4],
                "section": p.get("section", ""),
                "summary": p.get("summary_zh", p.get("summary_en", ""))[:200],
            })
        all_sources.append({
            "name": "adongwanai (Harness Evolution)",
            "url": "https://github.com/adongwanai/follow-rsi",
            "count": len(entries),
            "description": "Harness 自我演化专题综述的论文库，覆盖基础、搜索演化、改进器进化、组件进化、协同进化、评测与综述。",
            "entries": entries,
        })

    # 2. Kunlun-Zhu -- RSI AI4AI
    data = load_yaml(REFS / "Kunlun-Zhu--Awesome-RSI-AI4AI/data/papers.yaml")
    if data:
        entries = []
        for e in data:
            if not isinstance(e, dict):
                continue
            entries.append({
                "id": e.get("key", ""),
                "title": e.get("title", ""),
                "arxiv": norm_arxiv(e.get("arxiv", "")),
                "year": str(e.get("date", ""))[:4],
                "section": e.get("section", ""),
                "summary": e.get("note", "")[:200],
            })
        all_sources.append({
            "name": "Kunlun-Zhu (RSI AI4AI)",
            "url": "https://github.com/Kunlun-Zhu/Awesome-RSI-AI4AI",
            "count": len(entries),
            "description": "AI-for-AI 和 RSI 论文集合，覆盖自博弈、极限理论、AI 科学家、内核优化、安全失败、基准评测等。",
            "entries": entries,
        })

    # 3. Picrew
    data = load_yaml(REFS / "Picrew--awesome-rsi/data/projects.yaml")
    if data:
        entries = []
        for e in data.get("entries", []):
            entries.append({
                "id": e.get("name", ""),
                "title": e.get("name", ""),
                "url": e.get("repo_url", ""),
                "arxiv": "",
                "year": "",
                "section": e.get("category", ""),
                "summary": e.get("summary_zh", e.get("summary_en", ""))[:200],
            })
        all_sources.append({
            "name": "Picrew (Awesome RSI)",
            "url": "https://github.com/Picrew/awesome-rsi",
            "count": len(entries),
            "description": "RSI 研究地图，覆盖模型训练、Harness 自修改、提示/工作流优化、程序进化、技能学习等。",
            "entries": entries,
        })

    # 4. Junzhou-Chen -- Physical RSI
    data = load_json(REFS / "Junzhou-Chen--Awesome-Physical-RSI/data/papers.json")
    if data:
        entries = []
        for e in data:
            paper_url = e.get("paper_url", "")
            entries.append({
                "id": e.get("id", ""),
                "title": e.get("title", ""),
                "arxiv": norm_arxiv(paper_url),
                "year": str(e.get("year", "")),
                "section": e.get("category", ""),
                "summary": e.get("focus", "")[:200],
            })
        all_sources.append({
            "name": "Junzhou-Chen (Physical RSI)",
            "url": "https://github.com/Junzhou-Chen/Awesome-Physical-RSI",
            "count": len(entries),
            "description": "物理/具身领域的 RSI 论文，覆盖自主实践、基准、持续学习、课程、数据、数字智能体、反馈等。",
            "entries": entries,
        })

    # 5. TaoJinkai -- RSI4Science
    data = load_json(REFS / "TaoJinkai--Awesome-RSI4Science/papers/papers.json")
    if data:
        entries = []
        for e in data:
            paper_url = e.get("paper", "")
            entries.append({
                "id": e.get("name", ""),
                "title": e.get("title", ""),
                "arxiv": norm_arxiv(paper_url),
                "year": str(e.get("date", ""))[:4],
                "section": e.get("section", ""),
                "summary": e.get("key_result_zh", e.get("key_result", ""))[:200],
            })
        all_sources.append({
            "name": "TaoJinkai (RSI4Science)",
            "url": "https://github.com/TaoJinkai/Awesome-RSI4Science",
            "count": len(entries),
            "description": "科学发现中的 RSI，覆盖 L1-L4 各级别自主科研及基准、风险、综述与理论。",
            "entries": entries,
        })

    # 6. fan1997 -- infra RSI
    text = (REFS / "fan1997--awesome-infra-rsi/README.md").read_text(encoding="utf-8")
    entries = []
    for m in re.finditer(r'^\s*[-*]\s*(?:\*\*)?\[([^\]]+)\]\(([^)]+)\)(?:\*\*)?\s*(.*)$', text, re.M):
        entries.append({
            "id": m.group(1)[:50],
            "title": m.group(1),
            "arxiv": norm_arxiv(m.group(2) + " " + m.group(3)),
            "year": "",
            "section": "infra",
            "summary": m.group(3)[:200],
        })
    all_sources.append({
        "name": "fan1997 (Infra RSI)",
        "url": "https://github.com/fan1997/awesome-infra-rsi",
        "count": len(entries),
        "description": "推理基础设施的自我改进：GPU 内核、推理引擎、编译器优化等。",
        "entries": entries,
    })

    # 7. vicfei -- self-improving coding agents
    text = (REFS / "vicfei--awesome-self-improving-coding-agents/README.md").read_text(encoding="utf-8")
    entries = []
    for m in re.finditer(r'^\s*[-*]\s*(?:\*\*)?\[([^\]]+)\]\(([^)]+)\)(?:\*\*)?\s*(.*)$', text, re.M):
        entries.append({
            "id": m.group(1)[:50],
            "title": m.group(1),
            "arxiv": norm_arxiv(m.group(2) + " " + m.group(3)),
            "year": "",
            "section": "coding",
            "summary": m.group(3)[:200],
        })
    all_sources.append({
        "name": "vicfei (Self-Improving Coding Agents)",
        "url": "https://github.com/vicfei/awesome-self-improving-coding-agents",
        "count": len(entries),
        "description": "自我改进编码智能体。",
        "entries": entries,
    })

    # 8. ThreeSR -- Inference Time Scaling RSI section
    text = (REFS / "ThreeSR--Awesome-Inference-Time-Scaling/README.md").read_text(encoding="utf-8")
    # Extract Self-Improvement and RSI section
    in_rsi_section = False
    entries = []
    for line in text.split("\n"):
        if "Self-Improvement and RSI" in line:
            in_rsi_section = True
            continue
        if in_rsi_section and line.startswith("##"):
            break
        if in_rsi_section:
            m = re.match(r'^\s*🔹\s*\[([^\]]+)\]\(([^)]+)\)', line)
            if m:
                entries.append({
                    "id": m.group(1)[:50],
                    "title": m.group(1),
                    "arxiv": norm_arxiv(m.group(2)),
                    "year": "",
                    "section": "rsi",
                    "summary": "",
                })
    all_sources.append({
        "name": "ThreeSR (Inference-Time Scaling → RSI section)",
        "url": "https://github.com/ThreeSR/Awesome-Inference-Time-Scaling",
        "count": len(entries),
        "description": "推理时扩展论文列表中的「Self-Improvement and RSI」专题。",
        "entries": entries,
    })

    return all_sources


def generate_catalog(sources):
    """生成 CATALOG.md 内容。"""
    lines = [
        "# 📚 Awesome Agent RSI — 完整条目目录",
        "",
        f"> 自动生成于 {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}",
        f"> 从 {len(sources)} 个参考仓库提取，共 {sum(s['count'] for s in sources)} 条原始条目",
        "",
        "本文档是从所有参考仓库中提取的**完整条目目录**，按来源组织。",
        "主 README.md 收录的是经过人工审核和归类的精选条目。",
        "本文档作为补充参考，包含各来源仓库的原始分类和条目信息。",
        "",
        "---",
        "",
        "## 目录",
        "",
    ]
    for s in sources:
        lines.append(f"- [{s['name']}](#{s['name'].lower().replace(' ', '-').replace('(', '').replace(')', '')}) ({s['count']} 条)")
    lines.append("")

    for s in sources:
        anchor = s['name'].lower().replace(' ', '-').replace('(', '').replace(')', '')
        lines.extend([
            f"## {s['name']}",
            "",
            f"- **仓库**: [{s['url']}]({s['url']})",
            f"- **条目数**: {s['count']}",
            f"- **说明**: {s['description']}",
            "",
        ])

        # Group by section
        by_section = defaultdict(list)
        for e in s['entries']:
            sec = e.get('section', 'other') or 'other'
            by_section[sec].append(e)

        for sec, sec_entries in sorted(by_section.items()):
            lines.append(f"### {sec} ({len(sec_entries)} 条)")
            lines.append("")
            for e in sec_entries[:50]:  # Limit per section
                title = e.get('title', 'Untitled')
                arxiv = e.get('arxiv', '')
                year = e.get('year', '')
                summary = e.get('summary', '')[:150]
                url_text = f"https://arxiv.org/abs/{arxiv}" if arxiv else (e.get('url', '') or '#')
                year_str = f" ({year})" if year else ""
                summary_str = f" — {summary}" if summary else ""
                lines.append(f"- **[{title}]({url_text})**{year_str}{summary_str}")
            if len(sec_entries) > 50:
                lines.append(f"  - *...还有 {len(sec_entries) - 50} 条*")
            lines.append("")
        lines.append("---")
        lines.append("")

    return "\n".join(lines)


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, default=ROOT / "CATALOG.md")
    args = ap.parse_args()

    print("Extracting entries from all reference repos...")
    sources = extract_all_entries()
    total = sum(s['count'] for s in sources)
    print(f"Extracted {total} entries from {len(sources)} sources")

    print(f"Generating {args.output}...")
    catalog = generate_catalog(sources)
    args.output.write_text(catalog, encoding="utf-8")
    print(f"Done: {args.output} ({len(catalog):,} bytes)")


if __name__ == "__main__":
    main()