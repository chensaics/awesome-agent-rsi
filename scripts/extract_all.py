#!/usr/bin/env python3
"""从所有参考仓库提取论文和项目条目，与当前 README 交叉对比，生成缺失条目报告。

用法:
    python scripts/extract_all.py [--output data/gap-report.json] [--verbose]

从以下来源提取:
  - 结构化数据 (YAML/JSON): Picrew, adongwanai, Kunlun-Zhu, Junzhou-Chen, TaoJinkai
  - BibTeX: zgcagi
  - README.md: ThreeSR, pinkbubblebubble, lobehub, theseus-labs, Omni-Scientist, Persdre, fan1997, vicfei

输出: JSON 报告，包含按来源分组的缺失条目列表。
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
    """从 README.md 文件提取条目（支持多种格式）。"""
    entries = []
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return entries

    # Pattern 1: - **[Name](URL)** ... (standard awesome list)
    pattern1 = re.compile(r"^\s*[-*]\s*(?:\*\*)?\[([^\]]+)\]\(([^)]+)\)(?:\*\*)?\s*(.*)$", re.M)

    # Pattern 2: 🔹 [Name](URL) (ThreeSR format)
    pattern2 = re.compile(r"^\s*🔹\s*\[([^\]]+)\]\(([^)]+)\)\s*$", re.M)

    # Pattern 3: - [Name](URL) - description (simple format)
    pattern3 = re.compile(r"^\s*[-*]\s*\[([^\]]+)\]\(([^)]+)\)\s*[-—–]\s*(.*)$", re.M)

    # Pattern 4: <a href="url">Name</a> (HTML format, lobehub)
    pattern4 = re.compile(r'<a\s+href="([^"]+)"[^>]*>([^<]+)</a>', re.M)

    for pattern in [pattern1, pattern2, pattern3]:
        for m in pattern.finditer(text):
            name = m.group(1).strip()
            url = m.group(2).strip()
            rest = m.group(3).strip() if m.lastindex and m.lastindex >= 3 else ""

            arxiv_id = norm_arxiv(url) or norm_arxiv(rest)
            gh_repo = norm_github(url) or norm_github(rest)

            year_match = re.search(r"(?:20\d{2})", rest)
            year_val = year_match.group(0) if year_match else ""

            entries.append({
                "arxiv_id": arxiv_id,
                "github_repo": gh_repo,
                "title": name[:300],
                "summary": rest[:300],
                "section": source_name,
                "year": year_val,
                "urls": [url],
            })

    # HTML format (lobehub) - extract arxiv and github links
    for m in pattern4.finditer(text):
        url = m.group(1).strip()
        name = m.group(2).strip()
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

    return entries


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
            for e in missing_arxiv[:500]  # Limit to top 500
        ],
        "missing_github_projects": [
            {
                "github_repo": e["github_repo"],
                "title": e["title"],
                "source": e["source"],
                "year": e.get("year", ""),
                "summary": e.get("summary", "")[:200],
            }
            for e in missing_github[:200]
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