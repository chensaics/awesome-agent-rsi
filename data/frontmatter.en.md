<div align="center">

# ♾️ Awesome Agent RSI

**A curated list of LLM-agent self-iteration · self-improvement · Recursive Self-Improvement (RSI)**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
![Updated](https://img.shields.io/badge/Updated-{{DATE_BADGE}}-2563eb)

**English** | [中文](README.zh-CN.md)

A systematic collection of **open-source projects, papers, benchmarks, datasets and surveys** on agent self-improvement, spanning the full spectrum from *bounded self-refinement* to *persistent self-improvement* to *recursive self-improvement*. {{COUNT}} curated entries.

[Getting Started](#start) · [Glossary & Entry Format](#glossary) · [Contents](#toc) · [Contributing](#contributing) · [Taxonomy](docs/taxonomy.md) · [Full Catalog](CATALOG.md)

</div>

---

## Scope

**Recursive Self-Improvement (RSI)** is the process whereby an AI system improves its own capabilities *and* can simultaneously improve the mechanism that produces subsequent improvements. This list focuses on **LLM-based agents** and includes three kinds of work:

1. **Self-improving systems & methods**: updating weights, memory, skills, prompts, tools, own code, organizational structure or evaluation mechanisms, with changes carried into subsequent tasks;
2. **Key supporting techniques**: self-verification, automated evaluation, training infrastructure, safety gating — not RSI themselves, but they determine whether RSI can happen reliably;
3. **Evidence & evaluation**: benchmarks, datasets, evaluation methodology and negative-result studies answering "did improvement really happen, does it persist, does it transfer?".

**Excluded**: plain tool-calling loops, static RAG, human-maintained skill collections, and marketing projects with no paper/code/verifiable artifact. Each work appears exactly once, classified by its primary update target (rules in [docs/taxonomy.md](docs/taxonomy.md), currently maintained in Chinese).

<a id="start"></a>

## 🚀 Getting Started

| Path | Start here | What to look for |
| --- | --- | --- |
| ① Build the big picture | [A Survey of Self-Evolving Agents](https://arxiv.org/abs/2507.21046) | What / when / how / where to evolve |
| ② How experience accumulates | [Reflexion](https://arxiv.org/abs/2303.11366) → [ExpeL](https://arxiv.org/abs/2308.10144) → [ACE](https://arxiv.org/abs/2510.04618) | Reflection → cross-task insights → structured context playbooks, weights frozen throughout |
| ③ How models bootstrap | [STaR](https://arxiv.org/abs/2203.14465) → [Self-Rewarding LM](https://arxiv.org/abs/2401.10020) → [SEAL](https://arxiv.org/abs/2506.10943) | How self-generated training signal enters weights and drives the next round |
| ④ How systems rewrite themselves | [Gödel Agent](https://arxiv.org/abs/2410.04444) → [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) | Agents modify their own code, keep verified changes and continue evolving |
| ⑤ Is the evidence reliable | [Agents That Matter](https://arxiv.org/abs/2407.01502) → [Harness Self-Evolution survey](https://arxiv.org/abs/2610.18813) | Cost-controlled comparisons; selection/activation/attribution/improvement evidence classes |

<a id="glossary"></a>

## 📖 Glossary & Entry Format

<details>
<summary>📖 Core terms, column definitions & evidence note (click to expand)</summary>

### Core Terms

| Term | 中文 | Meaning |
| --- | --- | --- |
| Self-refinement | 自我精炼 | Improves only the current output, no persistent change (e.g. Self-Refine) |
| Persistent self-improvement | 持久自我改进 | Changes to weights/memory/skills/prompts/harness/code carry into the next round |
| Recursive Self-Improvement (RSI) | 递归自我提升 | The mechanism producing improvements is itself a target of improvement |
| Harness | 执行外壳 | The runnable scaffolding around the model: prompts, tools, memory, verification, execution control |
| Scaffold | 脚手架 | External structure supporting model execution; often used interchangeably with harness |
| RSI substrate | RSI 基底 | A runtime exposing the agent's own structure as modifiable; not necessarily self-improving by default |
| Self-evolving agent | 自我进化智能体 | An agent that continually improves itself through feedback and environment interaction |
| Self-training / Self-reward / Self-play | 自我训练 / 自我奖励 / 自我博弈 | Training on self-generated data / model generates and judges its own training data / learning from playing against itself |
| Self-distillation | 自我蒸馏 | Distilling knowledge from its own (or its own search) outputs into weights |
| Co-evolution | 协同进化 | Multiple systems (agents, evaluators, environments) mutually reinforce each other's evolution |
| Misevolution | 误进化 | Harmful drift emerging during self-evolution (memory, tools, workflows, etc.) |
| Introspection | 内省 | An AI's modeling and diagnosis of its own behavior and internal states |
| Test-time training (TTT) | 测试时训练 | Parameter updates on the current input distribution at inference time |

### Entry Format

Each chapter is organized into sections rendered as **tables**:

| Column | Values & meaning |
| --- | --- |
| Work | Name + primary link (paper → arXiv/original, project → repo) |
| Year | Publication/release year |
| Type | `Paper` `Project` `Benchmark` `Dataset` `Survey` `Blog` `Talk` `List` `Tool` |
| Openness | `✅ Open` (official code/weights/data public) · `🔓 Partial` (only some artifacts) · `🔒 Closed` · `❔ Unverified` (no public implementation found) |
| Strength | `Recursive` (the improvement mechanism itself is improved) · `Persistent` (changes inherited by later rounds, operator fixed) · `Supporting` (no persistent change, or provides verification/evaluation/theory/safety/infrastructure) |
| Summary | One-line summary + **Mechanism** + **Contribution** + extra links (code/paper/etc.) |

> ⚠️ **Evidence note**: all performance numbers are **author-reported** unless stated otherwise; vendor blog claims are not independent verification. "Structurally self-referential" does not mean "the improvement mechanism is proven to get stronger". Entries within each section are ordered by year, newest first.

</details>

<a id="toc"></a>

## 🗂️ Contents

> 💡 Entry tables are collapsed by default — click the ▶ summary line to expand a chapter; the ⬆ link at each chapter's end returns here. Browser in-page search skips collapsed content; use the [Full Catalog](CATALOG.md) for full-text search.

{{TOC}}

---

{{CHAPTERS}}

---

<a id="contributing"></a>

## Contributing

PRs welcome — add work, fix labels or improve classification. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/taxonomy.md](docs/taxonomy.md) first (both currently maintained in Chinese). Entries must have at least one of paper/code/verifiable artifact, belong to exactly one chapter by primary update target, and mark performance numbers as author-reported.

## License

[CC BY 4.0](LICENSE) · Entries remain the property of their original authors; summaries are original annotations of this list.