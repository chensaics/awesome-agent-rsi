#!/usr/bin/env python3
"""从所有参考仓库提取论文和项目条目，与当前 README 交叉对比，生成缺失条目报告。

用法:
    python scripts/extract_all.py [--output data/gap-report.json] [--verbose]

从全部 20 个参考仓库提取:
  - 结构化数据 (YAML/JSON): Picrew, adongwanai, Kunlun-Zhu, Junzhou-Chen, TaoJinkai
  - BibTeX: zgcagi (两个 .bib)
  - README.md: ThreeSR, pinkbubblebubble, lobehub, theseus-labs, Omni-Scientist,
    Persdre, fan1997, vicfei, RZRZ-Q, cocacola-lab, fendouai, MdMahadiHasan1,
    Prism-Shadow, Valen-Team

输出: JSON 报告，包含按来源分组的缺失条目列表（不截断）。
"""
import json
import re
import sys
import yaml
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
REFS = ROOT / "开源项目参考"
README = ROOT / "README.md"

# ---- Normalization -----------------------------------------------------------
ARXIV_RE = re.compile(r"(?:arxiv\.org/(?:abs|pdf)/)?((?:\d{4}\.\d{4,5}|[a-z-]+/\d{7})(?:v\d+)?)", re.I)
GITHUB_RE = re.compile(r"github\.com/([a-zA-Z0-9._-]+/[a-zA-Z0-9._-]+)", re.I)


def norm_arxiv(raw: str) -> str:
    m = ARXIV_RE.search(raw)
    return re.sub(r"v\d+$", "", m.group(1)) if m else ""


def norm_github(raw: str) -> str:
    m = GITHUB_RE.search(raw)
    return m.group(1).lower().rstrip("/") if m else ""


# ---- README existing IDs -----------------------------------------------------
def get_existing_ids() -> tuple[set[str], set[str]]:
    text = README.read_text(encoding="utf-8")
    arxiv_ids = set()
    for m in ARXIV_RE.finditer(text):
        aid = re.sub(r"v\d+$", "", m.group(1))
        arxiv_ids.add(aid)
    gh_repos = set()
    for m in GITHUB_RE.finditer(text):
        gh_repos.add(m.group(1).lower().rstrip("/"))
    return arxiv_ids, gh_repos


# ---- Extractors --------------------------------------------------------------
def extract_yaml_entries(path: Path, id_key="arxiv", url_keys=("url", "paper", "paper_url", "repo_url"),
                         title_key="title", summary_keys=("summary_zh", "summary_en", "key_result"),
                         section_key="section", year_key=("date", "year")) -> list[dict]:
    """从 YAML 文件提取条目。"""
    entries = []
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"  [WARN] Failed to load {path}: {e}", file=sys.stderr)
        return entries

    items = data if isinstance(data, list) else data.get("papers", data.get("entries", []))
    if isinstance(data, dict) and not items:
        # flat dict (Kunlun-Zhu style)
        if any(isinstance(v, dict) and "arxiv" in v for v in data.values()):
            items = list(data.values())

    for item in items:
        if not isinstance(item, dict):
            continue
        arxiv_id = norm_arxiv(item.get(id_key, "")) if item.get(id_key) else ""
        gh_repo = ""
        urls = []
        for uk in url_keys:
            v = item.get(uk, "")
            if v:
                urls.append(v)
                if not gh_repo:
                    gh_repo = norm_github(v)

        title = item.get(title_key, "")
        if not title:
            # try alternative keys
            for k in ("name", "short"):
                if item.get(k):
                    title = item[k]
                    break

        summary = ""
        for sk in summary_keys:
            if item.get(sk):
                summary = str(item[sk])[:300]
                break

        section = item.get(section_key, "") or item.get("category", "") or item.get("scope", "") or ""
        year_val = ""
        for yk in year_key:
            yv = item.get(yk, "")
            if yv:
                year_val = str(yv)[:7]  # YYYY or YYYY-MM
                break

        entries.append({
            "arxiv_id": arxiv_id,
            "github_repo": gh_repo,
            "title": str(title)[:300],
            "summary": summary[:300],
            "section": str(section),
            "year": year_val,
            "urls": urls[:3],
        })
    return entries


def extract_json_entries(path: Path, id_keys=("paper_url", "paper"), url_keys=("code", "repo_url"),
                         title_key="title", section_key=("section", "category"),
                         year_key=("date", "year")) -> list[dict]:
    """从 JSON 文件提取条目。"""
    entries = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"  [WARN] Failed to load {path}: {e}", file=sys.stderr)
        return entries

    items = data if isinstance(data, list) else data.get("papers", data.get("entries", []))
    for item in items:
        if not isinstance(item, dict):
            continue

        arxiv_id = ""
        for ik in id_keys:
            if item.get(ik):
                arxiv_id = norm_arxiv(str(item[ik]))
                if arxiv_id:
                    break

        gh_repo = ""
        urls = []
        for uk in url_keys:
            v = item.get(uk, "")
            if v:
                urls.append(v)
                if not gh_repo:
                    gh_repo = norm_github(v)

        title = item.get(title_key, "") or item.get("name", "") or ""

        section = ""
        if isinstance(section_key, tuple):
            for sk in section_key:
                if item.get(sk):
                    section = str(item[sk])
                    break
        else:
            section = str(item.get(section_key, "")) if item.get(section_key) else ""

        year_val = ""
        for yk in year_key:
            yv = item.get(yk, "")
            if yv:
                year_val = str(yv)[:7]
                break

        entries.append({
            "arxiv_id": arxiv_id,
            "github_repo": gh_repo,
            "title": str(title)[:300],
            "summary": str(item.get("key_result", item.get("summary_zh", "")))[:300],
            "section": section,
            "year": year_val,
            "urls": urls[:3],
        })
    return entries


def extract_readme_entries(path: Path, source_name: str) -> list[dict]:
    """从 README.md 文件提取条目（支持多种格式）。

    支持: 子弹链接 / 🔹 链接 / 表格行 / 加粗标题+邻近链接 / HTML <a>。
    过滤内部锚点、徽章图片与通用链接词（Paper/Code 等作为独立条目时）。
    """
    entries = []
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return entries

    badge_hosts = ("img.shields.io", "awesome.re", "githubusercontent.com")
    generic_labels = {
        "paper", "code", "github", "project", "list", "repo", "blog", "data",
        "website", "site", "hf", "model", "models", "leaderboard", "survey",
        "series", "original", "framework", "verified", "link", "pdf", "arxiv",
        "report", "talk", "video", "slides", "demo", "homepage", "page",
        "docs", "doc", "tutorial", "course", "issue", "issues", "pr",
        "release", "releases", "download", "report", "bib", "citation",
        "论文", "代码", "清单", "仓库", "项目", "博客", "数据", "榜单",
        "综述", "系列", "初代", "框架", "链接", "原文", "报告", "演讲",
        "视频", "幻灯片", "主页", "网站", "教程", "课程", "引用",
    }

    def bad_url(url: str) -> bool:
        u = url.lower()
        return (url.startswith("#") or any(h in u for h in badge_hosts)
                or u.split("?")[0].endswith((".svg", ".png", ".jpg", ".jpeg", ".webp", ".gif")))

    def generic(name: str) -> bool:
        return name.lower().strip(" *`") in generic_labels

    def make_entry(name: str, url: str, rest: str) -> dict:
        arxiv_id = norm_arxiv(url) or norm_arxiv(rest)
        gh_repo = norm_github(url) or norm_github(rest)
        year_match = re.search(r"(?:20\d{2})", rest)
        return {
            "arxiv_id": arxiv_id,
            "github_repo": gh_repo,
            "title": name.strip()[:300],
            "summary": rest[:300],
            "section": source_name,
            "year": year_match.group(0) if year_match else "",
            "urls": [url],
        }

    link_re = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
    lines = text.split("\n")

    # Pattern 1: - **[Name](URL)** ... / - [Name](URL) ...（含表格外的子弹链接）
    pattern1 = re.compile(r"^\s*[-*]\s*(?:\*\*)?\[([^\]]+)\]\(([^)]+)\)(?:\*\*)?\s*(.*)$")
    # Pattern 2: 🔹 [Name](URL) (ThreeSR format)
    pattern2 = re.compile(r"^\s*🔹\s*\[([^\]]+)\]\(([^)]+)\)\s*$")
    # Pattern 3: 加粗标题（无链接），链接在本行或后续 4 行内（cocacola-lab / theseus-labs）
    pattern3 = re.compile(r"^\s*(?:[-*]|\d+\.)\s+\*\*([^*]+)\*\*")

    for i, line in enumerate(lines):
        m = pattern1.match(line)
        if m:
            name, url, rest = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
            if not bad_url(url) and not generic(name):
                entries.append(make_entry(name, url, rest))
            continue
        m = pattern2.match(line)
        if m:
            name, url = m.group(1).strip(), m.group(2).strip()
            if not bad_url(url):
                entries.append(make_entry(name, url, ""))
            continue
        if line.lstrip().startswith("|"):
            # 表格行：取第一个非徽章、非通用词的链接作为条目
            for lm in link_re.finditer(line):
                name, url = lm.group(1).strip(), lm.group(2).strip()
                if not bad_url(url) and not generic(name):
                    entries.append(make_entry(name, url, ""))
                    break
            continue
        m = pattern3.match(line)
        if m:
            title = m.group(1).strip()
            if "](" in title:
                continue  # 标题本身是链接，已由 pattern1 处理
            window = "\n".join(lines[i:i + 5])
            best = None
            for lm in link_re.finditer(window):
                url = lm.group(2).strip()
                if bad_url(url):
                    continue
                if norm_arxiv(url):
                    best = url
                    break
                if best is None:
                    best = url
            if best:
                entries.append(make_entry(title, best, ""))

    # Pattern 4: <a href="url">Name</a> (HTML format, lobehub)
    pattern4 = re.compile(r'<a\s+href="([^"]+)"[^>]*>([^<]+)</a>')
    for m in pattern4.finditer(text):
        url = m.group(1).strip()
        name = m.group(2).strip()
        if bad_url(url):
            continue
        arxiv_id = norm_arxiv(url)
        gh_repo = norm_github(url)
        if arxiv_id or gh_repo:
            entries.append({
                "arxiv_id": arxiv_id,
                "github_repo": gh_repo,
                "title": name[:300],
                "summary": "",
                "section": source_name,
                "year": "",
                "urls": [url],
            })

    # 来源内按 (标题, URL) 去重（多模式可能重复命中）
    seen = set()
    uniq = []
    for e in entries:
        key = (e["title"].lower(), e["urls"][0] if e["urls"] else "")
        if key in seen:
            continue
        seen.add(key)
        uniq.append(e)
    return uniq


def extract_bib_entries(path: Path) -> list[dict]:
    """从 BibTeX 文件提取条目。"""
    entries = []
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return entries

    # Match @article{key, ...}
    for block in re.split(r"@\w+\{", text)[1:]:
        arxiv_id = ""
        for m in ARXIV_RE.finditer(block):
            arxiv_id = re.sub(r"v\d+$", "", m.group(1))
            if arxiv_id:
                break
        title_match = re.search(r"title\s*=\s*\{([^}]+)\}", block)
        title = title_match.group(1) if title_match else ""
        year_match = re.search(r"year\s*=\s*\{?(\d{4})\}?", block)
        year_val = year_match.group(1) if year_match else ""

        entries.append({
            "arxiv_id": arxiv_id,
            "github_repo": "",
            "title": title[:300],
            "summary": "",
            "section": "bib",
            "year": year_val,
            "urls": [],
        })
    return entries


# ---- Main extraction ---------------------------------------------------------
def extract_all() -> dict[str, list[dict]]:
    """从所有参考仓库提取条目。"""
    sources: dict[str, list[dict]] = defaultdict(list)

    # --- Structured YAML sources ---
    yaml_sources = [
        ("Picrew", REFS / "Picrew--awesome-rsi/data/projects.yaml"),
        ("adongwanai", REFS / "adongwanai--follow-rsi/data/papers.yaml"),
        ("Kunlun-Zhu", REFS / "Kunlun-Zhu--Awesome-RSI-AI4AI/data/papers.yaml"),
    ]
    for name, p in yaml_sources:
        if p.exists():
            entries = extract_yaml_entries(p)
            sources[name] = entries
            print(f"  {name}: {len(entries)} entries (YAML)")

    # --- Structured JSON sources ---
    json_sources = [
        ("Junzhou-Chen", REFS / "Junzhou-Chen--Awesome-Physical-RSI/data/papers.json"),
        ("TaoJinkai", REFS / "TaoJinkai--Awesome-RSI4Science/papers/papers.json"),
    ]
    for name, p in json_sources:
        if p.exists():
            entries = extract_json_entries(p)
            sources[name] = entries
            print(f"  {name}: {len(entries)} entries (JSON)")

    # --- BibTeX sources ---
    bib_sources = [
        ("zgcagi-harness", REFS / "zgcagi--Harness-RSI/paper/self-evolving-agent-harness-references.bib"),
        ("zgcagi-evolution", REFS / "zgcagi--Harness-RSI/paper/harness-self-evolution-references.bib"),
    ]
    for name, p in bib_sources:
        if p.exists():
            entries = extract_bib_entries(p)
            sources[name] = entries
            print(f"  {name}: {len(entries)} entries (BibTeX)")

    # --- README sources ---
    readme_sources = [
        ("ThreeSR", REFS / "ThreeSR--Awesome-Inference-Time-Scaling/README.md"),
        ("pinkbubblebubble", REFS / "pinkbubblebubble--awesome-rsi/README.md"),
        ("lobehub", REFS / "lobehub--awesome-rsi/README.md"),
        ("theseus-labs", REFS / "theseus-labs-rsi--awesome-rsi/README.md"),
        ("Omni-Scientist", REFS / "Omni-Scientist--Awesome-RSI/README.md"),
        ("Persdre", REFS / "Persdre--awesome-recursive-self-improvement/README.md"),
        ("fan1997", REFS / "fan1997--awesome-infra-rsi/README.md"),
        ("vicfei", REFS / "vicfei--awesome-self-improving-coding-agents/README.md"),
        ("RZRZ-Q", REFS / "RZRZ-Q--awesome-rsi-resources/README.md"),
        ("cocacola-lab", REFS / "cocacola-lab--awesome-embodied-rsi/README.md"),
        ("fendouai", REFS / "fendouai--awesome-rsi-zh/README.md"),
        ("MdMahadiHasan1", REFS / "MdMahadiHasan1--Awesome-Medical-Recursive-Self-Improvement/README.md"),
        ("Prism-Shadow", REFS / "Prism-Shadow--awesome-rsi/README.md"),
        ("Valen-Team", REFS / "Valen-Team--Awesome-RSI/README.md"),
    ]
    for name, p in readme_sources:
        if p.exists():
            entries = extract_readme_entries(p, name)
            sources[name] = entries
            print(f"  {name}: {len(entries)} entries (README)")

    return dict(sources)


def cross_reference(sources: dict[str, list[dict]],
                    existing_arxiv: set[str],
                    existing_github: set[str]) -> dict:
    """交叉引用：找出不在当前 README 中的唯一条目。"""
    # Merge all entries, dedup by arxiv_id first, then github_repo
    seen_arxiv: dict[str, dict] = {}
    seen_github: dict[str, dict] = {}
    no_id_entries: list[dict] = []

    for src_name, entries in sources.items():
        for entry in entries:
            entry["source"] = src_name
            aid = entry["arxiv_id"]
            gid = entry["github_repo"]

            if aid:
                if aid not in seen_arxiv:
                    seen_arxiv[aid] = entry
            elif gid:
                if gid not in seen_github:
                    seen_github[gid] = entry
            else:
                no_id_entries.append(entry)

    # Find missing (not in existing README)
    missing_arxiv = [
        v for k, v in seen_arxiv.items()
        if k not in existing_arxiv
    ]
    missing_github = [
        v for k, v in seen_github.items()
        if k not in existing_github
    ]

    # Sort by source then title
    missing_arxiv.sort(key=lambda e: (e.get("source", ""), e.get("title", "")))
    missing_github.sort(key=lambda e: (e.get("source", ""), e.get("title", "")))

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "summary": {
            "total_unique_arxiv": len(seen_arxiv),
            "total_unique_github": len(seen_github),
            "total_no_id": len(no_id_entries),
            "existing_in_readme_arxiv": len(existing_arxiv),
            "existing_in_readme_github": len(existing_github),
            "missing_arxiv": len(missing_arxiv),
            "missing_github": len(missing_github),
        },
        "missing_arxiv_papers": [
            {
                "arxiv_id": e["arxiv_id"],
                "title": e["title"],
                "source": e["source"],
                "year": e.get("year", ""),
                "section": e.get("section", ""),
                "summary": e.get("summary", "")[:200],
            }
            for e in missing_arxiv
        ],
        "missing_github_projects": [
            {
                "github_repo": e["github_repo"],
                "title": e["title"],
                "source": e["source"],
                "year": e.get("year", ""),
                "summary": e.get("summary", "")[:200],
            }
            for e in missing_github
        ],
    }


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, default=ROOT / "data/gap-report.json",
                    help="Output JSON path (default: data/gap-report.json)")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    print("Extracting existing IDs from README...")
    existing_arxiv, existing_github = get_existing_ids()
    print(f"  arXiv IDs in README: {len(existing_arxiv)}")
    print(f"  GitHub repos in README: {len(existing_github)}")

    print("\nExtracting from reference repos...")
    sources = extract_all()

    total = sum(len(v) for v in sources.values())
    print(f"\nTotal raw entries: {total}")

    print("\nCross-referencing...")
    report = cross_reference(sources, existing_arxiv, existing_github)
    s = report["summary"]

    print(f"\n=== Gap Report ===")
    print(f"Unique arXiv papers in refs:  {s['total_unique_arxiv']}")
    print(f"Already in README:            {s['existing_in_readme_arxiv']}")
    print(f"Missing from README:          {s['missing_arxiv']}")
    print(f"Unique GitHub repos in refs:  {s['total_unique_github']}")
    print(f"Missing from README:          {s['missing_github']}")

    # Write report
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    print(f"\nReport saved to: {args.output}")

    # Print top missing by source
    print("\n=== Missing papers by source ===")
    by_source = defaultdict(int)
    for p in report["missing_arxiv_papers"]:
        by_source[p["source"]] += 1
    for src, count in sorted(by_source.items(), key=lambda x: -x[1]):
        print(f"  {src}: {count}")


if __name__ == "__main__":
    main()