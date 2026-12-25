#!/usr/bin/env python3
"""Crossref 连接器（DOI 注册机构，公开元数据）。仅元数据。

提供: DOI、标题、期刊、发表日期、许可证 URL、作者、被引数。
"""
from __future__ import annotations

from urllib.parse import urlencode

from common import get_logger, norm_doi
from connectors.http import RateLimiter, http_json

LOG = get_logger("rsi.crossref")
_LIMITER = RateLimiter(min_interval=0.5)


def _norm(item: dict) -> dict:
    doi = norm_doi(item.get("DOI", "") or "")
    title = (item.get("title") or [""])[0]
    issued = (item.get("issued", {}) or {}).get("date-parts", [[None]])[0]
    year = str(issued[0]) if issued and issued[0] else ""
    licenses = item.get("license", []) or []
    lic_url = licenses[0].get("URL", "") if licenses else ""
    authors = [
        f"{a.get('given','')} {a.get('family','')}".strip()
        for a in (item.get("author", []) or [])
    ]
    return {
        "kind": "paper",
        "doi": doi,
        "title": title,
        "url": item.get("URL", "") or (f"https://doi.org/{doi}" if doi else ""),
        "year": year,
        "venue": (item.get("container-title") or [""])[0],
        "license_name": lic_url,
        "source": "crossref",
        "meta": {
            "authors": authors,
            "is_referenced_by_count": item.get("is-referenced-by-count", 0),
            "type": item.get("type", ""),
            "license_urls": [l.get("URL", "") for l in licenses],
        },
    }


def search(query: str, rows: int = 25) -> list[dict]:
    params = {"query": query, "rows": rows, "mailto": "awesome-agent-rsi@example.org"}
    data = http_json(f"https://api.crossref.org/works?{urlencode(params)}", limiter=_LIMITER)
    if not data:
        return []
    return [_norm(i) for i in (data.get("message", {}) or {}).get("items", [])]


def by_doi(doi: str) -> dict | None:
    data = http_json(f"https://api.crossref.org/works/{doi}", limiter=_LIMITER)
    if not data:
        return None
    return _norm(data.get("message", {}))