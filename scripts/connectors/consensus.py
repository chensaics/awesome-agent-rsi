#!/usr/bin/env python3
"""Consensus MCP（streamable HTTP）连接器。仅元数据。

Consensus 是语义学术搜索（2 亿+ 论文），通过 MCP 协议暴露 search 工具。
需要 CONSENSUS_ACCESS_TOKEN（OAuth 授权，见 scripts/consensus_auth.py）；
无 token 时 search() 直接返回 []（优雅跳过，零网络调用）。

每次 search 建立新 MCP 会话（每日一次量级，不复用）：
initialize → 取 Mcp-Session-Id → notifications/initialized → tools/call search。
响应可能是纯 JSON 或 SSE（text/event-stream），两者都支持。
"""
from __future__ import annotations

import json
import os
import re
import uuid

from common import extract_arxiv_id, get_logger, norm_doi, normalize_arxiv_id
from connectors.http import RateLimiter, http_post_json, http_post_form

LOG = get_logger("rsi.consensus")
ENDPOINT = "https://consensus.app/api-mcp/"
PROTOCOL_VERSION = "2025-03-26"
_LIMITER = RateLimiter(min_interval=2.0)


def _token() -> str:
    return os.environ.get("CONSENSUS_ACCESS_TOKEN", "").strip()


def _headers(token: str, session_id: str = "") -> dict:
    h = {"Authorization": f"Bearer {token}",
         "Accept": "application/json, text/event-stream"}
    if session_id:
        h["Mcp-Session-Id"] = session_id
    return h


def parse_sse_or_json(body: str, content_type: str = "") -> dict | None:
    """纯函数：SSE（data: 行，支持多行拼接）或纯 JSON → JSON-RPC dict。

    空 body（notifications 的 202 响应）→ None；跳过 ping 等无 result/error 的事件。
    """
    body = (body or "").strip()
    if not body:
        return None
    is_sse = ("text/event-stream" in (content_type or "").lower()
              or body.startswith(("event:", "data:", ":")))
    if not is_sse:
        try:
            msg = json.loads(body)
            return msg if isinstance(msg, dict) else None
        except json.JSONDecodeError:
            return None
    for event in re.split(r"\n\s*\n", body):
        data_lines = [ln[5:].lstrip() for ln in event.splitlines()
                      if ln.startswith("data:")]
        if not data_lines:
            continue
        try:
            msg = json.loads("\n".join(data_lines))
        except json.JSONDecodeError:
            continue
        if isinstance(msg, dict) and ("result" in msg or "error" in msg):
            return msg
    return None


def _rpc(method: str, params: dict, token: str, session_id: str = "",
         notify: bool = False) -> tuple[dict | None, str, int]:
    """单次 JSON-RPC POST。返回 (msg|None, session_id, http_status)。"""
    payload: dict = {"jsonrpc": "2.0", "method": method, "params": params}
    if not notify:
        payload["id"] = uuid.uuid4().hex[:8]
    env = http_post_json(ENDPOINT, payload, limiter=_LIMITER,
                         headers=_headers(token, session_id), timeout=60, retries=1)
    if env is None:
        return None, session_id, 0
    hdrs = env.get("headers") or {}
    sid = hdrs.get("mcp-session-id") or session_id
    msg = parse_sse_or_json(env.get("body", ""), hdrs.get("content-type", ""))
    return msg, sid, env.get("status", 0)


def _init_session(token: str) -> str:
    """MCP 握手，成功返回 session id，失败返回 ""。"""
    msg, sid, status = _rpc("initialize", {
        "protocolVersion": PROTOCOL_VERSION,
        "capabilities": {},
        "clientInfo": {"name": "awesome-agent-rsi", "version": "2.0"},
    }, token)
    if status != 200 or not msg or "result" not in msg or not sid:
        LOG.warning("consensus initialize failed: status=%s err=%s", status,
                    (msg or {}).get("error"))
        return ""
    _rpc("notifications/initialized", {}, token, session_id=sid, notify=True)
    return sid


def _extract_records(data) -> list[dict]:
    """从 structuredContent 或解析后的 JSON 中提取论文记录列表。"""
    if isinstance(data, list):
        return [r for r in data if isinstance(r, dict)]
    if isinstance(data, dict):
        for k in ("papers", "results", "data", "items", "records"):
            if isinstance(data.get(k), list):
                return [r for r in data[k] if isinstance(r, dict)]
    return []


_FIELD_RE = re.compile(
    r"^\s*(title|authors?|year|journal|venue|citations?|citationcount|"
    r"abstract|link|url|doi|id)\s*[:：]\s*(.+)$", re.I)
_KEY_MAP = {"citationcount": "citationCount", "citations": "citationCount",
            "url": "link", "venue": "journal", "author": "authors"}


def _records_from_text(text: str) -> list[dict]:
    """content[].text 容错解析：先整体 JSON；否则按 Title:/Year: 等标签行切块。"""
    text = (text or "").strip()
    try:
        return _extract_records(json.loads(text))
    except json.JSONDecodeError:
        pass
    records, cur = [], {}
    for line in text.splitlines():
        m = _FIELD_RE.match(line)
        if not m:
            continue
        k = _KEY_MAP.get(m.group(1).lower(), m.group(1).lower())
        if k == "title" and cur.get("title"):
            records.append(cur)
            cur = {}
        cur[k] = m.group(2).strip()
    if cur.get("title"):
        records.append(cur)
    return records


def _norm(p: dict) -> dict:
    title = " ".join((p.get("title") or "").split())
    link = p.get("link") or p.get("url") or ""
    doi = norm_doi(str(p.get("doi") or "")) or norm_doi(link)
    arxiv = extract_arxiv_id(link) or extract_arxiv_id(str(p.get("arxiv") or ""))
    if not arxiv and p.get("arxiv"):
        try:
            arxiv = normalize_arxiv_id(str(p["arxiv"]))
        except ValueError:
            pass
    abstract = p.get("abstract") or ""
    try:
        cites = int(p.get("citationCount", p.get("citations", 0)) or 0)
    except (TypeError, ValueError):
        cites = 0
    authors = p.get("authors") or []
    if isinstance(authors, str):
        authors = [a.strip() for a in authors.split(",") if a.strip()]
    return {
        "kind": "paper",
        "arxiv_id": arxiv,
        "doi": doi,
        "title": title,
        "url": (f"https://arxiv.org/abs/{arxiv}" if arxiv
                else f"https://doi.org/{doi}" if doi else link),
        "year": str(p.get("year") or ""),
        "venue": p.get("journal") or p.get("venue") or "",
        "summary": abstract[:2000],
        "source": "consensus",
        "meta": {
            "authors": authors,
            "citationCount": cites,  # rank.quality_score 认这个 key
            "consensus_id": str(p.get("id") or ""),
            "abstract": abstract,
        },
    }


def _try_refresh() -> str:
    """401 时可选刷新一次。需 CONSENSUS_REFRESH_TOKEN + CONSENSUS_CLIENT_ID。

    token endpoint 来自 CONSENSUS_TOKEN_ENDPOINT 或 consensus_auth.discover_metadata()。
    失败返回 ""。
    """
    rt = os.environ.get("CONSENSUS_REFRESH_TOKEN", "")
    cid = os.environ.get("CONSENSUS_CLIENT_ID", "")
    if not (rt and cid):
        return ""
    endpoint = os.environ.get("CONSENSUS_TOKEN_ENDPOINT", "")
    if not endpoint:
        try:
            from consensus_auth import discover_metadata
            endpoint = (discover_metadata() or {}).get("token_endpoint", "")
        except Exception as e:  # noqa: BLE001
            LOG.warning("consensus refresh: metadata discovery failed: %s", e)
            return ""
    if not endpoint:
        return ""
    fields = {"grant_type": "refresh_token", "refresh_token": rt, "client_id": cid}
    secret = os.environ.get("CONSENSUS_CLIENT_SECRET", "")
    if secret:
        fields["client_secret"] = secret
    env = http_post_form(endpoint, fields, limiter=_LIMITER)
    if not env or env.get("status") != 200:
        LOG.warning("consensus refresh failed: status=%s",
                    (env or {}).get("status"))
        return ""
    try:
        return json.loads(env["body"]).get("access_token", "")
    except json.JSONDecodeError:
        return ""


def search(query: str, page_size: int = 10) -> list[dict]:
    """语义搜索论文。无 token / 握手失败 / 工具错误 → []（不抛异常）。"""
    token = _token()
    if not token:
        LOG.info("consensus: CONSENSUS_ACCESS_TOKEN not set; skip")
        return []
    sid = _init_session(token)
    if not sid:
        new = _try_refresh()
        if new:
            token = new
            sid = _init_session(token)
        if not sid:
            return []
    msg, _, status = _rpc(
        "tools/call",
        {"name": "search", "arguments": {"query": query, "page_size": page_size}},
        token, session_id=sid)
    if not msg or "result" not in msg:
        LOG.warning("consensus tools/call failed: status=%s err=%s",
                    status, (msg or {}).get("error"))
        return []
    result = msg["result"]
    if result.get("isError"):
        LOG.warning("consensus tool error: %s", str(result.get("content"))[:300])
        return []
    records = _extract_records(result.get("structuredContent"))
    if not records:
        text = "\n".join(c.get("text", "") for c in result.get("content", [])
                         if isinstance(c, dict) and c.get("type") == "text")
        records = _records_from_text(text)
    out = [_norm(r) for r in records]
    return [n for n in out if n["title"]]
