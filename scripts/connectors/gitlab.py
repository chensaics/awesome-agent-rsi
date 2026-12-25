#!/usr/bin/env python3
"""GitLab 连接器（公开项目搜索 + 元数据）。仅公开元数据。"""
from __future__ import annotations

from urllib.parse import urlencode

from common import get_logger
from connectors.http import RateLimiter, http_json

LOG = get_logger("rsi.gitlab")
_LIMITER = RateLimiter(min_interval=1.0)


def _norm(p: dict) -> dict:
    lic = p.get("license") or {}
    path = p.get("path_with_namespace", "")
    return {
        "kind": "project",
        "gitlab_repo": path.lower(),
        "title": p.get("name_with_namespace") or path,
        "url": p.get("web_url", ""),
        "year": (p.get("created_at") or "")[:4],
        "license_name": lic.get("key") or lic.get("name") or "",
        "source": "gitlab",
        "summary": p.get("description") or "",
        "meta": {
            "stars": p.get("star_count", 0),
            "forks": p.get("forks_count", 0),
            "last_activity_at": p.get("last_activity_at", ""),
        },
    }


def search_projects(query: str, limit: int = 20) -> list[dict]:
    params = {"search": query, "per_page": min(limit, 100), "order_by": "star_count",
              "sort": "desc", "simple": "true"}
    data = http_json(f"https://gitlab.com/api/v4/projects?{urlencode(params)}", limiter=_LIMITER)
    if not isinstance(data, list):
        return []
    return [_norm(p) for p in data]