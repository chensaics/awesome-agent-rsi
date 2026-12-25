#!/usr/bin/env python3
"""GitHub 连接器：仓库搜索 + 单仓库更新监控（Release/Commit/Issue）+ 许可证元数据。

仅公开元数据。使用 GITHUB_TOKEN/GH_TOKEN 提升配额；无 token 时搜索限速严格。
"""
from __future__ import annotations

import os
from urllib.parse import urlencode

from common import get_logger, norm_github
from connectors.http import RateLimiter, http_json

LOG = get_logger("rsi.github")
_TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
_LIMITER = RateLimiter(min_interval=0.8 if _TOKEN else 6.0)


def _headers() -> dict:
    h = {"Accept": "application/vnd.github+json"}
    if _TOKEN:
        h["Authorization"] = f"Bearer {_TOKEN}"
    return h


def _norm_repo(r: dict) -> dict:
    lic = r.get("license") or {}
    return {
        "kind": "project",
        "github_repo": (r.get("full_name") or "").lower(),
        "title": r.get("full_name") or r.get("name") or "",
        "url": r.get("html_url", ""),
        "year": (r.get("created_at") or "")[:4],
        "license_name": lic.get("spdx_id") or lic.get("name") or "",
        "source": "github",
        "summary": r.get("description") or "",
        "meta": {
            "stars": r.get("stargazers_count", 0),
            "forks": r.get("forks_count", 0),
            "language": r.get("language", ""),
            "topics": r.get("topics", []),
            "archived": r.get("archived", False),
            "fork": r.get("fork", False),
            "pushed_at": r.get("pushed_at", ""),
            "open_issues": r.get("open_issues_count", 0),
        },
    }


def search_repos(query: str, limit: int = 30, sort: str = "stars") -> list[dict]:
    params = {"q": query, "per_page": min(limit, 100), "sort": sort, "order": "desc"}
    data = http_json(
        f"https://api.github.com/search/repositories?{urlencode(params)}",
        limiter=_LIMITER, headers=_headers(),
    )
    if not data:
        return []
    return [
        _norm_repo(r) for r in data.get("items", [])
        if not r.get("archived") and not r.get("fork")
    ]


def repo_metadata(full_name: str) -> dict | None:
    data = http_json(f"https://api.github.com/repos/{full_name}",
                     limiter=_LIMITER, headers=_headers())
    return _norm_repo(data) if data else None


def watch_updates(full_name: str, since_iso: str = "") -> dict:
    """返回自 since_iso 以来的 releases / commits / issues 摘要（仅元数据）。"""
    out = {"repo": full_name, "releases": [], "commits": [], "issues": []}
    rel = http_json(f"https://api.github.com/repos/{full_name}/releases?per_page=5",
                    limiter=_LIMITER, headers=_headers())
    for r in (rel or []):
        if since_iso and (r.get("published_at") or "") < since_iso:
            continue
        out["releases"].append({
            "tag": r.get("tag_name"), "name": r.get("name"),
            "published_at": r.get("published_at"), "url": r.get("html_url"),
        })
    cparams = {"per_page": 10}
    if since_iso:
        cparams["since"] = since_iso
    commits = http_json(
        f"https://api.github.com/repos/{full_name}/commits?{urlencode(cparams)}",
        limiter=_LIMITER, headers=_headers(),
    )
    for c in (commits or []):
        out["commits"].append({
            "sha": (c.get("sha") or "")[:12],
            "message": ((c.get("commit", {}) or {}).get("message") or "").split("\n")[0],
            "date": ((c.get("commit", {}) or {}).get("committer", {}) or {}).get("date"),
            "url": c.get("html_url"),
        })
    iparams = {"state": "all", "per_page": 10, "sort": "updated", "direction": "desc"}
    if since_iso:
        iparams["since"] = since_iso
    issues = http_json(
        f"https://api.github.com/repos/{full_name}/issues?{urlencode(iparams)}",
        limiter=_LIMITER, headers=_headers(),
    )
    for i in (issues or []):
        if "pull_request" in i:
            continue
        out["issues"].append({
            "number": i.get("number"), "title": i.get("title"),
            "state": i.get("state"), "updated_at": i.get("updated_at"),
            "url": i.get("html_url"),
        })
    return out