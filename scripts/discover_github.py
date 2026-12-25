#!/usr/bin/env python3
"""从 GitHub 搜索与 Agent RSI 相关的开源仓库。

用法:
    python scripts/discover_github.py [--limit 30] [--output results.json] [--create-issues]

特性:
- 多组关键词分别搜索 GitHub API (Repository search)，按 stars 降序;
- 与 README 已收录仓库名及历史发现缓存去重;
- 生成 JSON 候选清单，可选创建 GitHub Issues 供人工审核;
- 自动过滤 archived、fork、低质量仓库。
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

from common import (
    GITHUB_QUERIES,
    ISSUES_DIR,
    ROOT,
    load_existing_ids,
    save_json,
    setup_logging,
)

CACHE_FILE = ROOT / "data" / "github-cache.json"


def search_github_repos(query: str, limit: int = 30) -> list[dict]:
    """通过 GitHub API 搜索仓库（使用 gh CLI）。"""
    try:
        result = subprocess.run(
            ["gh", "search", "repos", query,
             "--limit", str(limit),
             "--sort", "stars",
             "--json", "fullName,description,url,stargazersCount,language,updatedAt,topics,isArchived,isFork,license"],
            capture_output=True, text=True, timeout=60,
        )
        if result.returncode != 0:
            print(f"  [WARN] gh search failed: {result.stderr}", file=sys.stderr)
            return []
        repos = json.loads(result.stdout)
        # 过滤 archived 和 fork
        return [
            r for r in repos
            if not r.get("isArchived") and not r.get("isFork")
        ]
    except Exception as e:
        print(f"  [WARN] GitHub search failed: {e}", file=sys.stderr)
        return []


def load_cache() -> dict:
    if CACHE_FILE.exists():
        return json.loads(CACHE_FILE.read_text(encoding="utf-8"))
    return {}


def save_cache(cache: dict) -> None:
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    CACHE_FILE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")


def deduplicate(repos: list[dict], existing_repos: set[str], cache: dict) -> list[dict]:
    """去重：排除已收录和已出现 3 次以上的仓库。"""
    result = []
    for repo in repos:
        name = repo["fullName"].lower()
        if name in existing_repos:
            continue
        count = cache.get(name, 0)
        if count >= 3:
            continue
        cache[name] = count + 1
        result.append(repo)
    return result


def filter_by_quality(repos: list[dict], min_stars: int = 5) -> list[dict]:
    """过滤低质量仓库。"""
    return [r for r in repos if r.get("stargazersCount", 0) >= min_stars]


def create_github_issues(candidates: list[dict], repo: str) -> int:
    """为候选仓库创建 GitHub Issues。"""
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

    existing = set()
    try:
        issues_raw = subprocess.run(
            ["gh", "api", "--paginate", "--slurp",
             f"repos/{repo}/issues?state=all&labels=candidate&per_page=100"],
            capture_output=True, text=True, check=True,
        ).stdout
        for page in json.loads(issues_raw):
            for issue in page:
                body = issue.get("body", "")
                for m in __import__("re").findall(r"github\.com/([^\s\)\"']+)", body):
                    existing.add(m.lower())
    except Exception:
        pass

    created = 0
    for entry in candidates:
        name = entry["fullName"].lower()
        if name in existing:
            continue
        title = f"[repo] {entry['fullName']} — {entry.get('description', 'No description')[:60]}"
        topics = ", ".join(entry.get("topics", [])[:10]) or "N/A"
        license_name = (entry.get("license") or {}).get("name", "N/A") if entry.get("license") else "N/A"
        body = f"""## {entry['fullName']}

- **URL**: {entry['url']}
- **Stars**: {entry.get('stargazersCount', 0):,}
- **Language**: {entry.get('language', 'N/A')}
- **License**: {license_name}
- **Last Updated**: {entry.get('updatedAt', 'N/A')}
- **Topics**: {topics}

### Description

{entry.get('description', 'No description provided.')}

---
*Auto-discovered by GitHub project discovery workflow. Please review and add to README if relevant.*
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
    ap.add_argument("--limit", type=int, default=30, help="Max results per query (default: 30)")
    ap.add_argument("--min-stars", type=int, default=5, help="Minimum stars (default: 5)")
    ap.add_argument("--output", type=Path, help="Output JSON path")
    ap.add_argument("--create-issues", action="store_true", help="Create GitHub Issues for candidates")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()
    setup_logging(args.verbose)

    _, existing_repos = load_existing_ids()
    cache = load_cache()
    print(f"Existing README repos: {len(existing_repos)}")

    all_repos: list[dict] = []
    for query in GITHUB_QUERIES:
        print(f"\nSearching: {query}")
        results = search_github_repos(query, limit=args.limit)
        print(f"  Got {len(results)} results")
        all_repos.extend(results)

    # 按 fullName 去重
    seen = set()
    unique = []
    for r in all_repos:
        name = r["fullName"].lower()
        if name not in seen:
            seen.add(name)
            unique.append(r)
    print(f"\nUnique repos (cross-query dedup): {len(unique)}")

    # 排除本项目自身
    unique = [r for r in unique if r["fullName"] != os.environ.get("GITHUB_REPOSITORY", "")]
    quality = filter_by_quality(unique, min_stars=args.min_stars)
    print(f"After quality filter (>= {args.min_stars} stars): {len(quality)}")

    candidates = deduplicate(quality, existing_repos, cache)
    print(f"After existing/cache dedup: {len(candidates)}")

    if args.dry_run:
        print("\n--- Dry Run Results ---")
        for c in candidates:
            print(f"  [{c['fullName']}] ⭐{c.get('stargazersCount', 0):,} — {c.get('description', '')[:70]}")
        return

    save_cache(cache)

    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_unique": len(unique),
        "total_candidates": len(candidates),
        "candidates": [
            {
                "full_name": r["fullName"],
                "description": r.get("description", ""),
                "url": r["url"],
                "stars": r.get("stargazersCount", 0),
                "language": r.get("language", ""),
                "updated_at": r.get("updatedAt", ""),
                "topics": r.get("topics", []),
            }
            for r in candidates
        ],
    }
    output_path = args.output or (ISSUES_DIR / f"github-candidates-{datetime.now().strftime('%Y-%m-%d')}.json")
    save_json(report, output_path)
    print(f"\nResults saved to: {output_path}")

    if args.create_issues and candidates:
        repo = os.environ.get("GITHUB_REPOSITORY", "")
        if repo:
            created = create_github_issues(candidates, repo)
            print(f"Created {created} GitHub Issues")
        else:
            print("[WARN] GITHUB_REPOSITORY not set, skipping issue creation")


if __name__ == "__main__":
    main()