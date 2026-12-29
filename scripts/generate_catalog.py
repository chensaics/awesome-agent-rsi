#!/usr/bin/env python3
"""生成 CATALOG.md — 从全部 20 个参考仓库提取的完整条目目录。

提取逻辑复用 extract_all.py（与 gap-report 同一套提取器，覆盖全部参考仓库），
按来源和原始分类组织，**不截断**，作为精选 README 的补充全量参考。

用法:
    python scripts/generate_catalog.py [--output CATALOG.md]
"""
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from extract_all import extract_all

ROOT = Path(__file__).resolve().parent.parent

# 来源 → (仓库 URL, 说明)
SOURCE_INFO = {
    "adongwanai": ("https://github.com/adongwanai/follow-rsi",
                   "Harness 自我演化专题综述论文库，覆盖基础、搜索演化、改进器进化、组件进化、协同进化、评测与综述。"),
    "Kunlun-Zhu": ("https://github.com/Kunlun-Zhu/Awesome-RSI-AI4AI",
                   "AI-for-AI 和 RSI 论文集合，覆盖自博弈、极限理论、AI 科学家、内核优化、安全失败、基准评测等。"),
    "Picrew": ("https://github.com/Picrew/awesome-rsi",
               "RSI 研究地图：一手博客、论文与活跃项目，结构化 YAML 数据。"),
    "Junzhou-Chen": ("https://github.com/Junzhou-Chen/Awesome-Physical-RSI",
                     "物理/具身领域的 RSI 论文，覆盖自主实践、基准、持续学习、课程、数据、数字智能体、反馈等。"),
    "TaoJinkai": ("https://github.com/TaoJinkai/Awesome-RSI4Science",
                  "科学发现中的 RSI，覆盖 L1-L4 各级别自主科研及基准、风险、综述与理论。"),
    "zgcagi-harness": ("https://github.com/zgcagi/Harness-RSI",
                       "Harness 自我演化综述参考文献（BibTeX：self-evolving-agent-harness）。"),
    "zgcagi-evolution": ("https://github.com/zgcagi/Harness-RSI",
                         "Harness 自我演化综述参考文献（BibTeX：harness-self-evolution）。"),
    "ThreeSR": ("https://github.com/ThreeSR/Awesome-Inference-Time-Scaling",
                "推理时扩展论文列表，含「Self-Improvement and RSI」专题。"),
    "pinkbubblebubble": ("https://github.com/pinkbubblebubble/awesome-rsi",
                         "高信噪比 RSI 索引：基础、自修改智能体、评测与安全。"),
    "lobehub": ("https://github.com/lobehub/awesome-rsi",
                "LobeHub 维护的 RSI 全景清单，按模型/记忆/外壳/具身/安全等方向组织。"),
    "theseus-labs": ("https://github.com/theseus-labs-rsi/awesome-rsi",
                     "565 篇论文 + L1–L5 自我改进分类学，配套综述 arXiv:2609.11873。"),
    "Omni-Scientist": ("https://github.com/Omni-Scientist/Awesome-RSI",
                       "以「改进回路同时改变改进者本身」为收录判据的论文清单。"),
    "Persdre": ("https://github.com/Persdre/awesome-recursive-self-improvement",
                "RSI 论文与资源清单，覆盖基础理论、自修改智能体、评测与安全。"),
    "fan1997": ("https://github.com/fan1997/awesome-infra-rsi",
                "推理基础设施的自我改进：GPU 内核、推理引擎、编译器优化等。"),
    "vicfei": ("https://github.com/vicfei/awesome-self-improving-coding-agents",
               "自我改进编码智能体，radar 工作流自动刷新。"),
    "RZRZ-Q": ("https://github.com/RZRZ-Q/awesome-rsi-resources",
               "「从论文到可运行改进回路」：Learn/Build/Evaluate 三段式资源清单。"),
    "cocacola-lab": ("https://github.com/cocacola-lab/awesome-embodied-rsi",
                     "具身 RSI 人工审核清单，覆盖机器人策略、技能与世界模型的自我改进。"),
    "fendouai": ("https://github.com/fendouai/awesome-rsi-zh",
                 "lobehub/awesome-rsi 的中文增强版，增补中文资源与近年新工作。"),
    "MdMahadiHasan1": ("https://github.com/MdMahadiHasan1/Awesome-Medical-Recursive-Self-Improvement",
                       "医疗领域自改进 AI：论文、数据集、模型、环境、评估器与资源。"),
    "Prism-Shadow": ("https://github.com/Prism-Shadow/awesome-rsi",
                     "配套网站与 Penguin Harness 实验外壳的 RSI 清单。"),
    "Valen-Team": ("https://github.com/Valen-Team/Awesome-RSI",
                   "按「经验→系统→模型」三层组织的 RSI 论文/代码/基准/模型清单。"),
}


def entry_url(e: dict) -> str:
    if e.get("arxiv_id"):
        return f"https://arxiv.org/abs/{e['arxiv_id']}"
    if e.get("urls"):
        return e["urls"][0]
    if e.get("github_repo"):
        return f"https://github.com/{e['github_repo']}"
    return ""


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", str(text)).strip()


def generate_catalog(sources: dict[str, list[dict]]) -> str:
    total = sum(len(v) for v in sources.values())
    lines = [
        "# 📚 Awesome Agent RSI — 完整条目目录",
        "",
        f"> 自动生成于 {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}",
        f"> 从 {len(sources)} 个来源（20 个参考仓库）提取，共 {total} 条原始条目（未截断）",
        "",
        "本文档是从所有参考仓库中提取的**完整条目目录**，按来源组织。",
        "主 README（[英文](README.md) / [中文](README.zh-CN.md)）收录的是经过人工审核和归类的精选条目；",
        "未收录候选由 `scripts/extract_all.py` 比对后进入审核管线（见 docs/automation.md）。",
        "本文档作为补充参考，保留各来源仓库的原始分类和条目信息。",
        "",
        "---",
        "",
        "## 目录",
        "",
    ]
    names = list(sources.keys())
    for i, name in enumerate(names, 1):
        lines.append(f"- [{name}](#src-{i}) ({len(sources[name])} 条)")
    lines.append("")

    for i, name in enumerate(names, 1):
        entries = sources[name]
        url, desc = SOURCE_INFO.get(name, ("", ""))
        lines.extend([
            f'<a id="src-{i}"></a>',
            "",
            f"## {name}",
            "",
            f"- **仓库**: [{url}]({url})",
            f"- **条目数**: {len(entries)}",
            f"- **说明**: {desc}",
            "",
        ])

        # 来源内按 (title, url) 去重（README 多模式提取可能重复命中同一行）
        seen = set()
        uniq = []
        for e in entries:
            key = (clean(e.get("title", "")).lower(), entry_url(e))
            if key in seen:
                continue
            seen.add(key)
            uniq.append(e)

        by_section = defaultdict(list)
        for e in uniq:
            sec = e.get("section") or "other"
            by_section[sec].append(e)

        for sec, sec_entries in sorted(by_section.items()):
            lines.append(f"### {sec} ({len(sec_entries)} 条)")
            lines.append("")
            for e in sec_entries:
                title = clean(e.get("title", "Untitled")) or "Untitled"
                link = entry_url(e)
                year = str(e.get("year", ""))[:4]
                summary = clean(e.get("summary", ""))[:200]
                year_str = f" ({year})" if year else ""
                summary_str = f" — {summary}" if summary else ""
                if link:
                    lines.append(f"- **[{title}]({link})**{year_str}{summary_str}")
                else:
                    lines.append(f"- **{title}**{year_str}{summary_str}")
            lines.append("")
        lines.extend(["---", ""])

    return "\n".join(lines)


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, default=ROOT / "CATALOG.md")
    args = ap.parse_args()

    print("Extracting entries from all reference repos (via extract_all)...")
    sources = extract_all()
    total = sum(len(v) for v in sources.values())
    print(f"Extracted {total} entries from {len(sources)} sources")

    print(f"Generating {args.output}...")
    catalog = generate_catalog(sources)
    args.output.write_text(catalog, encoding="utf-8")
    print(f"Done: {args.output} ({len(catalog):,} bytes)")


if __name__ == "__main__":
    main()