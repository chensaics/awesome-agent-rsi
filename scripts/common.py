#!/usr/bin/env python3
"""awesome-agent-rsi 共享核心模块（单一事实来源）。

提供:
- 路径常量与配置加载 (config/sources.yaml)
- 严格的 arXiv / GitHub / DOI 标识规范化（避免误匹配）
- 许可证分类与再分发合规判定
- 结构化日志
- README 已收录 ID 提取
- JSON 读写

所有其它脚本/连接器都应从本模块导入规范化与许可证逻辑，禁止各自复制正则。
"""
from __future__ import annotations

import json
import logging
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
ISSUES_DIR = DATA_DIR / "issues"
CONFIG_DIR = ROOT / "config"
DB_PATH = DATA_DIR / "state.db"

LOG = logging.getLogger("rsi")

# ---------------------------------------------------------------------------
# 标识规范化（严格版）
# ---------------------------------------------------------------------------
# 新式 arXiv: 2303.11366 / 2303.11366v2 ; 旧式: cs/0309048
_ARXIV_NEW = r"\d{4}\.\d{4,5}(?:v\d+)?"
_ARXIV_OLD = r"[a-z-]+(?:\.[A-Z]{2})?/\d{7}(?:v\d+)?"
ARXIV_ID_RE = re.compile(rf"(?:{_ARXIV_NEW}|{_ARXIV_OLD})", re.I)
# 仅当带 arxiv.org 前缀时才视为“论文链接”，避免把任意数字误判为 arXiv ID
ARXIV_URL_RE = re.compile(
    rf"arxiv\.org/(?:abs|pdf)/({_ARXIV_NEW}|{_ARXIV_OLD})", re.I
)
GITHUB_URL_RE = re.compile(
    r"github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+?)(?:\.git)?(?=[/\s)\]\"'>]|$)", re.I
)
GITLAB_URL_RE = re.compile(
    r"gitlab\.com/([A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+?)(?:\.git)?(?=[/\s)\]\"'>]|$)", re.I
)
DOI_RE = re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Z0-9]+\b", re.I)
HF_URL_RE = re.compile(
    r"huggingface\.co/(datasets|spaces|papers)/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)", re.I
)


def normalize_arxiv_id(raw: str) -> str:
    """从 URL 或裸 ID 提取规范化 arXiv ID（去版本号）。非法输入抛 ValueError。"""
    raw = (raw or "").strip()
    if "://" in raw or "arxiv.org" in raw:
        m = ARXIV_URL_RE.search(raw)
        if not m:
            raise ValueError(f"Not an arXiv URL: {raw}")
        token = m.group(1)
    else:
        m = ARXIV_ID_RE.fullmatch(raw)
        if not m:
            raise ValueError(f"Invalid arXiv identifier: {raw}")
        token = m.group(0)
    return re.sub(r"v\d+$", "", token, flags=re.I).strip()


def extract_arxiv_id(text: str) -> str:
    """从任意文本中安全提取 arXiv ID（要求 arxiv.org 上下文或裸 ID 全匹配）。"""
    m = ARXIV_URL_RE.search(text or "")
    if m:
        return re.sub(r"v\d+$", "", m.group(1), flags=re.I)
    return ""


def norm_github(raw: str) -> str:
    m = GITHUB_URL_RE.search(raw or "")
    return m.group(1).lower().rstrip("/") if m else ""


def norm_gitlab(raw: str) -> str:
    m = GITLAB_URL_RE.search(raw or "")
    return m.group(1).lower().rstrip("/") if m else ""


def norm_doi(raw: str) -> str:
    m = DOI_RE.search(raw or "")
    return m.group(0).lower().rstrip(".,;") if m else ""


def slugify(title: str) -> str:
    s = (title or "").lower().strip()
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------------------
# 许可证分类与合规（SPDX 精确优先 + 模糊回退）
# ---------------------------------------------------------------------------
# 规范 SPDX ID -> 类别（精确匹配）
SPDX_CLASS: dict[str, str] = {
    "MIT": "permissive", "Apache-2.0": "permissive", "BSD-2-Clause": "permissive",
    "BSD-3-Clause": "permissive", "ISC": "permissive", "Unlicense": "permissive",
    "CC0-1.0": "permissive", "0BSD": "permissive", "Zlib": "permissive",
    "WTFPL": "permissive", "CC-BY-4.0": "permissive", "CC-BY-3.0": "permissive",
    "GPL-2.0-only": "copyleft", "GPL-2.0-or-later": "copyleft",
    "GPL-3.0-only": "copyleft", "GPL-3.0-or-later": "copyleft",
    "AGPL-3.0-only": "copyleft", "AGPL-3.0-or-later": "copyleft",
    "LGPL-2.1-only": "copyleft", "LGPL-2.1-or-later": "copyleft",
    "LGPL-3.0-only": "copyleft", "LGPL-3.0-or-later": "copyleft",
    "MPL-2.0": "copyleft", "EPL-2.0": "copyleft",
    "CC-BY-SA-4.0": "copyleft", "CC-BY-SA-3.0": "copyleft",
    "CC-BY-NC-4.0": "non_commercial", "CC-BY-NC-3.0": "non_commercial",
    "CC-BY-NC-SA-4.0": "non_commercial", "CC-BY-NC-ND-4.0": "non_commercial",
    "CC-BY-ND-4.0": "no_derivatives", "CC-BY-ND-3.0": "no_derivatives",
    "BUSL-1.1": "proprietary", "Elastic-2.0": "proprietary",
    "SSPL-1.0": "proprietary", "LicenseRef-Commons-Clause": "proprietary",
}
# 常见别名/写法 -> 规范 SPDX ID
SPDX_ALIASES: dict[str, str] = {
    "mit": "MIT", "apache": "Apache-2.0", "apache-2": "Apache-2.0",
    "apache-2.0": "Apache-2.0", "apache license 2.0": "Apache-2.0",
    "bsd-2-clause": "BSD-2-Clause", "bsd-3-clause": "BSD-3-Clause",
    "bsd-2": "BSD-2-Clause", "bsd-3": "BSD-3-Clause", "isc": "ISC",
    "unlicense": "Unlicense", "cc0": "CC0-1.0", "cc0-1.0": "CC0-1.0",
    "0bsd": "0BSD", "zlib": "Zlib", "wtfpl": "WTFPL",
    "cc-by": "CC-BY-4.0", "cc-by-4.0": "CC-BY-4.0", "cc-by-3.0": "CC-BY-3.0",
    "gpl-2": "GPL-2.0-only", "gpl-2.0": "GPL-2.0-only",
    "gpl-3": "GPL-3.0-only", "gpl-3.0": "GPL-3.0-only",
    "agpl-3": "AGPL-3.0-only", "agpl-3.0": "AGPL-3.0-only",
    "lgpl-2.1": "LGPL-2.1-only", "lgpl-3": "LGPL-3.0-only", "lgpl-3.0": "LGPL-3.0-only",
    "mpl-2.0": "MPL-2.0", "epl-2.0": "EPL-2.0",
    "cc-by-sa": "CC-BY-SA-4.0", "cc-by-sa-4.0": "CC-BY-SA-4.0",
    "cc-by-nc": "CC-BY-NC-4.0", "cc-by-nc-4.0": "CC-BY-NC-4.0",
    "cc-by-nc-sa-4.0": "CC-BY-NC-SA-4.0", "cc-by-nc-nd-4.0": "CC-BY-NC-ND-4.0",
    "cc-by-nd": "CC-BY-ND-4.0", "cc-by-nd-4.0": "CC-BY-ND-4.0",
    "bsl-1.1": "BUSL-1.1", "business-source-license": "BUSL-1.1",
    "elastic-2.0": "Elastic-2.0", "sspl-1.0": "SSPL-1.0",
    "commons-clause": "LicenseRef-Commons-Clause",
}


def spdx_normalize(name_or_spdx: str | None) -> str:
    """把常见许可证写法规范化为 SPDX ID；无法识别返回 ''。"""
    if not name_or_spdx:
        return ""
    key = str(name_or_spdx).strip()
    if key in SPDX_CLASS:
        return key
    low = key.lower().replace(" ", "-")
    low = re.sub(r"-license$", "", low)
    if low in SPDX_ALIASES:
        return SPDX_ALIASES[low]
    # 已是 SPDX 但带 -only/-or-later 变体
    for spdx in SPDX_CLASS:
        if low == spdx.lower():
            return spdx
    return ""


# 类别: permissive / copyleft / non_commercial / no_derivatives / proprietary / unknown
LICENSE_CLASS: dict[str, str] = {
    # permissive
    "mit": "permissive", "apache-2.0": "permissive", "apache-2": "permissive",
    "bsd-2-clause": "permissive", "bsd-3-clause": "permissive", "bsd-2": "permissive",
    "bsd-3": "permissive", "isc": "permissive", "unlicense": "permissive",
    "cc0-1.0": "permissive", "cc0": "permissive", "0bsd": "permissive",
    "zlib": "permissive", "wtfpl": "permissive", "cc-by-4.0": "permissive",
    "cc-by-3.0": "permissive", "cc-by": "permissive",
    # copyleft
    "gpl-2.0": "copyleft", "gpl-3.0": "copyleft", "gpl-2": "copyleft",
    "gpl-3": "copyleft", "agpl-3.0": "copyleft", "agpl-3": "copyleft",
    "lgpl-2.1": "copyleft", "lgpl-3.0": "copyleft", "mpl-2.0": "copyleft",
    "epl-2.0": "copyleft", "cc-by-sa-4.0": "copyleft", "cc-by-sa": "copyleft",
    # non commercial / no derivatives
    "cc-by-nc-4.0": "non_commercial", "cc-by-nc": "non_commercial",
    "cc-by-nc-sa-4.0": "non_commercial", "cc-by-nc-nd-4.0": "non_commercial",
    "cc-by-nd-4.0": "no_derivatives", "cc-by-nd": "no_derivatives",
    # proprietary / source-available
    "proprietary": "proprietary", "bsl-1.1": "proprietary",
    "business-source-license": "proprietary", "elastic-2.0": "proprietary",
    "sspl-1.0": "proprietary", "commons-clause": "proprietary",
}


def classify_license(name_or_spdx: str | None) -> str:
    """返回许可证类别；SPDX 精确优先，模糊回退；无法识别返回 'unknown'。"""
    if not name_or_spdx:
        return "unknown"
    spdx = spdx_normalize(name_or_spdx)
    if spdx:
        return SPDX_CLASS[spdx]
    key = str(name_or_spdx).strip().lower()
    key = re.sub(r"\s+license$", "", key)
    key = key.replace(" ", "-")
    if key in LICENSE_CLASS:
        return LICENSE_CLASS[key]
    for token, cls in LICENSE_CLASS.items():
        if token in key:
            return cls
    if "creative commons" in key or key.startswith("cc"):
        if "nc" in key:
            return "non_commercial"
        if "nd" in key:
            return "no_derivatives"
        if "sa" in key:
            return "copyleft"
        return "permissive"
    return "unknown"


def is_redistributable(license_class: str) -> bool:
    """是否允许在本清单（CC BY 4.0）中合法引用/再分发其元数据与链接。

    注意: 本清单只收录元数据+链接，不复制受版权保护全文，因此即使
    non_commercial/no_derivatives 也可“引用”，但不应再分发其内容本体。
    这里返回 True 表示可安全收录条目；copyleft 需注意内容本体许可兼容。
    """
    return license_class in {"permissive", "copyleft", "unknown"}


def license_priority(license_class: str) -> int:
    """排序权重：越开放越靠前（数值越小越优先）。"""
    return {
        "permissive": 0,
        "copyleft": 1,
        "unknown": 2,
        "non_commercial": 3,
        "no_derivatives": 3,
        "proprietary": 4,
    }.get(license_class, 2)


# ---------------------------------------------------------------------------
# 配置
# ---------------------------------------------------------------------------
def load_sources_config() -> dict:
    """加载 config/sources.yaml；不存在时返回内置默认。"""
    path = CONFIG_DIR / "sources.yaml"
    if path.exists():
        try:
            import yaml
            return yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        except Exception as e:  # noqa: BLE001
            LOG.warning("Failed to load sources.yaml: %s", e)
    return {}


def get_queries() -> dict:
    cfg = load_sources_config()
    return cfg.get("arxiv_queries", ARXIV_QUERIES)


def get_github_queries() -> list:
    cfg = load_sources_config()
    return cfg.get("github_queries", GITHUB_QUERIES)


def get_s2_queries() -> list:
    cfg = load_sources_config()
    return cfg.get("s2_queries", S2_QUERIES)


def get_openalex_queries() -> list:
    cfg = load_sources_config()
    return cfg.get("openalex_queries", OPENALEX_QUERIES)


def get_consensus_queries() -> list:
    cfg = load_sources_config()
    return cfg.get("consensus_queries", CONSENSUS_QUERIES)


def source_enabled(name: str) -> bool:
    """discover 阶段 per-source 开关（sources.yaml discover_sources）；缺省全部启用。"""
    return bool(load_sources_config().get("discover_sources", {}).get(name, True))


def get_watched_repos() -> list:
    cfg = load_sources_config()
    return cfg.get("watched_repos", [])


def get_reference_repos() -> list:
    cfg = load_sources_config()
    return cfg.get("reference_repos", [])


# ---------------------------------------------------------------------------
# 查询词表（默认；可被 config 覆盖）
# ---------------------------------------------------------------------------
ARXIV_QUERIES = {
    "agent_self_improvement": (
        '(ti:"self-improving agent" OR ti:"self-evolving agent" OR '
        'abs:"self-improving agent" OR abs:"self-evolving agent")'
    ),
    "recursive_self_improvement": (
        '(ti:"recursive self-improvement" OR abs:"recursive self-improvement" OR '
        'ti:"recursive self improvement" OR abs:"recursive self improvement")'
    ),
    "agent_experience_memory": (
        '(ti:"agent memory" OR ti:"experience memory" OR '
        '(ti:reflexion AND ti:agent) OR (abs:reflexion AND abs:agent))'
    ),
    "self_rewarding_lm": (
        '(ti:"self-rewarding" OR ti:"self rewarding" OR '
        '(ti:"self-play" AND ti:language))'
    ),
    "agent_code_self_improvement": (
        '(ti:"self-improving code" OR ti:"self-modifying agent" OR '
        'ti:"gödel agent" OR ti:"darwin gödel" OR '
        '(abs:"self-modifying" AND abs:agent))'
    ),
    "multi_agent_self_improvement": (
        '((ti:"multi-agent" AND ti:"self-improve") OR '
        '(abs:"multi-agent" AND abs:"self-evolve") OR '
        '(ti:"agent society" AND ti:evolve))'
    ),
    "automated_ai_research": (
        '((ti:"automated research" AND ti:agent) OR '
        '(ti:"AI scientist" AND abs:agent) OR (ti:"automated ML" AND abs:agent))'
    ),
    "agent_tool_creation": (
        '((ti:"tool creation" AND ti:agent) OR (ti:"tool synthesis" AND ti:agent) OR '
        '(abs:"self-created tool" AND abs:agent))'
    ),
    # --- 对照 DEEP-JLU/Awesome-RSI 七里程碑补全（2027-01） ---
    # M-I 输出自精炼
    "output_self_refinement": (
        '(ti:"self-refine" OR ti:"self-refinement" OR ti:"self-debugging" OR '
        '(ti:"self-correction" AND (abs:agent OR abs:"language model")))'
    ),
    # M-II 内在能力：自训练推理（STaR / SPIN / ReST）
    "self_training_reasoning": (
        '(ti:"self-taught" OR ti:"self-play fine-tuning" OR '
        '(ti:"self-training" AND (ti:reasoning OR ti:"language model")))'
    ),
    # M-II 自适应能力：测试时训练
    "test_time_training": (
        '(ti:"test-time training" OR ti:"test-time adaptation" OR '
        'ti:"test-time learning" OR ti:"inference-time scaling")'
    ),
    # M-III 工作流优化（GPTSwarm / AutoFlow / AFlow / ADAS）
    "agent_workflow_optimization": (
        '((ti:"workflow optimization" AND (abs:agent OR abs:LLM)) OR '
        'ti:"agentic workflow" OR (ti:workflow AND ti:"self-evolving"))'
    ),
    # M-III Harness 设计与编排（AgentSquare / Meta-Harness）
    "agent_harness_evolution": (
        '(ti:"agent harness" OR ti:"harness evolution" OR '
        '(abs:harness AND abs:"self-evolving" AND abs:agent))'
    ),
    # M-III 技能演化（Voyager / SkillWeaver）
    "agent_skill_evolution": (
        '((ti:"skill library" OR ti:"skill discovery" OR ti:"skill evolution") AND '
        '(abs:agent OR abs:LLM))'
    ),
    # M-IV 环境工程：合成 / 编排 / 演化（EnvGen / AutoEnv / EnvHarness）
    "environment_engineering": (
        '(ti:"environment synthesis" OR ti:"environment generation" OR '
        'ti:"environment evolution" OR '
        '(ti:environment AND ti:curriculum AND abs:agent))'
    ),
    # M-VI 智能体-环境协同演化（POET / ACCEL / PAIRED）
    "agent_environment_coevolution": (
        '((ti:"co-evolution" OR ti:"co-evolving" OR ti:"coevolving") AND '
        '(abs:agent OR abs:"language model"))'
    ),
    # M-V 反馈自动化（RLAIF / LLM-as-judge / 演化中的奖励）
    "automated_ai_feedback": (
        '(ti:RLAIF OR ti:"AI feedback" OR '
        '(ti:"LLM-as-a-judge" AND (abs:"self-improving" OR abs:"self-evolving")) OR '
        '(ti:"reward model" AND ti:"self-evolving"))'
    ),
    # 挑战：可信 RSI
    "trustworthy_self_improvement": (
        '((ti:trustworthy OR ti:reliable OR ti:safe) AND '
        '(ti:"self-improvement" OR ti:"self-improving" OR ti:"self-evolving"))'
    ),
    # 挑战：开放式演化 / 智能爆炸（OMNI-EPIC）
    "open_ended_evolution": (
        '((ti:"open-ended" AND (abs:agent OR abs:"self-improvement")) OR '
        'ti:"intelligence explosion")'
    ),
}

GITHUB_QUERIES = [
    "awesome agent self-improvement recursive",
    "recursive self-improvement agent LLM",
    "self-evolving agent language model",
    "self-improving agent framework",
    "agent memory self-improvement LLM",
    "self-rewarding language model agent",
    "multi-agent self-evolution",
    "automated AI research agent",
    "agent tool creation self-improve",
    # 对照 DEEP-JLU/Awesome-RSI 补全
    "LLM self-refine self-correction agent",
    "self-taught reasoner self-play fine-tuning",
    "test-time training adaptation LLM",
    "agentic workflow optimization AFlow ADAS",
    "agent harness self-evolution scaffold",
    "agent skill library evolution Voyager",
    "environment generation evolution agent curriculum",
    "agent environment co-evolution POET",
    "RLAIF AI feedback LLM-as-judge",
    "trustworthy reliable self-evolving agents",
    "open-ended evolution intelligence explosion",
]

# S2 / OpenAlex 发现查询：自然语言（两家的 search 不认 arXiv 的 ti:/abs: 布尔语法），
# 主题与 ARXIV_QUERIES 一一对应。
S2_QUERIES = [
    "self-improving agent",
    "self-evolving agent",
    "recursive self-improvement language model",
    "agent experience memory reflexion",
    "self-rewarding language models",
    "self-modifying agent godel machine",
    "multi-agent self-evolution",
    "automated AI research agent tool creation",
    # 对照 DEEP-JLU/Awesome-RSI 补全
    "LLM self-refinement and self-correction",
    "self-taught reasoner self-play fine-tuning",
    "test-time training and adaptation",
    "agentic workflow optimization",
    "self-evolving agent harness",
    "agent skill library and skill evolution",
    "environment synthesis and evolution for agents",
    "agent environment co-evolution",
    "RLAIF and evolving AI feedback",
    "trustworthy recursive self-improvement",
    "open-ended evolution intelligence explosion",
]

OPENALEX_QUERIES = S2_QUERIES  # 初始同词表，可在 sources.yaml 独立覆盖

# Consensus 发现查询：自然语言问句（语义搜索）
CONSENSUS_QUERIES = [
    "LLM agent self-improvement",
    "recursive self-improvement language models",
    "prompt optimization evolutionary",
    "agent memory self-evolution",
    "self-rewarding language models",
    "automated skill discovery LLM agents",
    "self-evolving multi-agent systems",
    "AI scientist automated research",
    # 对照 DEEP-JLU/Awesome-RSI 补全
    "LLM agent output self-refinement and self-correction",
    "self-play fine-tuning and self-taught reasoning",
    "test-time training and adaptation for language models",
    "automated optimization of agentic workflows",
    "self-evolving agent harness and scaffold design",
    "skill library and skill evolution in LLM agents",
    "automated environment generation and evolution for agents",
    "co-evolution of agents and environments",
    "RLAIF and evolving AI feedback for self-improvement",
    "trustworthy and reliable recursive self-improvement",
    "open-ended evolution and intelligence explosion",
]


# ---------------------------------------------------------------------------
# README 已收录 ID
# ---------------------------------------------------------------------------
def load_existing_ids(md_path: Path | None = None) -> tuple[set[str], set[str]]:
    """返回 (arxiv_ids, github_repos)。仅统计带 arxiv.org / github.com 上下文的链接。"""
    if md_path is None:
        md_path = ROOT / "README.md"
    text = md_path.read_text(encoding="utf-8")
    arxiv_ids = {
        re.sub(r"v\d+$", "", m.group(1), flags=re.I)
        for m in ARXIV_URL_RE.finditer(text)
    }
    github_repos = {m.group(1).lower().rstrip("/") for m in GITHUB_URL_RE.finditer(text)}
    return arxiv_ids, github_repos


# ---------------------------------------------------------------------------
# 日志 / IO
# ---------------------------------------------------------------------------
def setup_logging(verbose: bool = False) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def get_logger(name: str = "rsi") -> logging.Logger:
    return logging.getLogger(name)


def save_json(data: Any, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2, default=str), encoding="utf-8"
    )
    return path


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# README 条目格式化（单一事实来源；与 validate_readme.ENTRY_RE 严格对齐）
# 格式: - **[名称](链接)** `年份` `类型` `开源状态` `强度` — 描述
# ---------------------------------------------------------------------------
KIND_TO_TYPE = {
    "paper": "论文", "project": "项目", "dataset": "数据集", "benchmark": "基准",
    "survey": "综述", "tool": "工具", "blog": "博客", "talk": "演讲", "list": "清单",
}


def entry_year(item: dict) -> str:
    """取 4 位年份；缺失时从 arXiv ID(YYMM) 推断，再回退当前年。"""
    y = (item.get("year") or "")[:4]
    if y.isdigit() and 1950 <= int(y) <= 2030:
        return y
    m = re.match(r"(\d{2})\d{2}\.", item.get("arxiv_id", "") or "")
    if m:
        yy = int(m.group(1))
        return str(2000 + yy if yy < 70 else 1900 + yy)
    from datetime import datetime
    return str(datetime.now().year)


def openness_label(item: dict) -> str:
    meta = item.get("meta", {}) or {}
    if isinstance(meta, str):
        try:
            meta = json.loads(meta)
        except Exception:  # noqa: BLE001
            meta = {}
    if item.get("github_repo") or meta.get("has_code"):
        return "✅ 开源"
    if item.get("license_class") in ("permissive", "copyleft"):
        return "🔓 部分开源"
    return "❔ 未确认"


def strength_label(item: dict) -> str:
    meta = item.get("meta", {}) or {}
    if isinstance(meta, str):
        try:
            meta = json.loads(meta)
        except Exception:  # noqa: BLE001
            meta = {}
    s = item.get("strength") or meta.get("strength") or "持久"
    return s if s in ("递归", "持久", "支撑") else "持久"


def _sanitize_title(title: str) -> str:
    t = (title or "?").replace("\n", " ").strip()
    t = t.replace("[", "(").replace("]", ")").replace("`", "'")
    return t or "?"


def format_readme_entry(item: dict) -> str:
    """生成符合 validate_readme 严格格式的单行条目。"""
    title = _sanitize_title(item.get("title", "?"))
    url = item.get("url", "") or ""
    year = entry_year(item)
    etype = KIND_TO_TYPE.get(item.get("kind", "paper"), "论文")
    openness = openness_label(item)
    strength = strength_label(item)
    summary = (item.get("summary", "") or title).replace("\n", " ").strip()[:120]
    summary = summary.replace("`", "'") or title
    return f"- **[{title}]({url})** `{year}` `{etype}` `{openness}` `{strength}` — {summary}"


def insert_entries_by_chapter(text: str, by_chapter: dict) -> tuple[str, int]:
    """把 {章节: [条目行]} 插入 README 对应章节末尾（下一个同级标题前）。

    用行首正则定位标题，避免 find('# 章节') 误匹配 '## 章节'。返回 (新文本, 插入数)。
    """
    inserted = 0
    for chapter, entries in by_chapter.items():
        if not entries:
            continue
        # 兼容带编号标题（如 "## 5. 自我修改智能体与代码自我改进"）
        m = re.search(rf"^(#{{2,3}})\s+(?:\d+[\.、]\s*)?{re.escape(chapter)}\s*$", text, re.M)
        if not m:
            continue
        heading_end = m.end()
        nxt = re.search(r"^#{2,3}\s+", text[heading_end:], re.M)
        insert_point = heading_end + nxt.start() if nxt else len(text)
        block = "\n" + "\n".join(entries) + "\n"
        text = text[:insert_point] + block + text[insert_point:]
        inserted += len(entries)
    return text, inserted