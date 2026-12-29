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


# ---------------------------------------------------------------------------
# /list/<cat>/new HTML 抓取回退（借鉴 vicfei radar）
# 背景: arXiv export API 对数据中心 IP（GitHub Actions runner）常返回 406，
#       RSS 亦不稳定；/new 列表页是长期稳定的纯 HTML，每日少量礼貌 GET 即可。
# ---------------------------------------------------------------------------
import re as _re
from connectors.http import http_text as _http_text

_DT_DD = _re.compile(r"<dt>(.*?)</dt>\s*<dd>(.*?)</dd>", _re.S)
_ID_IN_DT = _re.compile(r"arXiv:([0-9]{4}\.[0-9]{4,6}|[a-z-]+/[0-9]{7})")
_TITLE_IN_DD = _re.compile(r"list-title[^>]*>\s*(?:<span[^>]*>[^<]*</span>)?\s*(.*?)\s*</div>", _re.S)
_TAGS = _re.compile(r"<[^>]+>")
_LIST_LIMITER = RateLimiter(min_interval=3.0)


def search_listing(keywords_re: str, categories: list[str] | None = None,
                   max_per_cat: int = 200) -> list[dict]:
    """抓取 arxiv.org/list/<cat>/new，按标题关键词正则过滤。仅元数据。

    keywords_re: 作用于标题的正则（忽略大小写）。失败/无匹配返回 []。
    """
    cats = categories or ["cs.AI", "cs.CL", "cs.LG", "cs.SE", "cs.MA"]
    pat = _re.compile(keywords_re, _re.I)
    out: list[dict] = []
    seen: set[str] = set()
    for cat in cats:
        html = _http_text(f"https://arxiv.org/list/{cat}/new", limiter=_LIST_LIMITER, timeout=60)
        if not html:
            continue
        for dt, dd in _DT_DD.findall(html)[:max_per_cat]:
            mid = _ID_IN_DT.search(dt)
            mt = _TITLE_IN_DD.search(dd)
            if not mid or not mt:
                continue
            title = " ".join(_TAGS.sub("", mt.group(1)).split())
            if not title or not pat.search(title):
                continue
            try:
                pid = normalize_arxiv_id(mid.group(1))
            except ValueError:
                continue
            if pid in seen:
                continue
            seen.add(pid)
            out.append({
                "kind": "paper", "arxiv_id": pid, "title": title,
                "url": f"https://arxiv.org/abs/{pid}", "year": "",
                "source": "arxiv-listing", "meta": {"category": cat},
            })
    return out