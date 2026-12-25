#!/usr/bin/env python3
"""Semantic Scholar 连接器（Graph API，公开元数据）。仅元数据。

提供: paperId、externalIds(Arxiv/DOI)、标题、年份、venue、被引数、OA PDF 链接。
可选 S2_API_KEY 提升配额；无 key 时用公共配额（限速更严）。
"""
from __future__ import annotations

import os
from urllib.parse import urlencode

from common import extract_arxiv_id, get_logger, norm_doi
from connectors.http import RateLimiter, http_json

LOG = get_logger("rsi.s2")
_HAS_KEY = bool(os.environ.get("S2_API_KEY"))
_LIMITER = RateLimiter(min_interval=1.0 if _HAS_KEY else 3.0)
FIELDS = ("title,year,venue,externalIds,citationCount,openAccessPdf,authors,"
          "publicationDate,datasets,publicationTypes,journal")


def _headers() -> dict:
    h = {}
    key = os.environ.get("S2_API_KEY")
    if key:
        h["x-api-key"] = key
    return h


def _norm(p: dict) -> dict:
    ext = p.get("externalIds", {}) or {}
    arxiv = ext.get("ArXiv", "") or ""
    doi = norm_doi(ext.get("DOI", "") or "")
    oa = (p.get("openAccessPdf", {}) or {}).get("url", "")
    authors = [a.get("name", "") for a in (p.get("authors", []) or [])]

    # has_code / has_dataset detection from S2 datasets field
    datasets = p.get("datasets", []) or []
    data_urls = [d.get("url", "") for d in datasets]
    has_code = any("github.com" in u for u in data_urls)
    has_dataset = bool(datasets)

    # journal metadata for venue quality
    journal = (p.get("journal", {}) or {})

    return {
        "kind": "paper",
        "arxiv_id": arxiv,
        "doi": doi,
        "title": p.get("title", ""),
        "url": (f"https://arxiv.org/abs/{arxiv}" if arxiv
                else (f"https://doi.org/{doi}" if doi else oa)),
        "year": str(p.get("year") or ""),
        "venue": p.get("venue", ""),
        "source": "s2",
        "meta": {
            "authors": authors,
            "citationCount": p.get("citationCount", 0),
            "s2_id": p.get("paperId", ""),
            "oa_pdf": oa,
            "publicationDate": p.get("publicationDate", ""),
            "has_code": has_code,
            "has_dataset": has_dataset,
            "datasets": datasets,
            "publicationTypes": p.get("publicationTypes", []),
            "journal_name": journal.get("name", ""),
            "journal_volume": journal.get("volume", ""),
            "journal_pages": journal.get("pages", ""),
        },
    }


def search(query: str, limit: int = 25) -> list[dict]:
    params = {"query": query, "limit": limit, "fields": FIELDS}
    data = http_json(
        f"https://api.semanticscholar.org/graph/v1/paper/search?{urlencode(params)}",
        limiter=_LIMITER, headers=_headers(),
    )
    if not data:
        return []
    return [_norm(p) for p in data.get("data", [])]


def by_arxiv(arxiv_id: str) -> dict | None:
    data = http_json(
        f"https://api.semanticscholar.org/graph/v1/paper/arXiv:{arxiv_id}?fields={FIELDS}",
        limiter=_LIMITER, headers=_headers(),
    )
    return _norm(data) if data else None


def by_doi(doi: str) -> dict | None:
    data = http_json(
        f"https://api.semanticscholar.org/graph/v1/paper/DOI:{doi}?fields={FIELDS}",
        limiter=_LIMITER, headers=_headers(),
    )
    return _norm(data) if data else None