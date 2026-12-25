#!/usr/bin/env python3
"""分类与标签：规则映射到 README 章节 + 细粒度标签；可选 LLM hook（env 门控）。

规则优先（可复现、零成本）；LLM 仅作为可选增强，且必须人工审核后才发布。
"""
from __future__ import annotations

import os
import re

from common import get_logger

LOG = get_logger("rsi.classify")

# 章节关键词（按优先级顺序匹配）
CHAPTER_RULES = [
    ("安全、对齐与内省", ["reward hack", "misalign", "safety", "alignment", "mode collapse",
                          "model collapse", "oversight", "goal drift", "tamper"]),
    ("基准、数据集与环境", ["benchmark", "dataset", "bench:", "environment", "testbed", "leaderboard"]),
    ("自动评测与反馈", ["evaluation", "evaluator", "judge", "verifier", "verification",
                        "peer review", "metric", "audit"]),
    ("训练与蒸馏", ["self-play", "self-training", "self-reward", "distill", "fine-tun",
                    "reinforcement", "rlhf", "dpo", "pretrain", "post-train"]),
    ("自动化 AI 研发与科学发现", ["ai scientist", "automated research", "research agent",
                                  "ml engineering", "scientific discovery", "ai4ai", "autoresearch"]),
    ("具身与物理自我改进", ["robot", "embodied", "manipulation", "locomotion", "physical", "sim-to-real"]),
    ("多智能体协作与共同进化", ["multi-agent", "co-evolv", "debate", "team", "society", "swarm"]),
    ("工具创造与环境交互", ["tool creation", "tool synthesis", "skill", "tool-use", "gui", "computer-use"]),
    ("记忆与经验积累", ["memory", "experience", "reflexion", "episodic", "cheatsheet", "playbook"]),
    ("提示词与工作流自我改进", ["prompt", "workflow", "pipeline optim", "textgrad", "dspy", "compiler"]),
    ("自我修改智能体与代码自我改进", ["self-modif", "gödel", "godel", "self-improving cod",
                                      "harness", "self-evolv", "code evolution", "self-rewrit"]),
    ("开放式探索与进化搜索", ["open-ended", "quality diversity", "evolutionary search", "novelty",
                              "program evolution", "funsearch", "alphaevolve"]),
    ("综述与理论方法", ["survey", "review", "position", "theory", "formal", "taxonomy", "perspective"]),
]

TAG_RULES = {
    "mechanism:self-modify": ["self-modif", "self-rewrit", "gödel", "godel"],
    "mechanism:memory": ["memory", "experience", "reflexion"],
    "mechanism:self-play": ["self-play", "self-reward", "self-training"],
    "mechanism:evolution": ["evolution", "evolv", "genetic", "archive"],
    "mechanism:prompt-opt": ["prompt", "textgrad", "dspy", "mipro"],
    "domain:coding": ["code", "swe", "software", "coding"],
    "domain:embodied": ["robot", "embodied", "manipulation"],
    "domain:science": ["scientif", "research", "discovery", "biology", "chem"],
    "evidence:benchmark": ["benchmark", "swe-bench", "leaderboard"],
    "evidence:negative": ["collapse", "fail", "fragil", "illusion", "phantom", "placebo"],
}


def classify_chapter(title: str, summary: str = "") -> str:
    text = f"{title} {summary}".lower()
    for chapter, kws in CHAPTER_RULES:
        if any(k in text for k in kws):
            return chapter
    return "综述与理论方法"


def classify_tags(title: str, summary: str = "") -> list[str]:
    text = f"{title} {summary}".lower()
    tags = []
    for tag, kws in TAG_RULES.items():
        if any(k in text for k in kws):
            tags.append(tag)
    return tags


def classify(item: dict) -> dict:
    item["chapter"] = classify_chapter(item.get("title", ""), item.get("summary", ""))
    item["tags"] = sorted(set(item.get("tags", []) + classify_tags(
        item.get("title", ""), item.get("summary", ""))))
    return item


def llm_classify(item: dict) -> dict | None:
    """可选 LLM 增强；仅当 RSI_ENABLE_LLM=1 且 LLM_API_KEY 时启用。

    返回 {chapter, tags, summary} 或 None（未启用/失败回退规则）。
    绝不自动发布 LLM 结果；仍需人工审核。
    """
    import llm
    if not llm.chat_enabled():
        return None
    prompt = (
        "你是 awesome-agent-rsi 的分类器。给定论文/项目标题与摘要，返回严格 JSON："
        '{"chapter": <章节名>, "tags": [<标签>], "summary": <中文一句话简介>}。'
        "章节候选: 综述与理论方法/记忆与经验积累/提示词与工作流自我改进/工具创造与环境交互/"
        "自我修改智能体与代码自我改进/多智能体协作与共同进化/自动评测与反馈/训练与蒸馏/"
        "开放式探索与进化搜索/自动化 AI 研发与科学发现/具身与物理自我改进/基准、数据集与环境/"
        "安全、对齐与内省/开源框架与基础设施。\n"
        f"标题: {item.get('title','')}\n摘要: {item.get('summary','')[:800]}"
    )
    out = llm.chat([{"role": "user", "content": prompt}])
    if not out:
        return None
    try:
        import json as _json
        m = re.search(r"\{.*\}", out, re.S)
        data = _json.loads(m.group(0)) if m else {}
        return {
            "chapter": data.get("chapter") or classify_chapter(item.get("title", ""), item.get("summary", "")),
            "tags": data.get("tags", []),
            "summary": data.get("summary", ""),
        }
    except Exception:  # noqa: BLE001
        return None


def llm_summarize(item: dict) -> str | None:
    """可选 LLM 中文总结；默认关。"""
    import llm
    if not llm.chat_enabled():
        return None
    out = llm.chat([{"role": "user", "content":
                    f"用一句中文概括以下工作的核心机制与贡献（<=60字）：{item.get('title','')}。"
                    f"{item.get('summary','')[:800]}"}])
    return out.strip() if out else None