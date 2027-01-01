#!/usr/bin/env python3
"""共享 HTTP 工具：限速、退避、Retry-After、仅元数据。

合规约定:
- 只请求公开 API / 摘要页，不抓取付费全文。
- 尊重 Retry-After 与 429/503 退避。
- 设置可识别 User-Agent 与联系方式。
"""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from typing import Any

from common import get_logger

LOG = get_logger("rsi.http")
UA = {"User-Agent": "awesome-agent-rsi/2.0 (metadata-only; +https://github.com/awesome-agent-rsi)"}


class RateLimiter:
    """简单令牌桶：min_interval 秒/请求。"""

    def __init__(self, min_interval: float = 1.0):
        self.min_interval = min_interval
        self._last = 0.0

    def wait(self):
        now = time.monotonic()
        delta = now - self._last
        if delta < self.min_interval:
            time.sleep(self.min_interval - delta)
        self._last = time.monotonic()


def http_json(url: str, limiter: RateLimiter | None = None, timeout: int = 30,
              retries: int = 3, headers: dict | None = None) -> Any:
    """GET JSON，带退避与 Retry-After。失败返回 None。"""
    hdrs = dict(UA)
    if headers:
        hdrs.update(headers)
    for attempt in range(retries + 1):
        if limiter:
            limiter.wait()
        req = urllib.request.Request(url, headers=hdrs)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and attempt < retries:
                retry_after = e.headers.get("Retry-After")
                delay = float(retry_after) if retry_after and retry_after.isdigit() else 5 * (attempt + 1)
                LOG.warning("HTTP %s on %s; sleep %.1fs", e.code, url, delay)
                time.sleep(delay)
                continue
            LOG.warning("HTTP %s on %s", e.code, url)
            return None
        except Exception as e:  # noqa: BLE001
            if attempt < retries:
                time.sleep(2 * (attempt + 1))
                continue
            LOG.warning("Request failed %s: %s", url, e)
            return None
    return None


def http_text(url: str, limiter: RateLimiter | None = None, timeout: int = 30,
              retries: int = 2) -> str | None:
    for attempt in range(retries + 1):
        if limiter:
            limiter.wait()
        req = urllib.request.Request(url, headers=UA)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and attempt < retries:
                time.sleep(5 * (attempt + 1))
                continue
            return None
        except Exception:  # noqa: BLE001
            if attempt < retries:
                time.sleep(2 * (attempt + 1))
                continue
            return None
    return None


def _post_envelope(url: str, data: bytes, hdrs: dict, limiter: RateLimiter | None,
                   timeout: int, retries: int) -> dict | None:
    """POST 原始 envelope: {"status": int, "headers": {小写键}, "body": str}。

    HTTP 错误状态也返回 envelope（调用方自行处理 401/403）；
    网络失败重试耗尽返回 None。429/503 按 Retry-After 退避。
    body 不解析（JSON/SSE 由调用方处理）。
    """
    for attempt in range(retries + 1):
        if limiter:
            limiter.wait()
        req = urllib.request.Request(url, data=data, headers=hdrs, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return {"status": r.status,
                        "headers": {k.lower(): v for k, v in r.headers.items()},
                        "body": r.read().decode("utf-8", errors="replace")}
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and attempt < retries:
                retry_after = e.headers.get("Retry-After")
                delay = float(retry_after) if retry_after and retry_after.isdigit() else 5 * (attempt + 1)
                LOG.warning("HTTP %s on POST %s; sleep %.1fs", e.code, url, delay)
                time.sleep(delay)
                continue
            return {"status": e.code,
                    "headers": {k.lower(): v for k, v in (e.headers or {}).items()},
                    "body": e.read().decode("utf-8", errors="replace") if e.fp else ""}
        except Exception as e:  # noqa: BLE001
            if attempt < retries:
                time.sleep(2 * (attempt + 1))
                continue
            LOG.warning("POST failed %s: %s", url, e)
            return None
    return None


def http_post_json(url: str, payload: dict, limiter: RateLimiter | None = None,
                   timeout: int = 30, retries: int = 2,
                   headers: dict | None = None) -> dict | None:
    """POST JSON，返回原始 envelope（见 _post_envelope）。"""
    hdrs = dict(UA)
    hdrs["Content-Type"] = "application/json"
    if headers:
        hdrs.update(headers)
    return _post_envelope(url, json.dumps(payload).encode("utf-8"), hdrs, limiter, timeout, retries)


def http_post_form(url: str, fields: dict, limiter: RateLimiter | None = None,
                   timeout: int = 30, retries: int = 1,
                   headers: dict | None = None) -> dict | None:
    """POST form-encoded（OAuth token 交换等），返回原始 envelope。"""
    from urllib.parse import urlencode
    hdrs = dict(UA)
    hdrs["Content-Type"] = "application/x-www-form-urlencoded"
    if headers:
        hdrs.update(headers)
    return _post_envelope(url, urlencode(fields).encode("utf-8"), hdrs, limiter, timeout, retries)