#!/usr/bin/env python3
"""DBLP 连接器（计算机科学文献索引，公开元数据）。仅元数据。

提供 venue/年份/作者/DOI/ee 链接；适合会议论文补全。
"""
from __future__ import annotations

from urllib.parse import urlencode

from common import get_logger, norm_doi
from connectors.http import RateLimiter, http_json

LOG = get_logger("rsi.dblp")
_LIMITER = RateLimiter(min_interval=1.0)


def _norm(hit: dict) -> dict:
    info = hit.get("info", {}) or {}
    doi = norm_doi(info.get("doi", "") or "")
    authors = info.get("authors", {}).get("author", [])
    if isinstance(authors, dict):
        authors = [authors]
    names = [a.get("text", "") if isinstance(a, dict) else str(a) for a in authors]
    ee = info.get("ee", "")
    if isinstance(ee, list):
        ee = ee[0] if ee else ""
    return {
        "kind": "paper",
        "doi": doi,
        "title": info.get("title", "").rstrip("."),
        "url": ee or (f"https://doi.org/{doi}" if doi else ""),
        "year": str(info.get("year", "")),
        "venue": info.get("venue", ""),
        "source": "dblp",
        "meta": {"authors": names, "type": info.get("type", ""),
                 "dblp_key": info.get("key", "")},
    }


def search(query: str, limit: int = 25) -> list[dict]:
    params = {"q": query, "format": "json", "h": limit}
    data = http_json(f"https://dblp.org/search/publ/api?{urlencode(params)}", limiter=_LIMITER)
    if not data:
        return []
    hits = (data.get("result", {}) or {}).get("hits", {}) or {}
    return [_norm(h) for h in hits.get("hit", [])]