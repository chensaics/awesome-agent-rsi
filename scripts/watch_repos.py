#!/usr/bin/env python3
"""参考仓库与受监控项目的更新扫描。

功能:
  1. git fetch/pull 参考仓库（开源项目参考/*），记录 HEAD 变化；
  2. 对 watched_repos 拉取 Release/Commit/Issue 更新（GitHub 连接器）；
  3. 重新提取参考仓库条目，与上次 gap-report 对比，输出“新增”候选。

仅元数据；不下载全文。pull 使用 ff-only/reset 到远端默认分支（参考副本可安全重置）。
"""
from __future__ import annotations

import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from common import ROOT, get_logger, get_watched_repos, load_json, save_json
from connectors import github as gh_conn

LOG = get_logger("rsi.watch")
REFS = ROOT / "开源项目参考"
WATCH_STATE = ROOT / "data" / "watch-state.json"


def _git(repo: Path, *args: str) -> tuple[int, str]:
    p = subprocess.run(["git", "-C", str(repo), *args],
                       capture_output=True, text=True)
    return p.returncode, (p.stdout or p.stderr).strip()


def pull_reference_repos() -> list[dict]:
    updates = []
    if not REFS.exists():
        return updates
    for repo in sorted(REFS.iterdir()):
        if not (repo / ".git").exists():
            continue
        _, old_head = _git(repo, "rev-parse", "HEAD")
        # 浅克隆安全更新：fetch 默认分支并 ff/reset
        code, _ = _git(repo, "fetch", "--depth", "1", "origin")
        if code != 0:
            updates.append({"repo": repo.name, "status": "fetch-failed"})
            continue
        _, branch = _git(repo, "remote", "show", "origin")
        default = "HEAD"
        for line in branch.splitlines():
            if "HEAD branch:" in line:
                default = line.split(":")[-1].strip()
        _git(repo, "reset", "--hard", f"origin/{default}")
        _, new_head = _git(repo, "rev-parse", "HEAD")
        updates.append({
            "repo": repo.name,
            "status": "updated" if new_head != old_head else "unchanged",
            "old_head": old_head[:12], "new_head": new_head[:12],
        })
    return updates


def watch_github_repos(since_map: dict | None = None) -> list[dict]:
    since_map = since_map or {}
    out = []
    for entry in get_watched_repos():
        full = entry.get("github") or entry.get("repo") or ""
        if not full:
            continue
        since = since_map.get(full, "")
        upd = gh_conn.watch_updates(full, since_iso=since)
        upd["has_updates"] = bool(upd["releases"] or upd["commits"] or upd["issues"])
        out.append(upd)
    return out


def diff_reference_entries(prev_report: Path | None = None) -> dict:
    """重跑 extract_all，与上次 gap-report 对比，返回新增 arxiv/github。"""
    import extract_all
    sources = extract_all.extract_all()
    existing_arxiv, existing_github = extract_all.get_existing_ids()
    report = extract_all.cross_reference(sources, existing_arxiv, existing_github)
    prev_ids = set()
    prev_gh = set()
    if prev_report and prev_report.exists():
        prev = load_json(prev_report)
        prev_ids = {p["arxiv_id"] for p in prev.get("missing_arxiv_papers", [])}
        prev_gh = {p["github_repo"] for p in prev.get("missing_github_projects", [])}
    new_arxiv = [p for p in report["missing_arxiv_papers"] if p["arxiv_id"] not in prev_ids]
    new_gh = [p for p in report["missing_github_projects"] if p["github_repo"] not in prev_gh]
    return {"report": report, "new_arxiv": new_arxiv, "new_github": new_gh}


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pull", action="store_true", help="git fetch/pull reference repos")
    ap.add_argument("--watch", action="store_true", help="watch GitHub releases/commits/issues")
    ap.add_argument("--diff", action="store_true", help="diff reference entries vs last gap report")
    ap.add_argument("--output", type=Path, default=ROOT / "data" / "watch-report.json")
    args = ap.parse_args()

    state = load_json(WATCH_STATE) if WATCH_STATE.exists() else {}
    result = {"generated_at": datetime.now(timezone.utc).isoformat()}
    if args.pull:
        result["reference_updates"] = pull_reference_repos()
    if args.watch:
        result["github_updates"] = watch_github_repos(state.get("since", {}))
        state["since"] = {
            u["repo"]: datetime.now(timezone.utc).isoformat()
            for u in result.get("github_updates", [])
        }
    if args.diff:
        d = diff_reference_entries(ROOT / "data" / "gap-report.json")
        result["new_arxiv"] = d["new_arxiv"]
        result["new_github"] = d["new_github"]
        save_json(d["report"], ROOT / "data" / "gap-report.json")
    save_json(result, args.output)
    save_json(state, WATCH_STATE)
    print(json.dumps({k: (len(v) if isinstance(v, list) else v)
                      for k, v in result.items()}, ensure_ascii=False))


if __name__ == "__main__":
    main()