#!/usr/bin/env python3
"""OpenAlex 连接器（开放学术图谱，CC0 元数据）。仅元数据。

提供: DOI、标题、年份、期刊、许可证、开放获取状态、作者、被引数。
礼貌池: 带 mailto 参数进入 polite pool。
"""
from __future__ import annotations

import re
from urllib.parse import urlencode

from common import get_logger, norm_doi, normalize_arxiv_id
from connectors.http import RateLimiter, http_json

LOG = get_logger("rsi.openalex")
_LIMITER = RateLimiter(min_interval=0.2)
MAILTO = "awesome-agent-rsi@example.org"


def _norm_work(w: dict) -> dict:
    ids = w.get("ids", {}) or {}
    doi = norm_doi(ids.get("doi", "") or "")
    arxiv = ""
    # arXiv 预印本 DOI（10.48550/arXiv.XXXX）反推 arxiv_id，与 arxiv 源天然同键去重
    m = re.match(r"10\.48550/arxiv\.(.+)$", doi, re.I)
    if m:
        try:
            arxiv = normalize_arxiv_id(m.group(1))
        except ValueError:
            pass
    loc = w.get("primary_location", {}) or {}
    src = (loc.get("source") or {})
    license_ = (w.get("license") or "")
    authors = [
        (a.get("author", {}) or {}).get("display_name", "")
        for a in (w.get("authorships", []) or [])
    ]
    return {
        "kind": "paper",
        "doi": doi,
        "arxiv_id": arxiv,
        "title": w.get("title") or w.get("display_name") or "",
        "url": (f"https://arxiv.org/abs/{arxiv}" if arxiv
                else ids.get("doi") or loc.get("landing_page_url") or ""),
        "year": str(w.get("publication_year") or ""),
        "venue": src.get("display_name", ""),
        "license_name": license_,
        "source": "openalex",
        "meta": {
            "authors": authors,
            "cited_by_count": w.get("cited_by_count", 0),
            "open_access": (w.get("open_access", {}) or {}).get("is_oa", False),
            "oa_url": (w.get("open_access", {}) or {}).get("oa_url", ""),
            "type": w.get("type", ""),
            "openalex_id": ids.get("openalex", ""),
        },
    }


def search(query: str, per_page: int = 25, filter_: str = "") -> list[dict]:
    params = {"search": query, "per-page": per_page, "mailto": MAILTO}
    if filter_:
        params["filter"] = filter_
    data = http_json(f"https://api.openalex.org/works?{urlencode(params)}", limiter=_LIMITER)
    if not data:
        return []
    return [_norm_work(w) for w in data.get("results", [])]


def by_doi(doi: str) -> dict | None:
    data = http_json(f"https://api.openalex.org/works/https://doi.org/{doi}?mailto={MAILTO}",
                     limiter=_LIMITER)
    return _norm_work(data) if data else None


def by_arxiv(arxiv_id: str) -> dict | None:
    """通过 arXiv ID 反查 OpenAlex（用 alternate_host_venues 或 loc 索引）。"""
    from urllib.parse import quote_plus
    doi_hint = f"10.48550/arXiv.{arxiv_id}"
    data = http_json(
        f"https://api.openalex.org/works?filter=doi:{quote_plus(doi_hint)}&mailto={MAILTO}",
        limiter=_LIMITER,
    )
    if data and data.get("results"):
        return _norm_work(data["results"][0])
    # Fallback: search by title fragment
    # (No title available here, so return None for direct path)
    return None