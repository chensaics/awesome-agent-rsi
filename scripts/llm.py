#!/usr/bin/env python3
"""可选 LLM provider（OpenAI 兼容 REST，仅 urllib，无额外依赖）。

默认关闭：
  - 聊天/分类/总结: 需 RSI_ENABLE_LLM=1 且 LLM_API_KEY。
  - 向量/embedding: 需 RSI_ENABLE_EMBED=1 且 LLM_API_KEY。
env: LLM_BASE_URL(默认 https://api.openai.com/v1), LLM_MODEL, LLM_EMBED_MODEL。
失败返回 None，调用方回退规则/启发式。绝不自动发布 LLM 结果。
"""
from __future__ import annotations

import json
import os
import urllib.request

from common import get_logger

LOG = get_logger("rsi.llm")


def _base() -> str:
    return os.environ.get("LLM_BASE_URL", "https://api.openai.com/v1").rstrip("/")


def _post(path: str, payload: dict) -> dict | None:
    key = os.environ.get("LLM_API_KEY")
    if not key:
        return None
    req = urllib.request.Request(
        _base() + path,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode())
    except Exception as e:  # noqa: BLE001
        LOG.warning("LLM request failed: %s", e)
        return None


def chat_enabled() -> bool:
    return os.environ.get("RSI_ENABLE_LLM") == "1" and bool(os.environ.get("LLM_API_KEY"))


def embed_enabled() -> bool:
    return os.environ.get("RSI_ENABLE_EMBED") == "1" and bool(os.environ.get("LLM_API_KEY"))


def chat(messages: list[dict], model: str | None = None) -> str | None:
    if not chat_enabled():
        return None
    data = _post("/chat/completions", {
        "model": model or os.environ.get("LLM_MODEL", "gpt-4o-mini"),
        "messages": messages, "temperature": 0.0,
    })
    if not data:
        return None
    try:
        return data["choices"][0]["message"]["content"]
    except Exception:  # noqa: BLE001
        return None


def embed(texts: list[str], model: str | None = None) -> list[list[float]] | None:
    if not embed_enabled():
        return None
    data = _post("/embeddings", {
        "model": model or os.environ.get("LLM_EMBED_MODEL", "text-embedding-3-small"),
        "input": texts,
    })
    if not data:
        return None
    try:
        return [d["embedding"] for d in sorted(data["data"], key=lambda x: x["index"])]
    except Exception:  # noqa: BLE001
        return None


def cosine(a: list[float], b: list[float]) -> float:
    if not a or not b or len(a) != len(b):
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    na = sum(x * x for x in a) ** 0.5
    nb = sum(y * y for y in b) ** 0.5
    return dot / (na * nb) if na and nb else 0.0