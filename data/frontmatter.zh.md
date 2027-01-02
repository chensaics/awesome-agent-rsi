<div align="center">

# ♾️ Awesome Agent RSI

**基于 LLM 的 Agent 自我迭代 · 自我改进 · 递归自我提升（Recursive Self-Improvement）精选清单**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
![Updated](https://img.shields.io/badge/Updated-{{DATE_BADGE}}-2563eb)

[English](README.md) | **中文**

系统收集 Agent 自我改进领域的**开源项目、学术论文、基准测试、数据集与综述**，
覆盖从「有界自我精炼」到「持久自我改进」再到「递归自我提升」的完整谱系。共 {{COUNT}} 条精选条目。

[入门路径](#start) · [术语与条目格式](#glossary) · [目录](#toc) · [贡献指南](#contributing) · [分类边界](docs/taxonomy.md) · [完整目录](CATALOG.md)

</div>

---

## 范围说明

**递归自我提升（RSI）** 指 AI 系统改进自身能力、并且能够同时改进「产生后续改进的机制」的过程。本清单聚焦**基于大语言模型的智能体**，收录三类工作：

1. **自我改进系统与方法**：更新权重、记忆、技能、提示词、工具、自身代码、组织结构或评估机制，并将改动延续到后续任务；
2. **关键支撑技术**：自我验证、自动评测、训练基础设施、安全门控——它们本身不构成 RSI，但决定 RSI 能否可靠发生；
3. **证据与评测**：基准、数据集、评测方法学与负面结果研究，用于回答「改进是否真实发生、能否保留、能否迁移」。

**不收录**：普通工具调用循环、静态 RAG、人工维护的技能集合、无论文/无代码/无可验证产出的营销性项目。每个工作只出现一次，按主要更新对象归类（规则见 [docs/taxonomy.md](docs/taxonomy.md)）。

<a id="start"></a>

## 🚀 入门路径

| 路径 | 从这里开始 | 关注什么 |
| --- | --- | --- |
| ① 建立全景 | [A Survey of Self-Evolving Agents](https://arxiv.org/abs/2507.21046) | 进化什么、何时进化、如何进化、在哪进化 |
| ② 经验如何积累 | [Reflexion](https://arxiv.org/abs/2303.11366) → [ExpeL](https://arxiv.org/abs/2308.10144) → [ACE](https://arxiv.org/abs/2510.04618) | 反思 → 跨任务洞察 → 结构化上下文手册，权重全程冻结 |
| ③ 模型如何自举 | [STaR](https://arxiv.org/abs/2203.14465) → [Self-Rewarding LM](https://arxiv.org/abs/2401.10020) → [SEAL](https://arxiv.org/abs/2506.10943) | 自生成训练信号如何进入权重，并驱动下一轮 |
| ④ 系统如何改写自身 | [Gödel Agent](https://arxiv.org/abs/2410.04444) → [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954) | 智能体修改自己的代码，经验证后保留并继续进化 |
| ⑤ 证据是否可靠 | [Agents That Matter](https://arxiv.org/abs/2407.01502) → [Harness Self-Evolution 综述](https://arxiv.org/abs/2610.18813) | 成本受控比较、选择/激活/归因/改进四类证据 |

<a id="glossary"></a>

## 📖 术语与条目格式

<details>
<summary>📖 核心术语、列定义与证据提示（点击展开）</summary>

### 核心术语

| 术语 | English | 含义 |
| --- | --- | --- |
| 自我精炼 | Self-refinement | 只改进当前输出，不产生持久改变（如 Self-Refine） |
| 持久自我改进 | Persistent self-improvement | 对权重/记忆/技能/提示词/外壳/代码的改动延续到下一轮 |
| 递归自我提升 | Recursive Self-Improvement (RSI) | 产生改进的机制本身也是被改进的对象 |
| 执行外壳 | Harness | 围绕模型的提示词、工具、记忆、验证、执行控制等可运行脚手架 |
| 脚手架 | Scaffold | 支撑模型运行的外部结构，与 harness 常混用 |
| RSI 基底 | RSI substrate | 把智能体自身结构暴露为可修改对象的运行时，未必默认自动改进 |
| 自我进化智能体 | Self-evolving agent | 通过反馈与环境交互持续改进自身的智能体 |
| 自我训练 / 自我奖励 / 自我博弈 | Self-training / Self-reward / Self-play | 用自生成数据训练自身 / 模型生成并评判自己的训练数据 / 与自身对抗获得反馈 |
| 自我蒸馏 | Self-distillation | 从自身（或自身搜索产物）输出中蒸馏知识进权重 |
| 协同进化 | Co-evolution | 多个系统（智能体、评估器、环境）相互促进共同进化 |
| 误进化 | Misevolution | 自我进化过程中涌现的有害漂移（记忆、工具、工作流等路径） |
| 内省 | Introspection | AI 对自身行为与内部状态的建模与诊断 |
| 测试时训练 | Test-time training (TTT) | 在推理阶段对当前输入分布做参数更新 |

### 条目格式

每章按小节以**表格**著录，列含义如下：

| 列 | 取值与含义 |
| --- | --- |
| 工作 | 名称 + 主链接（论文→arXiv/原文，项目→仓库） |
| 年份 | 发表/发布年份 |
| 类型 | `论文` `项目` `基准` `数据集` `综述` `博客` `演讲` `清单` `工具` |
| 开源 | `✅ 开源`（官方代码/权重/数据公开）· `🔓 部分开源`（仅部分工件）· `🔒 闭源` · `❔ 未确认`（未找到公开实现） |
| 强度 | `递归`（改进机制本身被改进）· `持久`（改动被后续轮次继承，算子固定）· `支撑`（不产生持久改变，或提供验证/评测/理论/安全/基建） |
| 简介 | 一句话简介 + **机制** + **贡献/场景** + 代码/论文等附加链接 |

> ⚠️ **证据提示**：条目中的性能数字均为**作者报告**，除非另有说明；发布商博客声明不等于独立验证。「结构上自指」不等于「已证明改进机制变得更强」。各小节内条目按年份倒序排列。

</details>

<a id="toc"></a>

## 🗂️ 目录

> 💡 各章条目表默认折叠——点击 ▶ 摘要行展开；章末「⬆ 返回目录」可回到这里。浏览器页内搜索不覆盖折叠内容，全文检索请用[完整目录](CATALOG.md)。

{{TOC}}

---

{{CHAPTERS}}

---

<a id="contributing"></a>

## 贡献

欢迎提交 PR 补充工作、修正标签或改进分类，请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [docs/taxonomy.md](docs/taxonomy.md)。条目需满足：有论文/代码/可验证产出之一；按主要更新对象归入唯一章节；性能数字注明「作者报告」。

## 许可

[CC BY 4.0](LICENSE) · 条目版权归原作者所有，简介为本清单原创著录。