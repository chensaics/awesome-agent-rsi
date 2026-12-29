#!/usr/bin/env python3
"""全面的重复检测与去重工具。

用法:
    python scripts/dedup_check.py [--threshold 0.85] [--output data/duplicates.json]

检测类型:
  1. 完全重复：相同 arXiv ID 或 GitHub 仓库名出现多次
  2. 近重复标题：Levenshtein 相似度 > 阈值（同一论文的不同版本/预印本）
  3. 项目-论文关联：GitHub 仓库与对应 arXiv 论文同时存在
  4. 跨仓库重复：不同 GitHub URL 指向同一项目（fork/rename）

输出: JSON 报告 + 控制台摘要
"""
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
# 中文渲染版保留中文标签（项目/论文），检测与自动修复以它为准；
# 修复直接改数据源 data/readme-content.json 再重渲染双语 README。
README = ROOT / "README.zh-CN.md"
if not README.exists():
    README = ROOT / "README.md"

ARXIV_RE = re.compile(
    r"arxiv\.org/(?:abs|pdf)/((?:\d{4}\.\d{4,5}|[a-z-]+/\d{7})(?:v\d+)?)", re.I
)
GITHUB_RE = re.compile(r"github\.com/([a-zA-Z0-9._-]+/[a-zA-Z0-9._-]+)", re.I)


def norm_arxiv(raw: str) -> str:
    m = ARXIV_RE.search(str(raw))
    return re.sub(r"v\d+$", "", m.group(1)) if m else ""


def norm_github(raw: str) -> str:
    m = GITHUB_RE.search(str(raw))
    return m.group(1).lower().rstrip("/") if m else ""


def slugify(title: str) -> str:
    """将标题转换为用于比较的标准化 slug。"""
    s = title.lower().strip()
    s = re.sub(r"[^a-z0-9\s]", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


# ---- Entry extraction ---------------------------------------------------------
def extract_entries() -> list[dict]:
    """从 README（表格格式）提取所有条目，只看当前行（不跨越条目边界）。"""
    from validate_readme import TABLE_ROW_RE
    text = README.read_text(encoding="utf-8")
    lines = text.split("\n")
    entries = []

    for i, line in enumerate(lines):
        m = TABLE_ROW_RE.match(line)
        if not m:
            continue
        name, url, year, etype, _openness, strength, desc = m.groups()
        name = name.strip()
        url = url.strip()

        # 仅从主 URL 提取 arXiv ID / GitHub repo
        arxiv_id = norm_arxiv(url)
        github_repo = norm_github(url)

        # 也提取简介单元格内 [代码](link) 和 [论文](link) 中的链接
        inline_arxiv = ""
        inline_github = ""
        for im in re.finditer(r"\[([^\]]*)\]\(([^)]+)\)", desc):
            inline_url = im.group(2)
            if not inline_arxiv:
                inline_arxiv = norm_arxiv(inline_url)
            if not inline_github:
                inline_github = norm_github(inline_url)

        # 优先使用主 URL 的 ID，回退到行内链接
        arxiv_id = arxiv_id or inline_arxiv
        github_repo = github_repo or inline_github

        entries.append(
            {
                "line": i + 1,
                "name": name,
                "url": url,
                "arxiv_id": arxiv_id,
                "github_repo": github_repo,
                "year": year,
                "type": etype,
                "strength": strength,
                "slug": slugify(name),
            }
        )
    return entries


# ---- Detection ----------------------------------------------------------------
def find_exact_duplicates(entries: list[dict]) -> list[dict]:
    """检测相同 arXiv ID 或 GitHub 仓库名的完全重复。
    
    注意: 多个不同论文共享同一代码仓库（如 stanfordnlp/dspy）不算重复。
    仅当主 URL（而非 [代码] 链接）相同或 arXiv ID 相同时才标记。
    """
    arxiv_map: dict[str, list[dict]] = defaultdict(list)
    url_map: dict[str, list[dict]] = defaultdict(list)

    for e in entries:
        if e["arxiv_id"]:
            arxiv_map[e["arxiv_id"]].append(e)
        # 使用主 URL（而非 inline 代码链接）来检测 GitHub 重复
        url_map[e["url"]].append(e)

    dupes = []
    for aid, items in arxiv_map.items():
        if len(items) > 1:
            dupes.append({
                "type": "exact_arxiv",
                "key": aid,
                "entries": [
                    {"line": it["line"], "name": it["name"], "url": it["url"]}
                    for it in items
                ],
            })
    for url, items in url_map.items():
        if len(items) > 1:
            dupes.append({
                "type": "exact_url",
                "key": url,
                "entries": [
                    {"line": it["line"], "name": it["name"], "url": it["url"]}
                    for it in items
                ],
            })
    return dupes


def find_near_duplicates(entries: list[dict], threshold: float = 0.85) -> list[dict]:
    """检测标题相似度 > threshold 的近重复条目（过滤已知假阳性）。"""
    # 已知不同工作但名称相近的白名单（arxiv_id 对）
    ALLOWLIST = {
        frozenset({"2602.06911", "2504.01848"}),  # TamperBench vs PaperBench
    }
    dupes = []
    n = len(entries)
    for i in range(n):
        for j in range(i + 1, n):
            e1, e2 = entries[i], entries[j]
            # 跳过同一 arXiv ID 的条目（已在 exact 中处理）
            if e1["arxiv_id"] and e1["arxiv_id"] == e2["arxiv_id"]:
                continue

            ratio = SequenceMatcher(None, e1["slug"], e2["slug"]).ratio()
            if ratio >= threshold:
                pair = frozenset({e1["arxiv_id"], e2["arxiv_id"]})
                if pair in ALLOWLIST:
                    continue
                dupes.append(
                    {
                        "type": "near_duplicate_title",
                        "similarity": round(ratio, 3),
                        "entries": [
                            {
                                "line": e1["line"],
                                "name": e1["name"],
                                "url": e1["url"],
                                "arxiv_id": e1["arxiv_id"],
                            },
                            {
                                "line": e2["line"],
                                "name": e2["name"],
                                "url": e2["url"],
                                "arxiv_id": e2["arxiv_id"],
                            },
                        ],
                    }
                )
    # 按相似度降序
    dupes.sort(key=lambda d: -d["similarity"])
    return dupes


def find_project_paper_pairs(entries: list[dict]) -> list[dict]:
    """检测指向同一工作的 GitHub 仓库和 arXiv 论文。"""
    # 通过名称相似度匹配
    pairs = []
    projects = [e for e in entries if e["type"] == "项目"]
    papers = [e for e in entries if e["type"] == "论文"]

    for proj in projects:
        for pap in papers:
            # 跳过已通过 arxiv_id 关联的
            if proj["arxiv_id"] and proj["arxiv_id"] == pap["arxiv_id"]:
                continue
            if proj["github_repo"] and proj["github_repo"] == pap["github_repo"]:
                continue

            ratio = SequenceMatcher(None, proj["slug"], pap["slug"]).ratio()
            if ratio >= 0.80:
                pairs.append(
                    {
                        "type": "project_paper_pair",
                        "similarity": round(ratio, 3),
                        "entries": [
                            {
                                "line": proj["line"],
                                "name": proj["name"],
                                "url": proj["url"],
                                "github_repo": proj["github_repo"],
                            },
                            {
                                "line": pap["line"],
                                "name": pap["name"],
                                "url": pap["url"],
                                "arxiv_id": pap["arxiv_id"],
                            },
                        ],
                    }
                )
    pairs.sort(key=lambda d: -d["similarity"])
    return pairs


def find_no_id_entries(entries: list[dict]) -> list[dict]:
    """找出既无 arXiv ID 也无 GitHub 仓库的条目。"""
    return [
        {"line": e["line"], "name": e["name"], "url": e["url"]}
        for e in entries
        if not e["arxiv_id"] and not e["github_repo"]
    ]


# ---- Init caches for discover scripts ----------------------------------------
def init_caches() -> None:
    """初始化 discover 脚本需要的缓存文件。"""
    entries = extract_entries()

    arxiv_cache_path = ROOT / "data" / "arxiv-cache.json"
    github_cache_path = ROOT / "data" / "github-cache.json"

    # Load existing or create new
    arxiv_cache = {}
    github_cache = {}

    if arxiv_cache_path.exists():
        arxiv_cache = json.loads(arxiv_cache_path.read_text(encoding="utf-8"))
    if github_cache_path.exists():
        github_cache = json.loads(github_cache_path.read_text(encoding="utf-8"))

    # 将所有 README 中已有的 ID 标记为已出现（设为 3 以静默）
    for e in entries:
        if e["arxiv_id"] and e["arxiv_id"] not in arxiv_cache:
            arxiv_cache[e["arxiv_id"]] = 3
        if e["github_repo"] and e["github_repo"] not in github_cache:
            github_cache[e["github_repo"]] = 3

    arxiv_cache_path.parent.mkdir(parents=True, exist_ok=True)
    github_cache_path.parent.mkdir(parents=True, exist_ok=True)
    arxiv_cache_path.write_text(
        json.dumps(arxiv_cache, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    github_cache_path.write_text(
        json.dumps(github_cache, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    print(f"Initialized arxiv-cache.json: {len(arxiv_cache)} IDs")
    print(f"Initialized github-cache.json: {len(github_cache)} IDs")


# ---- Main --------------------------------------------------------------------
def main():
    import argparse

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--threshold",
        type=float,
        default=0.85,
        help="Title similarity threshold (default: 0.85)",
    )
    ap.add_argument(
        "--output",
        type=Path,
        default=ROOT / "data" / "duplicates.json",
        help="Output JSON path",
    )
    ap.add_argument("--init-caches", action="store_true", help="Initialize cache files")
    ap.add_argument(
        "--fix",
        action="store_true",
        help="Auto-remove exact duplicates from README",
    )
    ap.add_argument(
        "--strict",
        action="store_true",
        help="Treat near-duplicate titles as blocking errors (default: warn only)",
    )
    args = ap.parse_args()

    if args.init_caches:
        init_caches()
        return

    print("Extracting entries from README...")
    entries = extract_entries()
    print(f"  Total: {len(entries)}")

    with_arxiv = sum(1 for e in entries if e["arxiv_id"])
    with_github = sum(1 for e in entries if e["github_repo"])
    no_id = sum(1 for e in entries if not e["arxiv_id"] and not e["github_repo"])
    print(f"  With arXiv ID: {with_arxiv}")
    print(f"  With GitHub repo: {with_github}")
    print(f"  No standard ID: {no_id}")

    # Run all checks
    print("\n--- Exact Duplicates ---")
    exact = find_exact_duplicates(entries)
    if exact:
        for d in exact:
            lines_str = ", ".join(f"L{e['line']}" for e in d["entries"])
            print(f"  [{d['type']}] {d['key']}: {lines_str}")
    else:
        print("  ✅ None found")

    print(f"\n--- Near Duplicates (title similarity > {args.threshold}) ---")
    near = find_near_duplicates(entries, threshold=args.threshold)
    if near:
        for d in near:
            e1, e2 = d["entries"]
            print(f"  {d['similarity']:.3f}: L{e1['line']} ↔ L{e2['line']}")
            print(f"    \"{e1['name'][:70]}\"")
            print(f"    \"{e2['name'][:70]}\"")
            if e1["arxiv_id"] != e2["arxiv_id"]:
                print(f"    arXiv: {e1['arxiv_id']} ↔ {e2['arxiv_id']}")
    else:
        print("  ✅ None found")

    print("\n--- Project-Paper Pairs ---")
    pairs = find_project_paper_pairs(entries)
    if pairs:
        for d in pairs[:20]:
            e1, e2 = d["entries"]
            print(f"  {d['similarity']:.3f}: L{e1['line']}(项目) ↔ L{e2['line']}(论文)")
            print(f"    \"{e1['name'][:60]}\"")
            print(f"    \"{e2['name'][:60]}\"")
    else:
        print("  ✅ None found")

    no_id_entries = find_no_id_entries(entries)
    print(f"\n--- Entries Without Standard ID ---")
    print(f"  Count: {len(no_id_entries)}")
    if no_id_entries:
        print("  Sample:")
        for e in no_id_entries[:5]:
            print(f"    L{e['line']}: {e['name'][:70]}")

    # Build report
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "summary": {
            "total_entries": len(entries),
            "with_arxiv_id": with_arxiv,
            "with_github_repo": with_github,
            "no_standard_id": len(no_id_entries),
            "exact_duplicates": len(exact),
            "near_duplicates": len(near),
            "project_paper_pairs": len(pairs),
        },
        "exact_duplicates": exact,
        "near_duplicates": near,
        "project_paper_pairs": pairs,
        "no_id_entries": no_id_entries,
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(report, ensure_ascii=False, indent=2, default=str), encoding="utf-8"
    )
    print(f"\nReport saved to: {args.output}")

    # Auto-fix exact duplicates: 改数据源后重渲染双语 README（保持单一事实源）
    if args.fix and exact:
        print("\n--- Auto-fixing exact duplicates ---")
        from common import load_json, save_json
        from render_readme import render_all
        content_path = ROOT / "data" / "readme-content.json"
        content = load_json(content_path)
        removed = 0
        for d in exact:
            # Keep first occurrence, remove rest (by primary URL)
            for entry in d["entries"][1:]:
                url = entry["url"]
                for c in content["chapters"]:
                    for s in c["sections"]:
                        before = len(s["entries"])
                        s["entries"] = [e for e in s["entries"] if e["url"] != url]
                        removed += before - len(s["entries"])
        content["count"] = sum(len(s["entries"]) for c in content["chapters"]
                               for s in c["sections"])
        save_json(content, content_path)
        render_all()
        print(f"Removed {removed} duplicate entries from data source; READMEs re-rendered")

    # Return exit code: exact dup always blocks; near dup blocks only with --strict
    has_blocking = bool(exact) or (bool(near) and args.strict)
    if has_blocking:
        print(f"\n⚠️  Blocking issues: {len(exact)} exact"
              + (f" + {len(near)} near (strict)" if args.strict and near else ""))
    elif near:
        print(f"\n⚠️  {len(near)} near-duplicate warning(s) (non-blocking; review manually)")
    else:
        print("\n✅ All clear — no duplicates detected")
    return int(has_blocking)


if __name__ == "__main__":
    sys.exit(main())