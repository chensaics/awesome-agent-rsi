#!/usr/bin/env python3
"""Hugging Face 连接器（datasets / spaces / papers 公开元数据）。仅元数据。"""
from __future__ import annotations

import re
from urllib.parse import urlencode

from common import get_logger
from connectors.http import RateLimiter, http_json

LOG = get_logger("rsi.hf")
_LIMITER = RateLimiter(min_interval=0.5)


def search_datasets(query: str, limit: int = 20) -> list[dict]:
    params = {"search": query, "limit": limit, "full": "true"}
    data = http_json(f"https://huggingface.co/api/datasets?{urlencode(params)}", limiter=_LIMITER)
    if not isinstance(data, list):
        return []
    out = []
    for d in data:
        rid = d.get("id", "")
        card = d.get("cardData", {}) or {}
        out.append({
            "kind": "dataset",
            "hf_id": f"datasets/{rid}",
            "title": rid,
            "url": f"https://huggingface.co/datasets/{rid}",
            "license_name": card.get("license", ""),
            "source": "hf",
            "summary": d.get("description", "") or "",
            "meta": {"downloads": d.get("downloads", 0), "likes": d.get("likes", 0),
                     "tags": d.get("tags", [])},
        })
    return out


def search_spaces(query: str, limit: int = 20) -> list[dict]:
    params = {"search": query, "limit": limit, "full": "true"}
    data = http_json(f"https://huggingface.co/api/spaces?{urlencode(params)}", limiter=_LIMITER)
    if not isinstance(data, list):
        return []
    out = []
    for s in data:
        rid = s.get("id", "")
        out.append({
            "kind": "project",
            "hf_id": f"spaces/{rid}",
            "title": rid,
            "url": f"https://huggingface.co/spaces/{rid}",
            "source": "hf",
            "summary": s.get("description", "") or "",
            "meta": {"likes": s.get("likes", 0), "sdk": s.get("sdk", "")},
        })
    return out


def search_papers(query: str, limit: int = 20) -> list[dict]:
    """HF papers（每日论文/搜索）。仅元数据。"""
    params = {"query": query, "limit": limit}
    data = http_json(f"https://huggingface.co/api/papers?{urlencode(params)}", limiter=_LIMITER)
    if not isinstance(data, list):
        return []
    out = []
    for row in data:
        p = row.get("paper", row) or {}
        pid = p.get("id", "")
        out.append({
            "kind": "paper",
            "arxiv_id": pid if re.match(r"^\d{4}\.\d{4,5}$", pid or "") else "",
            "hf_id": f"papers/{pid}" if pid else "",
            "title": p.get("title", ""),
            "url": f"https://huggingface.co/papers/{pid}" if pid else "",
            "year": (p.get("publishedAt", "") or "")[:4],
            "source": "hf",
            "summary": p.get("summary", "") or "",
            "meta": {"authors": [a.get("name", "") for a in p.get("authors", [])],
                     "upvotes": p.get("upvotes", 0)},
        })
    return out