#!/usr/bin/env python3
"""从 arXiv API 搜索与 Agent RSI 相关的最新论文。

用法:
    python scripts/discover_arxiv.py [--days 7] [--limit 50] [--output results.json] [--create-issues]

特性:
- 多组关键词分别搜索 arXiv API (Atom feed)，按提交日期降序;
- 与 README 已收录 ID 及历史发现缓存去重;
- 生成 JSON 候选清单，可选创建 GitHub Issues 供人工审核;
- 支持 --dry-run 预览模式。
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from common import (
    ARXIV_QUERIES,
    ISSUES_DIR,
    ROOT,
    load_existing_ids,
    normalize_arxiv_id,
    save_json,
    setup_logging,
)

ATOM_NS = {"a": "http://www.w3.org/2005/Atom"}
UA = {"User-Agent": "awesome-agent-rsi/1.0 (automated paper discovery; contact: repo owner)"}
CACHE_FILE = ROOT / "data" / "arxiv-cache.json"


def parse_arxiv_feed(xml_bytes: bytes) -> list[dict]:
    """解析 arXiv Atom feed，返回论文列表。"""
    entries = []
    root = ET.fromstring(xml_bytes)
    for entry in root.findall("a:entry", ATOM_NS):
        raw_id = entry.findtext("a:id", namespaces=ATOM_NS)
        title = entry.findtext("a:title", namespaces=ATOM_NS)
        abstract = entry.findtext("a:summary", namespaces=ATOM_NS)
        published = entry.findtext("a:published", namespaces=ATOM_NS)
        if not raw_id or not title or not abstract:
            continue
        try:
            pid = normalize_arxiv_id(raw_id)
        except ValueError:
            continue
        entries.append({
            "arxiv_id": pid,
            "title": title.strip().replace("\n", " "),
            "abstract": abstract.strip().replace("\n", " "),
            "published": published or "",
            "url": f"https://arxiv.org/abs/{pid}",
            "source": "arxiv",
        })
    return entries


def search_arxiv(query: str, max_results: int = 50) -> list[dict]:
    """单次 arXiv API 搜索。"""
    params = urlencode({
        "search_query": query,
        "start": 0,
        "max_results": max_results,
        "sortBy": "submittedDate",
        "sortOrder": "descending",
    })
    url = f"https://export.arxiv.org/api/query?{params}"
    req = Request(url, headers=UA)
    for attempt in range(3):
        try:
            with urlopen(req, timeout=60) as resp:
                return parse_arxiv_feed(resp.read())
        except Exception as e:
            if attempt < 2:
                time.sleep(5 * (attempt + 1))
            else:
                print(f"  [WARN] arXiv query failed: {e}", file=sys.stderr)
                return []
    return []


def load_cache() -> dict:
    """加载历史发现缓存 (arxiv_id → 之前出现过的次数)。"""
    if CACHE_FILE.exists():
        return json.loads(CACHE_FILE.read_text(encoding="utf-8"))
    return {}


def save_cache(cache: dict) -> None:
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    CACHE_FILE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")


def deduplicate(entries: list[dict], existing_ids: set[str], cache: dict) -> list[dict]:
    """去重：排除已收录 ID 和已在缓存中出现 3 次以上的条目。"""
    result = []
    for entry in entries:
        pid = entry["arxiv_id"]
        if pid in existing_ids:
            continue
        count = cache.get(pid, 0)
        if count >= 3:
            continue
        cache[pid] = count + 1
        result.append(entry)
    return result


def filter_by_date(entries: list[dict], days: int) -> list[dict]:
    """只保留最近 N 天内的条目（根据 published 字段）。"""
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    filtered = []
    for entry in entries:
        pub = entry.get("published", "")
        if pub:
            try:
                pub_dt = datetime.fromisoformat(pub.replace("Z", "+00:00"))
                if pub_dt >= cutoff:
                    filtered.append(entry)
            except (ValueError, TypeError):
                # 无法解析日期则保留
                filtered.append(entry)
        else:
            filtered.append(entry)
    return filtered


def create_github_issues(candidates: list[dict], repo: str) -> int:
    """为候选论文创建 GitHub Issues（带 candidate 标签）。"""
    # 确保标签存在
    try:
        labels = json.loads(
            subprocess.run(
                ["gh", "label", "list", "--repo", repo, "--json", "name"],
                capture_output=True, text=True, check=True,
            ).stdout
        )
    except subprocess.CalledProcessError:
        labels = []
    has_candidate = any(lbl["name"] == "candidate" for lbl in labels)
    if not has_candidate:
        subprocess.run(
            ["gh", "label", "create", "candidate", "--repo", repo,
             "--color", "8B909B", "--description", "Automated paper/project discovery candidate"],
            capture_output=True, text=True,
        )

    existing_ids = set()
    try:
        issues_raw = subprocess.run(
            ["gh", "api", "--paginate", "--slurp",
             f"repos/{repo}/issues?state=all&labels=candidate&per_page=100"],
            capture_output=True, text=True, check=True,
        ).stdout
        for page in json.loads(issues_raw):
            for issue in page:
                body = issue.get("body", "")
                for m in __import__("re").findall(r"arxiv\.org/abs/([^\s\)]+)", body):
                    existing_ids.add(m.rstrip(".,;:!?"))
    except Exception:
        pass

    created = 0
    for entry in candidates:
        if entry["arxiv_id"] in existing_ids:
            continue
        title = f"[arxiv] {entry['title'][:80]}"
        body = f"""## {entry['title']}

**URL**: {entry['url']}
**Published**: {entry.get('published', 'N/A')}

### Abstract

{entry['abstract']}

---
*Auto-discovered by arXiv paper discovery workflow. Please review and add to README if relevant.*
"""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False) as f:
            f.write(body)
            f.flush()
            try:
                subprocess.run(
                    ["gh", "issue", "create", "--repo", repo,
                     "--title", title, "--label", "candidate",
                     "--body-file", f.name],
                    capture_output=True, text=True, check=True,
                )
                created += 1
            except subprocess.CalledProcessError as e:
                print(f"  [WARN] Failed to create issue: {e.stderr}", file=sys.stderr)
            finally:
                os.unlink(f.name)
    return created


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--days", type=int, default=7, help="Lookback days (default: 7)")
    ap.add_argument("--limit", type=int, default=50, help="Max results per query (default: 50)")
    ap.add_argument("--output", type=Path, help="Output JSON path")
    ap.add_argument("--create-issues", action="store_true", help="Create GitHub Issues for candidates")
    ap.add_argument("--dry-run", action="store_true", help="Preview mode: no writes, no issues")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()
    setup_logging(args.verbose)

    existing_arxiv, _ = load_existing_ids()
    cache = load_cache()
    print(f"Existing README entries (arXiv): {len(existing_arxiv)}")
    print(f"Cached discovery history: {len(cache)} IDs")

    all_entries: list[dict] = []
    for name, query in ARXIV_QUERIES.items():
        print(f"\nSearching: {name}")
        results = search_arxiv(query, max_results=args.limit)
        print(f"  Got {len(results)} results")
        all_entries.extend(results)

    # 按 arXiv ID 去重（同一查询可能返回相同结果）
    seen = set()
    unique: list[dict] = []
    for e in all_entries:
        if e["arxiv_id"] not in seen:
            seen.add(e["arxiv_id"])
            unique.append(e)
    print(f"\nUnique results (cross-query dedup): {len(unique)}")

    filtered = filter_by_date(unique, args.days)
    print(f"After date filter ({args.days} days): {len(filtered)}")

    candidates = deduplicate(filtered, existing_arxiv, cache)
    print(f"After existing/cache dedup: {len(candidates)}")

    if args.dry_run:
        print("\n--- Dry Run Results ---")
        for c in candidates:
            print(f"  [{c['arxiv_id']}] {c['title'][:70]}")
        return

    # 保存缓存
    save_cache(cache)

    # 保存结果
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "search_window_days": args.days,
        "total_unique": len(unique),
        "total_candidates": len(candidates),
        "candidates": candidates,
    }
    output_path = args.output or (ISSUES_DIR / f"arxiv-candidates-{datetime.now().strftime('%Y-%m-%d')}.json")
    save_json(report, output_path)
    print(f"\nResults saved to: {output_path}")

    # 创建 Issues
    if args.create_issues and candidates:
        repo = os.environ.get("GITHUB_REPOSITORY", "")
        if repo:
            created = create_github_issues(candidates, repo)
            print(f"Created {created} GitHub Issues")
        else:
            print("[WARN] GITHUB_REPOSITORY not set, skipping issue creation")


if __name__ == "__main__":
    main()