#!/usr/bin/env python3
"""LLM-judge feed（借鉴 adongwanai/follow-rsi 的 judge + guard 设计）。

核心原则:
  - 配置门控: 仅当 RSI_ENABLE_LLM=1 且 LLM_API_KEY 时启用；否则返回 None，
    流水线完全回退到规则打分（rank.py），行为与之前一致。
  - 仅用摘要（abstract-only），不下载全文。
  - 证据守卫: LLM 必须给出摘要原文引用(evidence_quote)；引用对不上摘要 →
    降级 verdict=borderline、verified=False、review_required=True，绝不采信其分数。
  - 严格 JSON 解析 + 字段校验；失败 → None（转人工，不污染分数）。
  - 提示缓存: 按 sha256(title|abstract|版本) 缓存，避免重复调用。
  - 保留原始 provenance 供人工复核；标注 "自动判断，未核实"。

judge 结果写入 item.meta["judge"]；verified 时才参与排序(effective_score)。
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import time
import unicodedata
from pathlib import Path

from common import ROOT, get_logger
import llm

LOG = get_logger("rsi.judge")
PROMPT_VERSION = "judge-v2"
CACHE_FILE = ROOT / "data" / "judge-cache.json"
EVIDENCE_NOTICE = "自动判断，未核实"
# RSI 专属结构化证据维度（借鉴 adongwanai guard.py 的 evidence 字段）。
# 仅为 LLM 声称、供人工复核参考，不参与打分、不影响 verified。
EVIDENCE_FIELDS = ("code_released", "held_out_eval", "benchmark_named", "cross_model")
EVIDENCE_CLAIM_NOTICE = "LLM 声称，未核实"

# 章节候选（与 classify.py 对齐）
_CHAPTERS = ("综述与理论方法/记忆与经验积累/提示词与工作流自我改进/工具创造与环境交互/"
             "自我修改智能体与代码自我改进/多智能体协作与共同进化/自动评测与反馈/训练与蒸馏/"
             "开放式探索与进化搜索/自动化 AI 研发与科学发现/具身与物理自我改进/基准、数据集与环境/"
             "安全、对齐与内省/开源框架与基础设施")


def judge_enabled() -> bool:
    return llm.chat_enabled()


def _norm_ws(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip()).lower()


# 数字一致性守卫（借鉴 adongwanai guard.numbers/check_summary）：
# 生成文本里的每个数字都必须真实出现在标题+摘要中，防 LLM 幻觉数字。
_NUM_RE = re.compile(r"[-+]?\d+/\d+|[-+]?\d+(?:\.\d+)?%?")
_THOUSANDS_RE = re.compile(r"(?<!\d)[-+]?\d{1,3}(?:,\d{3})+(?:\.\d+)?")


def _numbers(text: str) -> list[str]:
    s = unicodedata.normalize("NFKC", str(text or "")).replace("−", "-")
    s = _THOUSANDS_RE.sub(lambda m: m.group().replace(",", ""), s)
    s = re.sub(r"(?<=\d)\s*[-–—]\s*(?=\d)", " ", s)  # 数字区间非负号
    return _NUM_RE.findall(s)


def _numbers_supported(generated: str, source: str) -> bool:
    allowed = set(_numbers(source))
    return all(n in allowed for n in _numbers(generated))


def _abstract(item: dict) -> str:
    meta = item.get("meta", {}) or {}
    if isinstance(meta, str):
        try:
            meta = json.loads(meta)
        except Exception:  # noqa: BLE001
            meta = {}
    return meta.get("abstract") or item.get("summary") or ""


def _cache_key(item: dict) -> str:
    raw = f"{item.get('title','')}|{_abstract(item)}|{PROMPT_VERSION}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:32]


def _load_cache() -> dict:
    if CACHE_FILE.exists():
        try:
            return json.loads(CACHE_FILE.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            return {}
    return {}


def _save_cache(cache: dict) -> None:
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    CACHE_FILE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")


def _build_prompt(item: dict, abstract: str) -> str:
    return (
        "你是 awesome-agent-rsi 的论文评审(judge)。仅根据标题与摘要判断其与"
        "「智能体递归自我改进(RSI)」主题的相关性。严格只输出 JSON，不要多余文字：\n"
        '{"relevance": <0-10整数>, "novelty": <0-10整数>, '
        '"verdict": "include"|"borderline"|"exclude", '
        '"chapter": <章节名>, "reason_zh": <不超过60字中文理由>, '
        '"evidence_quote": <从摘要中原样摘录、支撑你判断的一句话>, '
        '"evidence": {"code_released": <bool 摘要是否声称开源代码>, '
        '"held_out_eval": <bool 是否有留出/独立评测>, '
        '"benchmark_named": <bool 是否点名具体基准>, '
        '"cross_model": <bool 是否跨模型验证>}}。\n'
        f"章节候选: {_CHAPTERS}\n"
        f"标题: {item.get('title','')}\n摘要: {abstract[:1500]}\n"
        "要求: evidence_quote 必须是摘要里真实出现的原文片段；无法支撑时 verdict 填 borderline。"
    )


def _parse(out: str) -> dict | None:
    if not out:
        return None
    m = re.search(r"\{.*\}", out, re.S)
    if not m:
        return None
    try:
        data = json.loads(m.group(0))
    except Exception:  # noqa: BLE001
        return None
    if not isinstance(data, dict):
        return None
    return data


def _validate(data: dict) -> bool:
    try:
        rel = int(data.get("relevance"))
        nov = int(data.get("novelty"))
    except (TypeError, ValueError):
        return False
    if not (0 <= rel <= 10 and 0 <= nov <= 10):
        return False
    if data.get("verdict") not in ("include", "borderline", "exclude"):
        return False
    if not isinstance(data.get("evidence_quote"), str):
        return False
    ev = data.get("evidence")
    if ev is not None:
        if not isinstance(ev, dict) or not all(isinstance(v, bool) for v in ev.values()):
            return False
    return True


def judge_item(item: dict, cache: dict | None = None) -> dict | None:
    """对单条 item 做 LLM 评审。未启用/无摘要/失败 → None（回退规则）。"""
    if not judge_enabled():
        return None
    abstract = _abstract(item)
    if not abstract:
        return None  # abstract-only：无摘要不评审

    own_cache = cache is None
    cache = cache if cache is not None else _load_cache()
    key = _cache_key(item)
    if key in cache:
        res = dict(cache[key])
        res["cached"] = True
        return res

    out = llm.chat([{"role": "user", "content": _build_prompt(item, abstract)}])
    data = _parse(out)
    if data is None or not _validate(data):
        LOG.debug("judge parse/validate failed for %s", item.get("id", ""))
        return None  # 转人工，不采信

    # 证据守卫：引用须真实出现在摘要中且长度 5–200（借鉴 guard.enforce_evidence）
    quote = data.get("evidence_quote", "")
    nq = _norm_ws(quote)
    quote_ok = 5 <= len(nq) <= 200 and nq in _norm_ws(abstract)
    # 数字一致性守卫：reason_zh 里的数字必须出现在标题+摘要中（防幻觉数字）
    reason = str(data.get("reason_zh", ""))
    numbers_ok = _numbers_supported(reason, item.get("title", "") + " " + abstract)
    verified = quote_ok and numbers_ok
    verdict = data.get("verdict")
    review_required = False
    if not verified:
        verdict = "borderline"
        review_required = True

    result = {
        "relevance": int(data["relevance"]),
        "novelty": int(data["novelty"]),
        "verdict": verdict,
        "chapter": data.get("chapter", ""),
        "reason_zh": str(data.get("reason_zh", ""))[:80],
        "evidence_quote": quote[:200],
        "verified": verified,
        "review_required": review_required or verdict == "borderline",
        "guard": {"quote_ok": quote_ok, "numbers_ok": numbers_ok},
        "notice": EVIDENCE_NOTICE,
        "model": os.environ.get("LLM_MODEL", "gpt-4o-mini"),
        "prompt_version": PROMPT_VERSION,
        "ts": time.time(),
        "cached": False,
    }
    # RSI 结构化证据维度：仅记录 LLM 声称，供人工复核；不参与打分/verified
    ev = data.get("evidence")
    if isinstance(ev, dict):
        result["evidence"] = {k: bool(ev.get(k, False)) for k in EVIDENCE_FIELDS}
        result["evidence_notice"] = EVIDENCE_CLAIM_NOTICE
    cache[key] = {k: v for k, v in result.items() if k != "cached"}
    if own_cache:
        _save_cache(cache)
    return result


def judge_batch(items: list[dict]) -> int:
    """批量评审，把结果写入 item.meta['judge']。返回成功评审数。"""
    if not judge_enabled():
        return 0
    cache = _load_cache()
    n = 0
    for it in items:
        res = judge_item(it, cache)
        if res is None:
            continue
        meta = it.get("meta", {}) or {}
        if isinstance(meta, str):
            try:
                meta = json.loads(meta)
            except Exception:  # noqa: BLE001
                meta = {}
        meta["judge"] = res
        it["meta"] = meta
        # 若 judge 给出章节且 verified，可覆盖规则分类（仍待人工审）
        if res.get("verified") and res.get("chapter"):
            it["chapter"] = res["chapter"]
        n += 1
    _save_cache(cache)
    LOG.info("LLM judge: %d/%d items judged", n, len(items))
    return n


def effective_score(item: dict) -> float:
    """排序用综合分：judge verified 时融合 judge 相关性，否则用规则 score。"""
    base = item.get("score", 0) or 0
    meta = item.get("meta", {}) or {}
    if isinstance(meta, str):
        try:
            meta = json.loads(meta)
        except Exception:  # noqa: BLE001
            meta = {}
    j = meta.get("judge")
    if not j or not j.get("verified"):
        return base  # 未配置/未核实 → 完全回退规则分
    if j.get("verdict") == "exclude":
        return base * 0.3  # 明确排除 → 降权（仍保留供人工复核）
    # judge relevance 0..10 归一化，与规则分加权融合
    judge_rel = j.get("relevance", 0) / 10.0
    return round(0.5 * base + 0.5 * judge_rel, 4)