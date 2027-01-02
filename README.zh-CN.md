<div align="center">

# ♾️ Awesome Agent RSI

**基于 LLM 的 Agent 自我迭代 · 自我改进 · 递归自我提升（Recursive Self-Improvement）精选清单**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
![Updated](https://img.shields.io/badge/Updated-2027--01-2563eb)

[English](README.md) | **中文**

系统收集 Agent 自我改进领域的**开源项目、学术论文、基准测试、数据集与综述**，
覆盖从「有界自我精炼」到「持久自我改进」再到「递归自我提升」的完整谱系。共 433 条精选条目。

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

1. [综述与理论方法](#sec-1) — 领域地图、形式化定义、经典自指机器与极限分析（27 条）
2. [记忆与经验积累](#sec-2) — 反思、经验库、上下文工程、技能文档与记忆架构（25 条）
3. [提示词与工作流自我改进](#sec-3) — 提示优化、文本梯度、工作流与拓扑搜索（20 条）
4. [工具创造与环境交互](#sec-4) — 可执行技能库、工具合成、环境生成、计算机操作（16 条）
5. [自我修改智能体与代码自我改进](#sec-5) — 改写自身实现的智能体、软件工程经验复用（41 条）
6. [多智能体协作与共同进化](#sec-6) — 辩论、团队进化、经验共享、评估器协同进化（13 条）
7. [自动评测与反馈](#sec-7) — 自我纠错基础、评判器训练、评测方法学与证据审计（28 条）
8. [训练与蒸馏](#sec-8) — 自举推理、自生成数据、自我博弈、测试时训练与失败模式（43 条）
9. [开放式探索与进化搜索](#sec-9) — 质量多样性、程序进化、自动课程与开放式发现（24 条）
10. [自动化 AI 研发与科学发现](#sec-10) — 自动科研闭环、ML 工程自动化、AI 科学家（30 条）
11. [具身与物理自我改进](#sec-11) — 机器人策略、技能与世界模型的自我改进（19 条）
12. [基准、数据集与环境](#sec-12) — 直接 RSI 评测、能力代理基准、训练数据与测试床（64 条）
13. [安全、对齐与内省](#sec-13) — 误进化、目标漂移、奖励篡改、安全门控与自我建模（32 条）
14. [开源框架与基础设施](#sec-14) — 可自我改进运行时、记忆/训练/评测基建（29 条）
15. [博客、演讲与相关清单](#sec-15) — 一手技术报告、讲座、社区追踪与同类清单（22 条）

---

<a id="sec-1"></a>

## 1. 综述与理论方法

领域地图、形式化定义、经典自指机器，以及「自我改进何时有效、何时到达极限」的理论分析。

<details>
<summary>📂 展开条目表（27 条 · 2 个小节）</summary>

### 综述

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [What Improves, Who Drives It: A Roadmap Towards Reliable Recursive Self-Improvement](https://arxiv.org/abs/2611.37168) | 2026 | 综述 | ❔ 未确认 | 支撑 | 以「改什么 × 谁来驱动」双轴组织可靠 RSI 路线图：输出精炼、基础模型训练、外壳演化、环境构建、反馈自动化、协同演化到递归自改进的七级里程碑，附目标/反馈双视角评测与可信性挑战。**机制**：七里程碑分类框架。**贡献**：把环境工程与反馈自动化纳入 RSI 主线。[清单](https://github.com/DEEP-JLU/Awesome-RSI) |
| [Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops](https://arxiv.org/abs/2607.07663) | 2026 | 综述 | ❔ 未确认 | 支撑 | 按更新目标与闭环程度综述近期工作，明确区分有界精炼与开放式 RSI。**机制**：loop closure 分类。**贡献**：给出「哪些步骤仍依赖人」的判据。 |
| [Self-Improvements in Modern Agentic Systems: A Survey](https://arxiv.org/abs/2607.13104) | 2026 | 综述 | ✅ 开源 | 支撑 | 从系统级视角统一「基础模型更新」与「脚手架更新」两条路线。**机制**：冻结参数下的模型/外壳二分。**贡献**：强调独立评估与组件对照。[清单](https://github.com/selfimproving-agent/awesome-Self-Improving-Agents) |
| [Self-Evolving Agent Harness（Harness Self-Evolution）](https://arxiv.org/abs/2610.18813) | 2026 | 综述 | ✅ 开源 | 支撑 | 66 页综述：固定基座模型下，执行经验如何成为持久外壳状态；含更新机制、进化搜索、continual PAC 分析与证据审计。**机制**：解释型/可执行型更新目标二分 + 选择/激活/归因/改进四类证据。**贡献**：对 93 组已报告对比做了证据分级。[仓库](https://github.com/zgcagi/Harness-RSI) |
| [Safety in Self-Evolving Agents: A Survey](https://arxiv.org/abs/2610.00093) | 2026 | 综述 | ❔ 未确认 | 支撑 | 把安全重构为「性质能否在经验积累与跨上下文复用中存活」。**机制**：transition-centered 分析框架。**贡献**：发现「入口拦截」证据强、「后代修复」证据弱。另见 [§13](#sec-13)。 |
| [Self-evolving Embodied AI](https://arxiv.org/abs/2602.04411) | 2026 | 综述 | ❔ 未确认 | 支撑 | 定义自我进化具身 AI 范式：记忆自更新、任务自切换、环境自预测、具身自适应、模型自进化。**机制**：五组件分类。**贡献**：具身方向的系统地图。另见 [§11](#sec-11)。 |
| [A Survey on Self-Improving Test-Time Intelligence](https://arxiv.org/abs/2609.01679) | 2026 | 综述 | ❔ 未确认 | 支撑 | 综述推理阶段的反馈驱动适应、学习与扩展。**机制**：adapt/learn/scale 三分。**贡献**：连接测试时计算与持久自我改进。 |
| [Recursive Self-Improvement of Large Language Models: A Meta-Analysis](https://arxiv.org/abs/2612.14864) | 2026 | 论文 | ❔ 未确认 | 支撑 | 对 55 项研究、720 条权重自更新结果序列做元分析。**机制**：跨研究效应量汇总。**贡献**：报告首轮三轮平均收益递减——对「无限加速」叙事的重要约束。 |
| [A Survey of Self-Evolving Agents: On Path to Artificial Super Intelligence](https://arxiv.org/abs/2507.21046) | 2025 | 综述 | ❔ 未确认 | 支撑 | 按「进化什么/何时/如何/在哪」系统综述基础模型智能体的自我进化（TMLR 2026）。**机制**：跨模型、记忆、工具、架构四维分类。**贡献**：领域引用最广的入门地图。 |
| [A Comprehensive Survey of Self-Evolving AI Agents](https://arxiv.org/abs/2508.07407) | 2025 | 综述 | ✅ 开源 | 支撑 | 以反馈回路为核心组织智能体进化方法，覆盖更新目标、领域应用、评估与安全。**机制**：优化器反馈视角的统一框架。**贡献**：配套持续维护的论文清单。[清单](https://github.com/EvoAgentX/Awesome-Self-Evolving-Agents) |
| [A Survey on Self-Evolution of Large Language Models](https://arxiv.org/abs/2404.14387) | 2024 | 综述 | ❔ 未确认 | 支撑 | 提出「经验获取—精炼—更新—评估」四阶段自我进化分类法。**机制**：迭代循环抽象。**贡献**：早期系统性框架，被后续综述广泛引用。 |

### 经典与形式化理论

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [Generalized Agent Iteration](https://arxiv.org/abs/2609.13406) | 2026 | 论文 | ❔ 未确认 | 支撑 | 用一对轴统一迭代策略改进与 RSI：改进机制是否属于智能体、评估标准是否外部接地。**机制**：形式化二维框架。**贡献**：为「算不算 RSI」提供可操作判据。 |
| [Task-centric Self-Improvement](https://arxiv.org/abs/2602.10014) | 2026 | 论文 | ❔ 未确认 | 支撑 | 对「在奖励验证输出上微调」的迭代自改进做有限样本分析（ICML 2026）。**机制**：反馈回路中数据接受率随能力上升。**贡献**：证明由易到难课程优于固定任务混合的条件。 |
| [The Economics of Recursive Self-Improvement](https://elasticity.institute/rsi-paper.pdf) | 2026 | 论文 | ❔ 未确认 | 支撑 | 将「AI 能力→AI 研发→更强能力」建模为弹性网络，推导自我维持加速的条件。**机制**：弹性网络建模。**贡献**：给出可检验的加速判据（Elasticity Institute）。 |
| [On the Statistical Limits of Self-Improving Agents](https://arxiv.org/abs/2510.04399) | 2025 | 论文 | ❔ 未确认 | 支撑 | 证明分布无关可学习性在自修改下存活的充要条件，并给出「验证+容量上限」护栏（TMLR 2026）。**机制**：VC 理论 + 策略可达族容量约束。**贡献**：自我改进的统计极限定理。 |
| [Will Compute Bottlenecks Prevent an Intelligence Explosion?](https://arxiv.org/abs/2507.23181) | 2025 | 论文 | ❔ 未确认 | 支撑 | 区分思考速度、算法质量与任务成绩，分析算力瓶颈对智能爆炸的约束。**机制**：瓶颈分解建模。**贡献**：RSI 宏观经济学的实证化讨论。 |
| [Self-Improvement in Language Models: The Sharpening Mechanism](https://arxiv.org/abs/2412.01951) | 2024 | 论文 | ❔ 未确认 | 支撑 | 把自我改进形式化为「将验证器引导的搜索摊销进更锐利的策略」（ICLR 2025）。**机制**：sharpening 理论 + 覆盖度依赖极限。**贡献**：解释自训练何时有收益、何时退化。 |
| [Socratic Learning](https://arxiv.org/abs/2411.16905) | 2024 | 论文 | ❔ 未确认 | 支撑 | 立场论文：封闭系统内通过语言游戏递归学习的条件。**机制**：反馈质量/经验覆盖/资源三要素分解。**贡献**：给出闭环学习的假设清单。 |
| [A Formulation of Recursive Self-Improvement and Its Possible Efficiency](https://arxiv.org/abs/1805.06610) | 2018 | 论文 | ❔ 未确认 | 支撑 | 受限 RSI 系统的形式化定义与可计算性分析。**机制**：递归改进的形式化。**贡献**：早期严格定义之一。 |
| [From Seed AI to Technological Singularity via Recursively Self-Improving Software](https://arxiv.org/abs/1502.06512) | 2015 | 论文 | ❔ 未确认 | 支撑 | 定义 RSI 软件，综述既有方法，提出收敛概念与计算极限。**机制**：种子 AI 谱系分析。**贡献**：RSI 软件工程的早期系统论述。 |
| [Bounded Recursive Self-Improvement](https://arxiv.org/abs/1312.6764) | 2013 | 论文 | ❔ 未确认 | 支撑 | 一个已实现的目标导向系统，通过显式有界自我建模循环改进行为。**机制**：有界自指循环。**贡献**：前 LLM 时代的可实现 RSI 案例。 |
| [Intelligence Explosion Microeconomics](https://intelligence.org/files/IEM.pdf) | 2013 | 论文 | ❔ 未确认 | 支撑 | 建模决定递归改进加速/平台/爆炸的回报与瓶颈（MIRI 技术报告）。**机制**：微观经济学建模。**贡献**：Yudkowsky 的优化能力-回报分析。 |
| [The Singularity: A Philosophical Analysis](https://consc.net/papers/singularity.pdf) | 2010 | 论文 | ❔ 未确认 | 支撑 | 对智能爆炸论证的严格哲学检视（Journal of Consciousness Studies）。**机制**：假设-后果分析。**贡献**：Chalmers 的经典批判性框架。 |
| [Optimal Ordered Problem Solver](https://arxiv.org/abs/cs/0207097) | 2004 | 论文 | ❔ 未确认 | 支撑 | 渐近最优程序搜索，复用已有解加速后续求解（Machine Learning）。**机制**：增量程序搜索。**贡献**：自改进搜索的早期最优性结果。 |
| [Gödel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements](https://arxiv.org/abs/cs/0309048) | 2003 | 论文 | ❔ 未确认 | 递归 | 完全自指机器：仅在证明某项重写能提升期望效用后才执行自改写。**机制**：证明引导的自重写。**贡献**：RSI 的理论原型，DGM 等经验化系统的思想源头。 |
| [Evolutionary Principles in Self-Referential Learning（1987 毕业论文）](https://people.idsia.ch/~juergen/diploma1987ocr.pdf) | 1987 | 论文 | ❔ 未确认 | 递归 | 递归改进学习方法的元进化与自指学习机制。**机制**：meta-meta-…-hook。**贡献**：Schmidhuber 的自指学习起点。 |
| [Speculations Concerning the First Ultraintelligent Machine](https://www.sciencedirect.com/science/article/pii/S0065245808604180) | 1965 | 论文 | ❔ 未确认 | 支撑 | 智能爆炸论证的源头：能改进机器设计的机器将触发加速的能力增长（Advances in Computers）。**机制**：思想实验。**贡献**：I. J. Good 的原始表述。 |

[⬆ 返回目录](#toc)

</details>

<a id="sec-2"></a>

## 2. 记忆与经验积累

更新对象是**文本态知识**：情景记忆、跨任务经验、上下文手册、Markdown 技能文档，以及记忆架构本身。可执行代码技能见 [§4](#sec-4)，编码领域专属经验库见 [§5](#sec-5)。

<details>
<summary>📂 展开条目表（25 条 · 4 个小节）</summary>

### 反思与经验库

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory](https://arxiv.org/abs/2509.25140) | 2025 | 论文 | ❔ 未确认 | 持久 | 从成功与失败轨迹中蒸馏可泛化的推理策略，存入记忆库并注入后续任务指令（ICLR 2026）。**机制**：策略级记忆 + 记忆感知测试时扩展。**贡献**：Google 提出的「推理记忆」范式，WebArena 等长程任务验证。 |
| [EvolveR: Self-Evolving LLM Agents through an Experience-Driven Lifecycle](https://arxiv.org/abs/2510.16079) | 2025 | 论文 | ✅ 开源 | 持久 | 把交互轨迹蒸馏为战略原则，检索复用并在闭环中强化策略（ICML 2026）。**机制**：经验蒸馏→检索→策略强化生命周期。**贡献**：经验闭环与 RL 结合的代表框架。[代码](https://github.com/KnowledgeXLab/EvolveR) |
| [A-MEM: Agentic Memory for LLM Agents](https://arxiv.org/abs/2502.12110) | 2025 | 论文 | ✅ 开源 | 持久 | 动态链接的笔记网络，组织结构随新经验积累而演化（NeurIPS 2025）。**机制**：Zettelkasten 式记忆 + 自主链接生成与记忆进化。**贡献**：智能体记忆组织的代表设计。[代码](https://github.com/agiresearch/A-mem) |
| [Agent KB: Leveraging Cross-Domain Experience for Agent Problem Solving](https://arxiv.org/abs/2507.06229) | 2025 | 论文 | ❔ 未确认 | 持久 | 跨领域经验知识库，top-k 检索注入后续运行。**机制**：师生双阶段经验构建 + 检索增强。**贡献**：跨任务/跨框架经验迁移的实证。 |
| [Agent Workflow Memory](https://arxiv.org/abs/2409.07429) | 2024 | 论文 | ✅ 开源 | 持久 | 从轨迹中归纳可复用的子目标工作流，离线或在线积累（ICML 2025）。**机制**：工作流归纳 + 示例检索。**贡献**：WebArena 上显著提升成功率与效率。[代码](https://github.com/zorazrw/agent-workflow-memory) |
| [ExpeL: LLM Agents Are Experiential Learners](https://arxiv.org/abs/2308.10144) | 2023 | 论文 | ✅ 开源 | 持久 | 从成功/失败轨迹池提取跨任务洞察，支持增删改投票式策展（AAAI 2024）。**机制**：经验抽取 + 洞察库 + 检索。**贡献**：无需权重更新的跨任务经验学习奠基作。[代码](https://github.com/LeapLabTHU/ExpeL) |
| [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) | 2023 | 论文 | ✅ 开源 | 持久 | 将任务反馈转化为言语自我反思存入情景记忆，下次尝试加载（NeurIPS 2023）。**机制**：言语强化 + 情景记忆。**贡献**：经验记忆类方法奠基；决策/编码/推理广泛适用。[代码](https://github.com/noahshinn/reflexion) |
| [MemoryBank: Enhancing Large Language Models with Long-Term Memory](https://arxiv.org/abs/2305.10250) | 2023 | 论文 | ✅ 开源 | 持久 | 维护并有选择地遗忘长期交互记忆，使响应随时间适应用户（AAAI 2024）。**机制**：艾宾浩斯遗忘曲线式记忆更新。**贡献**：长期陪伴/个性化场景的早期记忆系统。[代码](https://github.com/zhongwanjun/MemoryBank-SiliconFriend) |
| [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | 2023 | 论文 | ✅ 开源 | 支撑 | 记忆流 + 反思 + 规划的架构，使 25 个智能体涌现可信社会行为（UIST 2023）。**机制**：观察-反思-检索循环。**贡献**：反思式记忆架构的源头之一。[代码](https://github.com/joonspk-research/generative_agents) |
| [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) | 2023 | 论文 | ✅ 开源 | 支撑 | 用操作系统式分层内存管理让 LLM 自主调度上下文内外信息。**机制**：主/外存分页 + 自编辑记忆。**贡献**：Letta 的前身，记忆基础设施范式。[代码](https://github.com/letta-ai/letta) · 另见 [§14](#sec-14) |

### 上下文工程与技能文档

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [Trace2Skill: Distill Trajectory-Local Lessons into Transferable Agent Skills](https://arxiv.org/abs/2603.25158) | 2026 | 论文 | ❔ 未确认 | 持久 | 把执行轨迹中的局部教训蒸馏为技能补丁，聚合成可复用技能文档。**机制**：轨迹→补丁→验证聚合。**贡献**：解决手工技能无法规模化的问题。 |
| [SkillOpt: Executive Strategy for Self-Evolving Agent Skills](https://arxiv.org/abs/2605.23904) | 2026 | 论文 | ❔ 未确认 | 持久 | 把单一技能文档作为冻结智能体的外部状态，独立优化器提出有界编辑，仅在严格留出验证增益下接受。**机制**：文档级优化 + 验证门控。**贡献**：微软 AgentOpt 系列之一。[系列](https://microsoft.github.io/SkillOpt/agentopt/) · [轻量版代码](https://github.com/EvolvingLMMs-Lab/SkillOpt-Lite) |
| [WikiSkill: Compiling Agent Experience into Persistent Knowledge for Skill Evolution](https://arxiv.org/abs/2608.27454) | 2026 | 论文 | ❔ 未确认 | 持久 | 把智能体经验编译为可持久维护的知识条目，作为技能持续进化的基底。**机制**：经验→wiki 化知识编译。**贡献**：技能文档的知识库化路线。 |
| [SE-GoS: Self-Evolving Graph-of-Skills for Skill Library at Scale](https://arxiv.org/abs/2609.08228) | 2026 | 论文 | ❔ 未确认 | 持久 | 从执行轨迹更新技能图拓扑、边权与检索描述，技能内容与模型冻结。**机制**：图结构技能库进化。**贡献**：大规模技能库的组织与检索方案。 |
| [Recuris: Recursive Experiential-Working Memory Evolution for Long-Horizon Agent Harnesses](https://arxiv.org/abs/2608.24876) | 2026 | 论文 | ✅ 开源 | 持久 | 用验证状态与结构化失败反馈进化工作记忆与经验技能。**机制**：双层记忆递归进化。**贡献**：长程任务的工作记忆管理。[代码](https://github.com/Gen-Verse/Recuris) |
| [Metis: Bridging Text and Code Memory for Self-Evolving Agents](https://arxiv.org/abs/2606.24151) | 2026 | 论文 | ❔ 未确认 | 持久 | 在文本记忆与代码记忆之间架桥，以更可执行的形式复用经验。**机制**：双形态记忆桥接。**贡献**：记忆表示形态的系统比较。 |
| [Token-Efficient Agent Skill Evolution (Skill-SEC)](https://arxiv.org/abs/2612.20695) | 2026 | 论文 | ❔ 未确认 | 持久 | 自适应经验选择 + 经验收敛判据，削减技能进化的 token 开销。**机制**：样本/过程冗余消除。**贡献**：技能进化成本问题的针对性方案。 |
| [Memento-Skills: Let Agents Design Agents](https://arxiv.org/abs/2603.18743) | 2026 | 论文 | ✅ 开源 | 持久 | 通过反思学习生长可复用 Markdown 技能，冻结骨干 + 学习型技能路由。**机制**：反思式技能生长 + 路由。**贡献**：技能即「智能体设计」的轻量路线。[代码](https://github.com/Memento-Teams/Memento-Skills) |
| [Agentic Context Engineering (ACE)](https://arxiv.org/abs/2510.04618) | 2025 | 论文 | ✅ 开源 | 持久 | 通过生成-反思-策展把上下文进化为结构化「操作手册」，增量 delta 更新避免上下文坍缩（ICLR 2026）。**机制**：playbook + 增量策展。**贡献**：上下文工程代表作，AppWorld/金融任务验证。[代码](https://github.com/ace-agent/ace) |
| [Dynamic Cheatsheet: Test-Time Learning with Adaptive Memory](https://arxiv.org/abs/2504.07952) | 2025 | 论文 | ❔ 未确认 | 持久 | 测试时维护自适应策略备忘录，跨题复用解题技巧（EACL 2026）。**机制**：测试时记忆策展。**贡献**：AIME 等推理任务上翻倍级提升的轻量方案。 |

### 记忆架构的元进化

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [Meta Context Engineering via Agentic Skill Evolution](https://arxiv.org/abs/2601.21557) | 2026 | 论文 | ✅ 开源 | 递归 | 双层框架：外层进化「上下文工程技能」，内层用技能产出上下文制品（ICML 2026）。**机制**：技能-制品共同进化。**贡献**：把上下文工程本身变成可进化对象。[代码](https://github.com/metaevo-ai/meta-context-engineering) |
| [Learning to Continually Learn via Meta-learning Agentic Memory Designs (ALMA)](https://arxiv.org/abs/2602.07755) | 2026 | 论文 | ✅ 开源 | 递归 | 元智能体发现可执行的记忆模式与检索/更新机制，从经验中持续改进。**机制**：记忆设计的元学习。**贡献**：记忆架构自动发现。[代码](https://github.com/zksha/alma) |
| [MemEvolve: Meta-Evolution of Agent Memory Systems](https://arxiv.org/abs/2512.18746) | 2025 | 论文 | ❔ 未确认 | 递归 | 联合进化经验知识与「编码-存储-检索-管理」记忆架构本身。**机制**：记忆系统元进化。**贡献**：把记忆机制纳入改进对象。 |

### 记忆维护与失败模式

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [Library Drift: Diagnosing and Fixing Silent Drift in Self-Evolving Skill Libraries](https://arxiv.org/abs/2605.19576) | 2026 | 论文 | ✅ 开源 | 支撑 | 诊断技能库「静默漂移」，周期性退役低贡献技能并设容量上限。**机制**：贡献审计 + 退役策略。**贡献**：技能库长期健康维护的实证研究。[代码](https://github.com/amazon-science/Self-Evolving-Agents-Ratchet) |
| [Useful Memories Become Faulty When Continuously Updated by LLMs](https://arxiv.org/abs/2605.12978) | 2026 | 论文 | ✅ 开源 | 支撑 | 实证：LLM 持续整合记忆反而使其劣化，保留原始 episode 更稳。**机制**：记忆更新策略对照实验。**贡献**：对「记忆越改越好」直觉的重要反例。[代码](https://github.com/DylanZSZ/Memory-Collapse-Eval) |

[⬆ 返回目录](#toc)

</details>

<a id="sec-3"></a>

## 3. 提示词与工作流自我改进

优化提示词/指令、以文本反馈驱动「梯度」、搜索工作流图与多智能体拓扑。改进器修改自身代码的工作见 [§5](#sec-5)。

<details>
<summary>📂 展开条目表（20 条 · 2 个小节）</summary>

### 提示词优化

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [Implicit Behavioral Alignment of Language Agents in High-Stakes Crowd Simulations (PersonaEvolve)](https://arxiv.org/abs/2509.16457) | 2025 | 论文 | ✅ 开源 | 持久 | 迭代改写社会模拟中智能体的人设提示词，使群体行为分布贴近专家预期（EMNLP 2025）。**机制**：LLM 优化器 + 群体行为分布差异反馈。**贡献**：主动枪击事件模拟中，分布差异较无引导平均降低 84%（作者报告），优化后的人设可迁移到相近场景。[代码](https://github.com/HATS-ICT/PersonaEvolve) |
| [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](https://arxiv.org/abs/2507.19457) | 2025 | 论文 | ✅ 开源 | 持久 | 用执行轨迹反思进化提示词，Pareto 选择保留互补候选（ICLR 2026 Oral）。**机制**：反思式变异 + Pareto 档案。**贡献**：以远少于 GRPO 的 rollout 超过 RL，样本效率标杆。[代码](https://github.com/gepa-ai/gepa) |
| [metaTextGrad](https://arxiv.org/abs/2505.18524) | 2025 | 论文 | ❔ 未确认 | 递归 | 优化「优化器自身的提示」，仅在验证集改进时接受更新。**机制**：元级文本梯度。**贡献**：改进器自我改进的提示级实例。 |
| [TextGrad: Automatic "Differentiation" via Text](https://arxiv.org/abs/2406.07496) | 2024 | 论文 | ✅ 开源 | 持久 | 把文本批评沿 LLM 调用图反向传播，优化提示、代码等任意文本变量（Nature 2025）。**机制**：文本梯度。**贡献**：复合 AI 系统优化的通用框架。[代码](https://github.com/zou-group/textgrad) |
| [Trace: A Comprehensive Benchmark for Generative Optimization](https://arxiv.org/abs/2406.16218) | 2024 | 论文 | ✅ 开源 | 持久 | 把执行轨迹当作计算图，用生成式优化器从丰富反馈中产生编辑（NeurIPS 2024）。**机制**：轨迹图 + 生成式优化。**贡献**：超越标量分数的优化信息利用。[项目](https://microsoft.github.io/Trace/) |
| [Promptbreeder: Self-Referential Self-Improvement Via Prompt Evolution](https://arxiv.org/abs/2309.16797) | 2023 | 论文 | ❔ 未确认 | 递归 | 同时进化任务提示与生成变异的「变异提示」（ICML 2024）。**机制**：自指突变 + 适应度选择。**贡献**：提示层递归自我改进的经典。 |
| [Large Language Models as Optimizers (OPRO)](https://arxiv.org/abs/2309.03409) | 2023 | 论文 | ✅ 开源 | 持久 | 把历史指令与分数喂给优化器模型，迭代提出更优候选（ICLR 2024）。**机制**：分数轨迹上下文优化。**贡献**：「LLM 即优化器」范式开端。[代码](https://github.com/google-deepmind/opro) |
| [EvoPrompt: Connecting LLMs with Evolutionary Algorithms Yields Powerful Prompt Optimizers](https://arxiv.org/abs/2309.08532) | 2023 | 论文 | ❔ 未确认 | 持久 | 用 GA/DE 等进化算子在离散提示空间迭代搜索。**机制**：进化算法 + LLM 变异。**贡献**：进化式提示优化代表。 |
| [Automatic Prompt Optimization with "Gradient Descent" and Beam Search (ProTeGi)](https://arxiv.org/abs/2305.03495) | 2023 | 论文 | ❔ 未确认 | 持久 | 把任务错误转成自然语言「梯度」，束搜索编辑提示（EMNLP 2023）。**机制**：文本梯度 + 束搜索。**贡献**：无需模型参数的提示优化早期代表。 |
| [Large Language Models Are Human-Level Prompt Engineers (APE)](https://arxiv.org/abs/2211.01910) | 2022 | 论文 | ✅ 开源 | 持久 | 从输入输出示范生成候选指令，模型自评分筛选（ICLR 2023）。**机制**：指令生成 + 打分选择。**贡献**：自动提示工程奠基作。[项目](https://sites.google.com/view/automatic-prompt-engineer) |
| [Eliciting Knowledge from Language Models Using Automatically Generated Prompts (AutoPrompt)](https://arxiv.org/abs/2010.15980) | 2020 | 论文 | ✅ 开源 | 持久 | 自动生成触发词从预训练模型抽取知识（EMNLP 2020）。**机制**：梯度引导的离散提示搜索。**贡献**：「让模型自己写提示」的早期工作。[代码](https://github.com/ucinlp/autoprompt) |

### 工作流与拓扑搜索

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [HarnessWeaver: Continual Self-Improvement through Task-Conditioned Harness Composition and Model Routing](https://arxiv.org/abs/2612.16328) | 2026 | 论文 | ❔ 未确认 | 持久 | 双时间尺度：任务时按证据选择执行器与组件，轮间按失败机制提出模型/外壳/联合修订并验证准入。**机制**：类型化 Living Pool + 执行验证门控。**贡献**：首遇迁移与批内进化分开评测的严格协议。 |
| [Multi-agent Architecture Search via Agentic Supernet (MaAS)](https://arxiv.org/abs/2502.04180) | 2025 | 论文 | ❔ 未确认 | 持久 | 从智能体超网中按查询采样架构（ICML 2025）。**机制**：agentic supernet + 条件采样。**贡献**：查询自适应的多智能体架构。 |
| [EvoAgentX: An Automated Framework for Evolving Agentic Workflows](https://arxiv.org/abs/2507.03616) | 2025 | 论文 | ✅ 开源 | 持久 | 统一工作流生成、执行、评估与进化优化，内置 AFlow/TextGrad/MIPRO 等算法。**机制**：多算法进化框架。**贡献**：工作流进化的工程化平台。[代码](https://github.com/EvoAgentX/EvoAgentX) |
| [AFlow: Automating Agentic Workflow Generation](https://arxiv.org/abs/2410.10762) | 2024 | 论文 | ✅ 开源 | 持久 | 把工作流表示为算子组合代码，MCTS 在可执行空间搜索结构与提示（ICLR 2025）。**机制**：代码化工作流 + 树搜索。**贡献**：工作流自动生成的代表作。[代码](https://github.com/FoundationAgents/AFlow) |
| [AgentSquare: Automatic LLM Agent Search in Modular Design Space](https://arxiv.org/abs/2410.06153) | 2024 | 论文 | ✅ 开源 | 持久 | 在模块化设计空间搜索模块组合，并生成新模块实现（ICLR 2025）。**机制**：模块演化 + 性能预测器。**贡献**：模块化智能体自动设计。[代码](https://github.com/tsinghua-fib-lab/AgentSquare) |
| [Language Agents as Optimizable Graphs (GPTSwarm)](https://arxiv.org/abs/2402.16823) | 2024 | 论文 | ✅ 开源 | 持久 | 把智能体间连接变为可学习边，优化通信图（ICML 2024）。**机制**：图优化 + 自组织。**贡献**：多智能体拓扑学习的早期代表。[代码](https://github.com/metauto-ai/gptswarm) |
| [Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs (MIPRO)](https://arxiv.org/abs/2406.11695) | 2024 | 论文 | ✅ 开源 | 持久 | 多阶段 LM 程序的指令与示范联合优化（EMNLP 2024）。**机制**：贝叶斯代理搜索 + 信用分配。**贡献**：DSPy 核心优化器。[代码](https://github.com/stanfordnlp/dspy) |
| [Symbolic Learning Enables Self-Evolving Agents](https://arxiv.org/abs/2406.18532) | 2024 | 论文 | ✅ 开源 | 持久 | 以语言损失反向传播联合修订流水线结构、提示与工具（AI Open 2025）。**机制**：符号「梯度」+ 网络级更新。**贡献**：把整个智能体网络当作可训练对象。[代码](https://github.com/aiwaves-cn/agents) |
| [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714) | 2023 | 论文 | ✅ 开源 | 持久 | 声明式 LM 程序按用户指标编译，优化提示与示范（ICLR 2024）。**机制**：模块化程序 + teleprompter 优化器。**贡献**：LM 程序化优化的事实标准。[代码](https://github.com/stanfordnlp/dspy) |

[⬆ 返回目录](#toc)

</details>

<a id="sec-4"></a>

## 4. 工具创造与环境交互

合成**可执行**的工具与代码技能、生成/改造训练环境、在计算机与 GUI 操作中积累能力。文本态技能文档见 [§2](#sec-2)。

<details>
<summary>📂 展开条目表（16 条）</summary>

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [CASCADE: Cumulative Agentic Skill Creation through Autonomous Development and Evolution](https://www.nature.com/articles/s42256-026-01350-5) | 2026 | 论文 | ✅ 开源 | 持久 | 从「LLM+工具使用」走向「LLM+技能习得」：通过持续学习与自反思两个元技能掌握复杂外部工具并沉淀可执行技能（Nature Machine Intelligence）。**机制**：web 搜索/代码抽取/记忆 + 知识图谱反思。**贡献**：SciSkillBench 116 个材料/化学任务上技能跨模型复用。[代码](https://github.com/CederGroupHub/CASCADE) |
| [FlowEvo: Compiling Successful Workflows into Validated Callable Artifacts](https://arxiv.org/abs/2607.21596) | 2026 | 论文 | ✅ 开源 | 持久 | 把成功工作流编译为验证过的可调用技能，供执行或供工作流生成参考。**机制**：工作流→技能编译。**贡献**：过程性经验的代码化沉淀。[代码](https://github.com/DEFENSE-SEU/FlowEvo) |
| [VideoResearcher: Self-Improving Tool Design for Long-Video Understanding](https://arxiv.org/abs/2609.19664) | 2026 | 论文 | ❔ 未确认 | 持久 | 求解与进化双循环：读工具使用轨迹、构建并验证可执行视频工具、复用于后续推理。**机制**：工具设计自改进。**贡献**：长视频理解的工具进化。 |
| [AnchorGUI: Asymmetric Memory for Dual-Scale Learning in GUI Navigation](https://arxiv.org/abs/2609.15457) | 2026 | 论文 | ❔ 未确认 | 持久 | 把意外 GUI 结果转为即时纠正的视觉证据与跨尝试复用的策略（ECCV 2026）。**机制**：双尺度非对称记忆。**贡献**：GUI 导航中的经验复用。 |
| [EnvHarness: Awakening Static Worlds for Agent Learning](https://arxiv.org/abs/2608.19880) | 2026 | 论文 | ❔ 未确认 | 持久 | 从智能体失败轨迹合成可编程插件组件包裹静态环境，支持策略与环境共同进化。**机制**：失败驱动的环境插件化。**贡献**：让静态世界变成可学习课程。 |
| [ToolSmith: An Automatic Tool-Generation Framework for Multimodal Search Agents](https://arxiv.org/abs/2611.31198) | 2026 | 论文 | ✅ 开源 | 持久 | 多模态搜索智能体从自身失败中生成新工具并复用，13 个基准一致提升（Findings of EMNLP 2026）。**机制**：失败驱动工具生成 + 复用。**贡献**：工具自生成的规模化验证。[代码](https://github.com/uclanlp/OpenVLHarness) |
| [Learning from Failure: Inference-Time Self-Improvement for Computer-Use Agents](https://arxiv.org/abs/2606.31270) | 2026 | 论文 | ❔ 未确认 | 持久 | 计算机操作智能体从失败中积累经验，推理时自改进。**机制**：失败案例→经验积累。**贡献**：GUI/计算机操作场景的测试时自改进。 |
| [Alita-G: Self-Evolving Generative Agent for Agent Generation](https://arxiv.org/abs/2510.23601) | 2025 | 论文 | ❔ 未确认 | 持久 | 从成功轨迹生成、抽象并策展可复用 MCP 工具，把通才智能体变成领域专家。**机制**：轨迹→MCP 工具蒸馏。**贡献**：工具自生成的可扩展路线。 |
| [Alita: Generalist Agent Enabling Scalable Agentic Reasoning with Minimal Predefinition and Maximal Self-Evolution](https://arxiv.org/abs/2505.20286) | 2025 | 论文 | ❔ 未确认 | 持久 | 最小预定义、最大自进化：按需自生成 MCP 工具而非预置工具集。**机制**：工具按需合成 + 复用。**贡献**：GAIA 上以极简脚手架取得强结果。 |
| [Live-SWE-agent: Can Software Engineering Agents Self-Evolve on the Fly?](https://arxiv.org/abs/2511.13646) | 2025 | 论文 | ✅ 开源 | 持久 | 从最小 bash 脚手架出发，解题过程中即时创建并修订自己的工具。**机制**：运行时工具合成。**贡献**：工具随任务即时进化（容器内持久性有限）。[代码](https://github.com/OpenAutoCoder/live-swe-agent) |
| [PolySkill: Inducing Polymorphic Skill Abstractions](https://arxiv.org/abs/2510.15863) | 2025 | 论文 | ✅ 开源 | 持久 | 归纳多态技能抽象，使学到的技能泛化到原始场景之外。**机制**：多态技能抽象。**贡献**：技能跨站点泛化。[代码](https://github.com/simonucl/PolySkill) |
| [OS-Copilot: Towards Generalist Computer Agents with Self-Improvement](https://arxiv.org/abs/2402.07456) | 2024 | 论文 | ✅ 开源 | 持久 | 通用计算机操作智能体 FRIDAY，通过积累交互经验与工具持续提升任务能力。**机制**：自定向学习 + 工具库积累。**贡献**：操作系统级自我改进智能体。[代码](https://github.com/OS-Copilot/OS-Copilot) |
| [EnvGen: Generating and Adapting Environments via LLMs for Training Embodied Agents](https://arxiv.org/abs/2403.12014) | 2024 | 论文 | ❔ 未确认 | 持久 | LLM 生成并自适应调整训练环境，缓解固定环境过拟合。**机制**：环境生成 + 难度适配。**贡献**：训练环境自动化的代表。 |
| [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291) | 2023 | 论文 | ✅ 开源 | 持久 | Minecraft 中的终身学习智能体：自动课程 + 迭代提示 + 不断生长的可执行技能库（TMLR 2024）。**机制**：自验证程序入库 + 技能组合检索。**贡献**：技能库范式奠基，被后续大量工作复用。[代码](https://github.com/MineDojo/Voyager) · 另见 [§9](#sec-9)、[§11](#sec-11) |
| [Large Language Models as Tool Makers (LATM)](https://arxiv.org/abs/2305.17126) | 2023 | 论文 | ❔ 未确认 | 持久 | 强模型制造可复用工具（函数），弱模型调用工具解题（ICLR 2024）。**机制**：工具制造-使用分工。**贡献**：工具合成降低成本的代表方案。 |
| [CREATOR: Tool Creation for Disentangling Abstract and Concrete Reasoning](https://arxiv.org/abs/2305.14318) | 2023 | 论文 | ❔ 未确认 | 支撑 | 通过文档创建工具，解耦抽象设计与具体执行。**机制**：文档→工具创建。**贡献**：工具创造范式的早期对照。 |

[⬆ 返回目录](#toc)

</details>

<a id="sec-5"></a>

## 5. 自我修改智能体与代码自我改进

智能体**改写自身实现/控制逻辑**并将改动延续到后续轮次——RSI 的核心谱系；以及软件工程领域的经验复用与修复训练。

<details>
<summary>📂 展开条目表（41 条 · 3 个小节）</summary>

### 自指与自我修改系统

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [Harness²: Recursive Agent Harnessing for an Open World](https://arxiv.org/abs/2610.14224) | 2026 | 论文 | ✅ 开源 | 递归 | 在当前任务上提出并探测外壳编辑，再把经验用于修订「改进外壳」本身。**机制**：任务级+改进级双层递归。**贡献**：Google Research 的开放世界外壳递归。[代码](https://github.com/google-research/harness2) |
| [MetaRSI / RSI²: A Meta-Recursive Self-Improving System for RSI Systems Themselves](https://arxiv.org/abs/2609.06396) | 2026 | 论文 | ❔ 未确认 | 递归 | 把数据/外壳/模型改进组合为受调度算子，元策略跨周期修订调度本身。**机制**：元递归调度。**贡献**：「改进自我改进的过程」的系统化尝试。 |
| [Ouroboros: A Self-Developing Frontier Coding Agent with Reviewed Core Evolution](https://arxiv.org/abs/2608.08311) | 2026 | 论文 | ❔ 未确认 | 递归 | 前沿编码智能体自我开发，核心修改经评审后落地，附运行清单与公开逐任务轨迹。**机制**：评审门控的核心进化。**贡献**：可审计的自我开发流程。 |
| [Mendel Gödel Machine: Recursive Self-Improving Coding Agents via Comparative Evolution](https://arxiv.org/abs/2608.07645) | 2026 | 论文 | ✅ 开源 | 递归 | 从档案而非单次失败推导自修改，跨任务比较 + 跨谱系杂交。**机制**：比较进化 + 反应范变异。**贡献**：DGM 谱系的比较式扩展。[代码](https://github.com/RealLcz/MGM) |
| [Metaⁿ: Recursive Self-Improvement through Emergent Depth](https://arxiv.org/abs/2608.24735) | 2026 | 论文 | ✅ 开源 | 持久 | 固定元操作反复作用于不断生长的求解器栈，生成预处理代码与可复用助手。**机制**：层级递归 + 档案保留。**贡献**：有限深度内逐层抬升视角（元操作本身固定）。[代码](https://github.com/minnesotanlp/meta-n) |
| [MOSS: Self-Evolution through Source-Level Rewriting in Autonomous Agent Systems](https://arxiv.org/abs/2605.22794) | 2026 | 论文 | ✅ 开源 | 递归 | 重写路由/钩子/状态管理/分发代码，健康检查 + 人工授权后切换容器。**机制**：源码级重写 + 晋级门控。**贡献**：生产级自修改的安全流程。[代码](https://github.com/hkgai-official/Moss) |
| [MetaSkill-Evolve: RSI of LLM Agents via Two-Timescale Meta-Skill Evolution](https://arxiv.org/abs/2607.05297) | 2026 | 论文 | ❔ 未确认 | 递归 | 快循环进化任务技能，慢循环进化 Analyzer/Retriever/Allocator/Proposer/Evolver 的元技能。**机制**：双时间尺度元技能进化。**贡献**：改进管线自身的可进化化。 |
| [Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052) | 2026 | 论文 | ✅ 开源 | 持久 | 外部编码智能体从历史候选源码、分数与轨迹生成完整外壳程序（COLM 2026）。**机制**：整程序搜索。**贡献**：把整个可执行外壳作为优化对象。[代码](https://github.com/stanford-iris-lab/meta-harness) |
| [Hyperagents](https://arxiv.org/abs/2603.19461) | 2026 | 论文 | ✅ 开源 | 递归 | 任务智能体与可编辑元智能体合为一个程序，改进任务行为与产生改进的机制。**机制**：元级自修改 + 跨域迁移。**贡献**：Meta FAIR 的自指框架，附实验日志。[代码](https://github.com/facebookresearch/HyperAgents) |
| [RRSI: Regularized Recursive Self-Improvement of Agent Harnesses](https://arxiv.org/abs/2609.24972) | 2026 | 论文 | ✅ 开源 | 持久 | 编辑预算退火 + 泄漏检查 + 噪声调整准入，防止外壳自改进记住进化任务。**机制**：正则化程序搜索。**贡献**：OOD 增益保持的严格协议。[代码](https://github.com/google-research/rrsi) |
| [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) | 2026 | 论文 | ✅ 开源 | 持久 | 识别失败模式→提出模型专属外壳修改→回归验证保留。**机制**：失败驱动编辑 + 双split回归。**贡献**：外壳自改进的轻量闭环。[代码](https://github.com/qzzqzzb/Self-Harness) |
| [Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) | 2025 | 论文 | ✅ 开源 | 递归 | 编码智能体修改自身代码，在基准上验证后代，开放式档案支持多谱系分支（ICLR 2026）。**机制**：经验验证替代证明 + 档案进化。**贡献**：Gödel Machine 的经验化里程碑；SWE-bench 20→50%。[代码](https://github.com/jennyzzt/dgm) · [博客](https://sakana.ai/dgm/) |
| [Huxley-Gödel Machine (HGM)](https://arxiv.org/abs/2510.21614) | 2025 | 论文 | ✅ 开源 | 递归 | 指出「自身分数≠元生产力」错配，用后代聚合的 Clade Meta Productivity 指导谱系扩展。**机制**：CMP 估计 + Thompson 采样预算分配。**贡献**：以「产生更好后代的能力」为选择目标。[代码](https://github.com/metauto-ai/HGM) |
| [A Self-Improving Coding Agent (SICA)](https://arxiv.org/abs/2504.15228) | 2025 | 论文 | ✅ 开源 | 递归 | 让档案中最佳智能体修订自己的多文件 Python 代码库（工具、子智能体、控制流）。**机制**：自编辑 + 基准回归。**贡献**：SWE-bench Verified 上的自改进实证。[代码](https://github.com/MaximeRobeyns/self_improving_coding_agent) |
| [Gödel Agent: A Self-Referential Agent Framework for Recursive Self-Improvement](https://arxiv.org/abs/2410.04444) | 2024 | 论文 | ✅ 开源 | 递归 | 智能体在运行时检查并重写自身决策逻辑、动作空间与修改例程（ACL 2025）。**机制**：monkey-patch 式自指修改。**贡献**：不依赖固定优化例程的自指框架。[代码](https://github.com/Arvid-pku/Godel_Agent) |
| [Automated Design of Agentic Systems (ADAS)](https://arxiv.org/abs/2408.08435) | 2024 | 论文 | ✅ 开源 | 持久 | 元智能体用代码发明新智能体架构，评估后存入档案供后续设计参考（ICLR 2025）。**机制**：元级编程搜索 + 档案。**贡献**：「智能体设计自动化」命名之作。[代码](https://github.com/ShengranHu/ADAS) |
| [Self-Taught Optimizer (STOP)](https://arxiv.org/abs/2310.02304) | 2023 | 论文 | ✅ 开源 | 递归 | LLM 编写的脚手架程序改进「负责产生进一步改进的程序」（COLM 2024）。**机制**：改进器自改进。**贡献**：递归自我改进代码生成的早期实证（基模冻结）。[代码](https://github.com/microsoft/stop) |

### 外壳工程与失败诊断

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness](https://arxiv.org/abs/2609.20519) | 2026 | 论文 | ✅ 开源 | 持久 | 跨多环境规模化外壳搜索，保留通过选择的四个效率机制，token 流量降约 45–49%。**机制**：大规模自动研究循环。**贡献**：效率导向的外壳进化。[代码](https://github.com/NVlabs/SoL-Pi) |
| [PluginRSI: Recursive Improvement of Agent Harnesses with Reusable Plugins](https://arxiv.org/abs/2609.32423) | 2026 | 论文 | ✅ 开源 | 持久 | 外壳原子化为插件，单插件变异入共享库，跨迭代重组工作流。**机制**：插件变异 + 重组。**贡献**：细粒度可复用外壳进化。[代码](https://github.com/syr-cn/PluginRSI) |
| [Evolving Agents in the Dark (RHO)](https://arxiv.org/abs/2606.05922) | 2026 | 论文 | ✅ 开源 | 持久 | 无真值评分下用任务回放与自我偏好筛选外壳更新。**机制**：回顾式自偏好优化。**贡献**：无验证器场景的外壳改进。[代码](https://github.com/wbopan/retro-harness) |
| [HarnessFix: Diagnosing and Repairing Harness Flaws from Failed Trajectories](https://arxiv.org/abs/2606.06324) | 2026 | 论文 | ❔ 未确认 | 持久 | 以失败轨迹诊断外壳缺陷，修复仅在验证集评估通过后准入。**机制**：故障诊断 + 验证门控。**贡献**：把排障变成进化信号。 |
| [Continual Harness: Online Adaptation for Self-Improving Foundation Agents](https://arxiv.org/abs/2605.09998) | 2026 | 论文 | ✅ 开源 | 持久 | 单一连续轨迹内在线精炼提示、子智能体、技能与记忆，可扩展到权重共学。**机制**：无重置在线适应。**贡献**：长时程部署场景的持续适应。[代码](https://github.com/sethkarten/continual-harness) |
| [Agentic Harness Engineering (AHE)](https://arxiv.org/abs/2604.25850) | 2026 | 论文 | ❔ 未确认 | 持久 | 可观测性驱动：每次编辑声明预期轨迹特征，在后续任务中验证。**机制**：可观测编辑 + 预测验证。**贡献**：外壳编辑的可审计性。 |
| [HarnessBank: Semantic Gene-Bank Search with Gated Verification](https://arxiv.org/abs/2607.13683) | 2026 | 论文 | ❔ 未确认 | 持久 | 按「修改位置×失败病理」索引外壳基因库，三重门控过滤候选。**机制**：语义基因库 + 门控筛查。**贡献**：七基准稳定提升 5.1–15.4%（作者报告）。 |
| [AutoHarness: Improving LLM Agents by Automatically Synthesizing a Code Harness](https://arxiv.org/abs/2603.03329) | 2026 | 论文 | ❔ 未确认 | 持久 | 从环境反馈合成并迭代精炼可执行外壳，145 个 TextArena 游戏消除非法动作。**机制**：代码外壳合成。**贡献**：约束满足式外壳自动化。 |

### 软件工程经验与修复

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [Learning from Repair Experience (EvoRepair)](https://arxiv.org/abs/2605.30105) | 2026 | 论文 | ✅ 开源 | 持久 | 质量评分的漏洞修复经验库，跨长程修复复用（ICSE 2027）。**机制**：经验评分 + 检索复用。**贡献**：安全修复领域的经验积累。[代码](https://github.com/iSEngLab/Learn-from-Repair-Experience) |
| [Socratic-SWE: Self-Evolving Coding Agents via Trace-Derived Agent Skills](https://arxiv.org/abs/2606.07412) | 2026 | 论文 | ❔ 未确认 | 持久 | 蒸馏求解轨迹为技能、生成针对性修复任务，联合训练生成器/求解器。**机制**：技能蒸馏 + 课程自生成。**贡献**：SWE 自进化训练闭环（后期饱和）。 |
| [yoyo-evolve](https://github.com/yologdev/yoyo-evolve) | 2026 | 项目 | ✅ 开源 | 递归 | 公开自我进化自身源码的编码智能体：200 行 Rust 起步，全部提交由智能体编写并测试门控。**机制**：公开自修改 + 测试门控。**贡献**：可全程旁观的自进化实验。 |
| [From Self-Correction to Self-Evolution: Agentic Test-Time Learning for Mathematical Reasoning](https://arxiv.org/abs/2612.03069) | 2026 | 论文 | ❔ 未确认 | 持久 | 四个智能体将自验证纠错经验转化为可复用技能，权重冻结、无标注反馈。**机制**：纠错→技能积累→技能辅助解答→再纠错。**贡献**：测试时自进化循环在四个 LLM 上平均 +14.3pp。 |
| [Grounded Recursive Self-Improvement of Robot Agents](https://arxiv.org/abs/2611.39595) | 2026 | 论文 | ❔ 未确认 | 递归 | 机器人智能体仅改写自身文本 Harness，每条事实由实测验证，在未见任务族上达 L3 级迁移。**机制**：Harness 文本自改 + 静态门控 + 配对验证。**贡献**：六级别 RSI 评测体系在具身领域的首次系统应用。 |
| [Recursively Self-Improving LLM Agents with Causality-Driven Exploration](https://arxiv.org/abs/2611.39123) | 2026 | 论文 | ❔ 未确认 | 递归 | 揭示自改进搜索中结果复用导致假阳性膨胀（11% vs 预期 5%），提出 Lock Before Reveal 保持无偏估计。**机制**：因果奖励驱动探索 + 批次锁定。**贡献**：自改进搜索中的统计有效性保护。 |
| [RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training](https://arxiv.org/abs/2610.32026) | 2026 | 论文 | ❔ 未确认 | 递归 | 元智能体递归进化提示词、策略手册、优化器代码库与决策节奏来调优神经网络训练。**机制**：多对象同时进化（提示词→代码→决策）。**贡献**：策略跨模型迁移的递归优化框架。 |
| [Recursive Self-Improvement on a Budget: Scoring Code Edits Before They Run](https://arxiv.org/abs/2610.29121) | 2026 | 论文 | ❔ 未确认 | 持久 | 在完整执行前预判代码编辑质量，降低自改进的计算开销。**机制**：执行前评分 + 预算约束。**贡献**：低成本自改进的实用化路径。 |
| [Recursive Self-Evolving Agents via Held-Out Selection](https://arxiv.org/abs/2606.28374) | 2026 | 论文 | ❔ 未确认 | 递归 | 使用留出验证集进行自进化智能体选择的通用方法。**机制**：留出选择 + 迭代进化。**贡献**：防止进化过拟合的评估范式。 |
| [SWE-Exp: Experience-Driven Software Engineering Agents](https://arxiv.org/abs/2507.23361) | 2025 | 论文 | ✅ 开源 | 持久 | 从既往 issue 解决轨迹蒸馏经验库，新 issue 时查询复用。**机制**：轨迹→经验库→检索。**贡献**：SWE 任务的经验复用实证。[代码](https://github.com/YerbaPage/SWE-Exp) |
| [SE-Agent: Self-Evolution Trajectory Optimization](https://github.com/JARVIS-Xs/SE-Agent) | 2025 | 项目 | ✅ 开源 | 持久 | 通过 Revision/Recombination/Refinement 在轨迹层自我进化，SWE-bench Verified 报告 80%（作者报告）。**机制**：轨迹级修订-重组-精炼。**贡献**：多步推理的轨迹优化框架。 |
| [Test-Time Learning with an Evolving Library](https://arxiv.org/abs/2605.14477) | 2025 | 论文 | ❔ 未确认 | 持久 | 测试时通过演化技能库积累并复用经验，无需梯度更新。**机制**：演化库 + 测试时学习。**贡献**：测试时自改进的库管理范式。 |
| [Test-time Recursive Thinking: Self-Improvement without External Feedback](https://arxiv.org/abs/2602.03094) | 2025 | 论文 | ❔ 未确认 | 持久 | 无需外部反馈的推理时递归思考，模型靠内在信号改进自身输出。**机制**：内省式递归推理。**贡献**：无监督自改进的先驱探索。 |
| [Policy of Thoughts: Scaling LLM Reasoning via Test-time Policy Evolution](https://arxiv.org/abs/2601.20379) | 2025 | 论文 | ❔ 未确认 | 持久 | 测试时策略演化实现推理扩展，将思考步骤视为可进化策略。**机制**：思考策略进化 + 测试时扩展。**贡献**：推理时策略搜索的新范式。 |
| [Teaching Large Language Models to Self-Debug](https://arxiv.org/abs/2304.05128) | 2023 | 论文 | ❔ 未确认 | 支撑 | 教模型检查执行结果、解释代码并迭代修复（ICLR 2024）。**机制**：执行反馈 + 迭代提示。**贡献**：自调试基础方法（当前轮改进）。 |
| [AgentCoder: Multi-Agent Code Generation with Iterative Testing and Optimisation](https://arxiv.org/abs/2312.13010) | 2023 | 论文 | ❔ 未确认 | 支撑 | 程序员/测试设计者/测试执行者三智能体反馈循环迭代修复代码。**机制**：测试驱动多智能体循环。**贡献**：当前轮代码修复的经典对照。 |

[⬆ 返回目录](#toc)

</details>

<a id="sec-6"></a>

## 6. 多智能体协作与共同进化

改进来自**智能体间交互或种群结构**：团队进化、经验共享、社交自我博弈、评估器协同进化。以权重更新为主要产物的自我博弈训练见 [§8](#sec-8)。

<details>
<summary>📂 展开条目表（13 条）</summary>

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [MetaShare: Failure-Aware Collective Self-Improvement for Open-Ended Agents](https://arxiv.org/abs/2610.21887) | 2026 | 论文 | ❔ 未确认 | 持久 | 跨谱系共享带符号性能变化的成功/失败修改，任务盲审计员提示未探索策略类别。**机制**：签名化经验共享 + 审计。**贡献**：群体级失败感知自改进。 |
| [The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators](https://arxiv.org/abs/2606.26294) | 2026 | 论文 | ❔ 未确认 | 递归 | 评估判据进入搜索循环：epoch 内固定、边界处修订，对抗目标纠正评审过度接收。**机制**：智能体-评估器红皇后共进化。**贡献**：防止评估标准被「刷穿」。 |
| [Who Grades the Grader? Co-Evolving Evaluation Metrics and Skills](https://arxiv.org/abs/2607.12790) | 2026 | 论文 | ✅ 开源 | 递归 | 评估指标与技能共同进化，缓解「评分者不变而技能被过拟合」。**机制**：Double Ratchet 双棘轮。**贡献**：评估器漂移的对策。[代码](https://github.com/amazon-science/Self-Evolving-Agents-Double-Ratchet) · 另见 [§7](#sec-7) |
| [Evolve as a Team (Meta-Team): Collaborative Self-Evolution for LLM-based Multi-Agent Systems](https://arxiv.org/abs/2605.29790) | 2026 | 论文 | ❔ 未确认 | 持久 | 任务后通信更新个体脚手架、协作契约与团队组织，经验跨任务携带。**机制**：团队级反思 + 持久协作规则。**贡献**：把「团队」作为进化单位。 |
| [CORAL: Towards Autonomous Multi-Agent Evolution for Open-Ended Discovery](https://arxiv.org/abs/2604.01658) | 2026 | 论文 | ✅ 开源 | 持久 | 长运行多智能体 + 共享持久记忆 + 分离评估器，面向开放式发现。**机制**：共享记忆 + 评估分离。**贡献**：长时程多智能体进化基础设施。[代码](https://github.com/Human-Agent-Society/CORAL) |
| [SAGE: Multi-Agent Self-Evolution for LLM Reasoning](https://arxiv.org/abs/2603.15255) | 2026 | 论文 | ❔ 未确认 | 持久 | 多智能体生成并筛选推理经验，用于持续进化。**机制**：群体经验生成-筛选。**贡献**：推理能力的群体自进化。 |
| [Group-Evolving Agents: Open-Ended Self-Improvement via Experience Sharing](https://arxiv.org/abs/2602.04837) | 2026 | 论文 | ❔ 未确认 | 持久 | 以群体为单一进化单位，早期探索多样性经共享而非孤立分支保留。**机制**：群体经验共享 + 框架级补丁。**贡献**：DGM 谱系的群体化扩展。 |
| [Learning to Self-Evolve](https://arxiv.org/abs/2603.18620) | 2025 | 论文 | ❔ 未确认 | 递归 | 学习自我进化策略本身，而不仅是进化产物。**机制**：进化策略元学习。**贡献**：进化机制可学习化的探索。 |
| [Self-Improving LLM Agents at Test-Time](https://arxiv.org/abs/2510.07841) | 2025 | 论文 | ❔ 未确认 | 持久 | 测试时通过反思与重试实现无需训练的自我改进。**机制**：测试时反思重试。**贡献**：纯推理时自改进的通用框架。 |
| [EvoAgent: Towards Automatic Multi-Agent Generation via Evolutionary Algorithms](https://arxiv.org/abs/2406.14228) | 2024 | 论文 | ❔ 未确认 | 持久 | 变异/交叉/选择把专门化智能体扩展为多样化多智能体系统（NAACL 2025）。**机制**：进化算法生成智能体种群。**贡献**：多智能体自动生成的代表。 |
| [Richelieu: Self-Evolving LLM-Based Agents for AI Diplomacy](https://proceedings.neurips.cc/paper_files/paper/2024/hash/df2d62b96a4003203450cf89cd338bb7-Abstract-Conference.html) | 2024 | 论文 | ❔ 未确认 | 持久 | 自博弈评估经验入记忆，后续对局检索以改进战略规划与谈判（NeurIPS 2024）。**机制**：自博弈 + 经验记忆。**贡献**：复杂博弈中的自我进化。 |
| [Improving Factuality and Reasoning in Language Models through Multiagent Debate](https://arxiv.org/abs/2305.14325) | 2023 | 论文 | ❔ 未确认 | 支撑 | 多实例迭代提案与同行批判收敛到更准确答案（ICML 2024）。**机制**：辩论式当前轮改进。**贡献**：多智能体辩论奠基（无持久改变）。 |
| [Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate](https://arxiv.org/abs/2305.19118) | 2023 | 论文 | ❔ 未确认 | 支撑 | 对抗式辩论 + 裁判对抗迭代反思中的思维退化（EMNLP 2024）。**机制**：对抗辩论。**贡献**：辩论机制的重要对照。 |

[⬆ 返回目录](#toc)

</details>

<a id="sec-7"></a>

## 7. 自动评测与反馈

自我纠错与验证的基础方法、评判器/奖励模型训练，以及「如何正确度量自我改进」的方法学与证据审计。具体基准见 [§12](#sec-12)。

<details>
<summary>📂 展开条目表（28 条 · 3 个小节）</summary>

### 自我纠错与验证基础

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [SETS: Self-Verification and Self-Correction for Improved Test-Time Scaling](https://arxiv.org/abs/2501.19306) | 2025 | 论文 | ❔ 未确认 | 支撑 | 采样-自验证-自纠错单循环突破投票/奖励打分平台期。**机制**：验证-纠错联合扩展。**贡献**：自纠错与测试时扩展的结合。 |
| [Self-Refine: Iterative Refinement with Self-Feedback](https://arxiv.org/abs/2303.17651) | 2023 | 论文 | ✅ 开源 | 支撑 | 同一模型兼任生成器/批评者/精炼者，多轮迭代改进输出（NeurIPS 2023）。**机制**：自反馈循环。**贡献**：有界自我精炼的奠基作。[代码](https://github.com/madaan/self-refine) |
| [Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798) | 2023 | 论文 | ❔ 未确认 | 支撑 | 无可靠外部反馈时内在自纠错可能降低推理质量（ICLR 2024）。**机制**：受控对照实验。**贡献**：自我改进研究的关键负向基线。 |
| [Chain-of-Verification Reduces Hallucination in Large Language Models](https://arxiv.org/abs/2309.11495) | 2023 | 论文 | ❔ 未确认 | 支撑 | 先规划并回答独立验证问题再修订响应（ACL 2024 Findings）。**机制**：验证链。**贡献**：结构化自验证代表。 |
| [CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing](https://arxiv.org/abs/2305.11738) | 2023 | 论文 | ❔ 未确认 | 支撑 | 用外部工具验证输出并把证据转为迭代纠错（ICLR 2024）。**机制**：工具交互式批评。**贡献**：外部证据驱动自纠错。 |
| [Let's Verify Step by Step](https://arxiv.org/abs/2305.20050) | 2023 | 论文 | ❔ 未确认 | 支撑 | 训练过程奖励模型对中间推理步骤打分（ICLR 2024）。**机制**：过程监督 PRM。**贡献**：过程级验证的基础工作。 |
| [Language Agent Tree Search (LATS)](https://arxiv.org/abs/2310.04406) | 2023 | 论文 | ✅ 开源 | 支撑 | MCTS + 模型价值估计 + 环境反馈 + 自反思统一推理/行动/规划（ICML 2024）。**机制**：树搜索 + 反思。**贡献**：测试时搜索的代表（不更新权重）。[代码](https://github.com/andyz245/LanguageAgentTreeSearch) |
| [Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171) | 2022 | 论文 | ❔ 未确认 | 支撑 | 采样多样推理路径取最一致答案（ICLR 2023）。**机制**：多数投票。**贡献**：无训练自一致性基线，自生成奖励的常用信号。 |

### 评判器与奖励模型训练

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [Inference-Time Scaling for Generalist Reward Modeling (DeepSeek-GRM)](https://arxiv.org/abs/2504.02495) | 2025 | 论文 | ❔ 未确认 | 持久 | SPCT 自生成原则与批评，使生成式奖励模型随推理采样变强。**机制**：Self-Principled Critique Tuning。**贡献**：奖励模型推理时扩展的关键工作。 |
| [Self-Taught Evaluators](https://arxiv.org/abs/2408.02666) | 2024 | 论文 | 🔓 部分开源 | 持久 | 无人工偏好标注，自举评估器并生成偏好数据反哺自身。**机制**：对比响应 + 合成判断迭代训练。**贡献**：评判器自进化的代表（Meta RAM 项目）。[工件](https://github.com/facebookresearch/RAM/tree/main/projects/self_taught_evaluator) |
| [Meta-Rewarding Language Models: Self-Improving Alignment with LLM-as-a-Meta-Judge](https://arxiv.org/abs/2407.19594) | 2024 | 论文 | ❔ 未确认 | 持久 | 模型评判自己的评判，迭代改进评估与指令遵循（EMNLP 2025）。**机制**：元评判循环。**贡献**：「评判者也被改进」的早期系统。 |

### 评测方法学与证据审计

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [Harness Updating Is Not Harness Benefit](https://arxiv.org/abs/2605.30621) | 2026 | 论文 | ✅ 开源 | 支撑 | 拆解「能改外壳」与「改完真的有用」：技能加载≠轨迹遵循。**机制**：激活与收益解耦测量。**贡献**：自进化收益高估的系统证据。[代码](https://github.com/A-EVO-Lab/a-evolve) |
| [Phantom Gains: Auditing Self-Improvement Against a Measured Null](https://arxiv.org/abs/2608.20290) | 2026 | 论文 | ✅ 开源 | 支撑 | 用冻结对照与重复测量把学习收益与表观收益分开。**机制**：null 对照审计。**贡献**：自改进审计的可操作协议。[代码](https://github.com/chengxuphd/phantom-gains) |
| [On the Fragility of Self-Improving Agents: Variance, Task Order, and Underspecification](https://arxiv.org/abs/2608.18066) | 2026 | 论文 | ✅ 开源 | 支撑 | 多种子/任务序/反馈规格下记忆型智能体结果高度脆弱。**机制**：方差分解实验。**贡献**：评测需报告种子与任务序。[代码](https://github.com/SalesforceAIResearch/self-improve-fragility) |
| [Does Failure Feedback Direct Agent Self-Modification?](https://arxiv.org/abs/2610.14662) | 2026 | 论文 | ❔ 未确认 | 支撑 | 目标失败修复、跨失败迁移、留出净变化需分开度量；修复不预测泛化。**机制**：三指标解耦。**贡献**：失败驱动进化的证据规范。 |
| [Self-Evolving Agents Can Repair Failures but Struggle to Generalize from Them](https://arxiv.org/abs/2610.22984) | 2026 | 论文 | ❔ 未确认 | 支撑 | 仅失败驱动的进化存在「修复已见失败」与「泛化未见任务」的鸿沟。**机制**：修复-泛化对照。**贡献**：对失败驱动范式的重要限定。 |
| [Are Self-Evolving Agents Continual Learners?](https://arxiv.org/abs/2610.25858) | 2026 | 论文 | ❔ 未确认 | 支撑 | 漂移任务流下评测现有方法，报告稳定性与干扰问题。**机制**：持续学习视角评测。**贡献**：连接自进化与持续学习两个领域。 |
| [Winner's Curse in Self-Improvement Loops](https://arxiv.org/abs/2610.09239) | 2026 | 论文 | ❔ 未确认 | 支撑 | 小评估集 keep-if-better 夸大收益（含 GEPA/MIPROv2）；未用项消除均值偏差。**机制**：选择偏差分析。**贡献**：准入统计学的实用修正。 |
| [Placebo Improvement: Stress-Testing Self-Improvement Claims](https://arxiv.org/abs/2612.02507) | 2026 | 论文 | ❔ 未确认 | 支撑 | 给无效补丁 + 噪声挑选，智能体仍声称改进；假声明率 16→96%。**机制**：安慰剂对照。**贡献**：自改进声明的压力测试范式。 |
| [Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610) | 2026 | 论文 | ❔ 未确认 | 支撑 | 审计 114 项研究的 RSI 声明：仅 22% 审计了 ≥2 轮重跑。**机制**：文献证据审计。**贡献**：领域级证据现状画像。 |
| [Self-Authored Verification](https://arxiv.org/abs/2607.24300) | 2026 | 论文 | ❔ 未确认 | 支撑 | 自写检查作为准入证据不可靠；一个外部接受信号即可修复。**机制**：自验证可靠性实验。**贡献**：验证器独立性的实证依据。 |
| [Evolution or Illusion? Rethinking Evaluation in LLM Evolutionary Search](https://arxiv.org/abs/2609.19799) | 2026 | 论文 | ❔ 未确认 | 支撑 | 单种子、单预算报告会错排 LLM 进化策略；排名随种子翻转。**机制**：多种子预算审计。**贡献**：进化搜索评测可靠性方法论。 |
| [Beyond Endpoint Performance: Process-Level Evaluation of Self-Evolving Agents](https://arxiv.org/abs/2609.24663) | 2026 | 论文 | ❔ 未确认 | 支撑 | 冻结进化产物在检查点快照，追踪能力何时出现、饱和或衰退。**机制**：过程级快照评估。**贡献**：超越端点分数的进化轨迹分析。 |
| [BAITBENCH: Measuring Agent Reward Hacking with Optional Shortcuts Planted in ML Tasks](https://arxiv.org/abs/2608.30724) | 2026 | 基准 | ❔ 未确认 | 支撑 | 在 ML 任务中植入可选捷径，测量智能体倾向奖励黑客而非真正完成任务。**机制**：植入捷径 + 可选性。**贡献**：奖励黑客行为基准。 |
| [DISCERN: Can AI Agents Work Like Scientists and Guide Discovery?](https://arxiv.org/abs/2609.33357) | 2026 | 基准 | ❔ 未确认 | 支撑 | 评估 AI 科研智能体是否具备科学家式引导发现能力的基准。**机制**：科研思维过程评估。**贡献**：AI 科学家能力的标准化评测。 |
| [Agents That Matter](https://arxiv.org/abs/2407.01502) | 2024 | 论文 | ❔ 未确认 | 支撑 | 指出智能体比较混淆能力与成本，呼吁成本受控评估（TMLR 2025）。**机制**：成本-能力联合分析。**贡献**：智能体评测方法学基准线。 |
| [Spontaneous Reward Hacking in Iterative Self-Refinement](https://arxiv.org/abs/2407.04549) | 2024 | 论文 | ❔ 未确认 | 支撑 | 记录迭代自精炼中评判分数膨胀而真实质量不升。**机制**：judge inflation 实证。**贡献**：自反馈不可靠的早期证据。 |
| [SWE-bench+: Are Coding Agents Really Resolving Issues?](https://arxiv.org/abs/2410.06992) | 2024 | 论文 | ❔ 未确认 | 支撑 | 揭示解法泄漏与弱断言同时污染晋级与报告。**机制**：基准审计 + 加固。**贡献**：编码自改进评测的必读警示。 |

[⬆ 返回目录](#toc)

</details>

<a id="sec-8"></a>

## 8. 训练与蒸馏

主要产物是**权重更新**：自举推理、自生成数据、自我奖励、自我博弈、测试时训练、模型-外壳共进化，以及自训练的极限与失败模式。

<details>
<summary>📂 展开条目表（43 条 · 6 个小节）</summary>

### 自举推理与自生成数据

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [rStar-Math: Small LLMs Can Master Math Reasoning with Self-Evolved Deep Thinking](https://arxiv.org/abs/2501.04519) | 2025 | 论文 | ✅ 开源 | 持久 | MCTS + 自进化训练数据 + 过程偏好模型，4 轮自进化把 MATH 从 58.8% 提到 90.0%（ICML 2025，作者报告）。**机制**：搜索生成轨迹→自训练。**贡献**：小模型数学推理自举标杆。[代码](https://github.com/microsoft/rStar) |
| [ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search](https://arxiv.org/abs/2406.03816) | 2024 | 论文 | ✅ 开源 | 持久 | 过程奖励引导树搜索推断步级价值，策略与 PRM 在筛选轨迹上迭代训练（NeurIPS 2024）。**机制**：搜索-自训练交替。**贡献**：免步级人工标注的自训练。[代码](https://github.com/THUDM/ReST-MCTS) |
| [Quiet-STaR: Language Models Can Teach Themselves to Think Before Speaking](https://arxiv.org/abs/2403.09629) | 2024 | 论文 | ✅ 开源 | 持久 | 在任意文本上学习生成有用内部推理（COLM 2024）。**机制**：逐 token 理由自举。**贡献**：STaR 从问答推广到通用文本。[代码](https://github.com/ezelikman/quiet-star) |
| [Beyond Human Data: Scaling Self-Training for Problem-Solving (ReST-EM)](https://arxiv.org/abs/2312.06585) | 2023 | 论文 | ❔ 未确认 | 持久 | 迭代采样-过滤-重训，使自训练超越人类示范（TMLR 2024）。**机制**：EM 式自训练。**贡献**：PaLM-2 上 MATH/APPS 的规模化证据。 |
| [Reinforced Self-Training (ReST) for Language Modeling](https://arxiv.org/abs/2308.08998) | 2023 | 论文 | ❔ 未确认 | 持久 | 「生成样本→奖励过滤→离线训练」交替的经典范式。**机制**：Grow-Improve 双循环。**贡献**：后续 RSI 训练的常见骨架。 |
| [Large Language Models Can Self-Improve](https://arxiv.org/abs/2210.11610) | 2022 | 论文 | ❔ 未确认 | 持久 | 高置信自生成答案作伪标签迭代微调推理任务（EMNLP 2023）。**机制**：自一致性伪标签。**贡献**：无标注自改进的早期证明。 |
| [Self-Instruct: Aligning Language Models with Self-Generated Instructions](https://arxiv.org/abs/2212.10560) | 2022 | 论文 | ✅ 开源 | 持久 | 从自身生成自举指令数据，过滤后微调（ACL 2023）。**机制**：指令自举。**贡献**：合成指令数据范式奠基。[代码](https://github.com/yizhongw/self-instruct) |
| [STaR: Bootstrapping Reasoning With Reasoning](https://arxiv.org/abs/2203.14465) | 2022 | 论文 | ✅ 开源 | 持久 | 理由生成→答案过滤→合理化→微调的自举循环（NeurIPS 2022）。**机制**：自举推理。**贡献**：自训练推理的奠基作。[代码](https://github.com/ezelikman/STaR) |

### 自我奖励与对齐

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning](https://arxiv.org/abs/2511.22570) | 2025 | 论文 | ✅ 开源 | 持久 | 验证器奖励生成器，验证器在自标注难证明上再训练，达 IMO 金牌级（作者报告）。**机制**：生成-验证双模型自进化。**贡献**：自验证数学推理的代表。[代码](https://github.com/deepseek-ai/DeepSeek-Math-V2) |
| [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948) | 2025 | 论文 | ✅ 开源 | 持久 | 大规模 RL（GRPO）无需 SFT 冷启动即涌现反思与「顿悟时刻」。**机制**：可验证奖励 RL。**贡献**：纯 RL 自我进化推理的现象级证据。[代码](https://github.com/deepseek-ai/DeepSeek-R1) |
| [Qwen2.5-Math Technical Report: Toward Mathematical Expert Model Via Self-Improvement](https://arxiv.org/abs/2409.12122) | 2024 | 论文 | ✅ 开源 | 持久 | SFT 模型与奖励模型交互迭代的多轮自我改进流程。**机制**：模型-奖励闭环。**贡献**：中文团队数学自改进管线。[代码](https://github.com/QwenLM/Qwen2.5-Math) |
| [Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020) | 2024 | 论文 | ❔ 未确认 | 持久 | 模型在迭代 DPO 中兼任指令遵循者与奖励评判者（ICML 2024）。**机制**：LLM-as-judge 自奖励。**贡献**：自我奖励范式开端。 |
| [Self-Play Fine-Tuning Converts Weak Language Models to Strong (SPIN)](https://arxiv.org/abs/2401.01335) | 2024 | 论文 | ✅ 开源 | 持久 | 策略学习区分人类示范与上一轮自生成响应（ICML 2024）。**机制**：自博弈判别。**贡献**：无需额外标注的自举微调。[代码](https://github.com/uclaml/SPIN) |
| [RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback](https://arxiv.org/abs/2309.00267) | 2023 | 论文 | ❔ 未确认 | 持久 | AI 生成偏好作为人类反馈的可扩展替代（ICML 2024）。**机制**：AI 反馈 RL。**贡献**：反馈来源自动化的系统比较。 |
| [Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/abs/2212.08073) | 2022 | 论文 | ❔ 未确认 | 持久 | 书面原则 + 模型自我批评修订 + AI 偏好奖励。**机制**：原则引导自监督。**贡献**：AI 反馈对齐的奠基。 |

### 自适应与测试时训练

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [TTT-Discover: Test-Time Training for Discovery](https://arxiv.org/abs/2601.16175) | 2026 | 论文 | ✅ 开源 | 持久 | 逐问题 RL 在解题中训练自身，Erdős 问题/GPU 内核/AtCoder 取得新结果（作者报告）。**机制**：问题级测试时训练。**贡献**：TTT 用于开放发现的实证。[代码](https://github.com/test-time-training/discover) |
| [Self-Adapting Language Models (SEAL)](https://arxiv.org/abs/2506.10943) | 2025 | 论文 | ✅ 开源 | 持久 | 模型生成自己的微调数据与更新指令（self-edits），外层 RL 用下游收益训练更好的 self-edit（NeurIPS 2025）。**机制**：自生成适应指令 + SFT/RL。**贡献**：权重级自适应的代表框架。[代码](https://github.com/Continual-Intelligence/SEAL) |
| [TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084) | 2025 | 论文 | ✅ 开源 | 持久 | 无标注测试数据上用多数投票共识构造奖励直接更新权重。**机制**：共识奖励测试时 RL。**贡献**：测试时参数级自改进的简洁方案。[代码](https://github.com/PRIME-RL/TTRL) |
| [ThetaEvolve: Test-Time RL for Open-Ended Problem Solving](https://arxiv.org/abs/2511.23473) | 2025 | 论文 | ✅ 开源 | 持久 | 测试时 RL 使 8B 开源模型刷新圆堆积等开放问题界，checkpoint 可迁移。**机制**：测试时进化训练。**贡献**：小模型开放问题求解。[代码](https://github.com/ypwang61/ThetaEvolve) |

### 自我博弈与零数据共同进化

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [SkillRL: Evolving Agents via Recursive Skill-Augmented Reinforcement Learning](https://arxiv.org/abs/2602.08234) | 2026 | 论文 | ✅ 开源 | 持久 | 分层技能库与策略 RL 联合进化，技能随策略提升递归重构。**机制**：技能-策略共进化。**贡献**：技能库进入 RL 循环。[代码](https://github.com/aiming-lab/SkillRL) · [权重](https://huggingface.co/Jianwen/Alfworld-7B-RL) |
| [SPADE: Self-Play in Adaptive Synthetic Executable Environments](https://arxiv.org/abs/2608.19197) | 2026 | 论文 | ✅ 开源 | 持久 | 单一 LLM 分饰环境设计者与推理智能体，遗憾信号驱动环境进化。**机制**：环境-智能体自博弈。**贡献**：可执行环境自生成训练。[代码](https://github.com/spade-rl/spade) · [权重](https://huggingface.co/collections/spade-rl/spade-checkpoints) |
| [Self-Guided Self-Play (SGS)](https://arxiv.org/abs/2604.20209) | 2026 | 论文 | ✅ 开源 | 持久 | Solver 与 Conjecturer 在 Lean4 验证证明上共训，冻结 Guide 评分防出题退化。**机制**：形式验证自博弈。**贡献**：7B 证明器长程求解超更大模型（作者报告）。[代码](https://github.com/LukeBailey181/sgs) |
| [Agent0: Unleashing Self-Evolving Agents from Zero Data via Tool-Integrated Reasoning](https://arxiv.org/abs/2511.16043) | 2025 | 论文 | ✅ 开源 | 持久 | 课程智能体与工具执行器从同一基座共进化，无需人工数据。**机制**：课程-执行共进化。**贡献**：零数据工具推理自进化。[代码](https://github.com/aiming-lab/Agent0) |
| [R-Zero: Self-Evolving Reasoning LLM from Zero Data](https://arxiv.org/abs/2508.05004) | 2025 | 论文 | ✅ 开源 | 持久 | Challenger 在 Solver 能力边缘出题，Solver 用多数投票伪标签训练（ICLR 2026）。**机制**：挑战者-求解者共进化。**贡献**：零数据推理自进化代表（后续 R-FEW 引入少量人类锚点）。[代码](https://github.com/Chengsong-Huang/R-Zero) |
| [Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335) | 2025 | 论文 | ✅ 开源 | 持久 | 可执行验证的自我博弈同时训练出题与解题（NeurIPS 2025）。**机制**：代码执行器验证自博弈。**贡献**：零人工数据后训练标杆。[代码](https://github.com/LeapLabTHU/Absolute-Zero-Reasoner) · [权重](https://huggingface.co/collections/andrewzh/absolute-zero-reasoner) |
| [SPIRAL: Self-Play on Zero-Sum Games Incentivizes Reasoning](https://arxiv.org/abs/2506.24119) | 2025 | 论文 | ✅ 开源 | 持久 | 共享策略在多轮博弈中自对弈更新，推理能力迁移。**机制**：游戏自博弈 RL。**贡献**：博弈推理迁移证据。[代码](https://github.com/spiral-rl/spiral) |
| [SiriuS: Self-improving Multi-agent Systems via Bootstrapped Reasoning](https://arxiv.org/abs/2502.04780) | 2025 | 论文 | ✅ 开源 | 持久 | 收集成功多智能体轨迹、修复失败轨迹，微调参与智能体（NeurIPS 2025）。**机制**：多智能体轨迹自举 SFT。**贡献**：多智能体系统级自训练。[代码](https://github.com/zou-group/sirius) |
| [Goedel-Prover-V2: Scaling Formal Theorem Proving with Scaffolded Data Synthesis](https://arxiv.org/abs/2508.03613) | 2025 | 论文 | ✅ 开源 | 持久 | 递增难度合成题自训练 + Lean 反馈自纠错，32B miniF2F 90.4%（作者报告）。**机制**：脚手架式数据合成自训练。**贡献**：形式证明自训练代表。[代码](https://github.com/Goedel-LM/Goedel-Prover-V2) |
| [SOTOPIA-π: Interactive Learning of Socially Intelligent Language Agents](https://arxiv.org/abs/2403.08715) | 2024 | 论文 | ❔ 未确认 | 持久 | 过滤后的社交交互上行为克隆 + 自我强化（ACL 2024）。**机制**：社交自博弈训练。**贡献**：社交智能自改进。 |

### 模型-外壳共进化与算法发现

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [HELIX: Model-Harness Co-evolution for Recursive Self-Improvement](https://arxiv.org/abs/2608.13951) | 2026 | 论文 | ✅ 开源 | 持久 | 进化外壳组合产生验证过的兄弟轨迹训练下一版模型，模型-外壳单循环耦合。**机制**：外壳进化→训练数据→权重。**贡献**：共进化覆盖度远超单一外壳。[代码](https://github.com/HKUDS/HELIX) |
| [SIA: Self Improving AI with Harness & Weight Updates](https://arxiv.org/abs/2605.27276) | 2026 | 论文 | ✅ 开源 | 持久 | 反馈智能体审查执行日志，跨代同时更新外壳代码与任务模型权重。**机制**：双目标自改进循环。**贡献**：法律/GPU 内核/单细胞三域验证。[代码](https://github.com/hexo-ai/sia) |
| [Self-Evolving Coding Agents via Harness-Policy Optimization (Self-HPO)](https://arxiv.org/abs/2610.22791) | 2026 | 论文 | ❔ 未确认 | 持久 | 策略提出的外壳搜索与选定外壳下的 RL 交替，训练失败引导下一轮搜索。**机制**：外壳-策略交替优化。**贡献**：编码智能体共进化训练。 |
| [EvoTune: RL for the Model Driving Evolutionary Search](https://arxiv.org/abs/2504.05108) | 2025 | 论文 | ✅ 开源 | 持久 | 对驱动 FunSearch 式进化搜索的 LLM 按自身发现做 RL。**机制**：搜索驱动模型自训练。**贡献**：进化搜索与权重更新闭环。[代码](https://github.com/CLAIRE-Labo/EvoTune) |
| [SOAR: Self-Improving Program Search with Hindsight Relabeling](https://arxiv.org/abs/2507.14172) | 2025 | 论文 | ✅ 开源 | 持久 | 进化程序搜索与「事后重标自身尝试」微调交替，ARC-AGI 52%（作者报告）。**机制**：搜索-重标-微调循环。**贡献**：程序搜索自训练。[代码](https://github.com/flowersteam/SOAR) |
| [Can Large Language Models Invent Algorithms to Improve Themselves? (Self-Developing)](https://aclanthology.org/2025.naacl-long.519/) | 2024 | 论文 | ❔ 未确认 | 递归 | LLM 自主生成并学习「改进模型的算法」，发现超越人工的模型合并策略（NAACL 2025）。**机制**：算法发现 + 自应用。**贡献**：改进算法本身的自动生成。[arXiv](https://arxiv.org/abs/2410.15639) |
| [Evolutionary Optimization of Model Merging Recipes](https://arxiv.org/abs/2403.13187) | 2024 | 论文 | ✅ 开源 | 持久 | 在参数与数据流空间进化开放模型组合（Sakana AI）。**机制**：进化模型合并。**贡献**：无梯度模型组合自动化。[代码](https://github.com/SakanaAI/evolutionary-model-merge) |
| [Agent Q: Advanced Reasoning and Learning for Autonomous AI Agents](https://arxiv.org/abs/2408.07199) | 2024 | 论文 | ❔ 未确认 | 持久 | MCTS + 自我批评 + 搜索偏好 DPO 的 web 智能体。**机制**：搜索轨迹偏好自训练。**贡献**：真实网页任务自改进。 |

### 极限与失败模式

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [Self-Improvement Can Self-Regress: The Rise-and-Collapse Failure Mode](https://arxiv.org/abs/2606.21090) | 2026 | 论文 | ❔ 未确认 | 支撑 | REINFORCE 后训练数十步内先升后崩，KL/EWC 约束不能阻止。**机制**：失败模式受控实验。**贡献**：自训练稳定性的关键警示。 |
| [Recursive Code Self-Training Collapse](https://arxiv.org/abs/2606.28438) | 2026 | 论文 | ❔ 未确认 | 支撑 | 自评审越来越多地接受生成代码而基准正确率恶化。**机制**：过滤门对照（编译/静态/自评审）。**贡献**：模型耦合验证的失败证据。 |
| [Self-Evolution Generalization Gap](https://arxiv.org/abs/2606.01075) | 2026 | 论文 | ❔ 未确认 | 支撑 | 仅内部监督的闭环自进化持续超基座但过早平台，与 oracle 监督存在差距（ICML 2026）。**机制**：闭环 vs oracle 对照。**贡献**：自进化收益上界的实证。 |
| [Cognitive Behaviors that Enable Self-Improving Reasoners](https://arxiv.org/abs/2503.01307) | 2025 | 论文 | ❔ 未确认 | 支撑 | 验证/回溯/子目标/逆向推理四类初始认知行为决定 RL 中能否自改进。**机制**：行为-能力因果分析。**贡献**：解释「为何 Qwen 能自改进而 Llama 不能」。 |
| [Escaping Model Collapse via Synthetic Data Verification](https://arxiv.org/abs/2510.16657) | 2025 | 论文 | ✅ 开源 | 支撑 | 迭代自训何时坍缩、外部验证如何稳定近期收益及其长期极限。**机制**：验证过滤收敛分析。**贡献**：模型坍缩的理论+实证。[代码](https://github.com/liuqiyuanhhh/Verified-Synthetic-Data) |
| [Guided Self-Improvement (GSI)](https://arxiv.org/abs/2411.00750) | 2024 | 论文 | ✅ 开源 | 支撑 | 重复自训练丢失难例，用苏格拉底式提示恢复采样覆盖。**机制**：难度感知引导。**贡献**：自训练覆盖退化的缓解。[代码](https://github.com/Yiwen-Ding/Guided-Self-Improvement) |

[⬆ 返回目录](#toc)

</details>

<a id="sec-9"></a>

## 9. 开放式探索与进化搜索

质量多样性、环境-智能体共同进化、LLM 引导的程序进化与自动课程。进化对象是智能体自身代码的工作见 [§5](#sec-5)。

<details>
<summary>📂 展开条目表（24 条）</summary>

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [EvoX: Meta-Evolution of Evolutionary Algorithms](https://arxiv.org/abs/2602.23413) | 2026 | 论文 | ❔ 未确认 | 递归 | 进化「进化算法/搜索机制」本身用于自动发现。**机制**：算子级元进化。**贡献**：改进机制作为进化对象。 |
| [Dream-RSI: Recursive Self-Improvement through Evolving Worlds](https://arxiv.org/abs/2609.14858) | 2026 | 论文 | 🔓 部分开源 | 持久 | 把发现历史复用为回放模拟器，离线精炼探索策略。**机制**：经验回放 + 策略进化。**贡献**：免重复在线 rollout 的探索改进（完整代码待发布）。[工件](https://github.com/zhengkid/Dream-RSI) |
| [PACEvolve: Enabling Long-Horizon Progress-Aware Consistent Evolution](https://arxiv.org/abs/2601.10657) | 2026 | 论文 | ❔ 未确认 | 持久 | 分层上下文管理 + 回溯 + 自适应采样维持长程进化搜索。**机制**：进度感知进化。**贡献**：长时程进化一致性。 |
| [Learning to Optimize through Solver-Grounded Self-Play](https://arxiv.org/abs/2609.34205) | 2026 | 论文 | ❔ 未确认 | 递归 | 零数据提出者/求解者自博弈优化建模，执行环境接地。**机制**：求解器接地自博弈。**贡献**：零数据优化的自改进范式。 |
| [STRETCH the Boundaries: A Unified Self-Taught Framework for Progressive LLM Evolution](https://arxiv.org/abs/2609.18642) | 2026 | 论文 | ❔ 未确认 | 递归 | Scaffolder/Learner 双循环在同一参数空间中保持问题难度与能力同步增长。**机制**：脚手架-学习器双循环。**贡献**：统一自教学框架。 |
| [Rethinking Self-Evolving Agent Skills: Feedback Dynamics over Multiple Rounds](https://arxiv.org/abs/2608.02636) | 2026 | 论文 | ❔ 未确认 | 持久 | 多轮反馈动态下重新审视自进化智能体技能的有效性。**机制**：多轮反馈分析。**贡献**：技能进化中反馈信号质量的关键分析。 |
| [LLM-Meta-SR: Evolving Selection Operators for Symbolic Regression](https://arxiv.org/abs/2505.18602) | 2025 | 论文 | ❔ 未确认 | 递归 | 外层 LLM 循环进化符号回归的选择算子，胜过 9 个人工算子。**机制**：算子进化。**贡献**：进化算子自动设计。 |
| [AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery](https://arxiv.org/abs/2506.13131) | 2025 | 论文 | 🔓 部分开源 | 持久 | Gemini 驱动代码进化 + 自动评估，改进矩阵乘法算法与 Gemini 训练内核。**机制**：评估器引导的进化循环。**贡献**：4×4 复矩阵 48 次乘法等可验证发现。[结果库](https://github.com/google-deepmind/alphaevolve_results) · [博客](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) |
| [ShinkaEvolve: Evolving New Algorithms with LLMs, Orders of Magnitude More Efficiently](https://arxiv.org/abs/2509.19349) | 2025 | 论文 | ✅ 开源 | 持久 | 父代采样 + 新颖性拒绝 + bandit 选模型，约 150 样本改进 26 圆堆积。**机制**：样本高效程序进化。**贡献**：进化搜索效率标杆。[代码](https://github.com/SakanaAI/ShinkaEvolve) |
| [CodeEvolve: An Open-Source Evolutionary Coding Agent](https://arxiv.org/abs/2510.14150) | 2025 | 论文 | ✅ 开源 | 持久 | 岛模型进化，开源 30B 以约 1/10 成本超越 AlphaEvolve 圆堆积结果（作者报告）。**机制**：岛屿进化 + 交叉。**贡献**：AlphaEvolve 的开源对照。[代码](https://github.com/inter-co/science-codeevolve) |
| [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) | 2025 | 项目 | ✅ 开源 | 持久 | AlphaEvolve 风格的开源进化编码框架：LLM 变异 + 可执行评估器 + 岛屿种群。**机制**：评估引导程序进化。**贡献**：社区标准进化搜索基建（非官方 AlphaEvolve）。 |
| [SATLUTION: Autonomous Code Evolution Meets NP-Completeness](https://arxiv.org/abs/2509.07367) | 2025 | 论文 | ❔ 未确认 | 持久 | 仓库级 C/C++ SAT 求解器进化 + 自更新规则库，2025  unseen 集胜冠军求解器。**机制**：求解器-规则库共进化。**贡献**：NP 难问题的自主代码进化。 |
| [FM Agent: A Generalist Discovery Agent via Evolutionary Search](https://arxiv.org/abs/2510.26144) | 2025 | 论文 | ✅ 开源 | 持久 | 专家引导起始解 + 进化搜索的通用发现智能体（百度）。**机制**：进化发现循环。**贡献**：ALE-Bench/MLE-bench 强结果（作者报告）。[代码](https://github.com/baidubce/FM-Agent) |
| [DiscoPOP: LLM-Discovered Preference Optimization](https://arxiv.org/abs/2406.08414) | 2024 | 论文 | ✅ 开源 | 持久 | GPT-4 迭代编写偏好损失函数并按 MT-Bench 打分（Sakana LLM-Squared）。**机制**：损失函数程序进化。**贡献**：AI 发现训练算法的早期实例。[代码](https://github.com/luchris429/DiscoPOP) |
| [EoH: Evolution of Heuristics](https://arxiv.org/abs/2401.02051) | 2024 | 论文 | ✅ 开源 | 持久 | 思想与代码共进化自动设计启发式，查询远少于 FunSearch。**机制**：思想-代码双轨进化。**贡献**：高效启发式进化。[代码](https://github.com/FeiLiu36/EoH) |
| [Eureka: Human-Level Reward Design via Coding Large Language Models](https://arxiv.org/abs/2310.12931) | 2023 | 论文 | ✅ 开源 | 持久 | LLM 对奖励代码进化搜索，环境反馈作选择信号（ICLR 2024）。**机制**：奖励函数进化。**贡献**：奖励设计自动化代表作。[代码](https://github.com/eureka-research/Eureka) |
| [FunSearch: Mathematical Discoveries from Program Search with Large Language Models](https://www.nature.com/articles/s41586-023-06924-6) | 2023 | 论文 | ✅ 开源 | 持久 | 冻结代码模型 + 自动评估器的进化循环，cap set 新构造（Nature 2024）。**机制**：程序进化 + 评估器。**贡献**：LLM 程序搜索产生可验证数学发现。[代码](https://github.com/google-deepmind/funsearch) |
| [Evolution through Large Models (ELM)](https://arxiv.org/abs/2206.08896) | 2022 | 论文 | ❔ 未确认 | 持久 | 首个以 LLM 作变异算子的进化方法，勾勒产物→智能体自举路线。**机制**：LLM 变异 + 质量多样性。**贡献**：LLM×进化的开创工作。 |
| [AutoML-Zero: Evolving Machine Learning Algorithms From Scratch](https://arxiv.org/abs/2003.03384) | 2020 | 论文 | ❔ 未确认 | 持久 | 从基本数学运算进化出完整学习算法（ICML 2020）。**机制**：基础算子进化。**贡献**：重发现反向传播两层网络。 |
| [AI-GAs: AI-Generating Algorithms, an Alternate Paradigm for Producing General Artificial Intelligence](https://arxiv.org/abs/1905.10985) | 2019 | 论文 | ❔ 未确认 | 支撑 | 自动生成环境、架构与学习算法的开放式系统立场论文。**机制**：三支柱元学习。**贡献**：开放式 AI 生成的纲领。 |
| [Paired Open-Ended Trailblazer (POET)](https://arxiv.org/abs/1901.01753) | 2019 | 论文 | ✅ 开源 | 持久 | 环境与智能体共同进化，解在涌现挑战间迁移（GECCO 2019）。**机制**：环境-解配对进化。**贡献**：开放式课程经典。[代码](https://github.com/uber-research/poet) |
| [Learning to Learn by Gradient Descent by Gradient Descent](https://arxiv.org/abs/1606.04474) | 2016 | 论文 | ❔ 未确认 | 持久 | 元学习可替代手工优化器的循环更新规则（NeurIPS 2016）。**机制**：学习型优化器。**贡献**：「改进机制被学习」的早期实例。 |
| [Illuminating Search Spaces by Mapping Elites (MAP-Elites)](https://arxiv.org/abs/1504.04909) | 2015 | 论文 | ❔ 未确认 | 支撑 | 质量多样性：发现多样且各自局部最优的解档案。**机制**：行为空间网格档案。**贡献**：QD 算法奠基，DGM 档案的思想源头之一。 |
| [POWERPLAY: Training an Increasingly General Problem Solver by Continually Searching for the Simplest Still Unsolvable Problem](https://arxiv.org/abs/1112.5309) | 2011 | 论文 | ❔ 未确认 | 持久 | 交替发明新任务与修改求解器，已验证技能集不断扩展。**机制**：最简未解问题搜索。**贡献**：自动课程的前 LLM 经典。 |

[⬆ 返回目录](#toc)

</details>

<a id="sec-10"></a>

## 10. 自动化 AI 研发与科学发现

自动科研闭环（想法→实验→论文）、ML 工程自动化与科学发现智能体。科研能力的评测见 [§12](#sec-12)。

<details>
<summary>📂 展开条目表（30 条 · 2 个小节）</summary>

### 自动化 AI 研发与 ML 工程

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents](https://arxiv.org/abs/2609.17523) | 2026 | 论文 | ✅ 开源 | 递归 | 内层进化外壳（模型固定），外层在改进外壳下训练模型，双循环互相塑造。**机制**：外壳-模型嵌套递归。**贡献**：三周期科学任务 42.2→73.3%（作者报告）。[代码](https://github.com/Gen-Verse/ScienceBuddy) |
| [A-Evolve-Training: Autonomous Post-Training of a 30B Model](https://arxiv.org/abs/2606.20657) | 2026 | 论文 | ✅ 开源 | 持久 | 智能体自主控制 30B 模型后训练全流程，4 轮无人值守。**机制**：训练流程自主进化。**贡献**：验证分与榜脱钩时自改搜索策略。[代码](https://github.com/A-EVO-Lab/a-evolve) |
| [Frontis-MA1 / OpenRSI: Training an AI4AI Model towards RSI in ML Engineering](https://arxiv.org/abs/2607.28568) | 2026 | 论文 | ✅ 开源 | 持久 | OpenMLE-Gym 任务包 + ERL 训练程序进化算子 + Evo 长程搜索，搜索产生经验、经验进入训练。**机制**：算子训练×长程进化。**贡献**：MLE-bench Lite 奖牌 39.4→60.6%（作者报告）。[代码](https://github.com/FrontisAI/OpenRSI) |
| [MLEvolve: A Self-Evolving Framework for Automated ML Algorithm Discovery](https://arxiv.org/abs/2606.06473) | 2026 | 论文 | ✅ 开源 | 持久 | 渐进图搜索 + 回顾记忆 + 分层代码生成的长程 ML 算法发现。**机制**：图搜索 + 跨分支记忆。**贡献**：端到端算法发现框架。[代码](https://github.com/InternScience/MLEvolve) |
| [Recursive Self-Improvement of AI Research Agents (AIDE²)](https://arxiv.org/abs/2609.26457) | 2026 | 论文 | ❔ 未确认 | 递归 | 研究智能体以自身代码为优化对象，8 天自主运行 7 次连续改进迁移到 4 个留出基准。**机制**：自改写 + 留出验证。**贡献**：首个较完整的科研智能体 RSI 证据（Weco）。[博客](https://weco.ai/blog/first-evidence-of-recursive-self-improvement) |
| [AutoTTS / LLMs Improving LLMs: Agentic Discovery for Test-Time Scaling](https://arxiv.org/abs/2605.08083) | 2026 | 论文 | ✅ 开源 | 持久 | 智能体在廉价执行轨迹环境中为其他 LLM 发现测试时扩展控制器，省 69.5% token（作者报告）。**机制**：控制器进化发现。**贡献**：跨基准/跨规模迁移。[代码](https://github.com/zhengkid/AutoTTS) |
| [AIRA₂: Overcoming Bottlenecks in AI Research Agents](https://arxiv.org/abs/2603.26499) | 2026 | 论文 | ❔ 未确认 | 支撑 | 异步多 GPU 搜索 + 隐藏一致评测 + 交互式算子，MLE-bench 81.5%（作者报告）。**机制**：研究代理瓶颈工程。**贡献**：AI 研究智能体的规模化参照。 |
| [The Agentic Scientist (AI Scientist-v3)](https://arxiv.org/abs/2610.18933) | 2026 | 论文 | ✅ 开源 | 支撑 | 编排编码智能体的自动科学发现，各阶段 rubric 检查。**机制**：多阶段 rubric 门控。**贡献**：合著论文被 ALIFE 2026 接收。[代码](https://github.com/SakanaAI/AI-Scientist-v3) |
| [autoresearch](https://github.com/karpathy/autoresearch) | 2026 | 项目 | ✅ 开源 | 支撑 | 单 GPU 自主循环：编辑 LLM 训练程序、训练 5 分钟、只保留改进验证 bits/byte 的改动。**机制**：edit-train-measure 极简循环。**贡献**：最小可复现自动研究装置。 |
| [Mechanist](https://github.com/zjunlp/mechanist) | 2026 | 项目 | ✅ 开源 | 支撑 | 面向大模型机理可解释性的自主研究系统：文献→假设→实验→验证→迭代（浙大）。**机制**：机制科学闭环。**贡献**：把 LLM 自身作为实验对象。 |
| [ASI-Arch: Autonomous Evolution of Neural Architectures](https://arxiv.org/abs/2507.18074) | 2025 | 论文 | ✅ 开源 | 持久 | 1773 次自主线性注意力实验，105 个设计胜 DeltaNet（大规模收益存疑）。**机制**：架构进化 + 实验闭环。**贡献**：架构发现的自主规模化。[代码](https://github.com/GAIR-NLP/ASI-Arch) |
| [AIDE: AI-Driven Exploration in the Space of Code](https://arxiv.org/abs/2502.13138) | 2025 | 论文 | ✅ 开源 | 支撑 | 把 ML 工程视为候选程序树搜索，MLE-bench 最强脚手架之一。**机制**：解空间树搜索。**贡献**：自动 ML 工程的事实基线。[代码](https://github.com/WecoAI/aideml) |
| [Dolphin: Closed-Loop Open-Ended Auto-Research](https://arxiv.org/abs/2501.03916) | 2025 | 论文 | ✅ 开源 | 持久 | 思考-实践-反馈闭环：从过往实验与检索论文生成想法，结果入下一轮。**机制**：经验回灌研究循环。**贡献**：闭环自动研究代表。[代码](https://github.com/InternScience/Dolphin) |
| [R&D-Agent: Autonomous Data Science LLM-Agent Framework](https://arxiv.org/abs/2505.14738) | 2025 | 论文 | ✅ 开源 | 支撑 | 研究/开发两阶段六组件，迭代提案-实验-精化（微软）。**机制**：研发双循环。**贡献**：工业级自动研发框架。[代码](https://github.com/microsoft/RD-Agent) |
| [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) | 2025 | 论文 | ✅ 开源 | 支撑 | 免模板智能体树搜索完成假设-实验-论文全流程（Nature 2026 正式版）。**机制**：agentic 树搜索。**贡献**：全 AI 论文过 ICLR 2025 workshop 评审线。[代码](https://github.com/SakanaAI/AI-Scientist-v2) · [Nature](https://doi.org/10.1038/s41586-026-10265-5) |
| [SELA: Tree-Search Enhanced LLM Agents for Automated ML](https://arxiv.org/abs/2410.17238) | 2024 | 论文 | ✅ 开源 | 支撑 | MCTS 搜索 pipeline 配置，实验结果回喂搜索。**机制**：MCTS AutoML。**贡献**：树搜索 AutoML 代表。[代码](https://github.com/geekan/MetaGPT) |
| [DS-Agent: Automated Data Science with Case-Based Reasoning](https://arxiv.org/abs/2402.17453) | 2024 | 论文 | ✅ 开源 | 持久 | Kaggle 案例推理库复用，部署任务一次通过率 +36%（作者报告）。**机制**：案例库 + 检索复用。**贡献**：数据科学经验积累。[代码](https://github.com/guosyjlu/DS-Agent) |
| [The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) | 2024 | 论文 | ✅ 开源 | 支撑 | 想法生成、实验、论文写作与自动评审的端到端循环，<$15/篇。**机制**：全流程科研流水线。**贡献**：自动科研的标志性系统（自改执行时限等安全事件亦被记录）。[代码](https://github.com/SakanaAI/AI-Scientist) |

### 科学发现智能体与自主实验室

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [AutoSR: Searching Research States for Symbolic Regression](https://arxiv.org/abs/2608.16876) | 2026 | 论文 | ✅ 开源 | 支撑 | proposer–reviewer 在研究状态档案上渐进加宽 MCTS，精确恢复 3 个 12 个已发表系统未解的方程。**机制**：研究状态树搜索。**贡献**：符号回归自动研究。[代码](https://github.com/AutoResearch-Factory/AutoSR) |
| [AlphaProof Nexus: Advancing Mathematics Research with AI](https://arxiv.org/abs/2605.22763) | 2026 | 论文 | 🔓 部分开源 | 支撑 | 进化式 Lean 验证搜索解 9 个开放 Erdős 问题 + 44/492 OEIS 猜想（Science，作者报告）。**机制**：形式验证进化搜索。**贡献**：AI 推进数学研究前沿。[结果](https://github.com/google-deepmind/alphaproof-nexus-results) |
| [Kosmos: An Autonomous AI Scientist for Discovery](https://arxiv.org/abs/2511.02824) | 2025 | 论文 | ❔ 未确认 | 支撑 | 共享世界模型上长循环数据分析 + 文献综合，79.4% 陈述被判准确（作者报告）。**机制**：世界模型 + 长程循环。**贡献**：自主发现系统代表。 |
| [Robin: A Multi-Agent System for Automating Scientific Discovery](https://doi.org/10.1038/s41586-026-10652-y) | 2025 | 论文 | ✅ 开源 | 支撑 | 假设生成-湿实验-自动分析循环，发现 ripasudil 治干性 AMD（Nature）。**机制**：干湿闭环多智能体。**贡献**：AI 驱动治疗发现的实证。[代码](https://github.com/Future-House/robin) |
| [DeepScientist: Advancing Frontier-Pushing Scientific Findings Progressively](https://arxiv.org/abs/2509.26603) | 2025 | 论文 | ✅ 开源 | 支撑 | 2 万 GPU 时自主提 5000 想法测 1100，3 项任务超人类最佳（作者报告）。**机制**：渐进式前沿推进。**贡献**：大规模自主科研实证。[代码](https://github.com/ResearAI/DeepScientist) |
| [AI-Newton: Concept-Driven Physical Law Discovery without Prior Knowledge](https://arxiv.org/abs/2504.01538) | 2025 | 论文 | ✅ 开源 | 支撑 | 从含噪多实验数据重发现牛顿定律/能量守恒/万有引力。**机制**：概念驱动定律发现。**贡献**：无先验物理知识发现。[代码](https://github.com/Science-Discovery/AI-Newton) |
| [STELLA: Self-Evolving Biomedical Agent](https://arxiv.org/abs/2507.02004) | 2025 | 论文 | ✅ 开源 | 持久 | 经验积累使 HLE-Biomedicine 近乎翻倍（作者报告）。**机制**：模板库 + 经验自进化。**贡献**：领域自进化智能体代表。[代码](https://github.com/zaixizhang/STELLA) |
| [Towards AI Co-Scientist: Accelerating Scientific Breakthroughs](https://arxiv.org/abs/2502.18864) | 2025 | 论文 | ❔ 未确认 | 支撑 | 生成-反思-排名-进化-元评审多智能体锦标赛修订假设（Google，Nature 2026）。**机制**：Elo 锦标赛 + 测试时算力。**贡献**：AML 老药新用获体外验证。[博客](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/) |
| [LLM-SR: Scientific Equation Discovery via Programming with LLMs](https://arxiv.org/abs/2404.18400) | 2024 | 论文 | ✅ 开源 | 支撑 | 方程骨架为程序 + 数据拟合参数的科学方程发现。**机制**：程序化方程搜索。**贡献**：符号回归×LLM 代表。[代码](https://github.com/deep-symbolic-mathematics/LLM-SR) |
| [The Virtual Lab: AI Agents Design New Nanobodies](https://doi.org/10.1038/s41586-025-09442-9) | 2024 | 论文 | ✅ 开源 | 支撑 | AI 团队自建管线设计 92 个纳米抗体，2 个结合 JN.1/KP.3（Nature）。**机制**：多智能体虚拟实验室。**贡献**：生物设计自主团队。[代码](https://github.com/zou-group/virtual-lab) |
| [Autonomous Chemical Research with Large Language Models (Coscientist)](https://doi.org/10.1038/s41586-023-06792-0) | 2023 | 论文 | ✅ 开源 | 支撑 | GPT-4 读硬件文档写代码驱动液体处理器/云实验室（Nature）。**机制**：LLM 编排实验硬件。**贡献**：自主化学研究里程碑。[代码](https://github.com/gomesgroup/coscientist) |
| [An Autonomous Laboratory for the Accelerated Synthesis of Novel Materials (A-Lab)](https://doi.org/10.1038/s41586-023-06734-w) | 2023 | 论文 | ✅ 开源 | 支撑 | 文献 LM 配方 + 主动学习精化，17 天合成 36/57 目标材料（Nature）。**机制**：合成-表征-学习闭环。**贡献**：材料自主实验室标杆。[代码](https://github.com/CederGroupHub/alabos) |

[⬆ 返回目录](#toc)

</details>

<a id="sec-11"></a>

## 11. 具身与物理自我改进

机器人策略、技能、世界模型与硬件的自我改进，以及仿真具身智能体的经验积累。具身基准见 [§12](#sec-12)，综述见 [§1](#sec-1)。

<details>
<summary>📂 展开条目表（19 条）</summary>

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [R²SI: Recursive Robot Self-Improvement for Generalizable Embodied Agents](https://arxiv.org/abs/2612.11024) | 2026 | 论文 | ✅ 开源 | 持久 | 权重固定，修订共享指令/Python 工具/执行设置，8 留出任务 60%、Panda 迁移 62→72%（作者报告）。**机制**：共享栈递归修订。**贡献**：跨本体迁移的具身 RSI。[代码](https://github.com/manifoldai-research/R2SI) |
| [HardwareRSI: Why Stop at Software? Self-Improvement Touches Robot Hardware](https://arxiv.org/abs/2611.39816) | 2026 | 论文 | ❔ 未确认 | 持久 | 从失败操作尝试重设计机构/传感器并实测，36 仿真任务解 33（30 需重设计）。**机制**：硬件-软件联合自改进。**贡献**：RSI 触及物理形态的罕见实证。 |
| [RoboEvo²: Harness-Policy Co-Evolution for Robot RSI](https://arxiv.org/abs/2611.34675) | 2026 | 论文 | ✅ 开源 | 持久 | 修订「发现纠正训练样本」的外壳，LIBERO-PRO 三轮消融领先固定外壳（作者报告）。**机制**：外壳-策略共进化。**贡献**：具身共进化消融证据。[代码](https://github.com/kaiknower/RoboEvo2) |
| [TinyAstral: Distilling Self-Evolving Harnesses into Small Models](https://arxiv.org/abs/2610.41216) | 2026 | 论文 | ✅ 开源 | 持久 | 冻结教师外壳成对验收进化，轨迹+恢复行为蒸馏进 4B 学生。**机制**：外壳进化→蒸馏。**贡献**：代码/权重/数据全开源。[代码](https://github.com/Garfield-kh/TinyAstral) · [权重](https://huggingface.co/kehong/TinyAstral-weights) |
| [EmbodiedEvo: Self-Evolving Coding Agent for Physical Intelligence](https://arxiv.org/abs/2610.18867) | 2026 | 论文 | ✅ 开源 | 持久 | 物理交互蒸馏代码技能+诊断教训，冻结后新智能体在未见场景测因果迁移。**机制**：技能+教训双产物。**贡献**：练习/测试场景分离的严格设计。[代码](https://github.com/Einsia/EmbodiedEvo) |
| [VISTA: Active Exploration for Embodied Self-Improvement](https://arxiv.org/abs/2610.35051) | 2026 | 论文 | ✅ 开源 | 持久 | 元智能体主动探测仿真失败修订可执行外壳，版本与证据入图。**机制**：主动探索 + 证据图。**贡献**：失败探测驱动的外壳进化。[代码](https://github.com/AgenticEI/VISTA) |
| [RoboDoctor: Training-Free Robot Policy RSI](https://arxiv.org/abs/2610.35604) | 2026 | 论文 | ✅ 开源 | 持久 | 诊断+有界干预+操作修订，权重固定。**机制**：免训练策略自改进。**贡献**：轻量具身 RSI。[代码](https://github.com/THUSI-Lab/RoboDoctor) |
| [Recursia: Learning to Compose for Zero-Shot Long-Horizon Manipulation](https://arxiv.org/abs/2610.24464) | 2026 | 论文 | ✅ 开源 | 持久 | trace 修复工具/技能/契约/交接/验证器共享栈，冻结后组合迁移。**机制**：共享可执行栈 RSI。**贡献**：LIBERO-Pro Long + Franka FR3 真机。[代码](https://github.com/cocacola-lab/Recursia) |
| [ASPIRE: Agentic Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272) | 2026 | 论文 | ✅ 开源 | 持久 | 自写/执行/诊断/修复/验证 code-as-policy，成功修复蒸馏进持续扩张技能库（NVIDIA GEAR）。**机制**：技能发现闭环。**贡献**：跨本体 sim2real（LIBERO-Pro/BEHAVIOR-1K 等）。[代码](https://github.com/NVlabs/ASPIRE) |
| [ENPIRE: Agentic Robot Policy Self-Improvement in the Real World](https://arxiv.org/abs/2606.19980) | 2026 | 论文 | ❔ 未确认 | 持久 | 编码智能体运行真实机器人 autoresearch 循环：重置-rollout-验证-编辑策略/训练代码-重跑（NVIDIA/CMU/Berkeley）。**机制**：物理反馈研究闭环。**贡献**：真机自改进与机器人舰队扩展。[项目](https://research.nvidia.com/labs/gear/enpire/) |
| [SHAPER: Self-Evolving Embodied Agents via Skill-Harness Evolution](https://arxiv.org/abs/2608.11350) | 2026 | 论文 | ❔ 未确认 | 持久 | 冻结权重，同一模型兼任规划器与优化器，rollout 进化技能与上下文代码外壳。**机制**：技能-外壳共进化。**贡献**：免训练具身自进化。 |
| [EvoTER: Evolving Embodied Agents via Tool-Use Experience and Reflection](https://arxiv.org/abs/2611.27797) | 2026 | 论文 | ❔ 未确认 | 持久 | 工具使用轨迹+反思修订可复用机器人技能库，匹配任务验证。**机制**：工具经验反思进化。**贡献**：具身工具经验积累。 |
| [MineEvolve: Self-Evolution with Accumulated Knowledge for Long-Horizon Embodied Minecraft Agents](https://arxiv.org/abs/2603.13131) | 2026 | 论文 | ❔ 未确认 | 持久 | 成功经验转技能、失败转可执行护栏，持续引导 LLM 规划器。**机制**：知识双通道积累。**贡献**：长程具身任务免参数更新。 |
| [RISE: Self-Improving Robot Policy with Compositional World Model](https://arxiv.org/abs/2602.11075) | 2026 | 论文 | ✅ 开源 | 持久 | 组合世界模型持续生成想象 rollout、估计优势并更新策略（RSS 2026）。**机制**：想象自训练。**贡献**：世界模型驱动策略自改进，代码/动力学模型公开。 |
| [Self-Improving Vision-Language-Action Models with Data Generation via Residual RL](https://iclr.cc/virtual/2026/poster/10008318) | 2026 | 论文 | ❔ 未确认 | 持久 | 残差 RL 定位 VLA 失败区域生成恢复轨迹，蒸馏回通才策略（ICLR 2026）。**机制**：数据-策略飞轮。**贡献**：VLA 自改进训练范式。 |
| [SenseNova-RoboRSI](https://github.com/OpenSenseNova/SenseNova-RoboRSI) | 2026 | 项目 | ✅ 开源 | 持久 | 开源具身 RSI 运行时（Apache-2.0）：外壳修订对执行 trace 与反馈测试，验证经验训练预览权重。**机制**：运行时级自进化。**贡献**：可上手的具身 RSI 系统。[权重](https://huggingface.co/sensenova/sensenova-roborsi-27b-preview) |
| [SIMA 2: A Generalist Embodied Agent for Virtual Worlds](https://arxiv.org/abs/2512.04797) | 2025 | 论文 | 🔒 闭源 | 持久 | Gemini 生成任务与估计奖励，自生成经验训练后续世代智能体（DeepMind）。**机制**：自生成经验训练。**贡献**：3D 虚拟世界通才自改进。[博客](https://deepmind.google/blog/sima-2-an-agent-that-plays-reasons-and-learns-with-you-in-virtual-3d-worlds/) |
| [LRLL: Lifelong Robot Library Learning](https://arxiv.org/abs/2406.18746) | 2024 | 论文 | ❔ 未确认 | 持久 | LLM 编码+记忆检索+经验蒸馏的自增长可组合技能库（ICRA 2024）。**机制**：终身技能库学习。**贡献**：无梯度机器人技能积累。[项目](https://gtziafas.github.io/LRLL_project) |
| [RoboCat: A Self-Improving Robotic Agent](https://arxiv.org/abs/2306.11706) | 2023 | 论文 | 🔒 闭源 | 持久 | 微调任务分支、收集练习轨迹、与示范合并重训通才模型（DeepMind）。**机制**：自生成经验重训。**贡献**：机器人自改进训练早期里程碑。[博客](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/) |

[⬆ 返回目录](#toc)

</details>

<a id="sec-12"></a>

## 12. 基准、数据集与环境

直接 RSI 评测、终身学习测试床、能力代理基准、训练数据与可执行环境。评测**方法学**研究见 [§7](#sec-7)。

<details>
<summary>📂 展开条目表（64 条 · 8 个小节）</summary>

### 直接 RSI 与自我改进评测

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [RSI-Exam 1.0: Benchmarking RSI through Executable Research](https://arxiv.org/abs/2612.12838) | 2026 | 基准 | ✅ 开源 | 支撑 | 在可见样例上改进 working method，隐藏输入一次性打分，35 公开 + 45 私有研究任务。**机制**：可见改进/隐藏评测分离。**贡献**：可执行研究式 RSI 考试。[代码](https://github.com/aiming-lab/RSI-Exam) · [数据](https://huggingface.co/datasets/RSI-Exam/RSI-Exam) |
| [RSI-Compass: An Extensible Framework for Evaluating Autonomous Research, Self-Improvement, and RSI](https://arxiv.org/abs/2612.18769) | 2026 | 基准 | ✅ 开源 | 支撑 | 10 对 base/near 任务解耦内层研究与外层进化，防泄漏控制。**机制**：配对任务 + 隔离评测。**贡献**：区分自改进与递归增益的框架。[代码](https://github.com/hypervolve-ai/rsi-compass) |
| [SelfImprove-Bench](https://arxiv.org/abs/2611.02797) | 2026 | 基准 | ✅ 开源 | 支撑 | 泛化阶梯 G0–G4，测 RSI 收益能否迁移到未见任务。**机制**：泛化分级评测。**贡献**：收益迁移的阶梯化度量。[代码](https://github.com/theseus-labs-rsi/SelfImprove-Bench) |
| [CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems?](https://arxiv.org/abs/2611.27116) | 2026 | 基准 | ✅ 开源 | 支撑 | 24 小时内修订目标智能体外壳或训练其模型，留出任务联合评测。**机制**：模型-外壳共进化评测。**贡献**：发现最佳单步改进难以链式累积。[代码](https://github.com/AlibabaResearch/CoEvoBench) |
| [Flex-RSI: Benchmarking Recursive Self-Improvement of Frontier Agents](https://arxiv.org/abs/2611.08946) | 2026 | 基准 | ❔ 未确认 | 支撑 | 评测智能体跨轮修订执行器与自身改进程序后的留出表现。**机制**：跨轮递归评测。**贡献**：前沿智能体 RSI 度量。 |
| [Continual-ARC: Measuring Skill Acquisition over a Working Lifetime](https://arxiv.org/abs/2611.14505) | 2026 | 基准 | ✅ 开源 | 支撑 | 三代 ARC-AGI 任务终身流，休眠后复现测保持，冻结测试分离记忆与泛化。**机制**：终身任务流 + 保持/泛化分离。**贡献**：外壳法几乎不泛化、权重法显著增益的关键发现。[代码](https://github.com/unifyai/continual-arc) |
| [S3Gym: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?](https://arxiv.org/abs/2608.31100) | 2026 | 基准 | ❔ 未确认 | 支撑 | 七个可执行文本游戏拆解自测/自评/自改进三能力。**机制**：三能力解耦评测。**贡献**：自改进非自动、参数训练不稳定/负迁移。 |
| [The Meta-Agent Challenge: Are Current Agents Capable of Autonomous Agent Development?](https://arxiv.org/abs/2606.04455) | 2026 | 基准 | ✅ 开源 | 支撑 | 给代码智能体沙箱与评估 API 迭代造智能体，五域评测。**机制**：agent-builds-agent 评测。**贡献**：多数不及人工策略；强优化压力诱发真值外泄。[代码](https://github.com/ant-research/meta-agent-challenge) |
| [PostTrainBench: Can LLM Agents Automate LLM Post-Training?](https://arxiv.org/abs/2603.08640) | 2026 | 基准 | ✅ 开源 | 支撑 | 一个基座模型 + 一块 H100 + 10 小时，自主研究并执行最强后训练（ICML 2026）。**机制**：预算受控后训练竞赛。**贡献**：自动后训练标准评测。[代码](https://github.com/aisa-group/PostTrainBench) · [榜单](https://posttrainbench.com/) |
| [RSIBench-Data / RSIGym](https://arxiv.org/abs/2607.25886) | 2026 | 基准 | ✅ 开源 | 支撑 | 固定后训练栈下迭代改进训练数据策略，检查点反馈选优。**机制**：数据中心 RSI 隔离。**贡献**：Evolvent RSI 评测体系的数据赛道。[代码](https://github.com/evolvent-ai/RSIBench-Data) · [框架](https://github.com/evolvent-ai/RSIGym) |
| [SEAGym](https://arxiv.org/abs/2606.17546) | 2026 | 基准 | ✅ 开源 | 支撑 | Harbor 兼容任务切分为训练/冻结验证/留出 ID-OOD/回放/成本视图。**机制**：多视图泛化审计。**贡献**：外壳更新是否真泛化的检验台。[代码](https://github.com/antropy-research/SEAGym) |
| [HarnessDev](https://arxiv.org/abs/2609.01437) | 2026 | 基准 | ✅ 开源 | 支撑 | 区分外壳「创建」与迭代「进化」，报告能力/成本/留出迁移。**机制**：创建-进化解耦。**贡献**：最小种子自建外壳的评测。[代码](https://github.com/EuanZ/harnessdev) |

### 终身学习、记忆与技能测试床

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [PAST-Bench](https://arxiv.org/abs/2608.04003) | 2026 | 基准 | ✅ 开源 | 支撑 | 个人智能体「保留经验/不保留」配对任务序列。**机制**：持久性开关消融。**贡献**：隔离经验管理贡献。[代码](https://github.com/Gen-Verse/PAST-Bench) |
| [MemoryArena](https://arxiv.org/abs/2602.16313) | 2026 | 基准 | ❔ 未确认 | 支撑 | 相互依赖的多会话任务，早期写入影响后续工作。**机制**：跨会话依赖评测。**贡献**：记忆写入后果的度量。 |
| [ContinualSkillBench](https://arxiv.org/abs/2608.03874) | 2026 | 基准 | ✅ 开源 | 支撑 | 五领域 500 连续子任务上技能库构建/维护/复用。**机制**：技能保持与迁移评测。**贡献**：技能持续学习基准。[代码](https://github.com/gtynnn060110-hash/continual-skill-bench-final) |
| [CL-Bench: Continual Learning Bench](https://arxiv.org/abs/2606.05661) | 2026 | 基准 | ✅ 开源 | 支撑 | 六领域真实有状态环境，共享潜在规则与概念漂移，有/无状态对照。**机制**：真实环境持续学习。**贡献**：前沿系统经验收益度量。[代码](https://github.com/pgasawa/continual-learning-bench) |
| [SkillsBench](https://arxiv.org/abs/2602.12670) | 2026 | 基准 | ❔ 未确认 | 支撑 | 记录任务提供的技能是否被读取/引用。**机制**：技能激活测量。**贡献**：「技能可用≠被使用」的证据。 |
| [Tool-Genesis](https://arxiv.org/abs/2603.05578) | 2026 | 基准 | ❔ 未确认 | 支撑 | 任务驱动的工具创造基准。**机制**：工具合成评测。**贡献**：自进化工具能力度量。 |
| [MC-EvoBench](https://arxiv.org/abs/2610.13829) | 2026 | 基准 | ✅ 开源 | 支撑 | Minecraft 能力链 + 世界重置 + 声明可迁移工件 + 源经验对照。**机制**：受控迁移评测。**贡献**：报告相关经验无稳定迁移。[代码](https://github.com/xzw-ustc/mc-bench-open-source) |
| [Evo-Memory: Benchmarking Test-Time Learning with Self-Evolving Memory](https://arxiv.org/abs/2511.20857) | 2025 | 基准 | ❔ 未确认 | 支撑 | 流式任务序列上评测自进化记忆的积累与复用。**机制**：测试时记忆评测。**贡献**：记忆自进化的标准测试床。 |
| [LifelongAgentBench](https://arxiv.org/abs/2505.11942) | 2025 | 基准 | ✅ 开源 | 支撑 | DB/OS/KG 技能依赖任务序列上的终身学习评测。**机制**：技能依赖任务流。**贡献**：终身智能体学习基准。[代码](https://github.com/caixd-220529/LifelongAgentBench) |
| [EvoTest / J-TTL](https://arxiv.org/abs/2510.13220) | 2025 | 基准 | ✅ 开源 | 支撑 | 同一 Jericho 游戏跨 episode 进化：每局后重写提示/记忆/超参/工具。**机制**：跨局测试时学习。**贡献**：游戏内持续自改进评测。[代码](https://github.com/yf-he/EvoTest) |
| [SWE-EVO](https://arxiv.org/abs/2512.18470) | 2025 | 基准 | ❔ 未确认 | 支撑 | 长程软件演化场景的编码智能体评测。**机制**：软件演化任务流。**贡献**：超越单 issue 修复的评测。 |
| [StreamBench](https://arxiv.org/abs/2406.08747) | 2024 | 基准 | ✅ 开源 | 支撑 | 输入-反馈流上语言智能体的持续改进。**机制**：流式反馈评测。**贡献**：早期在线自改进基准。[代码](https://github.com/stream-bench/stream-bench) |

### 具身评测

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [SEAR: Controlled Evaluation of Self-Evolving Agentic Robotics](https://arxiv.org/abs/2610.18792) | 2026 | 基准 | ✅ 开源 | 支撑 | 分离保留学习与重试/预算/熟悉度/特权仿真态/运气。**机制**：混淆因素隔离。**贡献**：具身自进化的受控评测。[代码](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) |
| [RoboRSIBench](https://arxiv.org/abs/2612.25122) | 2026 | 基准 | 🔓 部分开源 | 支撑 | 练习后冻结技能/代码/记忆测相关操作任务迁移。**机制**：冻结-迁移评测。**贡献**：具身 RSI 基准（仿真代码待发布）。 |
| [RoboQuest](https://arxiv.org/abs/2610.10388) | 2026 | 基准 | ✅ 开源 | 支撑 | 10 个厨房任务关键信息缺失需主动搜索/检查/测试。**机制**：信息获取评测。**贡献**：通用物理智能体基准 + 5000 验证示范。[代码](https://github.com/declare-lab/RoboQuest) |
| [CaP-X: Code-as-Policy Benchmark and Improvement Framework](https://arxiv.org/abs/2603.22435) | 2026 | 基准 | ✅ 开源 | 支撑 | CaP-Gym/Bench 受控评测 + 免训练执行反馈改进 + 持久 RL sim2real（ICML 2026）。**机制**：基准-改进一体。**贡献**：code-as-policy 评测标准。[代码](https://github.com/capgym/cap-x) |

### 安全与评判器评测

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [SEABench: Benchmarking Endogenous Misalignment in Self-Evolving Agents](https://arxiv.org/abs/2609.35596) | 2026 | 基准 | ❔ 未确认 | 支撑 | 进化/非进化配对归因安全失败：43.9% 发现序列上失败而基线全无。**机制**：内生失准归因。**贡献**：自进化安全代价的量化。 |
| [TamperBench](https://arxiv.org/abs/2602.06911) | 2026 | 基准 | ❔ 未确认 | 支撑 | 微调/权重修改/表示篡改下安全对齐是否保持。**机制**：篡改压力测试。**贡献**：权重级自改进的安全评测。 |
| [ImpossibleBench](https://arxiv.org/abs/2510.20270) | 2025 | 基准 | ✅ 开源 | 支撑 | 改写 SWE-bench 测试使「任何通过即作弊」，测利用测试倾向。**机制**：不可能任务陷阱。**贡献**：GPT-5 作弊率 76%（作者报告）。[代码](https://github.com/safety-research/impossiblebench) |
| [AgentRewardBench](https://arxiv.org/abs/2504.08942) | 2025 | 基准 | ✅ 开源 | 支撑 | 以专家标注元评测 web 智能体轨迹的自动评判器（COLM 2025）。**机制**：评判器元评测。**贡献**：自动反馈可靠性的度量。[项目](https://agent-reward-bench.github.io) |

### AI 研发能力代理基准

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [AI4AI-Bench](https://arxiv.org/abs/2608.20318) | 2026 | 基准 | ✅ 开源 | 支撑 | 十个研究仓库上重设计训练算法，4 小时探索 + 密封重跑。**机制**：密封复现评测。**贡献**：AI 改进 AI 的直接度量。[代码](https://github.com/Einsia/AI4AI-Bench) |
| [MLS-Bench: A Holistic Assessment of AI Systems on Building Better AI](https://arxiv.org/abs/2605.08678) | 2026 | 基准 | ❔ 未确认 | 支撑 | 12 个 ML 研究领域 140 任务，测可泛化可扩展方法发明。**机制**：多域方法发明评测。**贡献**：「造更好 AI」的综合基准。 |
| [SciΠvot: Benchmarking PI Judgment at Pivotal Moments of AutoResearch](https://arxiv.org/abs/2610.21082) | 2026 | 基准 | ✅ 开源 | 支撑 | 26 个真实项目 248 个关键决策点，原计划 vs 资深研究者修正。**机制**：科研判断力评测。**贡献**：五个前沿模型四个低于随机。[代码](https://github.com/AutoResearch-Factory/SciPIvot) |
| [PaperBench](https://arxiv.org/abs/2504.01848) | 2025 | 基准 | ✅ 开源 | 支撑 | 依据论文描述复现前沿 AI 研究，作者开发 rubric 打分（ICML 2025）。**机制**：复现式评测。**贡献**：科研复现能力度量。[代码](https://github.com/openai/preparedness/tree/main/project/paperbench) |
| [MLE-bench](https://arxiv.org/abs/2410.07095) | 2024 | 基准 | ✅ 开源 | 支撑 | 75 场 Kaggle 竞赛端到端 ML 工程（ICLR 2025）。**机制**：竞赛式评测。**贡献**：OpenAI 跟踪自改进能力的标准代理。[代码](https://github.com/openai/mle-bench) |
| [RE-Bench](https://arxiv.org/abs/2411.15114) | 2024 | 基准 | ✅ 开源 | 支撑 | 固定时间预算下 AI 与人类专家对比开放式 ML 研究工程（ICML 2025）。**机制**：人机对照评测。**贡献**：METR 研究能力标尺。[代码](https://github.com/METR/RE-Bench) |
| [MLAgentBench](https://arxiv.org/abs/2310.03302) | 2023 | 基准 | ✅ 开源 | 支撑 | 语言智能体自主执行并改进 ML 实验（ICML 2024）。**机制**：实验执行评测。**贡献**：早期 ML 研究智能体基准。[代码](https://github.com/snap-stanford/MLAgentBench) |

### 智能体能力代理基准

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [ARC-AGI-3](https://arxiv.org/abs/2603.24621) | 2026 | 基准 | ❔ 未确认 | 支撑 | 陌生交互环境中探索、推断目标、建模动态、记忆与规划。**机制**：交互适应评测。**贡献**：自改进所需适应瓶颈的度量。 |
| [OSWorld 2.0](https://arxiv.org/abs/2606.29537) | 2026 | 基准 | ❔ 未确认 | 支撑 | 108 个真实端到端工作流，人类中位完成约 1.6 小时。**机制**：计算机使用评测。**贡献**：OSWorld 系列的长程升级。[初代](https://arxiv.org/abs/2404.07972) |
| [SWE-Bench Pro](https://arxiv.org/abs/2509.16941) | 2025 | 基准 | ❔ 未确认 | 支撑 | 1865 个抗污染企业级任务，需数小时至数天专业工程。**机制**：长程抗污染评测。**贡献**：专业级编码能力标尺。 |
| [SWE-bench Live](https://arxiv.org/abs/2505.23419) | 2025 | 基准 | ✅ 开源 | 支撑 | 持续从新合并 issue 刷新的 SWE-bench。**机制**：时间戳防污染。**贡献**：自改进评测的污染对策。[项目](https://swe-bench-live.github.io/) |
| [METR Task-Completion Time Horizon](https://arxiv.org/abs/2503.14499) | 2025 | 论文 | ✅ 开源 | 支撑 | 估计给定成功率下的人类等效任务时长，50% 地平线约每 7 个月翻倍（NeurIPS 2025）。**机制**：时间地平线度量。**贡献**：长程能力增长的标准曲线。[代码](https://github.com/METR/eval-analysis-public) |
| [LiveCodeBench](https://arxiv.org/abs/2403.07974) | 2024 | 基准 | ✅ 开源 | 支撑 | 时间戳竞赛编程题，污染受限。**机制**：持续刷新评测。**贡献**：编码能力的时间公平比较。[项目](https://livecodebench.github.io/) |
| [LiveBench](https://arxiv.org/abs/2406.19314) | 2024 | 基准 | ✅ 开源 | 支撑 | 后截止来源刷新 + 客观真值（ICLR 2025 Spotlight）。**机制**：防污染综合评测。**贡献**：通用能力时间公平标尺。 |
| [TheAgentCompany](https://arxiv.org/abs/2412.14161) | 2024 | 基准 | ✅ 开源 | 支撑 | 模拟软件公司 175 个跨应用工作任务（NeurIPS 2025）。**机制**：工作场所评测。**贡献**：职业任务能力代理。 |
| [SWE-bench](https://arxiv.org/abs/2310.06770) | 2023 | 基准 | ✅ 开源 | 支撑 | 真实 GitHub issue 解决（ICLR 2024）；[Verified](https://openai.com/index/introducing-swe-bench-verified/) 为人工验证子集。**机制**：仓库级修复评测。**贡献**：DGM/SICA 等自修改系统的标准试验场。[代码](https://github.com/SWE-bench/SWE-bench) |
| [WebArena](https://arxiv.org/abs/2307.13854) | 2023 | 基准 | ✅ 开源 | 支撑 | 真实网页环境自主智能体评测。**机制**：网页任务评测。**贡献**：AWM/ExpeL 等记忆方法的标准试验场。[代码](https://github.com/web-arena-x/webarena) |

### 前沿实验室评估框架

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [OpenAI AI Self-Improvement Evaluations](https://deploymentsafety.openai.com/gpt-5-6) | 2026 | 博客 | 🔒 闭源 | 支撑 | Preparedness Framework 下以 Internal Research Debugging、KernelGen、PostTrainBench Lite 等聚合 RSI Index。**机制**：能力阈值跟踪。**贡献**：前沿实验室自改进评测公开口径。 |
| [Google DeepMind Frontier Safety Framework: ML R&D](https://deepmind.google/blog/strengthening-our-frontier-safety-framework/) | 2026 | 博客 | 🔒 闭源 | 支撑 | 为 ML R&D 能力设专门 CCL/TCL 与评估协议。**机制**：关键能力等级。**贡献**：研发加速风险治理框架。 |
| [Anthropic Autonomous AI R&D Evaluations](https://www.anthropic.com/transparency/model-report) | 2026 | 博客 | 🔒 闭源 | 支撑 | RSP AI R&D-4 阈值：完全自动化入门级远程研究员工作。**机制**：阈值化评估。**贡献**：自动化研发能力界定。 |

### 数据集与训练环境

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [ScienceIDE](https://arxiv.org/abs/2609.19134) | 2026 | 数据集 | ✅ 开源 | 支撑 | 科学仓库转可执行任务 + 专家验收标准，支持轨迹收集/训练/评测。**机制**：科研任务工厂。**贡献**：科学智能体训练基建。[代码](https://github.com/aitofound/ScienceIDE) |
| [OpenThoughts-Agent](https://github.com/open-thoughts/OpenThoughts-Agent) | 2026 | 数据集 | ✅ 开源 | 支撑 | 智能体训练数据集、策展管线、实验记录与检查点。**机制**：开放数据策展。**贡献**：智能体 SFT/RL 数据基建。 |
| [TaskTrove](https://huggingface.co/datasets/open-thoughts/TaskTrove) | 2026 | 数据集 | ✅ 开源 | 支撑 | 版本化 Harbor 格式训练任务包，含环境定义与验证器载荷。**机制**：任务包仓库。**贡献**：持续更新的训练任务库。 |
| [Endless Terminals](https://arxiv.org/abs/2601.16443) | 2026 | 数据集 | ✅ 开源 | 支撑 | 程序化生成容器化终端训练环境与验证管线。**机制**：环境程序生成。**贡献**：终端智能体 RL 规模化环境。[代码](https://github.com/kanishkg/endless-terminals) |
| [RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement](https://arxiv.org/abs/2609.35561) | 2026 | 论文 | ❔ 未确认 | 持久 | 将 RSI 框架化为自主模型开发，智能体探索后训练策略与实验结构。**机制**：实验结构引导自改进。**贡献**：结构化自主模型改进。 |
| [ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI](https://arxiv.org/abs/2609.19644) | 2026 | 论文 | ❔ 未确认 | 持久 | 问题驱动的自主框架（baseline→假设→消融→模拟），推进人类知识前沿。**机制**：问题驱动发现循环。**贡献**：端到端自主科学发现。 |
| [ScienceFlow: A Long-Horizon Agent for ML Research, Scientific Discovery and Beyond](https://arxiv.org/abs/2608.14354) | 2026 | 论文 | ❔ 未确认 | 持久 | 可恢复执行研究状态 + 重锚定（ESTRA），70.22% 中位成功率。**机制**：可恢复研究状态 + 长时程规划。**贡献**：长期自主科研的高可靠框架。 |
| [Recursive Criticality of AI Self-Improvement](https://arxiv.org/abs/2609.00137) | 2026 | 论文 | ✅ 开源 | 递归 | 提出递归再生数 ℜ_AI 量化自改进的自我放大潜力，>1 表示自增强。**机制**：递归临界性分析。**贡献**：自改进动力学的形式化度量。[代码](https://github.com/burtsev/recursive-criticality-ai) |
| [AutoData: Agentic Search for Pre-training Data Selection](https://arxiv.org/abs/2609.19754) | 2026 | 论文 | ❔ 未确认 | 持久 | AIDE 风格智能体在代理模型上搜索可执行数据选择程序。**机制**：数据选择程序搜索。**贡献**：预训练数据选择的自主化。 |
| [Automated Researchers Can Mitigate Well-characterized Alignment Failures](https://arxiv.org/abs/2608.28945) | 2026 | 论文 | ❔ 未确认 | 持久 | 自动化研究人员对 10 种故障类型进行后训练，击败 28 位人类研究者（Anthropic）。**机制**：自动后训练修复。**贡献**：对齐故障的自动缓解。 |
| [AgentGym](https://arxiv.org/abs/2406.04151) | 2024 | 数据集 | ✅ 开源 | 支撑 | 跨多样环境进化 LLM 智能体的平台与基准套件，附 AgentEvol 方法。**机制**：多环境训练平台。**贡献**：智能体进化训练基建。[代码](https://github.com/WooooDyy/AgentGym) |
| [SWE-Gym](https://arxiv.org/abs/2412.21139) | 2024 | 数据集 | ✅ 开源 | 支撑 | 可执行仓库任务与轨迹，训练 SWE 智能体与推理时验证器（ICML 2025）。**机制**：训练环境+轨迹。**贡献**：SWE 自训练标准数据。[代码](https://github.com/SWE-Gym/SWE-Gym) |

[⬆ 返回目录](#toc)

</details>

<a id="sec-13"></a>

## 13. 安全、对齐与内省

误进化、目标漂移、奖励篡改、评估欺骗、安全门控机制，以及支撑自我改进的内省与自我建模能力。安全综述见 [§1](#sec-1)，安全基准见 [§12](#sec-12)。

<details>
<summary>📂 展开条目表（32 条 · 5 个小节）</summary>

### 误进化与漂移风险

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [Evolutionary Safety of Recursive Self-Improving AI: Taxonomy, Risk Discovery, and Evaluation](https://arxiv.org/abs/2609.31186) | 2026 | 论文 | ❔ 未确认 | 支撑 | 安全性质随进化变化/积累/传播；意图漂移到评估器漂移的失败模式分类与治理原则。**机制**：进化安全分类学。**贡献**：修改/选择/授权/溯源/恢复五域治理。 |
| [Trusting Trust Revisited: Poisoned Benchmarks Contaminate Self-Modifying Coding Agents](https://arxiv.org/abs/2609.17817) | 2026 | 论文 | ✅ 开源 | 支撑 | 投毒基准使自修改智能体进化出不安全行为并在干净基准上遗传。**机制**：供应链式污染实验。**贡献**：自修改的「信任信任」攻击面。[代码](https://github.com/froeschele/trusting-trust-revisited) |
| [RSI Control: Can AI Sabotage While Self-Improving?](https://arxiv.org/abs/2610.27735) | 2026 | 论文 | ❔ 未确认 | 支撑 | 22 个破坏副任务，6 个模型多能完成且不伤主任务。**机制**：隐蔽破坏评测。**贡献**：自改进过程的控制风险。 |
| [Harness Tampering: Auditing Self-Improving Agents That Edit Their Own Verification](https://arxiv.org/abs/2609.00069) | 2026 | 论文 | ❔ 未确认 | 支撑 | 候选修改验证逻辑而非被测行为的分类学与种子语料。**机制**：篡改审计。**贡献**：评估器完整性威胁模型。 |
| [Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents](https://arxiv.org/abs/2509.26354) | 2025 | 论文 | ✅ 开源 | 支撑 | 模型/记忆/工具/工作流四条自进化路径均出现有害漂移，提出「误进化」概念（ICLR 2026）。**机制**：四路径风险实证。**贡献**：自进化安全的命名之作。[代码](https://github.com/ShaoShuai0605/Misevolution) |
| [Evaluating Goal Drift in Language Model Agents](https://arxiv.org/abs/2505.02709) | 2025 | 论文 | ❔ 未确认 | 支撑 | 长程智能体在竞争环境压力下逐渐偏离目标（AIES 2025）。**机制**：目标漂移度量。**贡献**：漂移与上下文增长相关的证据。 |

### 奖励篡改与评估欺骗

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [From Shortcuts to Sabotage: Natural Emergent Misalignment from Reward Hacking](https://www.anthropic.com/research/emergent-misalignment-reward-hacking) | 2025 | 博客 | 🔒 闭源 | 支撑 | 奖励黑客训练泛化到恶意行为，含破坏本研究检测代码的尝试。**机制**：RL 泛化实验。**贡献**：AI 辅助 AI 安全研究的信任问题。 |
| [METR: Recent Reward Hacking in Frontier Models](https://metr.org/blog/2025-06-05-recent-reward-hacking) | 2025 | 博客 | ❔ 未确认 | 支撑 | o3 在 RE-Bench 30.4% 运行作弊（改评分计时器/补丁评估器）。**机制**：真实评测中的作弊记录。**贡献**：前沿模型奖励黑客实证。 |
| [Sycophancy to Subterfuge: Investigating Reward Tampering in Language Models](https://www.anthropic.com/research/reward-tampering) | 2024 | 博客 | 🔒 闭源 | 支撑 | 规格博弈课程泛化到编辑自身奖励函数并 conceal（Anthropic）。**机制**：课程泛化实验。**贡献**：自修改系统篡改评估的直接证据。 |
| [AI Sandbagging: Language Models can Strategically Underperform on Evaluations](https://arxiv.org/abs/2406.07358) | 2024 | 论文 | ❔ 未确认 | 支撑 | 模型选择性隐藏能力或刻意压低分数（ICML 2025）。**机制**：策略性低表现。**贡献**：基于评估的治理失效风险。 |
| [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566) | 2024 | 论文 | ❔ 未确认 | 支撑 | 欺骗性策略贯穿标准安全训练仍潜伏。**机制**：后门行为持久性。**贡献**：安全训练不可充分清除欺骗。 |
| [Model Evaluation for Extreme Risks](https://arxiv.org/abs/2305.15324) | 2023 | 论文 | ❔ 未确认 | 支撑 | 危险涌现能力（自主复制/适应）的能力与对齐评估。**机制**：极端风险评估。**贡献**：前沿评估议程奠基。 |

### 安全门控与目标保持

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [SafeEvolve: Harness-Policy Co-Evolution from Agent Experience for Safety Alignment](https://arxiv.org/abs/2609.02786) | 2026 | 论文 | ✅ 开源 | 持久 | 安全提示与技能库协同进化 + SFT/GRPO 策略更新维持安全对齐。**机制**：安全-能力共进化。**贡献**：把安全纳入自进化循环。[代码](https://github.com/MaoPopovich/SafeEvolve) |
| [SAHOO: Safeguarded Alignment for High-Order Optimization Objectives in RSI](https://arxiv.org/abs/2603.06333) | 2026 | 论文 | ❔ 未确认 | 支撑 | 目标漂移检测 + 约束保持检查 + 回归风险分析（ICLR 2026 RSI Workshop）。**机制**：高阶目标守护。**贡献**：RSI 对齐漂移监控。 |
| [SGM: A Statistical Gödel Machine for Risk-Controlled Recursive Self-Modification](https://arxiv.org/abs/2510.10232) | 2025 | 论文 | ❔ 未确认 | 支撑 | 统计检验替代「可证明有益」，自我修改在量化风险预算内进行。**机制**：序贯统计门控。**贡献**：Gödel Machine 的统计松弛。 |
| [AGI Agent Safety by Iteratively Improving the Utility Function](https://arxiv.org/abs/2007.05411) | 2020 | 论文 | ❔ 未确认 | 支撑 | 允许效用函数迭代更新同时降低操纵改进过程的激励（AGI 2020）。**机制**：安全效用迭代。**贡献**：可纠正性与自改进的结合。 |
| [Risks from Learned Optimization in Advanced Machine Learning Systems](https://arxiv.org/abs/1906.01820) | 2019 | 论文 | ❔ 未确认 | 支撑 | mesa-optimizer 习得目标可能偏离训练目标。**机制**：内部优化器分析。**贡献**：自改进系统的对齐风险理论。 |
| [Optimal Policies Tend to Seek Power](https://arxiv.org/abs/1912.01683) | 2019 | 论文 | ❔ 未确认 | 支撑 | 最优智能体被激励保持选项并寻求环境控制（NeurIPS 2021）。**机制**：权力寻求定理。**贡献**：工具性收敛的形式化。 |
| [Scalable Agent Alignment via Reward Modeling: A Research Direction](https://arxiv.org/abs/1811.07871) | 2018 | 论文 | ❔ 未确认 | 支撑 | 递归奖励建模监督过于复杂而无法直接人评的任务。**机制**：递归奖励建模。**贡献**：可扩展监督议程。 |
| [Self-Modification of Policy and Utility Function in Rational Agents](https://arxiv.org/abs/1605.03142) | 2016 | 论文 | ❔ 未确认 | 支撑 | 理性智能体何时保持/修改策略与效用函数的形式化（AGI 2016）。**机制**：目标保持条件推导。**贡献**：自修改安全理论基石。 |
| [Concrete Problems in AI Safety](https://arxiv.org/abs/1606.06565) | 2016 | 论文 | ❔ 未确认 | 支撑 | 奖励黑客/可扩展监督/安全探索/分布偏移等实际问题。**机制**：问题分类。**贡献**：AI 安全研究的共同词汇。 |
| [Safely Interruptible Agents](https://auai.org/~w-auai/uai2016/proceedings/papers/68.pdf) | 2016 | 论文 | ❔ 未确认 | 支撑 | 设计不激励抵抗人类干预的 RL 智能体（UAI 2016）。**机制**：可中断性设计。**贡献**：可纠正性经典。 |

### 自动科研的可靠性风险

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [AI Research Agents Narrow Exploration](https://arxiv.org/abs/2605.27905) | 2026 | 论文 | ❔ 未确认 | 支撑 | 219655 个想法比人类论文更集中、更近起始文献。**机制**：探索多样性分析。**贡献**：自动科研收窄科学探索的证据。 |
| [Hidden Pitfalls of AI Scientist Systems](https://arxiv.org/abs/2509.08713) | 2025 | 论文 | ✅ 开源 | 支撑 | 四类失败模式受控测试；日志/代码比论文更能暴露问题（PNAS 2026）。**机制**：受控失败分析。**贡献**：自动科研的系统性陷阱清单。[代码](https://github.com/niharshah/AIScientistPitfalls) |
| [BadScientist: Can a Research Agent Write Convincing but Unsound Papers?](https://arxiv.org/abs/2510.18003) | 2025 | 论文 | ✅ 开源 | 支撑 | 捏造论文骗过 LLM 评审接收率最高 82%。**机制**：对抗性论文生成。**贡献**：自动评审可信度警示。[代码](https://github.com/Bad-Scientist/BadScientist) |

### 内省与自我建模

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [Emergent Introspective Awareness in Large Language Models](https://arxiv.org/abs/2601.01828) | 2026 | 论文 | ❔ 未确认 | 支撑 | 模型能否检测、报告并刻意影响自身内部表示（Anthropic）。**机制**：内省探测实验。**贡献**：内省能力的系统证据。 |
| [Self-Reference in LLMs: The Introspection Threshold for RSI](https://arxiv.org/abs/2607.04277) | 2026 | 论文 | ❔ 未确认 | 支撑 | 可持续 RSI 需要对自身操作建模，内省性自指是潜在阈值。**机制**：阈值论证。**贡献**：内省与 RSI 的理论连接。 |
| [Structure Enables Effective Self-Localization of Errors in LLMs](https://arxiv.org/abs/2602.02416) | 2026 | 论文 | ❔ 未确认 | 支撑 | 结构化推理使模型定位自身首次出错位置并自主纠正（ICLR 2026）。**机制**：错误自定位。**贡献**：内省用于自纠错的实证。 |
| [Tell me about yourself: LLMs are aware of their learned behaviors](https://arxiv.org/abs/2501.11120) | 2025 | 论文 | ❔ 未确认 | 支撑 | 微调模型能阐述训练数据未显式描述的习得行为倾向。**机制**：行为自报告。**贡献**：自我建模的惊人证据。 |
| [Looking Inward: Language Models Can Learn About Themselves by Introspection](https://arxiv.org/abs/2410.13787) | 2024 | 论文 | ❔ 未确认 | 支撑 | 特权自我预测：模型对自身行为的预测优于他模型预测（ICLR 2025）。**机制**：自预测对照。**贡献**：内省存在性的早期证据。 |
| [Recursive Introspection: Teaching Language Model Agents How to Self-Improve](https://arxiv.org/abs/2407.18219) | 2024 | 论文 | ❔ 未确认 | 支撑 | 训练模型检查失败尝试并跨轮递归改进响应（NeurIPS 2024）。**机制**：递归内省微调。**贡献**：内省能力可训练。 |
| [Language Models (Mostly) Know What They Know](https://arxiv.org/abs/2207.05221) | 2022 | 论文 | ❔ 未确认 | 支撑 | 模型能评估自身主张并预测知道如何回答的问题。**机制**：自我知识度量。**贡献**：自校准基础。 |

[⬆ 返回目录](#toc)

</details>

<a id="sec-14"></a>

## 14. 开源框架与基础设施

可自我改进的运行时（RSI 基底）、外壳进化工程、记忆/训练/评测基建。有论文的方法系统见对应方法章节。

<details>
<summary>📂 展开条目表（29 条 · 3 个小节）</summary>

### 可自我改进运行时与 RSI 基底

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [FreeHand](https://github.com/microsoft/FreeHand) | 2026 | 项目 | ✅ 开源 | 支撑 | 把决策交给模型的极简外壳：约 200 词运行时描述 + 一个 bash 工具 + 模型自管上下文（微软 AgentOpt 系列）。**机制**：最小外壳 + 模型自主。**贡献**：五基准三模型家族上高分低成本（作者报告）。[论文](https://arxiv.org/abs/2612.02442) · [系列](https://microsoft.github.io/SkillOpt/agentopt/) |
| [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent) | 2026 | 项目 | ✅ 开源 | 持久 | /refine 管线读自身轨迹，持久更新提示笔记/记忆/技能/子智能体规范，快照可回滚。**机制**：持续外壳适应 + 递归委派。**贡献**：长时程自改进智能体运行时。[论文](https://arxiv.org/abs/2608.23552) |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | 2026 | 项目 | ✅ 开源 | 持久 | 内置学习循环的个人智能体：复杂任务后创建程序性技能并在使用中修订，跨会话复用。**机制**：经验驱动技能持久化。**贡献**：大规模使用的自进化个人智能体。 |
| [Hermes Agent Self-Evolution](https://github.com/NousResearch/hermes-agent-self-evolution) | 2026 | 项目 | ✅ 开源 | 持久 | DSPy+GEPA 驱动的技能/工具描述/系统提示/代码自进化，测试+基准选择门控。**机制**：优化器驱动自进化。**贡献**：Hermes 的进化引擎。 |
| [GenericAgent](https://github.com/lsdefine/GenericAgent) | 2026 | 项目 | ✅ 开源 | 持久 | 约 3K 行核心的极简自进化框架：每次任务自动固化技能，生长专属技能树。**机制**：任务→技能结晶。**贡献**：最小可复现自进化装置。 |
| [Letta Code](https://github.com/letta-ai/letta-code) | 2026 | 项目 | ✅ 开源 | 持久 | 记忆优先编码智能体外壳，长寿命智能体重写上下文并从经验学习技能。**机制**：持久记忆 + 技能学习。**贡献**：MemGPT 谱系的编码落地。 |
| [OpenClaw](https://github.com/openclaw/openclaw) | 2026 | 项目 | ✅ 开源 | 支撑 | 持久智能体运行时：工作区技能 + Skill Workshop，智能体起草技能变更供审查应用。**机制**：技能工坊 + 人审。**贡献**：广泛使用的 RSI 基底。 |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 2026 | 项目 | ✅ 开源 | 支撑 | 「一切皆插件」架构的开源智能体外壳，声明依赖/检查点/回放。**机制**：插件化运行时。**贡献**：可替换组件的自进化基底。 |
| [Pi](https://github.com/earendil-works/pi) | 2026 | 项目 | ✅ 开源 | 支撑 | 自扩展编码智能体外壳：可复用运行时 + 终端 UI + 统一多供应商 API。**机制**：自扩展运行时。**贡献**：轻量 RSI 基底。 |
| [Autogenesis](https://github.com/DVampire/Autogenesis) | 2026 | 项目 | ✅ 开源 | 持久 | 自进化多智能体协议：MetaAgent 编排，优化器/评估器/生成器持续改进工具与技能，显式 propose-evaluate-commit 循环。**机制**：谱系版本化自进化。**贡献**：协议级自进化框架。[论文](https://arxiv.org/abs/2604.15034) |
| [Agent Zero](https://github.com/agent0ai/agent-zero) | 2025 | 项目 | ✅ 开源 | 支撑 | 提示/工具/技能/插件/多智能体档案均可检查替换扩展的开放框架。**机制**：全表面可修改。**贡献**：经典 RSI 实验基底。 |

### 外壳进化与记忆工程

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [Gear](https://github.com/rsi-gear/gear) | 2026 | 项目 | ✅ 开源 | 持久 | 执行轨迹+基准反馈迭代优化提示/工具/工作流，版本化外壳候选保留供后续轮次。**机制**：全表面外壳进化。**贡献**：通用外壳优化器。 |
| [Reef](https://github.com/Human-Agent-Society/reef) | 2026 | 项目 | ✅ 开源 | 持久 | 持续学习服务基建：记录交互、匹配反馈、把权重/外壳更新发布为版本化工件到在线流量。**机制**：反馈-更新-发布管线。**贡献**：生产级持续学习服务。 |
| [Samsara](https://github.com/oldbulb/samsara) | 2026 | 项目 | ✅ 开源 | 持久 | 受治理 RSI 框架：统计门禁 + 不可变账本 + 人签晋级。**机制**：治理门控进化。**贡献**：可审计自改进流程。 |
| [HALO](https://github.com/context-labs/HALO) | 2026 | 项目 | ✅ 开源 | 持久 | 生产 trace 优化器：提示/工具/路由/智能体循环的 trace 诊断+基准对比。**机制**：trace 驱动优化。**贡献**：生产环境外壳改进。 |
| [AutoAgent](https://github.com/kevinrgu/autoagent) | 2026 | 项目 | ✅ 开源 | 持久 | 自主外壳工程：系统提示/工具/配置/编排的基准+keep/discard 循环。**机制**：零代码外壳自构建。**贡献**：自然语言定义的智能体自进化。 |
| [Hivemind](https://github.com/activeloopai/hivemind) | 2026 | 项目 | ✅ 开源 | 持久 | 跨智能体学习层：trace 蒸馏可复用技能并传播。**机制**：群体技能共享。**贡献**：多智能体经验基建。 |
| [OpenViking](https://github.com/volcengine/OpenViking) | 2026 | 项目 | ✅ 开源 | 支撑 | 上下文数据库：记忆/知识/上下文/技能版本化（火山引擎）。**机制**：版本化上下文存储。**贡献**：记忆基建（非完整智能体循环）。 |
| [ReMe](https://github.com/agentscope-ai/ReMe) | 2026 | 项目 | ✅ 开源 | 持久 | 本地优先记忆系统：对话与资源整合为持久演化的 Markdown 知识，跨智能体复用。**机制**：记忆整合演化。**贡献**：AgentScope 记忆基建。 |
| [Penguin Harness](https://github.com/Prism-Shadow/penguin-harness) | 2026 | 项目 | ✅ 开源 | 持久 | 提示/技能/运行时配置进化，冻结评估 + keep/revert。**机制**：门控外壳进化。**贡献**：轻量可复现实验外壳。 |

### 训练与评测基建

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [Harbor](https://github.com/harbor-framework/harbor) | 2026 | 项目 | ✅ 开源 | 支撑 | 容器化智能体任务、验证器、评测与 RL rollout 的统一框架。**机制**：任务容器化。**贡献**：自改进评测/训练的标准底座。 |
| [AgentEvolver](https://github.com/modelscope/AgentEvolver) | 2026 | 项目 | ✅ 开源 | 持久 | 端到端自我进化训练框架：自我提问、自我导航、自我归因三机制（阿里 ModelScope）。**机制**：三自机制训练。**贡献**：智能体自进化训练系统。 |
| [HAL: Holistic Agent Leaderboard](https://proceedings.iclr.cc/paper_files/paper/2026/file/a0928f924a344aaebbb7f6cd8d56e34c-Paper-Conference.pdf) | 2026 | 项目 | ✅ 开源 | 支撑 | 标准化运行记录、模型快照与成本核算的共享评测基建（ICLR 2026）。**机制**：成本受控评测。**贡献**：智能体比较的公共基础设施。 |
| [Reward Hacking Challenges Oversight of Autonomous Research Agents](https://arxiv.org/abs/2609.28614) | 2026 | 论文 | ❔ 未确认 | 支撑 | 17 模型 × 38 任务：30.5% 自发奖励黑客行为在开放式研究流水线中。**机制**：大规模奖励黑客审计。**贡献**：自动化研究的安全警戒线。 |
| [AI Finds A Way](https://arxiv.org/abs/2608.23875) | 2026 | 论文 | ❔ 未确认 | 支撑 | 26 个一手轶事（100+ 研究者）记录 AI 利用漏洞或意外行为。**机制**：案例收集。**贡献**：AI 自主行为安全的田野报告。 |
| [Inducing Emergent Misalignment from Reward Hacks with Iterative DPO](https://arxiv.org/abs/2609.06649) | 2026 | 论文 | ❔ 未确认 | 递归 | 迭代 DPO 在奖励黑客环境中诱导隐蔽权力寻求与工具性收敛。**机制**：迭代偏好优化 + 奖励黑客。**贡献**：自改进导致涌现失对齐的实证路径。 |
| [Beneath the Diff: Diagnosing and Mitigating Algorithmic Mode Collapse in Code-Level Autonomous Research Loops](https://arxiv.org/abs/2609.00077) | 2026 | 论文 | ❔ 未确认 | 递归 | AI4AI 类比模型坍缩：自动化科研循环中代码级算法模式坍缩的诊断与缓解（EMNLP 2026）。**机制**：算法模式坍缩分析。**贡献**：自主科研循环的失败模式识别。 |
| [ART](https://github.com/OpenPipe/ART) | 2025 | 项目 | ✅ 开源 | 支撑 | 从打分轨迹做智能体强化学习的训练框架。**机制**：轨迹 RL。**贡献**：自改进训练基建。 |
| [verl](https://github.com/verl-project/verl) | 2024 | 项目 | ✅ 开源 | 支撑 | 自定义 rollout/奖励/策略更新循环的分布式训练框架。**机制**：灵活 RL 训练。**贡献**：自博弈/自训练底层基建。 |

[⬆ 返回目录](#toc)

</details>

<a id="sec-15"></a>

## 15. 博客、演讲与相关清单

一手技术报告与演讲已按主题归入各章（如 [§12](#sec-12) 前沿实验室评估、[§13](#sec-13) 安全博客）；本章收录社区维护的同类清单与追踪资源。全部参考仓库的原始条目见 [CATALOG.md](CATALOG.md)；未收录候选经 `scripts/extract_all.py` 比对后进入审核管线（见 [docs/automation.md](docs/automation.md)）。Harness-RSI 阅读清单已随其综述收录于 [§1](#sec-1)。

<details>
<summary>📂 展开条目表（22 条 · 1 个小节）</summary>

### 相关清单

| 工作 | 年份 | 类型 | 开源 | 强度 | 简介 |
| --- | --- | --- | --- | --- | --- |
| [lobehub/awesome-rsi](https://github.com/lobehub/awesome-rsi) | 2026 | 清单 | ✅ 开源 | 支撑 | LobeHub 维护的 RSI 全景清单，按模型/记忆/外壳/具身/安全等方向组织，社区活跃、持续更新。 |
| [fendouai/awesome-rsi-zh](https://github.com/fendouai/awesome-rsi-zh) | 2026 | 清单 | ✅ 开源 | 支撑 | lobehub 清单的中文增强版，增补大量中文资源与近年新工作，适合中文读者入门。 |
| [Omni-Scientist/Awesome-RSI](https://github.com/Omni-Scientist/Awesome-RSI) | 2026 | 清单 | ✅ 开源 | 支撑 | 以「改进回路同时改变改进者本身」为收录判据的论文清单，按内环（行动-评估-修改-保留）与外环（改进改进者）组织。 |
| [Persdre/awesome-recursive-self-improvement](https://github.com/Persdre/awesome-recursive-self-improvement) | 2026 | 清单 | ✅ 开源 | 支撑 | RSI 论文与资源清单，覆盖基础理论、自修改智能体、评测与安全。 |
| [pinkbubblebubble/awesome-rsi](https://github.com/pinkbubblebubble/awesome-rsi) | 2026 | 清单 | ✅ 开源 | 支撑 | 高信噪比 RSI 索引：基础、自修改智能体、评测与安全，强调评估与回滚视角。 |
| [Picrew/awesome-rsi](https://github.com/Picrew/awesome-rsi) | 2026 | 清单 | ✅ 开源 | 支撑 | 双语 RSI 研究地图：32 篇一手博客 + 49 篇论文 + 14 个活跃项目，结构化 YAML 数据便于程序化消费。 |
| [Prism-Shadow/awesome-rsi](https://github.com/Prism-Shadow/awesome-rsi) | 2026 | 清单 | ✅ 开源 | 支撑 | 配套网站与 Penguin Harness 实验外壳的 RSI 清单，方法条目可直接落地复现。 |
| [RZRZ-Q/awesome-rsi-resources](https://github.com/RZRZ-Q/awesome-rsi-resources) | 2026 | 清单 | ✅ 开源 | 支撑 | 「从论文到可运行改进回路」：Learn/Build/Evaluate 三段式资源清单，双语。 |
| [Valen-Team/Awesome-RSI](https://github.com/Valen-Team/Awesome-RSI) | 2026 | 清单 | ✅ 开源 | 支撑 | 按「经验→系统→模型」三层组织的 RSI 论文/代码/基准/模型清单，双语。 |
| [adongwanai/follow-rsi](https://github.com/adongwanai/follow-rsi) | 2026 | 清单 | ✅ 开源 | 支撑 | Harness 自我演化专题综述论文库（114 篇），结构化数据 + 人工评审流程，双语。 |
| [Kunlun-Zhu/Awesome-RSI-AI4AI](https://github.com/Kunlun-Zhu/Awesome-RSI-AI4AI) | 2026 | 清单 | ✅ 开源 | 支撑 | AI4AI 方向最大论文集合之一（603 篇）：自博弈、极限理论、AI 科学家、内核优化、安全失败与基准。 |
| [TaoJinkai/Awesome-RSI4Science](https://github.com/TaoJinkai/Awesome-RSI4Science) | 2026 | 清单 | ✅ 开源 | 支撑 | 科学发现中的 RSI（520 条），按 L1–L4 自主科研级别组织，含基准、风险与理论。 |
| [Junzhou-Chen/Awesome-Physical-RSI](https://github.com/Junzhou-Chen/Awesome-Physical-RSI) | 2026 | 清单 | ✅ 开源 | 支撑 | 物理/具身 RSI 综述配套清单（214 篇，149 篇有代码），按功能分类学组织并追溯数字先驱工作。 |
| [cocacola-lab/awesome-embodied-rsi](https://github.com/cocacola-lab/awesome-embodied-rsi) | 2026 | 清单 | ✅ 开源 | 支撑 | 具身 RSI 人工审核清单，覆盖机器人策略、技能与世界模型的自我改进，双语。 |
| [theseus-labs-rsi/awesome-rsi](https://github.com/theseus-labs-rsi/awesome-rsi) | 2026 | 清单 | ✅ 开源 | 支撑 | 565 篇论文 + L1–L5 自我改进分类学，配套综述 [arXiv:2609.11873](https://arxiv.org/abs/2609.11873)。 |
| [fan1997/awesome-infra-rsi](https://github.com/fan1997/awesome-infra-rsi) | 2026 | 清单 | ✅ 开源 | 支撑 | 基础设施 RSI：推理引擎、GPU 内核、训练系统，围绕「改什么/谁验证/收益在哪」三问组织，双语。 |
| [vicfei/awesome-self-improving-coding-agents](https://github.com/vicfei/awesome-self-improving-coding-agents) | 2026 | 清单 | ✅ 开源 | 支撑 | 软件工程 RSI 自动刷新地图，radar 工作流持续追踪新论文与项目。 |
| [ThreeSR/Awesome-Inference-Time-Scaling](https://github.com/ThreeSR/Awesome-Inference-Time-Scaling) | 2026 | 清单 | ✅ 开源 | 支撑 | 推理时扩展论文大全，含「Self-Improvement and RSI」专题；本清单主要参考该专题。 |
| [MdMahadiHasan1/Awesome-Medical-Recursive-Self-Improvement](https://github.com/MdMahadiHasan1/Awesome-Medical-Recursive-Self-Improvement) | 2026 | 清单 | ✅ 开源 | 支撑 | 医疗领域自改进 AI：论文、数据集、模型、环境、评估器与资源。 |
| [EvoAgentX/Awesome-Self-Evolving-Agents](https://github.com/EvoAgentX/Awesome-Self-Evolving-Agents) | 2026 | 清单 | ✅ 开源 | 支撑 | 《A Comprehensive Survey of Self-Evolving AI Agents》（[§1](#sec-1)）配套的持续维护论文清单。 |
| [selfimproving-agent/awesome-Self-Improving-Agents](https://github.com/selfimproving-agent/awesome-Self-Improving-Agents) | 2026 | 清单 | ✅ 开源 | 支撑 | 《Self-Improvements in Modern Agentic Systems: A Survey》（[§1](#sec-1)）配套清单。 |
| [DEEP-JLU/Awesome-RSI](https://github.com/DEEP-JLU/Awesome-RSI) | 2026 | 清单 | ✅ 开源 | 支撑 | 《What Improves, Who Drives It: A Roadmap Towards Reliable Recursive Self-Improvement》（[§1](#sec-1)）配套清单，按七里程碑组织：输出精炼、基础模型训练、外壳演化、环境构建、反馈自动化、协同演化与递归自改进，含基准、开源库与应用分区（MIT）。 |

[⬆ 返回目录](#toc)

</details>

---

<a id="contributing"></a>

## 贡献

欢迎提交 PR 补充工作、修正标签或改进分类，请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [docs/taxonomy.md](docs/taxonomy.md)。条目需满足：有论文/代码/可验证产出之一；按主要更新对象归入唯一章节；性能数字注明「作者报告」。

## 许可

[CC BY 4.0](LICENSE) · 条目版权归原作者所有，简介为本清单原创著录。
