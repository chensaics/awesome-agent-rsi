"""LLM-judge 测试：配置门控回退 + 证据守卫（mock，无网络）。"""
import json

import judge
import llm


def _item(abstract="We propose a self-improving agent that edits its own harness."):
    return {"id": "arxiv:2401.00001", "title": "Self-Improving Agent",
            "summary": abstract, "score": 0.6,
            "meta": {"abstract": abstract}}


def test_disabled_returns_none(monkeypatch):
    monkeypatch.delenv("RSI_ENABLE_LLM", raising=False)
    monkeypatch.delenv("LLM_API_KEY", raising=False)
    assert judge.judge_enabled() is False
    assert judge.judge_item(_item()) is None
    # 未配置 → effective_score 完全回退规则分
    assert judge.effective_score(_item()) == 0.6


def test_batch_disabled_noop(monkeypatch):
    monkeypatch.delenv("RSI_ENABLE_LLM", raising=False)
    items = [_item()]
    assert judge.judge_batch(items) == 0
    assert "judge" not in items[0]["meta"]


def test_evidence_guard_rejects_unsupported_quote(monkeypatch):
    monkeypatch.setenv("RSI_ENABLE_LLM", "1")
    monkeypatch.setenv("LLM_API_KEY", "test")
    fake = json.dumps({"relevance": 9, "novelty": 8, "verdict": "include",
                       "chapter": "自我修改智能体与代码自我改进", "reason_zh": "相关",
                       "evidence_quote": "这句话根本不在摘要里"})
    monkeypatch.setattr(llm, "chat", lambda *a, **k: fake)
    res = judge.judge_item(_item(), cache={})
    assert res is not None
    assert res["verified"] is False
    assert res["verdict"] == "borderline"
    assert res["review_required"] is True


def test_evidence_guard_accepts_real_quote(monkeypatch):
    monkeypatch.setenv("RSI_ENABLE_LLM", "1")
    monkeypatch.setenv("LLM_API_KEY", "test")
    abstract = "We propose a self-improving agent that edits its own harness."
    fake = json.dumps({"relevance": 9, "novelty": 8, "verdict": "include",
                       "chapter": "自我修改智能体与代码自我改进", "reason_zh": "相关",
                       "evidence_quote": "edits its own harness"})
    monkeypatch.setattr(llm, "chat", lambda *a, **k: fake)
    res = judge.judge_item(_item(abstract), cache={})
    assert res["verified"] is True
    assert res["verdict"] == "include"


def test_effective_score_fuses_when_verified():
    it = _item()
    it["meta"]["judge"] = {"verified": True, "verdict": "include", "relevance": 10}
    # 0.5*0.6 + 0.5*1.0 = 0.8
    assert judge.effective_score(it) == 0.8


def test_effective_score_exclude_downweights():
    it = _item()
    it["meta"]["judge"] = {"verified": True, "verdict": "exclude", "relevance": 1}
    assert judge.effective_score(it) == round(0.6 * 0.3, 4)


def test_invalid_json_returns_none(monkeypatch):
    monkeypatch.setenv("RSI_ENABLE_LLM", "1")
    monkeypatch.setenv("LLM_API_KEY", "test")
    monkeypatch.setattr(llm, "chat", lambda *a, **k: "not json at all")
    assert judge.judge_item(_item(), cache={}) is None


def test_number_guard_rejects_hallucinated_number(monkeypatch):
    monkeypatch.setenv("RSI_ENABLE_LLM", "1")
    monkeypatch.setenv("LLM_API_KEY", "test")
    abstract = "We propose a self-improving agent that edits its own harness."
    fake = json.dumps({"relevance": 9, "novelty": 8, "verdict": "include",
                       "chapter": "x", "reason_zh": "准确率提升 99%",  # 99 不在摘要
                       "evidence_quote": "edits its own harness"})
    monkeypatch.setattr(llm, "chat", lambda *a, **k: fake)
    res = judge.judge_item(_item(abstract), cache={})
    assert res["verified"] is False
    assert res["guard"]["numbers_ok"] is False
    assert res["verdict"] == "borderline"


def test_short_quote_rejected(monkeypatch):
    monkeypatch.setenv("RSI_ENABLE_LLM", "1")
    monkeypatch.setenv("LLM_API_KEY", "test")
    fake = json.dumps({"relevance": 9, "novelty": 8, "verdict": "include",
                       "chapter": "x", "reason_zh": "相关",
                       "evidence_quote": "ab"})  # 长度 < 5
    monkeypatch.setattr(llm, "chat", lambda *a, **k: fake)
    res = judge.judge_item(_item(), cache={})
    assert res["verified"] is False
    assert res["guard"]["quote_ok"] is False


def test_evidence_fields_recorded_not_scored(monkeypatch):
    """RSI 结构化证据维度：记录 LLM 声称，不影响 verified/分数。"""
    monkeypatch.setenv("RSI_ENABLE_LLM", "1")
    monkeypatch.setenv("LLM_API_KEY", "test")
    fake = json.dumps({"relevance": 9, "novelty": 8, "verdict": "include",
                       "chapter": "自我修改智能体与代码自我改进", "reason_zh": "相关",
                       "evidence_quote": "edits its own harness",
                       "evidence": {"code_released": True, "held_out_eval": False,
                                    "benchmark_named": True, "cross_model": False}})
    monkeypatch.setattr(llm, "chat", lambda *a, **k: fake)
    res = judge.judge_item(_item(), cache={})
    assert res["verified"] is True
    assert res["evidence"]["code_released"] is True
    assert res["evidence"]["benchmark_named"] is True
    assert res["evidence_notice"] == judge.EVIDENCE_CLAIM_NOTICE
    # evidence 不参与 effective_score
    it = _item()
    it["meta"]["judge"] = res
    assert judge.effective_score(it) == round(0.5 * 0.6 + 0.5 * 0.9, 4)


def test_malformed_evidence_rejected(monkeypatch):
    monkeypatch.setenv("RSI_ENABLE_LLM", "1")
    monkeypatch.setenv("LLM_API_KEY", "test")
    fake = json.dumps({"relevance": 9, "novelty": 8, "verdict": "include",
                       "chapter": "x", "reason_zh": "相关",
                       "evidence_quote": "edits its own harness",
                       "evidence": {"code_released": "yes"}})  # 非 bool
    monkeypatch.setattr(llm, "chat", lambda *a, **k: fake)
    assert judge.judge_item(_item(), cache={}) is None