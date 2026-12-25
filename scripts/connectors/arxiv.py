#!/usr/bin/env python3
"""arXiv 连接器（Atom API，仅元数据）。遵守 ~3s/请求 的礼貌间隔。"""
from __future__ import annotations

import xml.etree.ElementTree as ET
from urllib.parse import urlencode

from common import extract_arxiv_id, get_logger, normalize_arxiv_id
from connectors.http import RateLimiter, http_text

LOG = get_logger("rsi.arxiv")
ATOM = {"a": "http://www.w3.org/2005/Atom"}
_LIMITER = RateLimiter(min_interval=3.0)  # arXiv 建议 >=3s


def search(query: str, max_results: int = 50, start: int = 0) -> list[dict]:
    params = urlencode({
        "search_query": query, "start": start, "max_results": max_results,
        "sortBy": "submittedDate", "sortOrder": "descending",
    })
    xml = http_text(f"https://export.arxiv.org/api/query?{params}", limiter=_LIMITER, timeout=60)
    if not xml:
        return []
    out = []
    try:
        root = ET.fromstring(xml)
    except ET.ParseError as e:
        LOG.warning("arXiv parse error: %s", e)
        return []
    for entry in root.findall("a:entry", ATOM):
        raw_id = entry.findtext("a:id", namespaces=ATOM) or ""
        title = (entry.findtext("a:title", namespaces=ATOM) or "").strip()
        abstract = (entry.findtext("a:summary", namespaces=ATOM) or "").strip()
        published = entry.findtext("a:published", namespaces=ATOM) or ""
        if not raw_id or not title:
            continue
        try:
            pid = normalize_arxiv_id(raw_id)
        except ValueError:
            continue
        authors = [
            (a.findtext("a:name", namespaces=ATOM) or "").strip()
            for a in entry.findall("a:author", ATOM)
        ]
        out.append({
            "kind": "paper",
            "arxiv_id": pid,
            "title": " ".join(title.split()),
            "url": f"https://arxiv.org/abs/{pid}",
            "year": published[:4],
            "summary": " ".join(abstract.split())[:2000],
            "source": "arxiv",
            "meta": {"authors": authors, "published": published, "abstract": abstract},
        })
    return out


def fetch_metadata(arxiv_id: str) -> dict | None:
    """单篇元数据（用于 enrich）。"""
    params = urlencode({"id_list": arxiv_id, "max_results": 1})
    xml = http_text(f"https://export.arxiv.org/api/query?{params}", limiter=_LIMITER, timeout=60)
    if not xml:
        return None
    items = search_from_xml(xml)
    return items[0] if items else None


def search_from_xml(xml: str) -> list[dict]:
    out = []
    try:
        root = ET.fromstring(xml)
    except ET.ParseError:
        return []
    for entry in root.findall("a:entry", ATOM):
        raw_id = entry.findtext("a:id", namespaces=ATOM) or ""
        title = (entry.findtext("a:title", namespaces=ATOM) or "").strip()
        if not raw_id or not title:
            continue
        try:
            pid = normalize_arxiv_id(raw_id)
        except ValueError:
            continue
        out.append({
            "kind": "paper", "arxiv_id": pid, "title": " ".join(title.split()),
            "url": f"https://arxiv.org/abs/{pid}",
            "year": (entry.findtext("a:published", namespaces=ATOM) or "")[:4],
            "source": "arxiv", "meta": {},
        })
    return out