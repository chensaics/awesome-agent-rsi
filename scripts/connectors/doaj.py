#!/usr/bin/env python3
"""DOAJ 连接器（开放获取期刊目录，公开元数据）。仅元数据。"""
from __future__ import annotations

from urllib.parse import urlencode

from common import get_logger, norm_doi
from connectors.http import RateLimiter, http_json

LOG = get_logger("rsi.doaj")
_LIMITER = RateLimiter(min_interval=0.5)


def _norm(a: dict) -> dict:
    bib = a.get("bibjson", {}) or {}
    doi = ""
    for ident in bib.get("identifier", []):
        if ident.get("type") == "doi":
            doi = norm_doi(ident.get("id", ""))
    links = bib.get("link", [])
    url = links[0].get("url", "") if links else (f"https://doi.org/{doi}" if doi else "")
    authors = [x.get("name", "") for x in bib.get("author", [])]
    lic = bib.get("license", [])
    lic_name = ""
    if isinstance(lic, list) and lic:
        lic_name = lic[0].get("title", lic[0].get("type", "")) or ""
    elif isinstance(lic, dict):
        lic_name = lic.get("title", lic.get("type", "")) or ""
    elif isinstance(lic, str):
        lic_name = lic
    return {
        "kind": "paper",
        "doi": doi,
        "title": bib.get("title", ""),
        "url": url,
        "year": str(bib.get("year", "")),
        "venue": (bib.get("journal", {}) or {}).get("title", ""),
        "license_name": lic_name,
        "source": "doaj",
        "meta": {"authors": authors, "abstract": bib.get("abstract", ""),
                 "open_access": True, "doaj_id": a.get("id", "")},
    }


def search(query: str, page_size: int = 20) -> list[dict]:
    qs = urlencode({"q": query, "pageSize": page_size})
    data = http_json(f"https://doaj.org/api/search/articles?{qs}", limiter=_LIMITER)
    if not data:
        return []
    return [_norm(r) for r in data.get("results", [])]