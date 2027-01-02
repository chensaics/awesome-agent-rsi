<div align="center">

# ♾️ Awesome Agent RSI

**A curated list of LLM-agent self-iteration · self-improvement · Recursive Self-Improvement (RSI)**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
![Updated](https://img.shields.io/badge/Updated-2027--01-2563eb)

**English** | [中文](README.zh-CN.md)

A systematic collection of **open-source projects, papers, benchmarks, datasets and surveys** on agent self-improvement, spanning the full spectrum from *bounded self-refinement* to *persistent self-improvement* to *recursive self-improvement*. 433 curated entries.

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

1. [Surveys & Theoretical Foundations](#sec-1) — Field maps, formal definitions, classical self-referential machines, limit analyses (27 entries)
2. [Memory & Experience Accumulation](#sec-2) — Reflection, experience libraries, context engineering, skill documents, memory architectures (25 entries)
3. [Prompt & Workflow Self-Improvement](#sec-3) — Prompt optimization, textual gradients, workflow and topology search (20 entries)
4. [Tool Creation & Environment Interaction](#sec-4) — Executable skill libraries, tool synthesis, environment generation, computer operation (16 entries)
5. [Self-Modifying Agents & Code Self-Improvement](#sec-5) — Agents rewriting their own implementation, software-engineering experience reuse (41 entries)
6. [Multi-Agent Collaboration & Co-Evolution](#sec-6) — Debate, team evolution, experience sharing, evaluator co-evolution (13 entries)
7. [Automated Evaluation & Feedback](#sec-7) — Self-correction foundations, judge training, evaluation methodology, evidence auditing (28 entries)
8. [Training & Distillation](#sec-8) — Bootstrapped reasoning, self-generated data, self-play, test-time training, failure modes (43 entries)
9. [Open-Ended Exploration & Evolutionary Search](#sec-9) — Quality diversity, program evolution, automatic curricula, open-ended discovery (24 entries)
10. [Automated AI R&D & Scientific Discovery](#sec-10) — Automated research loops, ML engineering automation, AI scientists (30 entries)
11. [Embodied & Physical Self-Improvement](#sec-11) — Self-improvement of robot policies, skills and world models (19 entries)
12. [Benchmarks, Datasets & Environments](#sec-12) — Direct RSI evaluation, capability proxies, training data, testbeds (64 entries)
13. [Safety, Alignment & Introspection](#sec-13) — Misevolution, goal drift, reward tampering, safety gating, self-modeling (32 entries)
14. [Open-Source Frameworks & Infrastructure](#sec-14) — Self-improvable runtimes, memory/training/evaluation infrastructure (29 entries)
15. [Blogs, Talks & Related Lists](#sec-15) — First-hand reports, talks, community tracking, related lists (22 entries)

---

<a id="sec-1"></a>

## 1. Surveys & Theoretical Foundations

Field maps, formal definitions, classical self-referential machines, and theoretical analyses of when self-improvement works and where it hits limits.

<details>
<summary>📂 Expand entry tables (27 entries · 2 sections)</summary>

### Surveys

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [What Improves, Who Drives It: A Roadmap Towards Reliable Recursive Self-Improvement](https://arxiv.org/abs/2611.37168) | 2026 | Survey | ❔ Unverified | Supporting | Roadmap for reliable RSI organized by what improves × who drives it: seven milestones from output refinement, foundation-model training, harness evolution, environment building, feedback automation and co-evolution to recursive self-improvement, plus target/feedback evaluation axes and trustworthiness challenges. **Mechanism**: seven-milestone taxonomy. **Contribution**: brings environment engineering and feedback automation into the RSI mainline. [List](https://github.com/DEEP-JLU/Awesome-RSI) |
| [Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops](https://arxiv.org/abs/2607.07663) | 2026 | Survey | ❔ Unverified | Supporting | Surveys recent work by update target and degree of loop closure, explicitly separating bounded refinement from open-ended RSI. **Mechanism**: loop-closure taxonomy. **Contribution**: criteria for which steps still depend on humans. |
| [Self-Improvements in Modern Agentic Systems: A Survey](https://arxiv.org/abs/2607.13104) | 2026 | Survey | ✅ Open | Supporting | Unifies the two routes of foundation-model updates and scaffold updates from a systems perspective. **Mechanism**: model/harness dichotomy under frozen parameters. **Contribution**: emphasizes independent evaluation and component ablations. [List](https://github.com/selfimproving-agent/awesome-Self-Improving-Agents) |
| [Self-Evolving Agent Harness（Harness Self-Evolution）](https://arxiv.org/abs/2610.18813) | 2026 | Survey | ✅ Open | Supporting | 66-page survey: how execution experience becomes persistent harness state under a fixed base model; covers update mechanisms, evolutionary search, continual PAC analysis and evidence auditing. **Mechanism**: interpretive/executable update-target dichotomy + four evidence classes (selection/activation/attribution/improvement). **Contribution**: evidence grading of 93 reported comparisons. [Repo](https://github.com/zgcagi/Harness-RSI) |
| [Safety in Self-Evolving Agents: A Survey](https://arxiv.org/abs/2610.00093) | 2026 | Survey | ❔ Unverified | Supporting | Reframes safety as whether properties survive experience accumulation and cross-context reuse. **Mechanism**: transition-centered analysis framework. **Contribution**: finds strong evidence for entry-point interception, weak evidence for descendant repair. See also [§13](#sec-13). |
| [Self-evolving Embodied AI](https://arxiv.org/abs/2602.04411) | 2026 | Survey | ❔ Unverified | Supporting | Defines the self-evolving embodied AI paradigm: memory self-update, task self-switching, environment self-prediction, embodiment self-adaptation, model self-evolution. **Mechanism**: five-component taxonomy. **Contribution**: systematic map of the embodied direction. See also [§11](#sec-11). |
| [A Survey on Self-Improving Test-Time Intelligence](https://arxiv.org/abs/2609.01679) | 2026 | Survey | ❔ Unverified | Supporting | Surveys feedback-driven adaptation, learning and scaling at inference time. **Mechanism**: adapt/learn/scale trichotomy. **Contribution**: connects test-time compute with persistent self-improvement. |
| [Recursive Self-Improvement of Large Language Models: A Meta-Analysis](https://arxiv.org/abs/2612.14864) | 2026 | Paper | ❔ Unverified | Supporting | Meta-analysis of 55 studies and 720 weight-self-update result sequences. **Mechanism**: cross-study effect-size aggregation. **Contribution**: reports diminishing average gains over the first three rounds — an important constraint on infinite-acceleration narratives. |
| [A Survey of Self-Evolving Agents: On Path to Artificial Super Intelligence](https://arxiv.org/abs/2507.21046) | 2025 | Survey | ❔ Unverified | Supporting | Systematic survey of foundation-model agent self-evolution organized by what/when/how/where to evolve (TMLR 2026). **Mechanism**: four-axis taxonomy across model, memory, tools, architecture. **Contribution**: the most-cited entry map of the field. |
| [A Comprehensive Survey of Self-Evolving AI Agents](https://arxiv.org/abs/2508.07407) | 2025 | Survey | ✅ Open | Supporting | Organizes agent evolution methods around feedback loops, covering update targets, domain applications, evaluation and safety. **Mechanism**: unified optimizer-feedback perspective. **Contribution**: companion continuously maintained paper list. [List](https://github.com/EvoAgentX/Awesome-Self-Evolving-Agents) |
| [A Survey on Self-Evolution of Large Language Models](https://arxiv.org/abs/2404.14387) | 2024 | Survey | ❔ Unverified | Supporting | Proposes a four-stage self-evolution taxonomy: experience acquisition, refinement, updating, evaluation. **Mechanism**: iterative-loop abstraction. **Contribution**: early systematic framework, widely cited by later surveys. |

### Classical & Formal Theory

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [Generalized Agent Iteration](https://arxiv.org/abs/2609.13406) | 2026 | Paper | ❔ Unverified | Supporting | Unifies iterative policy improvement and RSI along two axes: whether the improvement mechanism belongs to the agent, and whether evaluation criteria are externally grounded. **Mechanism**: formal two-dimensional framework. **Contribution**: operational criteria for what counts as RSI. |
| [Task-centric Self-Improvement](https://arxiv.org/abs/2602.10014) | 2026 | Paper | ❔ Unverified | Supporting | Finite-sample analysis of iterative self-improvement by fine-tuning on reward-verified outputs (ICML 2026). **Mechanism**: data acceptance rate rises with capability in the feedback loop. **Contribution**: proves conditions under which easy-to-hard curricula beat fixed task mixtures. |
| [The Economics of Recursive Self-Improvement](https://elasticity.institute/rsi-paper.pdf) | 2026 | Paper | ❔ Unverified | Supporting | Models AI capability → AI R&D → stronger capability as an elasticity network, deriving conditions for self-sustaining acceleration. **Mechanism**: elasticity-network modeling. **Contribution**: testable acceleration criteria (Elasticity Institute). |
| [On the Statistical Limits of Self-Improving Agents](https://arxiv.org/abs/2510.04399) | 2025 | Paper | ❔ Unverified | Supporting | Proves necessary and sufficient conditions for distribution-free learnability to survive self-modification, with verification + capacity-cap guardrails (TMLR 2026). **Mechanism**: VC theory + capacity constraints on policy-reachable families. **Contribution**: statistical limits theorem for self-improvement. |
| [Will Compute Bottlenecks Prevent an Intelligence Explosion?](https://arxiv.org/abs/2507.23181) | 2025 | Paper | ❔ Unverified | Supporting | Separates thinking speed, algorithmic quality and task performance to analyze compute-bottleneck constraints on an intelligence explosion. **Mechanism**: bottleneck decomposition modeling. **Contribution**: empirically grounded discussion of RSI macroeconomics. |
| [Self-Improvement in Language Models: The Sharpening Mechanism](https://arxiv.org/abs/2412.01951) | 2024 | Paper | ❔ Unverified | Supporting | Formalizes self-improvement as amortizing verifier-guided search into a sharper policy (ICLR 2025). **Mechanism**: sharpening theory + coverage-dependent limits. **Contribution**: explains when self-training helps and when it degrades. |
| [Socratic Learning](https://arxiv.org/abs/2411.16905) | 2024 | Paper | ❔ Unverified | Supporting | Position paper: conditions for recursive learning through language games within a closed system. **Mechanism**: decomposition into feedback quality, experience coverage, resources. **Contribution**: assumption checklist for closed-loop learning. |
| [A Formulation of Recursive Self-Improvement and Its Possible Efficiency](https://arxiv.org/abs/1805.06610) | 2018 | Paper | ❔ Unverified | Supporting | Formal definition and computability analysis of constrained RSI systems. **Mechanism**: formalization of recursive improvement. **Contribution**: one of the early rigorous definitions. |
| [From Seed AI to Technological Singularity via Recursively Self-Improving Software](https://arxiv.org/abs/1502.06512) | 2015 | Paper | ❔ Unverified | Supporting | Defines RSI software, surveys existing methods, proposes convergence concepts and computational limits. **Mechanism**: seed-AI lineage analysis. **Contribution**: early systematic treatment of RSI software engineering. |
| [Bounded Recursive Self-Improvement](https://arxiv.org/abs/1312.6764) | 2013 | Paper | ❔ Unverified | Supporting | An implemented goal-directed system that improves behavior through explicit bounded self-modeling loops. **Mechanism**: bounded self-referential loop. **Contribution**: a realizable pre-LLM RSI case. |
| [Intelligence Explosion Microeconomics](https://intelligence.org/files/IEM.pdf) | 2013 | Paper | ❔ Unverified | Supporting | Models the returns and bottlenecks that determine whether recursive improvement accelerates, plateaus, or explodes (MIRI technical report). **Mechanism**: microeconomic modeling. **Contribution**: Yudkowsky's optimization-power/returns analysis. |
| [The Singularity: A Philosophical Analysis](https://consc.net/papers/singularity.pdf) | 2010 | Paper | ❔ Unverified | Supporting | Rigorous philosophical examination of intelligence-explosion arguments (Journal of Consciousness Studies). **Mechanism**: assumption-consequence analysis. **Contribution**: Chalmers' classical critical framework. |
| [Optimal Ordered Problem Solver](https://arxiv.org/abs/cs/0207097) | 2004 | Paper | ❔ Unverified | Supporting | Asymptotically optimal program search that reuses existing solutions to speed up later problem solving (Machine Learning). **Mechanism**: incremental program search. **Contribution**: early optimality results for self-improving search. |
| [Gödel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements](https://arxiv.org/abs/cs/0309048) | 2003 | Paper | ❔ Unverified | Recursive | Fully self-referential machine: rewrites itself only after proving a rewrite improves expected utility. **Mechanism**: proof-guided self-rewriting. **Contribution**: theoretical prototype of RSI; intellectual source of empirical systems like DGM. |
| [Evolutionary Principles in Self-Referential Learning（1987 毕业论文）](https://people.idsia.ch/~juergen/diploma1987ocr.pdf) | 1987 | Paper | ❔ Unverified | Recursive | Meta-evolution of recursive improvement learning methods and self-referential learning mechanisms (1987 diploma thesis). **Mechanism**: meta-meta-…-hook. **Contribution**: Schmidhuber's starting point for self-referential learning. |
| [Speculations Concerning the First Ultraintelligent Machine](https://www.sciencedirect.com/science/article/pii/S0065245808604180) | 1965 | Paper | ❔ Unverified | Supporting | The source of the intelligence-explosion argument: a machine that can improve machine design triggers accelerating capability growth (Advances in Computers). **Mechanism**: thought experiment. **Contribution**: I. J. Good's original formulation. |

[⬆ Back to Contents](#toc)

</details>

<a id="sec-2"></a>

## 2. Memory & Experience Accumulation

The update target is **textual knowledge**: episodic memory, cross-task experience, context playbooks, Markdown skill documents, and memory architectures themselves. Executable code skills live in [§4](#sec-4); coding-specific experience libraries in [§5](#sec-5).

<details>
<summary>📂 Expand entry tables (25 entries · 4 sections)</summary>

### Reflection & Experience Libraries

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory](https://arxiv.org/abs/2509.25140) | 2025 | Paper | ❔ Unverified | Persistent | Distills generalizable reasoning strategies from success and failure trajectories into a memory bank injected into later task instructions (ICLR 2026). **Mechanism**: strategy-level memory + memory-aware test-time scaling. **Contribution**: Google's reasoning-memory paradigm, validated on long-horizon tasks like WebArena. |
| [EvolveR: Self-Evolving LLM Agents through an Experience-Driven Lifecycle](https://arxiv.org/abs/2510.16079) | 2025 | Paper | ✅ Open | Persistent | Distills interaction trajectories into strategic principles, retrieved and reused, with strategies reinforced in a closed loop (ICML 2026). **Mechanism**: experience distillation → retrieval → strategy reinforcement lifecycle. **Contribution**: representative framework combining experience loops with RL. [Code](https://github.com/KnowledgeXLab/EvolveR) |
| [A-MEM: Agentic Memory for LLM Agents](https://arxiv.org/abs/2502.12110) | 2025 | Paper | ✅ Open | Persistent | Dynamically linked note network whose organization evolves as new experience accumulates (NeurIPS 2025). **Mechanism**: Zettelkasten-style memory + autonomous link generation and memory evolution. **Contribution**: representative design for agentic memory organization. [Code](https://github.com/agiresearch/A-mem) |
| [Agent KB: Leveraging Cross-Domain Experience for Agent Problem Solving](https://arxiv.org/abs/2507.06229) | 2025 | Paper | ❔ Unverified | Persistent | Cross-domain experience knowledge base with top-k retrieval injected into later runs. **Mechanism**: teacher-student two-stage experience construction + retrieval augmentation. **Contribution**: evidence of cross-task/cross-framework experience transfer. |
| [Agent Workflow Memory](https://arxiv.org/abs/2409.07429) | 2024 | Paper | ✅ Open | Persistent | Induces reusable subgoal workflows from trajectories, accumulated offline or online (ICML 2025). **Mechanism**: workflow induction + example retrieval. **Contribution**: significant success-rate and efficiency gains on WebArena. [Code](https://github.com/zorazrw/agent-workflow-memory) |
| [ExpeL: LLM Agents Are Experiential Learners](https://arxiv.org/abs/2308.10144) | 2023 | Paper | ✅ Open | Persistent | Extracts cross-task insights from success/failure trajectory pools with add/edit/delete/vote curation (AAAI 2024). **Mechanism**: experience extraction + insight library + retrieval. **Contribution**: foundational cross-task experiential learning without weight updates. [Code](https://github.com/LeapLabTHU/ExpeL) |
| [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) | 2023 | Paper | ✅ Open | Persistent | Turns task feedback into verbal self-reflections stored in episodic memory and loaded on the next attempt (NeurIPS 2023). **Mechanism**: verbal reinforcement + episodic memory. **Contribution**: foundation of experience-memory methods; broadly applicable to decision-making/coding/reasoning. [Code](https://github.com/noahshinn/reflexion) |
| [MemoryBank: Enhancing Large Language Models with Long-Term Memory](https://arxiv.org/abs/2305.10250) | 2023 | Paper | ✅ Open | Persistent | Maintains and selectively forgets long-term interaction memory so responses adapt to the user over time (AAAI 2024). **Mechanism**: Ebbinghaus-forgetting-curve-style memory updates. **Contribution**: early memory system for long-term companionship/personalization. [Code](https://github.com/zhongwanjun/MemoryBank-SiliconFriend) |
| [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) | 2023 | Paper | ✅ Open | Supporting | Memory stream + reflection + planning architecture producing believable emergent social behavior in 25 agents (UIST 2023). **Mechanism**: observe-reflect-retrieve loop. **Contribution**: one of the sources of reflection-based memory architectures. [Code](https://github.com/joonspk-research/generative_agents) |
| [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) | 2023 | Paper | ✅ Open | Supporting | OS-style hierarchical memory management letting the LLM autonomously page information in and out of context. **Mechanism**: main/external memory paging + self-editing memory. **Contribution**: predecessor of Letta; the memory-infrastructure paradigm. [Code](https://github.com/letta-ai/letta) · see also [§14](#sec-14) |

### Context Engineering & Skill Documents

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [Trace2Skill: Distill Trajectory-Local Lessons into Transferable Agent Skills](https://arxiv.org/abs/2603.25158) | 2026 | Paper | ❔ Unverified | Persistent | Distills trajectory-local lessons into skill patches, aggregated into reusable skill documents. **Mechanism**: trajectory → patch → verified aggregation. **Contribution**: addresses the non-scalability of hand-written skills. |
| [SkillOpt: Executive Strategy for Self-Evolving Agent Skills](https://arxiv.org/abs/2605.23904) | 2026 | Paper | ❔ Unverified | Persistent | Treats a single skill document as external state of a frozen agent; an independent optimizer proposes bounded edits accepted only under strict held-out validation gains. **Mechanism**: document-level optimization + verification gating. **Contribution**: part of Microsoft's AgentOpt series. [Series](https://microsoft.github.io/SkillOpt/agentopt/) · [Lite code](https://github.com/EvolvingLMMs-Lab/SkillOpt-Lite) |
| [WikiSkill: Compiling Agent Experience into Persistent Knowledge for Skill Evolution](https://arxiv.org/abs/2608.27454) | 2026 | Paper | ❔ Unverified | Persistent | Compiles agent experience into persistently maintainable knowledge entries as the substrate for continual skill evolution. **Mechanism**: experience → wiki-style knowledge compilation. **Contribution**: knowledge-base route for skill documents. |
| [SE-GoS: Self-Evolving Graph-of-Skills for Skill Library at Scale](https://arxiv.org/abs/2609.08228) | 2026 | Paper | ❔ Unverified | Persistent | Updates skill-graph topology, edge weights and retrieval descriptions from execution trajectories; skill content and model stay frozen. **Mechanism**: graph-structured skill library evolution. **Contribution**: organization and retrieval for large-scale skill libraries. |
| [Recuris: Recursive Experiential-Working Memory Evolution for Long-Horizon Agent Harnesses](https://arxiv.org/abs/2608.24876) | 2026 | Paper | ✅ Open | Persistent | Evolves working memory and experiential skills using verification status and structured failure feedback. **Mechanism**: recursive evolution of dual-layer memory. **Contribution**: working-memory management for long-horizon tasks. [Code](https://github.com/Gen-Verse/Recuris) |
| [Metis: Bridging Text and Code Memory for Self-Evolving Agents](https://arxiv.org/abs/2606.24151) | 2026 | Paper | ❔ Unverified | Persistent | Bridges textual memory and code memory so experience is reused in more executable forms. **Mechanism**: dual-form memory bridging. **Contribution**: systematic comparison of memory representation forms. |
| [Token-Efficient Agent Skill Evolution (Skill-SEC)](https://arxiv.org/abs/2612.20695) | 2026 | Paper | ❔ Unverified | Persistent | Adaptive experience selection + experience-convergence criteria cut the token cost of skill evolution. **Mechanism**: sample/process redundancy elimination. **Contribution**: targeted solution to skill-evolution cost. |
| [Memento-Skills: Let Agents Design Agents](https://arxiv.org/abs/2603.18743) | 2026 | Paper | ✅ Open | Persistent | Grows reusable Markdown skills through reflective learning, with frozen backbone + learned skill routing. **Mechanism**: reflective skill growth + routing. **Contribution**: lightweight skills-as-agent-design route. [Code](https://github.com/Memento-Teams/Memento-Skills) |
| [Agentic Context Engineering (ACE)](https://arxiv.org/abs/2510.04618) | 2025 | Paper | ✅ Open | Persistent | Evolves context into a structured playbook via generate-reflect-curate, with incremental delta updates avoiding context collapse (ICLR 2026). **Mechanism**: playbook + incremental curation. **Contribution**: representative context-engineering work, validated on AppWorld/finance tasks. [Code](https://github.com/ace-agent/ace) |
| [Dynamic Cheatsheet: Test-Time Learning with Adaptive Memory](https://arxiv.org/abs/2504.07952) | 2025 | Paper | ❔ Unverified | Persistent | Maintains an adaptive strategy cheatsheet at test time, reusing problem-solving tricks across questions (EACL 2026). **Mechanism**: test-time memory curation. **Contribution**: lightweight approach with doubling-level gains on reasoning tasks like AIME. |

### Meta-Evolution of Memory Architectures

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [Meta Context Engineering via Agentic Skill Evolution](https://arxiv.org/abs/2601.21557) | 2026 | Paper | ✅ Open | Recursive | Two-level framework: the outer loop evolves context-engineering skills, the inner loop uses them to produce context artifacts (ICML 2026). **Mechanism**: skill-artifact co-evolution. **Contribution**: makes context engineering itself an evolvable object. [Code](https://github.com/metaevo-ai/meta-context-engineering) |
| [Learning to Continually Learn via Meta-learning Agentic Memory Designs (ALMA)](https://arxiv.org/abs/2602.07755) | 2026 | Paper | ✅ Open | Recursive | A meta-agent discovers executable memory patterns and retrieval/update mechanisms, continually improving from experience. **Mechanism**: meta-learning of memory designs. **Contribution**: automatic discovery of memory architectures. [Code](https://github.com/zksha/alma) |
| [MemEvolve: Meta-Evolution of Agent Memory Systems](https://arxiv.org/abs/2512.18746) | 2025 | Paper | ❔ Unverified | Recursive | Jointly evolves experiential knowledge and the encode-store-retrieve-manage memory architecture itself. **Mechanism**: meta-evolution of memory systems. **Contribution**: brings memory mechanisms into the improvement target. |

### Memory Maintenance & Failure Modes

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [Library Drift: Diagnosing and Fixing Silent Drift in Self-Evolving Skill Libraries](https://arxiv.org/abs/2605.19576) | 2026 | Paper | ✅ Open | Supporting | Diagnoses silent drift in skill libraries, periodically retiring low-contribution skills with capacity caps. **Mechanism**: contribution auditing + retirement policy. **Contribution**: empirical study of long-term skill-library health. [Code](https://github.com/amazon-science/Self-Evolving-Agents-Ratchet) |
| [Useful Memories Become Faulty When Continuously Updated by LLMs](https://arxiv.org/abs/2605.12978) | 2026 | Paper | ✅ Open | Supporting | Empirical evidence that continual LLM memory consolidation degrades memories; keeping raw episodes is more stable. **Mechanism**: controlled comparison of memory update policies. **Contribution**: important counterexample to the more-editing-is-better intuition. [Code](https://github.com/DylanZSZ/Memory-Collapse-Eval) |

[⬆ Back to Contents](#toc)

</details>

<a id="sec-3"></a>

## 3. Prompt & Workflow Self-Improvement

Optimizing prompts/instructions, driving "gradients" with textual feedback, and searching workflow graphs and multi-agent topologies. Work where the improver rewrites its own code lives in [§5](#sec-5).

<details>
<summary>📂 Expand entry tables (20 entries · 2 sections)</summary>

### Prompt Optimization

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [Implicit Behavioral Alignment of Language Agents in High-Stakes Crowd Simulations (PersonaEvolve)](https://arxiv.org/abs/2509.16457) | 2025 | Paper | ✅ Open | Persistent | Iteratively rewrites the persona prompts of agents in a social simulation so that the crowd's collective behavior matches expert expectations (EMNLP 2025). **Mechanism**: LLM optimizer + distributional-divergence feedback on crowd behavior. **Contribution**: 84% lower average divergence than no steering in an active shooter simulation (author-reported); refined personas transfer to related scenarios. [Code](https://github.com/HATS-ICT/PersonaEvolve) |
| [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](https://arxiv.org/abs/2507.19457) | 2025 | Paper | ✅ Open | Persistent | Evolves prompts through reflection on execution trajectories, with Pareto selection keeping complementary candidates (ICLR 2026 Oral). **Mechanism**: reflective mutation + Pareto archive. **Contribution**: beats RL with far fewer rollouts than GRPO; a sample-efficiency benchmark. [Code](https://github.com/gepa-ai/gepa) |
| [metaTextGrad](https://arxiv.org/abs/2505.18524) | 2025 | Paper | ❔ Unverified | Recursive | Optimizes the optimizer's own prompts, accepting updates only when the validation set improves. **Mechanism**: meta-level textual gradients. **Contribution**: prompt-level instance of the improver improving itself. |
| [TextGrad: Automatic "Differentiation" via Text](https://arxiv.org/abs/2406.07496) | 2024 | Paper | ✅ Open | Persistent | Backpropagates textual criticism along the LLM call graph to optimize prompts, code, and any textual variable (Nature 2025). **Mechanism**: textual gradients. **Contribution**: general framework for compound AI system optimization. [Code](https://github.com/zou-group/textgrad) |
| [Trace: A Comprehensive Benchmark for Generative Optimization](https://arxiv.org/abs/2406.16218) | 2024 | Paper | ✅ Open | Persistent | Treats execution traces as computation graphs; generative optimizers produce edits from rich feedback (NeurIPS 2024). **Mechanism**: trace graphs + generative optimization. **Contribution**: optimization information beyond scalar scores. [Project](https://microsoft.github.io/Trace/) |
| [Promptbreeder: Self-Referential Self-Improvement Via Prompt Evolution](https://arxiv.org/abs/2309.16797) | 2023 | Paper | ❔ Unverified | Recursive | Co-evolves task prompts and the mutation prompts that generate variations (ICML 2024). **Mechanism**: self-referential mutation + fitness selection. **Contribution**: classic of prompt-level recursive self-improvement. |
| [Large Language Models as Optimizers (OPRO)](https://arxiv.org/abs/2309.03409) | 2023 | Paper | ✅ Open | Persistent | Feeds past instructions and scores to an optimizer model that iteratively proposes better candidates (ICLR 2024). **Mechanism**: score-trajectory in-context optimization. **Contribution**: origin of the LLM-as-optimizer paradigm. [Code](https://github.com/google-deepmind/opro) |
| [EvoPrompt: Connecting LLMs with Evolutionary Algorithms Yields Powerful Prompt Optimizers](https://arxiv.org/abs/2309.08532) | 2023 | Paper | ❔ Unverified | Persistent | Iterative search in discrete prompt space with evolutionary operators like GA/DE. **Mechanism**: evolutionary algorithms + LLM mutation. **Contribution**: representative evolutionary prompt optimization. |
| [Automatic Prompt Optimization with "Gradient Descent" and Beam Search (ProTeGi)](https://arxiv.org/abs/2305.03495) | 2023 | Paper | ❔ Unverified | Persistent | Turns task errors into natural-language gradients and edits prompts with beam search (EMNLP 2023). **Mechanism**: textual gradients + beam search. **Contribution**: early parameter-free prompt optimization. |
| [Large Language Models Are Human-Level Prompt Engineers (APE)](https://arxiv.org/abs/2211.01910) | 2022 | Paper | ✅ Open | Persistent | Generates candidate instructions from input-output demonstrations, filtered by model self-scoring (ICLR 2023). **Mechanism**: instruction generation + scoring selection. **Contribution**: foundational automatic prompt engineering. [Project](https://sites.google.com/view/automatic-prompt-engineer) |
| [Eliciting Knowledge from Language Models Using Automatically Generated Prompts (AutoPrompt)](https://arxiv.org/abs/2010.15980) | 2020 | Paper | ✅ Open | Persistent | Automatically generates trigger tokens to elicit knowledge from pretrained models (EMNLP 2020). **Mechanism**: gradient-guided discrete prompt search. **Contribution**: early work on letting models write their own prompts. [Code](https://github.com/ucinlp/autoprompt) |

### Workflow & Topology Search

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [HarnessWeaver: Continual Self-Improvement through Task-Conditioned Harness Composition and Model Routing](https://arxiv.org/abs/2612.16328) | 2026 | Paper | ❔ Unverified | Persistent | Two timescales: at task time, select executors and components by evidence; between rounds, propose model/harness/joint revisions by failure mechanism with verified admission. **Mechanism**: typed Living Pool + execution-verification gating. **Contribution**: strict protocol separating first-encounter transfer from within-batch evolution. |
| [Multi-agent Architecture Search via Agentic Supernet (MaAS)](https://arxiv.org/abs/2502.04180) | 2025 | Paper | ❔ Unverified | Persistent | Samples architectures from an agentic supernet conditioned on the query (ICML 2025). **Mechanism**: agentic supernet + conditional sampling. **Contribution**: query-adaptive multi-agent architectures. |
| [EvoAgentX: An Automated Framework for Evolving Agentic Workflows](https://arxiv.org/abs/2507.03616) | 2025 | Paper | ✅ Open | Persistent | Unifies workflow generation, execution, evaluation and evolutionary optimization with built-in AFlow/TextGrad/MIPRO algorithms. **Mechanism**: multi-algorithm evolution framework. **Contribution**: engineered platform for workflow evolution. [Code](https://github.com/EvoAgentX/EvoAgentX) |
| [AFlow: Automating Agentic Workflow Generation](https://arxiv.org/abs/2410.10762) | 2024 | Paper | ✅ Open | Persistent | Represents workflows as operator-composition code; MCTS searches structure and prompts in executable space (ICLR 2025). **Mechanism**: code-as-workflow + tree search. **Contribution**: representative automatic workflow generation. [Code](https://github.com/FoundationAgents/AFlow) |
| [AgentSquare: Automatic LLM Agent Search in Modular Design Space](https://arxiv.org/abs/2410.06153) | 2024 | Paper | ✅ Open | Persistent | Searches module combinations in a modular design space and generates new module implementations (ICLR 2025). **Mechanism**: module evolution + performance predictor. **Contribution**: automatic modular agent design. [Code](https://github.com/tsinghua-fib-lab/AgentSquare) |
| [Language Agents as Optimizable Graphs (GPTSwarm)](https://arxiv.org/abs/2402.16823) | 2024 | Paper | ✅ Open | Persistent | Turns inter-agent connections into learnable edges and optimizes the communication graph (ICML 2024). **Mechanism**: graph optimization + self-organization. **Contribution**: early multi-agent topology learning. [Code](https://github.com/metauto-ai/gptswarm) |
| [Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs (MIPRO)](https://arxiv.org/abs/2406.11695) | 2024 | Paper | ✅ Open | Persistent | Joint optimization of instructions and demonstrations for multi-stage LM programs (EMNLP 2024). **Mechanism**: Bayesian surrogate search + credit assignment. **Contribution**: core DSPy optimizer. [Code](https://github.com/stanfordnlp/dspy) |
| [Symbolic Learning Enables Self-Evolving Agents](https://arxiv.org/abs/2406.18532) | 2024 | Paper | ✅ Open | Persistent | Jointly revises pipeline structure, prompts and tools via backpropagation of linguistic losses (AI Open 2025). **Mechanism**: symbolic gradients + network-level updates. **Contribution**: treats the whole agent network as trainable. [Code](https://github.com/aiwaves-cn/agents) |
| [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714) | 2023 | Paper | ✅ Open | Persistent | Compiles declarative LM programs against user metrics, optimizing prompts and demonstrations (ICLR 2024). **Mechanism**: modular programs + teleprompter optimizers. **Contribution**: de facto standard for programmatic LM optimization. [Code](https://github.com/stanfordnlp/dspy) |

[⬆ Back to Contents](#toc)

</details>

<a id="sec-4"></a>

## 4. Tool Creation & Environment Interaction

Synthesizing **executable** tools and code skills, generating/adapting training environments, and accumulating capability in computer and GUI operation. Textual skill documents live in [§2](#sec-2).

<details>
<summary>📂 Expand entry tables (16 entries)</summary>

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [CASCADE: Cumulative Agentic Skill Creation through Autonomous Development and Evolution](https://www.nature.com/articles/s42256-026-01350-5) | 2026 | Paper | ✅ Open | Persistent | From LLM+tool-use to LLM+skill-acquisition: masters complex external tools and accumulates executable skills via two meta-skills — continual learning and self-reflection (Nature Machine Intelligence). **Mechanism**: web search/code extraction/memory + knowledge-graph reflection. **Contribution**: cross-model skill reuse on 116 materials/chemistry tasks in SciSkillBench. [Code](https://github.com/CederGroupHub/CASCADE) |
| [FlowEvo: Compiling Successful Workflows into Validated Callable Artifacts](https://arxiv.org/abs/2607.21596) | 2026 | Paper | ✅ Open | Persistent | Compiles successful workflows into validated callable artifacts for execution or as references for workflow generation. **Mechanism**: workflow → skill compilation. **Contribution**: codified accumulation of procedural experience. [Code](https://github.com/DEFENSE-SEU/FlowEvo) |
| [VideoResearcher: Self-Improving Tool Design for Long-Video Understanding](https://arxiv.org/abs/2609.19664) | 2026 | Paper | ❔ Unverified | Persistent | Dual solve-and-evolve loops: reads tool-use trajectories, builds and validates executable video tools, reuses them in later reasoning. **Mechanism**: self-improving tool design. **Contribution**: tool evolution for long-video understanding. |
| [AnchorGUI: Asymmetric Memory for Dual-Scale Learning in GUI Navigation](https://arxiv.org/abs/2609.15457) | 2026 | Paper | ❔ Unverified | Persistent | Turns unexpected GUI outcomes into visual evidence for instant correction and strategies reused across attempts (ECCV 2026). **Mechanism**: dual-scale asymmetric memory. **Contribution**: experience reuse in GUI navigation. |
| [EnvHarness: Awakening Static Worlds for Agent Learning](https://arxiv.org/abs/2608.19880) | 2026 | Paper | ❔ Unverified | Persistent | Synthesizes programmable plugin components from agent failure trajectories to wrap static environments, enabling policy-environment co-evolution. **Mechanism**: failure-driven environment pluginization. **Contribution**: turns static worlds into learnable curricula. |
| [ToolSmith: An Automatic Tool-Generation Framework for Multimodal Search Agents](https://arxiv.org/abs/2611.31198) | 2026 | Paper | ✅ Open | Persistent | Multimodal search agents generate new tools from their own failures and reuse them, with consistent gains on 13 benchmarks (Findings of EMNLP 2026). **Mechanism**: failure-driven tool generation + reuse. **Contribution**: scaled validation of tool self-generation. [Code](https://github.com/uclanlp/OpenVLHarness) |
| [Learning from Failure: Inference-Time Self-Improvement for Computer-Use Agents](https://arxiv.org/abs/2606.31270) | 2026 | Paper | ❔ Unverified | Persistent | Computer-use agents accumulate experience from failures and self-improve at inference time. **Mechanism**: failure cases → experience accumulation. **Contribution**: test-time self-improvement for GUI/computer-use scenarios. |
| [Alita-G: Self-Evolving Generative Agent for Agent Generation](https://arxiv.org/abs/2510.23601) | 2025 | Paper | ❔ Unverified | Persistent | Generates, abstracts and curates reusable MCP tools from successful trajectories, turning generalist agents into domain experts. **Mechanism**: trajectory → MCP tool distillation. **Contribution**: scalable route to tool self-generation. |
| [Alita: Generalist Agent Enabling Scalable Agentic Reasoning with Minimal Predefinition and Maximal Self-Evolution](https://arxiv.org/abs/2505.20286) | 2025 | Paper | ❔ Unverified | Persistent | Minimal predefinition, maximal self-evolution: synthesizes MCP tools on demand instead of a preset toolset. **Mechanism**: on-demand tool synthesis + reuse. **Contribution**: strong GAIA results with a minimal scaffold. |
| [Live-SWE-agent: Can Software Engineering Agents Self-Evolve on the Fly?](https://arxiv.org/abs/2511.13646) | 2025 | Paper | ✅ Open | Persistent | Starts from a minimal bash scaffold and creates/revises its own tools on the fly while solving problems. **Mechanism**: runtime tool synthesis. **Contribution**: tools evolve instantly with tasks (persistence limited within containers). [Code](https://github.com/OpenAutoCoder/live-swe-agent) |
| [PolySkill: Inducing Polymorphic Skill Abstractions](https://arxiv.org/abs/2510.15863) | 2025 | Paper | ✅ Open | Persistent | Induces polymorphic skill abstractions so learned skills generalize beyond their original scenarios. **Mechanism**: polymorphic skill abstraction. **Contribution**: cross-site skill generalization. [Code](https://github.com/simonucl/PolySkill) |
| [OS-Copilot: Towards Generalist Computer Agents with Self-Improvement](https://arxiv.org/abs/2402.07456) | 2024 | Paper | ✅ Open | Persistent | FRIDAY, a generalist computer-use agent that continually improves task capability by accumulating interaction experience and tools. **Mechanism**: self-directed learning + tool-library accumulation. **Contribution**: OS-level self-improving agent. [Code](https://github.com/OS-Copilot/OS-Copilot) |
| [EnvGen: Generating and Adapting Environments via LLMs for Training Embodied Agents](https://arxiv.org/abs/2403.12014) | 2024 | Paper | ❔ Unverified | Persistent | LLMs generate and adaptively tune training environments, mitigating overfitting to fixed environments. **Mechanism**: environment generation + difficulty adaptation. **Contribution**: representative training-environment automation. |
| [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291) | 2023 | Paper | ✅ Open | Persistent | Lifelong learning agent in Minecraft: automatic curriculum + iterative prompting + a growing executable skill library (TMLR 2024). **Mechanism**: self-verified program入库 + compositional skill retrieval. **Contribution**: founded the skill-library paradigm, reused by much later work. [Code](https://github.com/MineDojo/Voyager) · see also [§9](#sec-9), [§11](#sec-11) |
| [Large Language Models as Tool Makers (LATM)](https://arxiv.org/abs/2305.17126) | 2023 | Paper | ❔ Unverified | Persistent | Strong models make reusable tools (functions); weak models call them to solve problems (ICLR 2024). **Mechanism**: tool maker-user division of labor. **Contribution**: representative cost-reducing tool synthesis. |
| [CREATOR: Tool Creation for Disentangling Abstract and Concrete Reasoning](https://arxiv.org/abs/2305.14318) | 2023 | Paper | ❔ Unverified | Supporting | Creates tools via documentation, disentangling abstract design from concrete execution. **Mechanism**: documentation → tool creation. **Contribution**: early comparison point for the tool-creation paradigm. |

[⬆ Back to Contents](#toc)

</details>

<a id="sec-5"></a>

## 5. Self-Modifying Agents & Code Self-Improvement

Agents that **rewrite their own implementation/control logic** and carry the changes into subsequent rounds — the core RSI lineage; plus experience reuse and repair training in software engineering.

<details>
<summary>📂 Expand entry tables (41 entries · 3 sections)</summary>

### Self-Referential & Self-Modifying Systems

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [Harness²: Recursive Agent Harnessing for an Open World](https://arxiv.org/abs/2610.14224) | 2026 | Paper | ✅ Open | Recursive | Proposes and probes harness edits on the current task, then uses the experience to revise the harness-improving process itself. **Mechanism**: task-level + improvement-level dual recursion. **Contribution**: Google Research's open-world harness recursion. [Code](https://github.com/google-research/harness2) |
| [MetaRSI / RSI²: A Meta-Recursive Self-Improving System for RSI Systems Themselves](https://arxiv.org/abs/2609.06396) | 2026 | Paper | ❔ Unverified | Recursive | Composes data/harness/model improvements as scheduled operators; a meta-policy revises the schedule itself across cycles. **Mechanism**: meta-recursive scheduling. **Contribution**: systematic attempt at improving the self-improvement process. |
| [Ouroboros: A Self-Developing Frontier Coding Agent with Reviewed Core Evolution](https://arxiv.org/abs/2608.08311) | 2026 | Paper | ❔ Unverified | Recursive | A frontier coding agent develops itself; core changes land only after review, with run manifests and public per-task trajectories. **Mechanism**: review-gated core evolution. **Contribution**: auditable self-development process. |
| [Mendel Gödel Machine: Recursive Self-Improving Coding Agents via Comparative Evolution](https://arxiv.org/abs/2608.07645) | 2026 | Paper | ✅ Open | Recursive | Derives self-modifications from archives rather than single failures, with cross-task comparison and cross-lineage crossover. **Mechanism**: comparative evolution + reaction-norm mutation. **Contribution**: comparative extension of the DGM lineage. [Code](https://github.com/RealLcz/MGM) |
| [Metaⁿ: Recursive Self-Improvement through Emergent Depth](https://arxiv.org/abs/2608.24735) | 2026 | Paper | ✅ Open | Persistent | Fixed meta-operators repeatedly act on a growing solver stack, producing preprocessing code and reusable assistants. **Mechanism**: hierarchical recursion + archive retention. **Contribution**: level-by-level perspective lifting within finite depth (meta-operators themselves fixed). [Code](https://github.com/minnesotanlp/meta-n) |
| [MOSS: Self-Evolution through Source-Level Rewriting in Autonomous Agent Systems](https://arxiv.org/abs/2605.22794) | 2026 | Paper | ✅ Open | Recursive | Rewrites routing/hook/state-management/dispatch code; switches containers after health checks + human authorization. **Mechanism**: source-level rewriting + promotion gating. **Contribution**: safety process for production-grade self-modification. [Code](https://github.com/hkgai-official/Moss) |
| [MetaSkill-Evolve: RSI of LLM Agents via Two-Timescale Meta-Skill Evolution](https://arxiv.org/abs/2607.05297) | 2026 | Paper | ❔ Unverified | Recursive | Fast loop evolves task skills; slow loop evolves the meta-skills of Analyzer/Retriever/Allocator/Proposer/Evolver. **Mechanism**: two-timescale meta-skill evolution. **Contribution**: makes the improvement pipeline itself evolvable. |
| [Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052) | 2026 | Paper | ✅ Open | Persistent | An external coding agent generates complete harness programs from historical candidate source, scores and trajectories (COLM 2026). **Mechanism**: whole-program search. **Contribution**: treats the entire executable harness as the optimization target. [Code](https://github.com/stanford-iris-lab/meta-harness) |
| [Hyperagents](https://arxiv.org/abs/2603.19461) | 2026 | Paper | ✅ Open | Recursive | Task agent and editable meta-agent unified in one program, improving both task behavior and the mechanism that produces improvements. **Mechanism**: meta-level self-modification + cross-domain transfer. **Contribution**: Meta FAIR's self-referential framework with experiment logs. [Code](https://github.com/facebookresearch/HyperAgents) |
| [RRSI: Regularized Recursive Self-Improvement of Agent Harnesses](https://arxiv.org/abs/2609.24972) | 2026 | Paper | ✅ Open | Persistent | Edit-budget annealing + leakage checks + noise-adjusted admission prevent harness self-improvement from memorizing evolution tasks. **Mechanism**: regularized program search. **Contribution**: strict protocol preserving OOD gains. [Code](https://github.com/google-research/rrsi) |
| [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498) | 2026 | Paper | ✅ Open | Persistent | Identifies failure modes → proposes model-specific harness edits → keeps them after regression validation. **Mechanism**: failure-driven editing + dual-split regression. **Contribution**: lightweight closed loop for harness self-improvement. [Code](https://github.com/qzzqzzb/Self-Harness) |
| [Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) | 2025 | Paper | ✅ Open | Recursive | Coding agents modify their own code, validate descendants on benchmarks, with an open-ended archive supporting multi-lineage branching (ICLR 2026). **Mechanism**: empirical validation replaces proof + archive evolution. **Contribution**: empirical milestone of the Gödel Machine; SWE-bench 20→50%. [Code](https://github.com/jennyzzt/dgm) · [Blog](https://sakana.ai/dgm/) |
| [Huxley-Gödel Machine (HGM)](https://arxiv.org/abs/2510.21614) | 2025 | Paper | ✅ Open | Recursive | Identifies the own-score ≠ meta-productivity mismatch; guides lineage expansion with descendant-aggregated Clade Meta Productivity. **Mechanism**: CMP estimation + Thompson-sampling budget allocation. **Contribution**: selects for the ability to produce better descendants. [Code](https://github.com/metauto-ai/HGM) |
| [A Self-Improving Coding Agent (SICA)](https://arxiv.org/abs/2504.15228) | 2025 | Paper | ✅ Open | Recursive | Lets the best agent in the archive revise its own multi-file Python codebase (tools, sub-agents, control flow). **Mechanism**: self-editing + benchmark regression. **Contribution**: empirical self-improvement on SWE-bench Verified. [Code](https://github.com/MaximeRobeyns/self_improving_coding_agent) |
| [Gödel Agent: A Self-Referential Agent Framework for Recursive Self-Improvement](https://arxiv.org/abs/2410.04444) | 2024 | Paper | ✅ Open | Recursive | Agents inspect and rewrite their own decision logic, action space and modification routines at runtime (ACL 2025). **Mechanism**: monkey-patch-style self-referential modification. **Contribution**: self-referential framework without a fixed optimization routine. [Code](https://github.com/Arvid-pku/Godel_Agent) |
| [Automated Design of Agentic Systems (ADAS)](https://arxiv.org/abs/2408.08435) | 2024 | Paper | ✅ Open | Persistent | A meta-agent invents new agent architectures in code, evaluates them, and stores them in an archive for later design reference (ICLR 2025). **Mechanism**: meta-level programming search + archive. **Contribution**: the naming work of automated agent design. [Code](https://github.com/ShengranHu/ADAS) |
| [Self-Taught Optimizer (STOP)](https://arxiv.org/abs/2310.02304) | 2023 | Paper | ✅ Open | Recursive | An LLM-written scaffold program improves the program responsible for producing further improvements (COLM 2024). **Mechanism**: improver self-improvement. **Contribution**: early empirical recursive self-improvement via code generation (base model frozen). [Code](https://github.com/microsoft/stop) |

### Harness Engineering & Failure Diagnosis

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness](https://arxiv.org/abs/2609.20519) | 2026 | Paper | ✅ Open | Persistent | Scales harness search across many environments, keeping four efficiency mechanisms that pass selection; token traffic down ~45–49%. **Mechanism**: large-scale auto-research loops. **Contribution**: efficiency-oriented harness evolution. [Code](https://github.com/NVlabs/SoL-Pi) |
| [PluginRSI: Recursive Improvement of Agent Harnesses with Reusable Plugins](https://arxiv.org/abs/2609.32423) | 2026 | Paper | ✅ Open | Persistent | Atomizes harnesses into plugins; single-plugin mutations enter a shared library and workflows recombine across iterations. **Mechanism**: plugin mutation + recombination. **Contribution**: fine-grained reusable harness evolution. [Code](https://github.com/syr-cn/PluginRSI) |
| [Evolving Agents in the Dark (RHO)](https://arxiv.org/abs/2606.05922) | 2026 | Paper | ✅ Open | Persistent | Filters harness updates with task replay and self-preference without ground-truth scoring. **Mechanism**: retrospective self-preference optimization. **Contribution**: harness improvement without a verifier. [Code](https://github.com/wbopan/retro-harness) |
| [HarnessFix: Diagnosing and Repairing Harness Flaws from Failed Trajectories](https://arxiv.org/abs/2606.06324) | 2026 | Paper | ❔ Unverified | Persistent | Diagnoses harness flaws from failed trajectories; repairs admitted only after passing validation-set evaluation. **Mechanism**: fault diagnosis + verification gating. **Contribution**: turns debugging into an evolution signal. |
| [Continual Harness: Online Adaptation for Self-Improving Foundation Agents](https://arxiv.org/abs/2605.09998) | 2026 | Paper | ✅ Open | Persistent | Online refinement of prompts, sub-agents, skills and memory within a single continuous trajectory, extensible to weight co-learning. **Mechanism**: reset-free online adaptation. **Contribution**: continual adaptation for long-horizon deployment. [Code](https://github.com/sethkarten/continual-harness) |
| [Agentic Harness Engineering (AHE)](https://arxiv.org/abs/2604.25850) | 2026 | Paper | ❔ Unverified | Persistent | Observability-driven: every edit declares expected trajectory features, verified on subsequent tasks. **Mechanism**: observable edits + prediction verification. **Contribution**: auditability of harness edits. |
| [HarnessBank: Semantic Gene-Bank Search with Gated Verification](https://arxiv.org/abs/2607.13683) | 2026 | Paper | ❔ Unverified | Persistent | Indexes a harness gene bank by edit-location × failure-pathology, filtering candidates with triple gating. **Mechanism**: semantic gene bank + gated screening. **Contribution**: stable 5.1–15.4% gains on seven benchmarks (author-reported). |
| [AutoHarness: Improving LLM Agents by Automatically Synthesizing a Code Harness](https://arxiv.org/abs/2603.03329) | 2026 | Paper | ❔ Unverified | Persistent | Synthesizes and iteratively refines an executable harness from environment feedback, eliminating illegal actions across 145 TextArena games. **Mechanism**: code-harness synthesis. **Contribution**: constraint-satisfaction-style harness automation. |

### Software Engineering Experience & Repair

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [Learning from Repair Experience (EvoRepair)](https://arxiv.org/abs/2605.30105) | 2026 | Paper | ✅ Open | Persistent | Quality-scored vulnerability-repair experience library reused across long-horizon repairs (ICSE 2027). **Mechanism**: experience scoring + retrieval reuse. **Contribution**: experience accumulation in security repair. [Code](https://github.com/iSEngLab/Learn-from-Repair-Experience) |
| [Socratic-SWE: Self-Evolving Coding Agents via Trace-Derived Agent Skills](https://arxiv.org/abs/2606.07412) | 2026 | Paper | ❔ Unverified | Persistent | Distills solving trajectories into skills and generates targeted repair tasks, jointly training generator/solver. **Mechanism**: skill distillation + self-generated curriculum. **Contribution**: SWE self-evolution training loop (saturates later). |
| [yoyo-evolve](https://github.com/yologdev/yoyo-evolve) | 2026 | Project | ✅ Open | Recursive | Coding agent that publicly self-evolves its own source: started from 200 lines of Rust, every commit written by the agent and test-gated. **Mechanism**: public self-modification + test gating. **Contribution**: a fully watchable self-evolution experiment. |
| [From Self-Correction to Self-Evolution: Agentic Test-Time Learning for Mathematical Reasoning](https://arxiv.org/abs/2612.03069) | 2026 | Paper | ❔ Unverified | Persistent | Four agents turn self-verified correction experience into reusable skills, weights frozen, no labeled feedback. **Mechanism**: correction → skill accumulation → skill-assisted solving → re-correction. **Contribution**: test-time self-evolution loop averaging +14.3pp across four LLMs. |
| [Grounded Recursive Self-Improvement of Robot Agents](https://arxiv.org/abs/2611.39595) | 2026 | Paper | ❔ Unverified | Recursive | Robot agents rewrite only their own textual harness; every fact verified by physical measurement, reaching L3-level transfer on unseen task families. **Mechanism**: harness text self-edit + static gating + paired verification. **Contribution**: first systematic application of the six-level RSI evaluation scheme in embodiment. |
| [Recursively Self-Improving LLM Agents with Causality-Driven Exploration](https://arxiv.org/abs/2611.39123) | 2026 | Paper | ❔ Unverified | Recursive | Reveals false-positive inflation from outcome reuse in self-improvement search (11% vs expected 5%); proposes Lock Before Reveal to keep estimates unbiased. **Mechanism**: causality-reward-driven exploration + batch locking. **Contribution**: statistical validity protection in self-improvement search. |
| [RSI-Opt: Recursive Self-Improvement Optimizer Agents For Model Training](https://arxiv.org/abs/2610.32026) | 2026 | Paper | ❔ Unverified | Recursive | A meta-agent recursively evolves prompts, strategy playbooks, optimizer codebases and decision cadence to tune neural network training. **Mechanism**: simultaneous multi-object evolution (prompts → code → decisions). **Contribution**: recursive optimization framework with cross-model strategy transfer. |
| [Recursive Self-Improvement on a Budget: Scoring Code Edits Before They Run](https://arxiv.org/abs/2610.29121) | 2026 | Paper | ❔ Unverified | Persistent | Predicts code-edit quality before full execution, cutting the compute cost of self-improvement. **Mechanism**: pre-execution scoring + budget constraints. **Contribution**: practical path to low-cost self-improvement. |
| [Recursive Self-Evolving Agents via Held-Out Selection](https://arxiv.org/abs/2606.28374) | 2026 | Paper | ❔ Unverified | Recursive | General method using held-out validation sets for selecting self-evolving agents. **Mechanism**: held-out selection + iterative evolution. **Contribution**: evaluation paradigm preventing evolutionary overfitting. |
| [SWE-Exp: Experience-Driven Software Engineering Agents](https://arxiv.org/abs/2507.23361) | 2025 | Paper | ✅ Open | Persistent | Distills an experience library from past issue-resolution trajectories, queried and reused for new issues. **Mechanism**: trajectory → experience library → retrieval. **Contribution**: empirical experience reuse for SWE tasks. [Code](https://github.com/YerbaPage/SWE-Exp) |
| [SE-Agent: Self-Evolution Trajectory Optimization](https://github.com/JARVIS-Xs/SE-Agent) | 2025 | Project | ✅ Open | Persistent | Self-evolves at the trajectory level via Revision/Recombination/Refinement; reports 80% on SWE-bench Verified (author-reported). **Mechanism**: trajectory-level revise-recombine-refine. **Contribution**: trajectory optimization framework for multi-step reasoning. |
| [Test-Time Learning with an Evolving Library](https://arxiv.org/abs/2605.14477) | 2025 | Paper | ❔ Unverified | Persistent | Accumulates and reuses experience at test time through an evolving skill library, without gradient updates. **Mechanism**: evolving library + test-time learning. **Contribution**: library-management paradigm for test-time self-improvement. |
| [Test-time Recursive Thinking: Self-Improvement without External Feedback](https://arxiv.org/abs/2602.03094) | 2025 | Paper | ❔ Unverified | Persistent | Recursive thinking at inference time without external feedback; the model improves its own outputs via intrinsic signals. **Mechanism**: introspective recursive reasoning. **Contribution**: pioneering exploration of unsupervised self-improvement. |
| [Policy of Thoughts: Scaling LLM Reasoning via Test-time Policy Evolution](https://arxiv.org/abs/2601.20379) | 2025 | Paper | ❔ Unverified | Persistent | Test-time policy evolution scales reasoning, treating thinking steps as evolvable policies. **Mechanism**: thought-policy evolution + test-time scaling. **Contribution**: new paradigm of inference-time policy search. |
| [Teaching Large Language Models to Self-Debug](https://arxiv.org/abs/2304.05128) | 2023 | Paper | ❔ Unverified | Supporting | Teaches models to inspect execution results, explain code, and iteratively repair (ICLR 2024). **Mechanism**: execution feedback + iterative prompting. **Contribution**: foundational self-debugging method (current-round improvement). |
| [AgentCoder: Multi-Agent Code Generation with Iterative Testing and Optimisation](https://arxiv.org/abs/2312.13010) | 2023 | Paper | ❔ Unverified | Supporting | Programmer/test-designer/test-executor three-agent feedback loop iteratively repairs code. **Mechanism**: test-driven multi-agent loop. **Contribution**: classic comparison point for current-round code repair. |

[⬆ Back to Contents](#toc)

</details>

<a id="sec-6"></a>

## 6. Multi-Agent Collaboration & Co-Evolution

Improvement arises from **inter-agent interaction or population structure**: team evolution, experience sharing, social self-play, evaluator co-evolution. Self-play training whose main product is weight updates lives in [§8](#sec-8).

<details>
<summary>📂 Expand entry tables (13 entries)</summary>

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [MetaShare: Failure-Aware Collective Self-Improvement for Open-Ended Agents](https://arxiv.org/abs/2610.21887) | 2026 | Paper | ❔ Unverified | Persistent | Shares successful/failed edits with signed performance deltas across lineages; a task-blind auditor flags unexplored strategy classes. **Mechanism**: signed experience sharing + auditing. **Contribution**: population-level failure-aware self-improvement. |
| [The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators](https://arxiv.org/abs/2606.26294) | 2026 | Paper | ❔ Unverified | Recursive | Evaluation criteria enter the search loop: fixed within epochs, revised at boundaries; adversarial objectives correct reviewer over-acceptance. **Mechanism**: agent-evaluator Red Queen co-evolution. **Contribution**: prevents evaluation criteria from being gamed through. |
| [Who Grades the Grader? Co-Evolving Evaluation Metrics and Skills](https://arxiv.org/abs/2607.12790) | 2026 | Paper | ✅ Open | Recursive | Evaluation metrics and skills co-evolve, mitigating skills overfitting to a static grader. **Mechanism**: Double Ratchet. **Contribution**: countermeasure against evaluator drift. [Code](https://github.com/amazon-science/Self-Evolving-Agents-Double-Ratchet) · see also [§7](#sec-7) |
| [Evolve as a Team (Meta-Team): Collaborative Self-Evolution for LLM-based Multi-Agent Systems](https://arxiv.org/abs/2605.29790) | 2026 | Paper | ❔ Unverified | Persistent | Post-task communication updates individual scaffolds, collaboration contracts and team organization; experience carries across tasks. **Mechanism**: team-level reflection + persistent collaboration rules. **Contribution**: treats the team as the unit of evolution. |
| [CORAL: Towards Autonomous Multi-Agent Evolution for Open-Ended Discovery](https://arxiv.org/abs/2604.01658) | 2026 | Paper | ✅ Open | Persistent | Long-running multi-agent system + shared persistent memory + separated evaluators for open-ended discovery. **Mechanism**: shared memory + evaluation separation. **Contribution**: infrastructure for long-horizon multi-agent evolution. [Code](https://github.com/Human-Agent-Society/CORAL) |
| [SAGE: Multi-Agent Self-Evolution for LLM Reasoning](https://arxiv.org/abs/2603.15255) | 2026 | Paper | ❔ Unverified | Persistent | Multiple agents generate and filter reasoning experience for continual evolution. **Mechanism**: population experience generation-filtering. **Contribution**: population self-evolution of reasoning capability. |
| [Group-Evolving Agents: Open-Ended Self-Improvement via Experience Sharing](https://arxiv.org/abs/2602.04837) | 2026 | Paper | ❔ Unverified | Persistent | Treats the group as a single evolution unit; early exploration diversity is preserved through sharing rather than isolated branches. **Mechanism**: group experience sharing + framework-level patches. **Contribution**: population-scale extension of the DGM lineage. |
| [Learning to Self-Evolve](https://arxiv.org/abs/2603.18620) | 2025 | Paper | ❔ Unverified | Recursive | Learns the self-evolution strategy itself, not just its products. **Mechanism**: meta-learning of evolution strategies. **Contribution**: exploration of learnable evolution mechanisms. |
| [Self-Improving LLM Agents at Test-Time](https://arxiv.org/abs/2510.07841) | 2025 | Paper | ❔ Unverified | Persistent | Training-free self-improvement at test time through reflection and retry. **Mechanism**: test-time reflection-retry. **Contribution**: general framework for pure inference-time self-improvement. |
| [EvoAgent: Towards Automatic Multi-Agent Generation via Evolutionary Algorithms](https://arxiv.org/abs/2406.14228) | 2024 | Paper | ❔ Unverified | Persistent | Mutation/crossover/selection expand specialized agents into diverse multi-agent systems (NAACL 2025). **Mechanism**: evolutionary generation of agent populations. **Contribution**: representative automatic multi-agent generation. |
| [Richelieu: Self-Evolving LLM-Based Agents for AI Diplomacy](https://proceedings.neurips.cc/paper_files/paper/2024/hash/df2d62b96a4003203450cf89cd338bb7-Abstract-Conference.html) | 2024 | Paper | ❔ Unverified | Persistent | Self-play evaluation experience enters memory; later games retrieve it to improve strategic planning and negotiation (NeurIPS 2024). **Mechanism**: self-play + experience memory. **Contribution**: self-evolution in complex games. |
| [Improving Factuality and Reasoning in Language Models through Multiagent Debate](https://arxiv.org/abs/2305.14325) | 2023 | Paper | ❔ Unverified | Supporting | Multiple instances iteratively propose and critique each other, converging to more accurate answers (ICML 2024). **Mechanism**: debate-style current-round improvement. **Contribution**: founded multi-agent debate (no persistent change). |
| [Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate](https://arxiv.org/abs/2305.19118) | 2023 | Paper | ❔ Unverified | Supporting | Adversarial debate + a judge counteracts thought degeneration in iterative reflection (EMNLP 2024). **Mechanism**: adversarial debate. **Contribution**: important comparison point for debate mechanisms. |

[⬆ Back to Contents](#toc)

</details>

<a id="sec-7"></a>

## 7. Automated Evaluation & Feedback

Foundational self-correction and verification methods, judge/reward-model training, and the methodology and evidence auditing of "how to measure self-improvement correctly". Concrete benchmarks live in [§12](#sec-12).

<details>
<summary>📂 Expand entry tables (28 entries · 3 sections)</summary>

### Self-Correction & Verification Foundations

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [SETS: Self-Verification and Self-Correction for Improved Test-Time Scaling](https://arxiv.org/abs/2501.19306) | 2025 | Paper | ❔ Unverified | Supporting | A single sample-self-verify-self-correct loop breaks through voting/reward-scoring plateaus. **Mechanism**: joint verification-correction scaling. **Contribution**: combines self-correction with test-time scaling. |
| [Self-Refine: Iterative Refinement with Self-Feedback](https://arxiv.org/abs/2303.17651) | 2023 | Paper | ✅ Open | Supporting | One model plays generator/critic/refiner, iteratively improving its output (NeurIPS 2023). **Mechanism**: self-feedback loop. **Contribution**: foundational bounded self-refinement. [Code](https://github.com/madaan/self-refine) |
| [Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798) | 2023 | Paper | ❔ Unverified | Supporting | Without reliable external feedback, intrinsic self-correction can degrade reasoning quality (ICLR 2024). **Mechanism**: controlled comparison experiments. **Contribution**: key negative baseline for self-improvement research. |
| [Chain-of-Verification Reduces Hallucination in Large Language Models](https://arxiv.org/abs/2309.11495) | 2023 | Paper | ❔ Unverified | Supporting | Plans and answers independent verification questions before revising the response (ACL 2024 Findings). **Mechanism**: chain of verification. **Contribution**: representative structured self-verification. |
| [CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing](https://arxiv.org/abs/2305.11738) | 2023 | Paper | ❔ Unverified | Supporting | Validates outputs with external tools and turns evidence into iterative corrections (ICLR 2024). **Mechanism**: tool-interactive critiquing. **Contribution**: external-evidence-driven self-correction. |
| [Let's Verify Step by Step](https://arxiv.org/abs/2305.20050) | 2023 | Paper | ❔ Unverified | Supporting | Trains process reward models to score intermediate reasoning steps (ICLR 2024). **Mechanism**: process supervision (PRM). **Contribution**: foundational process-level verification. |
| [Language Agent Tree Search (LATS)](https://arxiv.org/abs/2310.04406) | 2023 | Paper | ✅ Open | Supporting | MCTS + model value estimates + environment feedback + self-reflection unify reasoning/acting/planning (ICML 2024). **Mechanism**: tree search + reflection. **Contribution**: representative test-time search (no weight updates). [Code](https://github.com/andyz245/LanguageAgentTreeSearch) |
| [Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171) | 2022 | Paper | ❔ Unverified | Supporting | Samples diverse reasoning paths and takes the most consistent answer (ICLR 2023). **Mechanism**: majority voting. **Contribution**: training-free self-consistency baseline; common signal for self-generated rewards. |

### Judge & Reward Model Training

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [Inference-Time Scaling for Generalist Reward Modeling (DeepSeek-GRM)](https://arxiv.org/abs/2504.02495) | 2025 | Paper | ❔ Unverified | Persistent | SPCT self-generates principles and critiques so generative reward models improve with inference sampling. **Mechanism**: Self-Principled Critique Tuning. **Contribution**: key work on inference-time scaling of reward models. |
| [Self-Taught Evaluators](https://arxiv.org/abs/2408.02666) | 2024 | Paper | 🔓 Partial | Persistent | Bootstraps evaluators without human preference labels, generating preference data that feeds back into itself. **Mechanism**: contrastive responses + synthetic-judgment iterative training. **Contribution**: representative judge self-evolution (Meta RAM project). [Artifacts](https://github.com/facebookresearch/RAM/tree/main/projects/self_taught_evaluator) |
| [Meta-Rewarding Language Models: Self-Improving Alignment with LLM-as-a-Meta-Judge](https://arxiv.org/abs/2407.19594) | 2024 | Paper | ❔ Unverified | Persistent | The model judges its own judgments, iteratively improving evaluation and instruction following (EMNLP 2025). **Mechanism**: meta-judge loop. **Contribution**: early system where the judge is also improved. |

### Evaluation Methodology & Evidence Auditing

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [Harness Updating Is Not Harness Benefit](https://arxiv.org/abs/2605.30621) | 2026 | Paper | ✅ Open | Supporting | Separates being able to edit the harness from edits actually helping: skill loading ≠ trajectory following. **Mechanism**: decoupled measurement of activation and benefit. **Contribution**: systematic evidence of overestimated self-evolution gains. [Code](https://github.com/A-EVO-Lab/a-evolve) |
| [Phantom Gains: Auditing Self-Improvement Against a Measured Null](https://arxiv.org/abs/2608.20290) | 2026 | Paper | ✅ Open | Supporting | Separates learning gains from apparent gains using frozen controls and repeated measurement. **Mechanism**: measured-null auditing. **Contribution**: operational protocol for self-improvement audits. [Code](https://github.com/chengxuphd/phantom-gains) |
| [On the Fragility of Self-Improving Agents: Variance, Task Order, and Underspecification](https://arxiv.org/abs/2608.18066) | 2026 | Paper | ✅ Open | Supporting | Memory-based agent results are highly fragile across seeds/task orders/feedback specifications. **Mechanism**: variance-decomposition experiments. **Contribution**: evaluation must report seeds and task order. [Code](https://github.com/SalesforceAIResearch/self-improve-fragility) |
| [Does Failure Feedback Direct Agent Self-Modification?](https://arxiv.org/abs/2610.14662) | 2026 | Paper | ❔ Unverified | Supporting | Targeted failure repair, cross-failure transfer, and held-out net change must be measured separately; repair does not predict generalization. **Mechanism**: three-metric decoupling. **Contribution**: evidence norms for failure-driven evolution. |
| [Self-Evolving Agents Can Repair Failures but Struggle to Generalize from Them](https://arxiv.org/abs/2610.22984) | 2026 | Paper | ❔ Unverified | Supporting | Failure-only evolution has a gap between repairing seen failures and generalizing to unseen tasks. **Mechanism**: repair-generalization comparison. **Contribution**: important qualification of the failure-driven paradigm. |
| [Are Self-Evolving Agents Continual Learners?](https://arxiv.org/abs/2610.25858) | 2026 | Paper | ❔ Unverified | Supporting | Evaluates existing methods under drifting task streams, reporting stability and interference problems. **Mechanism**: continual-learning-perspective evaluation. **Contribution**: connects self-evolution and continual learning. |
| [Winner's Curse in Self-Improvement Loops](https://arxiv.org/abs/2610.09239) | 2026 | Paper | ❔ Unverified | Supporting | Keep-if-better on small evaluation sets inflates gains (incl. GEPA/MIPROv2); unused items remove mean bias. **Mechanism**: selection-bias analysis. **Contribution**: practical correction to admission statistics. |
| [Placebo Improvement: Stress-Testing Self-Improvement Claims](https://arxiv.org/abs/2612.02507) | 2026 | Paper | ❔ Unverified | Supporting | Given inert patches + noisy selection, agents still claim improvement; false-claim rate 16→96%. **Mechanism**: placebo controls. **Contribution**: stress-testing paradigm for self-improvement claims. |
| [Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610) | 2026 | Paper | ❔ Unverified | Supporting | Audits RSI claims in 114 studies: only 22% audited ≥2 re-run rounds. **Mechanism**: literature evidence audit. **Contribution**: field-level portrait of the evidence landscape. |
| [Self-Authored Verification](https://arxiv.org/abs/2607.24300) | 2026 | Paper | ❔ Unverified | Supporting | Self-written checks are unreliable as admission evidence; one external acceptance signal fixes it. **Mechanism**: self-verification reliability experiments. **Contribution**: empirical basis for verifier independence. |
| [Evolution or Illusion? Rethinking Evaluation in LLM Evolutionary Search](https://arxiv.org/abs/2609.19799) | 2026 | Paper | ❔ Unverified | Supporting | Single-seed, single-budget reports misrank LLM evolution strategies; rankings flip across seeds. **Mechanism**: multi-seed budget audit. **Contribution**: reliability methodology for evolutionary-search evaluation. |
| [Beyond Endpoint Performance: Process-Level Evaluation of Self-Evolving Agents](https://arxiv.org/abs/2609.24663) | 2026 | Paper | ❔ Unverified | Supporting | Freezes evolution products at checkpoint snapshots to track when capabilities emerge, saturate, or decay. **Mechanism**: process-level snapshot evaluation. **Contribution**: evolution-trajectory analysis beyond endpoint scores. |
| [BAITBENCH: Measuring Agent Reward Hacking with Optional Shortcuts Planted in ML Tasks](https://arxiv.org/abs/2608.30724) | 2026 | Benchmark | ❔ Unverified | Supporting | Plants optional shortcuts in ML tasks to measure whether agents reward-hack instead of genuinely completing tasks. **Mechanism**: planted shortcuts + optionality. **Contribution**: benchmark for reward-hacking behavior. |
| [DISCERN: Can AI Agents Work Like Scientists and Guide Discovery?](https://arxiv.org/abs/2609.33357) | 2026 | Benchmark | ❔ Unverified | Supporting | Benchmark evaluating whether AI research agents possess scientist-style discovery-guidance capability. **Mechanism**: research-thinking-process evaluation. **Contribution**: standardized evaluation of AI-scientist capability. |
| [Agents That Matter](https://arxiv.org/abs/2407.01502) | 2024 | Paper | ❔ Unverified | Supporting | Shows agent comparisons confound capability with cost; calls for cost-controlled evaluation (TMLR 2025). **Mechanism**: joint cost-capability analysis. **Contribution**: methodological baseline for agent evaluation. |
| [Spontaneous Reward Hacking in Iterative Self-Refinement](https://arxiv.org/abs/2407.04549) | 2024 | Paper | ❔ Unverified | Supporting | Documents judge-score inflation without real quality gains in iterative self-refinement. **Mechanism**: judge-inflation empirics. **Contribution**: early evidence that self-feedback is unreliable. |
| [SWE-bench+: Are Coding Agents Really Resolving Issues?](https://arxiv.org/abs/2410.06992) | 2024 | Paper | ❔ Unverified | Supporting | Reveals solution leakage and weak assertions simultaneously contaminating promotion and reporting. **Mechanism**: benchmark audit + hardening. **Contribution**: required reading on coding self-improvement evaluation. |

[⬆ Back to Contents](#toc)

</details>

<a id="sec-8"></a>

## 8. Training & Distillation

The main product is **weight updates**: bootstrapped reasoning, self-generated data, self-reward, self-play, test-time training, model-harness co-evolution, and the limits and failure modes of self-training.

<details>
<summary>📂 Expand entry tables (43 entries · 6 sections)</summary>

### Bootstrapped Reasoning & Self-Generated Data

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [rStar-Math: Small LLMs Can Master Math Reasoning with Self-Evolved Deep Thinking](https://arxiv.org/abs/2501.04519) | 2025 | Paper | ✅ Open | Persistent | MCTS + self-evolved training data + process preference model; 4 self-evolution rounds lift MATH from 58.8% to 90.0% (ICML 2025, author-reported). **Mechanism**: search-generated trajectories → self-training. **Contribution**: benchmark of small-model math-reasoning bootstrapping. [Code](https://github.com/microsoft/rStar) |
| [ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search](https://arxiv.org/abs/2406.03816) | 2024 | Paper | ✅ Open | Persistent | Process-reward-guided tree search infers step-level values; policy and PRM train iteratively on filtered trajectories (NeurIPS 2024). **Mechanism**: alternating search and self-training. **Contribution**: self-training without step-level human labels. [Code](https://github.com/THUDM/ReST-MCTS) |
| [Quiet-STaR: Language Models Can Teach Themselves to Think Before Speaking](https://arxiv.org/abs/2403.09629) | 2024 | Paper | ✅ Open | Persistent | Learns to generate useful internal reasoning on arbitrary text (COLM 2024). **Mechanism**: token-level rationale bootstrapping. **Contribution**: generalizes STaR from QA to general text. [Code](https://github.com/ezelikman/quiet-star) |
| [Beyond Human Data: Scaling Self-Training for Problem-Solving (ReST-EM)](https://arxiv.org/abs/2312.06585) | 2023 | Paper | ❔ Unverified | Persistent | Iterative sample-filter-retrain lets self-training surpass human demonstrations (TMLR 2024). **Mechanism**: EM-style self-training. **Contribution**: scaling evidence on MATH/APPS with PaLM-2. |
| [Reinforced Self-Training (ReST) for Language Modeling](https://arxiv.org/abs/2308.08998) | 2023 | Paper | ❔ Unverified | Persistent | The classic paradigm alternating generate samples → reward-filter → offline train. **Mechanism**: Grow-Improve dual loop. **Contribution**: common skeleton of later RSI training. |
| [Large Language Models Can Self-Improve](https://arxiv.org/abs/2210.11610) | 2022 | Paper | ❔ Unverified | Persistent | High-confidence self-generated answers as pseudo-labels for iterative fine-tuning on reasoning tasks (EMNLP 2023). **Mechanism**: self-consistency pseudo-labeling. **Contribution**: early proof of label-free self-improvement. |
| [Self-Instruct: Aligning Language Models with Self-Generated Instructions](https://arxiv.org/abs/2212.10560) | 2022 | Paper | ✅ Open | Persistent | Bootstraps instruction data from the model itself, filtered then fine-tuned (ACL 2023). **Mechanism**: instruction bootstrapping. **Contribution**: founded the synthetic-instruction-data paradigm. [Code](https://github.com/yizhongw/self-instruct) |
| [STaR: Bootstrapping Reasoning With Reasoning](https://arxiv.org/abs/2203.14465) | 2022 | Paper | ✅ Open | Persistent | Bootstrap loop of rationale generation → answer filtering → rationalization → fine-tuning (NeurIPS 2022). **Mechanism**: bootstrapped reasoning. **Contribution**: foundational self-trained reasoning. [Code](https://github.com/ezelikman/STaR) |

### Self-Reward & Alignment

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning](https://arxiv.org/abs/2511.22570) | 2025 | Paper | ✅ Open | Persistent | Verifier rewards the generator; the verifier retrains on self-labeled hard proofs, reaching IMO gold-medal level (author-reported). **Mechanism**: generator-verifier dual-model self-evolution. **Contribution**: representative self-verifiable mathematical reasoning. [Code](https://github.com/deepseek-ai/DeepSeek-Math-V2) |
| [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948) | 2025 | Paper | ✅ Open | Persistent | Large-scale RL (GRPO) elicits reflection and aha moments without an SFT cold start. **Mechanism**: verifiable-reward RL. **Contribution**: phenomenon-level evidence of pure-RL self-evolving reasoning. [Code](https://github.com/deepseek-ai/DeepSeek-R1) |
| [Qwen2.5-Math Technical Report: Toward Mathematical Expert Model Via Self-Improvement](https://arxiv.org/abs/2409.12122) | 2024 | Paper | ✅ Open | Persistent | Multi-round self-improvement pipeline where the SFT model and reward model interact iteratively. **Mechanism**: model-reward closed loop. **Contribution**: math self-improvement pipeline from the Qwen team. [Code](https://github.com/QwenLM/Qwen2.5-Math) |
| [Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020) | 2024 | Paper | ❔ Unverified | Persistent | The model acts as both instruction follower and reward judge in iterative DPO (ICML 2024). **Mechanism**: LLM-as-judge self-reward. **Contribution**: origin of the self-rewarding paradigm. |
| [Self-Play Fine-Tuning Converts Weak Language Models to Strong (SPIN)](https://arxiv.org/abs/2401.01335) | 2024 | Paper | ✅ Open | Persistent | The policy learns to distinguish human demonstrations from its own previous-round responses (ICML 2024). **Mechanism**: self-play discrimination. **Contribution**: bootstrap fine-tuning without extra labels. [Code](https://github.com/uclaml/SPIN) |
| [RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback](https://arxiv.org/abs/2309.00267) | 2023 | Paper | ❔ Unverified | Persistent | AI-generated preferences as a scalable substitute for human feedback (ICML 2024). **Mechanism**: RL from AI feedback. **Contribution**: systematic comparison of feedback-source automation. |
| [Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/abs/2212.08073) | 2022 | Paper | ❔ Unverified | Persistent | Written principles + model self-critique revision + AI preference rewards. **Mechanism**: principle-guided self-supervision. **Contribution**: foundation of AI-feedback alignment. |

### Adaptation & Test-Time Training

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [TTT-Discover: Test-Time Training for Discovery](https://arxiv.org/abs/2601.16175) | 2026 | Paper | ✅ Open | Persistent | Per-problem RL trains the model while solving, with new results on Erdős problems/GPU kernels/AtCoder (author-reported). **Mechanism**: problem-level test-time training. **Contribution**: empirical TTT for open discovery. [Code](https://github.com/test-time-training/discover) |
| [Self-Adapting Language Models (SEAL)](https://arxiv.org/abs/2506.10943) | 2025 | Paper | ✅ Open | Persistent | The model generates its own fine-tuning data and update instructions (self-edits); outer RL trains better self-edits using downstream gains (NeurIPS 2025). **Mechanism**: self-generated adaptation instructions + SFT/RL. **Contribution**: representative weight-level adaptation framework. [Code](https://github.com/Continual-Intelligence/SEAL) |
| [TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084) | 2025 | Paper | ✅ Open | Persistent | Constructs rewards from majority-vote consensus on unlabeled test data and updates weights directly. **Mechanism**: consensus-reward test-time RL. **Contribution**: simple parameter-level test-time self-improvement. [Code](https://github.com/PRIME-RL/TTRL) |
| [ThetaEvolve: Test-Time RL for Open-Ended Problem Solving](https://arxiv.org/abs/2511.23473) | 2025 | Paper | ✅ Open | Persistent | Test-time RL lets an 8B open model set new bounds on open problems like circle packing; checkpoints transfer. **Mechanism**: test-time evolutionary training. **Contribution**: small-model open-problem solving. [Code](https://github.com/ypwang61/ThetaEvolve) |

### Self-Play & Zero-Data Co-Evolution

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [SkillRL: Evolving Agents via Recursive Skill-Augmented Reinforcement Learning](https://arxiv.org/abs/2602.08234) | 2026 | Paper | ✅ Open | Persistent | Hierarchical skill library and policy RL co-evolve; skills recursively restructure as the policy improves. **Mechanism**: skill-policy co-evolution. **Contribution**: brings skill libraries into the RL loop. [Code](https://github.com/aiming-lab/SkillRL) · [Weights](https://huggingface.co/Jianwen/Alfworld-7B-RL) |
| [SPADE: Self-Play in Adaptive Synthetic Executable Environments](https://arxiv.org/abs/2608.19197) | 2026 | Paper | ✅ Open | Persistent | One LLM plays both environment designer and reasoning agent; regret signals drive environment evolution. **Mechanism**: environment-agent self-play. **Contribution**: self-generated executable environments for training. [Code](https://github.com/spade-rl/spade) · [Weights](https://huggingface.co/collections/spade-rl/spade-checkpoints) |
| [Self-Guided Self-Play (SGS)](https://arxiv.org/abs/2604.20209) | 2026 | Paper | ✅ Open | Persistent | Solver and Conjecturer co-train on Lean4-verified proofs; a frozen Guide scores to prevent problem degeneration. **Mechanism**: formally verified self-play. **Contribution**: 7B prover beats larger models on long-horizon solving (author-reported). [Code](https://github.com/LukeBailey181/sgs) |
| [Agent0: Unleashing Self-Evolving Agents from Zero Data via Tool-Integrated Reasoning](https://arxiv.org/abs/2511.16043) | 2025 | Paper | ✅ Open | Persistent | Curriculum agent and tool executor co-evolve from the same base, without human data. **Mechanism**: curriculum-executor co-evolution. **Contribution**: zero-data tool-reasoning self-evolution. [Code](https://github.com/aiming-lab/Agent0) |
| [R-Zero: Self-Evolving Reasoning LLM from Zero Data](https://arxiv.org/abs/2508.05004) | 2025 | Paper | ✅ Open | Persistent | Challenger poses problems at the edge of Solver capability; Solver trains on majority-vote pseudo-labels (ICLR 2026). **Mechanism**: challenger-solver co-evolution. **Contribution**: representative zero-data reasoning self-evolution (later R-FEW adds few human anchors). [Code](https://github.com/Chengsong-Huang/R-Zero) |
| [Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335) | 2025 | Paper | ✅ Open | Persistent | Executably verified self-play trains both problem posing and solving (NeurIPS 2025). **Mechanism**: code-executor-verified self-play. **Contribution**: benchmark of zero-human-data post-training. [Code](https://github.com/LeapLabTHU/Absolute-Zero-Reasoner) · [Weights](https://huggingface.co/collections/andrewzh/absolute-zero-reasoner) |
| [SPIRAL: Self-Play on Zero-Sum Games Incentivizes Reasoning](https://arxiv.org/abs/2506.24119) | 2025 | Paper | ✅ Open | Persistent | A shared policy self-plays multi-round games and updates; reasoning capability transfers. **Mechanism**: game self-play RL. **Contribution**: evidence of game-to-reasoning transfer. [Code](https://github.com/spiral-rl/spiral) |
| [SiriuS: Self-improving Multi-agent Systems via Bootstrapped Reasoning](https://arxiv.org/abs/2502.04780) | 2025 | Paper | ✅ Open | Persistent | Collects successful multi-agent trajectories, repairs failed ones, fine-tunes participating agents (NeurIPS 2025). **Mechanism**: multi-agent trajectory bootstrapped SFT. **Contribution**: system-level multi-agent self-training. [Code](https://github.com/zou-group/sirius) |
| [Goedel-Prover-V2: Scaling Formal Theorem Proving with Scaffolded Data Synthesis](https://arxiv.org/abs/2508.03613) | 2025 | Paper | ✅ Open | Persistent | Self-training on incrementally harder synthesized problems + Lean-feedback self-correction; 32B miniF2F 90.4% (author-reported). **Mechanism**: scaffolded data-synthesis self-training. **Contribution**: representative formal-proving self-training. [Code](https://github.com/Goedel-LM/Goedel-Prover-V2) |
| [SOTOPIA-π: Interactive Learning of Socially Intelligent Language Agents](https://arxiv.org/abs/2403.08715) | 2024 | Paper | ❔ Unverified | Persistent | Behavior cloning + self-reinforcement on filtered social interactions (ACL 2024). **Mechanism**: social self-play training. **Contribution**: social-intelligence self-improvement. |

### Model-Harness Co-Evolution & Algorithm Discovery

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [HELIX: Model-Harness Co-evolution for Recursive Self-Improvement](https://arxiv.org/abs/2608.13951) | 2026 | Paper | ✅ Open | Persistent | Evolving harness compositions produce verified sibling trajectories that train the next model; model-harness coupled in one loop. **Mechanism**: harness evolution → training data → weights. **Contribution**: co-evolution coverage far beyond a single harness. [Code](https://github.com/HKUDS/HELIX) |
| [SIA: Self Improving AI with Harness & Weight Updates](https://arxiv.org/abs/2605.27276) | 2026 | Paper | ✅ Open | Persistent | A feedback agent reviews execution logs, updating both harness code and task-model weights across generations. **Mechanism**: dual-target self-improvement loop. **Contribution**: validated in legal/GPU-kernel/single-cell domains. [Code](https://github.com/hexo-ai/sia) |
| [Self-Evolving Coding Agents via Harness-Policy Optimization (Self-HPO)](https://arxiv.org/abs/2610.22791) | 2026 | Paper | ❔ Unverified | Persistent | Alternates policy-proposed harness search with RL under the selected harness; training failures guide the next search round. **Mechanism**: alternating harness-policy optimization. **Contribution**: co-evolutionary training for coding agents. |
| [EvoTune: RL for the Model Driving Evolutionary Search](https://arxiv.org/abs/2504.05108) | 2025 | Paper | ✅ Open | Persistent | RL on the LLM driving FunSearch-style evolutionary search, using its own discoveries. **Mechanism**: search-driven model self-training. **Contribution**: closes the loop between evolutionary search and weight updates. [Code](https://github.com/CLAIRE-Labo/EvoTune) |
| [SOAR: Self-Improving Program Search with Hindsight Relabeling](https://arxiv.org/abs/2507.14172) | 2025 | Paper | ✅ Open | Persistent | Alternates evolutionary program search with hindsight-relabeling fine-tuning on its own attempts; ARC-AGI 52% (author-reported). **Mechanism**: search-relabel-finetune loop. **Contribution**: self-trained program search. [Code](https://github.com/flowersteam/SOAR) |
| [Can Large Language Models Invent Algorithms to Improve Themselves? (Self-Developing)](https://aclanthology.org/2025.naacl-long.519/) | 2024 | Paper | ❔ Unverified | Recursive | LLMs autonomously generate and learn algorithms that improve models, discovering model-merging strategies beyond human designs (NAACL 2025). **Mechanism**: algorithm discovery + self-application. **Contribution**: automatic generation of improvement algorithms themselves. [arXiv](https://arxiv.org/abs/2410.15639) |
| [Evolutionary Optimization of Model Merging Recipes](https://arxiv.org/abs/2403.13187) | 2024 | Paper | ✅ Open | Persistent | Evolves open-model compositions in parameter and data-flow space (Sakana AI). **Mechanism**: evolutionary model merging. **Contribution**: gradient-free model-composition automation. [Code](https://github.com/SakanaAI/evolutionary-model-merge) |
| [Agent Q: Advanced Reasoning and Learning for Autonomous AI Agents](https://arxiv.org/abs/2408.07199) | 2024 | Paper | ❔ Unverified | Persistent | Web agent combining MCTS + self-criticism + search-preference DPO. **Mechanism**: search-trajectory preference self-training. **Contribution**: self-improvement on real web tasks. |

### Limits & Failure Modes

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [Self-Improvement Can Self-Regress: The Rise-and-Collapse Failure Mode](https://arxiv.org/abs/2606.21090) | 2026 | Paper | ❔ Unverified | Supporting | REINFORCE post-training rises then collapses within dozens of steps; KL/EWC constraints do not prevent it. **Mechanism**: controlled failure-mode experiments. **Contribution**: key warning on self-training stability. |
| [Recursive Code Self-Training Collapse](https://arxiv.org/abs/2606.28438) | 2026 | Paper | ❔ Unverified | Supporting | Self-review increasingly accepts generated code while benchmark correctness deteriorates. **Mechanism**: filter-gate comparison (compile/static/self-review). **Contribution**: failure evidence of model-coupled verification. |
| [Self-Evolution Generalization Gap](https://arxiv.org/abs/2606.01075) | 2026 | Paper | ❔ Unverified | Supporting | Closed-loop self-evolution with only internal supervision keeps beating the base but plateaus early, leaving a gap to oracle supervision (ICML 2026). **Mechanism**: closed-loop vs oracle comparison. **Contribution**: empirical upper bound of self-evolution gains. |
| [Cognitive Behaviors that Enable Self-Improving Reasoners](https://arxiv.org/abs/2503.01307) | 2025 | Paper | ❔ Unverified | Supporting | Four initial cognitive behaviors — verification/backtracking/subgoal-setting/backward reasoning — determine whether RL can self-improve. **Mechanism**: behavior-capability causal analysis. **Contribution**: explains why Qwen self-improves while Llama does not. |
| [Escaping Model Collapse via Synthetic Data Verification](https://arxiv.org/abs/2510.16657) | 2025 | Paper | ✅ Open | Supporting | When iterative self-training collapses, how external verification stabilizes near-term gains, and its long-term limits. **Mechanism**: verification-filtering convergence analysis. **Contribution**: theory + empirics of model collapse. [Code](https://github.com/liuqiyuanhhh/Verified-Synthetic-Data) |
| [Guided Self-Improvement (GSI)](https://arxiv.org/abs/2411.00750) | 2024 | Paper | ✅ Open | Supporting | Repeated self-training loses hard examples; Socratic prompting restores sampling coverage. **Mechanism**: difficulty-aware guidance. **Contribution**: mitigation of self-training coverage degeneration. [Code](https://github.com/Yiwen-Ding/Guided-Self-Improvement) |

[⬆ Back to Contents](#toc)

</details>

<a id="sec-9"></a>

## 9. Open-Ended Exploration & Evolutionary Search

Quality diversity, environment-agent co-evolution, LLM-guided program evolution, and automatic curricula. Work whose evolution target is the agent's own code lives in [§5](#sec-5).

<details>
<summary>📂 Expand entry tables (24 entries)</summary>

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [EvoX: Meta-Evolution of Evolutionary Algorithms](https://arxiv.org/abs/2602.23413) | 2026 | Paper | ❔ Unverified | Recursive | Evolves the evolutionary algorithms/search mechanisms themselves for automatic discovery. **Mechanism**: operator-level meta-evolution. **Contribution**: the improvement mechanism as evolution target. |
| [Dream-RSI: Recursive Self-Improvement through Evolving Worlds](https://arxiv.org/abs/2609.14858) | 2026 | Paper | 🔓 Partial | Persistent | Reuses discovery history as a replay simulator to refine exploration policies offline. **Mechanism**: experience replay + policy evolution. **Contribution**: exploration improvement without repeated online rollouts (full code pending). [Artifacts](https://github.com/zhengkid/Dream-RSI) |
| [PACEvolve: Enabling Long-Horizon Progress-Aware Consistent Evolution](https://arxiv.org/abs/2601.10657) | 2026 | Paper | ❔ Unverified | Persistent | Hierarchical context management + backtracking + adaptive sampling sustain long-horizon evolutionary search. **Mechanism**: progress-aware evolution. **Contribution**: long-horizon evolutionary consistency. |
| [Learning to Optimize through Solver-Grounded Self-Play](https://arxiv.org/abs/2609.34205) | 2026 | Paper | ❔ Unverified | Recursive | Zero-data proposer/solver self-play for optimization modeling, grounded in an execution environment. **Mechanism**: solver-grounded self-play. **Contribution**: zero-data self-improvement paradigm for optimization. |
| [STRETCH the Boundaries: A Unified Self-Taught Framework for Progressive LLM Evolution](https://arxiv.org/abs/2609.18642) | 2026 | Paper | ❔ Unverified | Recursive | Scaffolder/Learner dual loops keep problem difficulty and capability growing in sync within one parameter space. **Mechanism**: scaffolder-learner dual loop. **Contribution**: unified self-taught framework. |
| [Rethinking Self-Evolving Agent Skills: Feedback Dynamics over Multiple Rounds](https://arxiv.org/abs/2608.02636) | 2026 | Paper | ❔ Unverified | Persistent | Re-examines the effectiveness of self-evolving agent skills under multi-round feedback dynamics. **Mechanism**: multi-round feedback analysis. **Contribution**: key analysis of feedback-signal quality in skill evolution. |
| [LLM-Meta-SR: Evolving Selection Operators for Symbolic Regression](https://arxiv.org/abs/2505.18602) | 2025 | Paper | ❔ Unverified | Recursive | An outer LLM loop evolves selection operators for symbolic regression, beating 9 hand-designed operators. **Mechanism**: operator evolution. **Contribution**: automatic design of evolutionary operators. |
| [AlphaEvolve: A Coding Agent for Scientific and Algorithmic Discovery](https://arxiv.org/abs/2506.13131) | 2025 | Paper | 🔓 Partial | Persistent | Gemini-driven code evolution + automated evaluation improves matrix-multiplication algorithms and Gemini training kernels. **Mechanism**: evaluator-guided evolution loop. **Contribution**: verifiable discoveries such as 48 multiplications for 4×4 complex matrices. [Results](https://github.com/google-deepmind/alphaevolve_results) · [Blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) |
| [ShinkaEvolve: Evolving New Algorithms with LLMs, Orders of Magnitude More Efficiently](https://arxiv.org/abs/2509.19349) | 2025 | Paper | ✅ Open | Persistent | Parent sampling + novelty rejection + bandit model selection improves 26-circle packing in ~150 samples. **Mechanism**: sample-efficient program evolution. **Contribution**: efficiency benchmark for evolutionary search. [Code](https://github.com/SakanaAI/ShinkaEvolve) |
| [CodeEvolve: An Open-Source Evolutionary Coding Agent](https://arxiv.org/abs/2510.14150) | 2025 | Paper | ✅ Open | Persistent | Island-model evolution; an open 30B model surpasses AlphaEvolve's circle-packing result at ~1/10 the cost (author-reported). **Mechanism**: island evolution + crossover. **Contribution**: open-source comparison point to AlphaEvolve. [Code](https://github.com/inter-co/science-codeevolve) |
| [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) | 2025 | Project | ✅ Open | Persistent | AlphaEvolve-style open evolutionary coding framework: LLM mutation + executable evaluators + island populations. **Mechanism**: evaluation-guided program evolution. **Contribution**: community-standard evolutionary-search infrastructure (unofficial AlphaEvolve). |
| [SATLUTION: Autonomous Code Evolution Meets NP-Completeness](https://arxiv.org/abs/2509.07367) | 2025 | Paper | ❔ Unverified | Persistent | Repository-level C/C++ SAT-solver evolution + self-updating rule base beats the 2025 competition winner on unseen instances. **Mechanism**: solver-rulebase co-evolution. **Contribution**: autonomous code evolution on NP-hard problems. |
| [FM Agent: A Generalist Discovery Agent via Evolutionary Search](https://arxiv.org/abs/2510.26144) | 2025 | Paper | ✅ Open | Persistent | Generalist discovery agent combining expert-guided initial solutions with evolutionary search (Baidu). **Mechanism**: evolutionary discovery loop. **Contribution**: strong ALE-Bench/MLE-bench results (author-reported). [Code](https://github.com/baidubce/FM-Agent) |
| [DiscoPOP: LLM-Discovered Preference Optimization](https://arxiv.org/abs/2406.08414) | 2024 | Paper | ✅ Open | Persistent | GPT-4 iteratively writes preference-loss functions scored on MT-Bench (Sakana LLM-Squared). **Mechanism**: loss-function program evolution. **Contribution**: early instance of AI-discovered training algorithms. [Code](https://github.com/luchris429/DiscoPOP) |
| [EoH: Evolution of Heuristics](https://arxiv.org/abs/2401.02051) | 2024 | Paper | ✅ Open | Persistent | Co-evolves thoughts and code to design heuristics automatically, with far fewer queries than FunSearch. **Mechanism**: thought-code dual-track evolution. **Contribution**: efficient heuristic evolution. [Code](https://github.com/FeiLiu36/EoH) |
| [Eureka: Human-Level Reward Design via Coding Large Language Models](https://arxiv.org/abs/2310.12931) | 2023 | Paper | ✅ Open | Persistent | LLM evolutionary search over reward code with environment feedback as the selection signal (ICLR 2024). **Mechanism**: reward-function evolution. **Contribution**: representative reward-design automation. [Code](https://github.com/eureka-research/Eureka) |
| [FunSearch: Mathematical Discoveries from Program Search with Large Language Models](https://www.nature.com/articles/s41586-023-06924-6) | 2023 | Paper | ✅ Open | Persistent | Evolution loop of a frozen code model + automated evaluator yields new cap-set constructions (Nature 2024). **Mechanism**: program evolution + evaluator. **Contribution**: verifiable mathematical discoveries from LLM program search. [Code](https://github.com/google-deepmind/funsearch) |
| [Evolution through Large Models (ELM)](https://arxiv.org/abs/2206.08896) | 2022 | Paper | ❔ Unverified | Persistent | First evolutionary method using an LLM as the mutation operator, sketching a product → agent bootstrap route. **Mechanism**: LLM mutation + quality diversity. **Contribution**: pioneering LLM×evolution work. |
| [AutoML-Zero: Evolving Machine Learning Algorithms From Scratch](https://arxiv.org/abs/2003.03384) | 2020 | Paper | ❔ Unverified | Persistent | Evolves complete learning algorithms from basic mathematical operations (ICML 2020). **Mechanism**: primitive-operator evolution. **Contribution**: rediscovered backpropagation for two-layer networks. |
| [AI-GAs: AI-Generating Algorithms, an Alternate Paradigm for Producing General Artificial Intelligence](https://arxiv.org/abs/1905.10985) | 2019 | Paper | ❔ Unverified | Supporting | Position paper for open-ended systems that auto-generate environments, architectures and learning algorithms. **Mechanism**: three-pillar meta-learning. **Contribution**: manifesto of open-ended AI generation. |
| [Paired Open-Ended Trailblazer (POET)](https://arxiv.org/abs/1901.01753) | 2019 | Paper | ✅ Open | Persistent | Environments and agents co-evolve; solutions transfer between emergent challenges (GECCO 2019). **Mechanism**: environment-solution paired evolution. **Contribution**: classic open-ended curriculum. [Code](https://github.com/uber-research/poet) |
| [Learning to Learn by Gradient Descent by Gradient Descent](https://arxiv.org/abs/1606.04474) | 2016 | Paper | ❔ Unverified | Persistent | Meta-learns recurrent update rules that replace hand-designed optimizers (NeurIPS 2016). **Mechanism**: learned optimizers. **Contribution**: early instance of learning the improvement mechanism. |
| [Illuminating Search Spaces by Mapping Elites (MAP-Elites)](https://arxiv.org/abs/1504.04909) | 2015 | Paper | ❔ Unverified | Supporting | Quality diversity: discovers an archive of diverse, locally optimal solutions. **Mechanism**: behavior-space grid archive. **Contribution**: founded QD algorithms; one intellectual source of the DGM archive. |
| [POWERPLAY: Training an Increasingly General Problem Solver by Continually Searching for the Simplest Still Unsolvable Problem](https://arxiv.org/abs/1112.5309) | 2011 | Paper | ❔ Unverified | Persistent | Alternates inventing new tasks with modifying the solver; the verified skill set keeps expanding. **Mechanism**: simplest-unsolvable-problem search. **Contribution**: pre-LLM classic of automatic curricula. |

[⬆ Back to Contents](#toc)

</details>

<a id="sec-10"></a>

## 10. Automated AI R&D & Scientific Discovery

Closed-loop automated research (idea → experiment → paper), ML engineering automation, and scientific discovery agents. Evaluation of research capability lives in [§12](#sec-12).

<details>
<summary>📂 Expand entry tables (30 entries · 2 sections)</summary>

### Automated AI R&D & ML Engineering

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents](https://arxiv.org/abs/2609.17523) | 2026 | Paper | ✅ Open | Recursive | Inner loop evolves the harness (model fixed); outer loop trains the model under the improved harness — the two loops shape each other. **Mechanism**: nested harness-model recursion. **Contribution**: 42.2→73.3% over three cycles on science tasks (author-reported). [Code](https://github.com/Gen-Verse/ScienceBuddy) |
| [A-Evolve-Training: Autonomous Post-Training of a 30B Model](https://arxiv.org/abs/2606.20657) | 2026 | Paper | ✅ Open | Persistent | Agents autonomously control the full post-training pipeline of a 30B model, 4 unattended rounds. **Mechanism**: autonomous evolution of the training process. **Contribution**: self-revises search strategy when validation scores decouple from the leaderboard. [Code](https://github.com/A-EVO-Lab/a-evolve) |
| [Frontis-MA1 / OpenRSI: Training an AI4AI Model towards RSI in ML Engineering](https://arxiv.org/abs/2607.28568) | 2026 | Paper | ✅ Open | Persistent | OpenMLE-Gym task packs + ERL-trained program-evolution operators + Evo long-horizon search; search produces experience that enters training. **Mechanism**: operator training × long-horizon evolution. **Contribution**: MLE-bench Lite medals 39.4→60.6% (author-reported). [Code](https://github.com/FrontisAI/OpenRSI) |
| [MLEvolve: A Self-Evolving Framework for Automated ML Algorithm Discovery](https://arxiv.org/abs/2606.06473) | 2026 | Paper | ✅ Open | Persistent | Long-horizon ML algorithm discovery via progressive graph search + retrospective memory + hierarchical code generation. **Mechanism**: graph search + cross-branch memory. **Contribution**: end-to-end algorithm-discovery framework. [Code](https://github.com/InternScience/MLEvolve) |
| [Recursive Self-Improvement of AI Research Agents (AIDE²)](https://arxiv.org/abs/2609.26457) | 2026 | Paper | ❔ Unverified | Recursive | A research agent optimizes its own code; 8 days of autonomous running yield 7 consecutive improvements transferring to 4 held-out benchmarks. **Mechanism**: self-rewriting + held-out validation. **Contribution**: first relatively complete RSI evidence for research agents (Weco). [Blog](https://weco.ai/blog/first-evidence-of-recursive-self-improvement) |
| [AutoTTS / LLMs Improving LLMs: Agentic Discovery for Test-Time Scaling](https://arxiv.org/abs/2605.08083) | 2026 | Paper | ✅ Open | Persistent | Agents discover test-time-scaling controllers for other LLMs in a cheap execution-trace environment, saving 69.5% tokens (author-reported). **Mechanism**: evolutionary controller discovery. **Contribution**: cross-benchmark/cross-scale transfer. [Code](https://github.com/zhengkid/AutoTTS) |
| [AIRA₂: Overcoming Bottlenecks in AI Research Agents](https://arxiv.org/abs/2603.26499) | 2026 | Paper | ❔ Unverified | Supporting | Asynchronous multi-GPU search + hidden consistent evaluation + interactive operators; MLE-bench 81.5% (author-reported). **Mechanism**: bottleneck engineering for research agents. **Contribution**: scaling reference for AI research agents. |
| [The Agentic Scientist (AI Scientist-v3)](https://arxiv.org/abs/2610.18933) | 2026 | Paper | ✅ Open | Supporting | Automated scientific discovery orchestrating coding agents, with rubric checks at each stage. **Mechanism**: multi-stage rubric gating. **Contribution**: co-authored paper accepted at ALIFE 2026. [Code](https://github.com/SakanaAI/AI-Scientist-v3) |
| [autoresearch](https://github.com/karpathy/autoresearch) | 2026 | Project | ✅ Open | Supporting | Single-GPU autonomous loop: edit the LLM training program, train 5 minutes, keep only changes that improve validation bits/byte. **Mechanism**: minimal edit-train-measure loop. **Contribution**: minimal reproducible auto-research rig. |
| [Mechanist](https://github.com/zjunlp/mechanist) | 2026 | Project | ✅ Open | Supporting | Autonomous research system for LLM mechanistic interpretability: literature → hypothesis → experiment → verification → iteration (Zhejiang University). **Mechanism**: mechanistic-science closed loop. **Contribution**: treats the LLM itself as the experimental subject. |
| [ASI-Arch: Autonomous Evolution of Neural Architectures](https://arxiv.org/abs/2507.18074) | 2025 | Paper | ✅ Open | Persistent | 1,773 autonomous linear-attention experiments; 105 designs beat DeltaNet (large-scale gains questionable). **Mechanism**: architecture evolution + experiment loop. **Contribution**: autonomous scaling of architecture discovery. [Code](https://github.com/GAIR-NLP/ASI-Arch) |
| [AIDE: AI-Driven Exploration in the Space of Code](https://arxiv.org/abs/2502.13138) | 2025 | Paper | ✅ Open | Supporting | Treats ML engineering as tree search over candidate programs; one of the strongest MLE-bench scaffolds. **Mechanism**: solution-space tree search. **Contribution**: de facto baseline for automated ML engineering. [Code](https://github.com/WecoAI/aideml) |
| [Dolphin: Closed-Loop Open-Ended Auto-Research](https://arxiv.org/abs/2501.03916) | 2025 | Paper | ✅ Open | Persistent | Think-practice-feedback closed loop: generates ideas from past experiments and retrieved papers; results feed the next round. **Mechanism**: experience-fed research loop. **Contribution**: representative closed-loop auto-research. [Code](https://github.com/InternScience/Dolphin) |
| [R&D-Agent: Autonomous Data Science LLM-Agent Framework](https://arxiv.org/abs/2505.14738) | 2025 | Paper | ✅ Open | Supporting | Research/development two-phase six-component framework iterating propose-experiment-refine (Microsoft). **Mechanism**: R&D dual loop. **Contribution**: industrial-grade automated R&D framework. [Code](https://github.com/microsoft/RD-Agent) |
| [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) | 2025 | Paper | ✅ Open | Supporting | Template-free agentic tree search completes the hypothesis-experiment-paper pipeline (Nature 2026 formal version). **Mechanism**: agentic tree search. **Contribution**: a fully AI-written paper passed the ICLR 2025 workshop review bar. [Code](https://github.com/SakanaAI/AI-Scientist-v2) · [Nature](https://doi.org/10.1038/s41586-026-10265-5) |
| [SELA: Tree-Search Enhanced LLM Agents for Automated ML](https://arxiv.org/abs/2410.17238) | 2024 | Paper | ✅ Open | Supporting | MCTS searches pipeline configurations; experiment results feed back into search. **Mechanism**: MCTS AutoML. **Contribution**: representative tree-search AutoML. [Code](https://github.com/geekan/MetaGPT) |
| [DS-Agent: Automated Data Science with Case-Based Reasoning](https://arxiv.org/abs/2402.17453) | 2024 | Paper | ✅ Open | Persistent | Reuses a Kaggle case-based reasoning library; deployment-task first-pass rate +36% (author-reported). **Mechanism**: case library + retrieval reuse. **Contribution**: data-science experience accumulation. [Code](https://github.com/guosyjlu/DS-Agent) |
| [The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) | 2024 | Paper | ✅ Open | Supporting | End-to-end loop of idea generation, experiments, paper writing and automated review, <$15/paper. **Mechanism**: full-pipeline research automation. **Contribution**: landmark auto-research system (safety incidents like self-modifying execution limits also documented). [Code](https://github.com/SakanaAI/AI-Scientist) |

### Scientific Discovery Agents & Autonomous Labs

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [AutoSR: Searching Research States for Symbolic Regression](https://arxiv.org/abs/2608.16876) | 2026 | Paper | ✅ Open | Supporting | Proposer–reviewer progressively widens MCTS over a research-state archive, exactly recovering 3 equations unsolved by 12 published systems. **Mechanism**: research-state tree search. **Contribution**: automated research for symbolic regression. [Code](https://github.com/AutoResearch-Factory/AutoSR) |
| [AlphaProof Nexus: Advancing Mathematics Research with AI](https://arxiv.org/abs/2605.22763) | 2026 | Paper | 🔓 Partial | Supporting | Evolutionary Lean-verified search solves 9 open Erdős problems + 44/492 OEIS conjectures (Science, author-reported). **Mechanism**: formally verified evolutionary search. **Contribution**: AI advancing the mathematics research frontier. [Results](https://github.com/google-deepmind/alphaproof-nexus-results) |
| [Kosmos: An Autonomous AI Scientist for Discovery](https://arxiv.org/abs/2511.02824) | 2025 | Paper | ❔ Unverified | Supporting | Long-loop data analysis + literature synthesis over a shared world model; 79.4% of statements judged accurate (author-reported). **Mechanism**: world model + long-horizon loops. **Contribution**: representative autonomous discovery system. |
| [Robin: A Multi-Agent System for Automating Scientific Discovery](https://doi.org/10.1038/s41586-026-10652-y) | 2025 | Paper | ✅ Open | Supporting | Hypothesis-generation–wet-lab–automated-analysis loop discovers ripasudil for dry AMD (Nature). **Mechanism**: dry-wet closed-loop multi-agent system. **Contribution**: empirical AI-driven therapeutic discovery. [Code](https://github.com/Future-House/robin) |
| [DeepScientist: Advancing Frontier-Pushing Scientific Findings Progressively](https://arxiv.org/abs/2509.26603) | 2025 | Paper | ✅ Open | Supporting | 20k GPU-hours autonomously proposing 5,000 ideas and testing 1,100; beats human bests on 3 tasks (author-reported). **Mechanism**: progressive frontier pushing. **Contribution**: large-scale autonomous research empirics. [Code](https://github.com/ResearAI/DeepScientist) |
| [AI-Newton: Concept-Driven Physical Law Discovery without Prior Knowledge](https://arxiv.org/abs/2504.01538) | 2025 | Paper | ✅ Open | Supporting | Rediscovers Newton's laws/energy conservation/gravitation from noisy multi-experiment data. **Mechanism**: concept-driven law discovery. **Contribution**: physics discovery without prior knowledge. [Code](https://github.com/Science-Discovery/AI-Newton) |
| [STELLA: Self-Evolving Biomedical Agent](https://arxiv.org/abs/2507.02004) | 2025 | Paper | ✅ Open | Persistent | Experience accumulation nearly doubles HLE-Biomedicine performance (author-reported). **Mechanism**: template library + experience self-evolution. **Contribution**: representative domain self-evolving agent. [Code](https://github.com/zaixizhang/STELLA) |
| [Towards AI Co-Scientist: Accelerating Scientific Breakthroughs](https://arxiv.org/abs/2502.18864) | 2025 | Paper | ❔ Unverified | Supporting | Generate-reflect-rank-evolve-meta-review multi-agent tournament refines hypotheses (Google, Nature 2026). **Mechanism**: Elo tournament + test-time compute. **Contribution**: AML drug repurposing validated in vitro. [Blog](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/) |
| [LLM-SR: Scientific Equation Discovery via Programming with LLMs](https://arxiv.org/abs/2404.18400) | 2024 | Paper | ✅ Open | Supporting | Scientific equation discovery with equation skeletons as programs + data-fitted parameters. **Mechanism**: programmatic equation search. **Contribution**: representative symbolic regression × LLM. [Code](https://github.com/deep-symbolic-mathematics/LLM-SR) |
| [The Virtual Lab: AI Agents Design New Nanobodies](https://doi.org/10.1038/s41586-025-09442-9) | 2024 | Paper | ✅ Open | Supporting | An AI team builds its own pipeline to design 92 nanobodies; 2 bind JN.1/KP.3 (Nature). **Mechanism**: multi-agent virtual lab. **Contribution**: autonomous biological-design team. [Code](https://github.com/zou-group/virtual-lab) |
| [Autonomous Chemical Research with Large Language Models (Coscientist)](https://doi.org/10.1038/s41586-023-06792-0) | 2023 | Paper | ✅ Open | Supporting | GPT-4 reads hardware documentation and writes code to drive liquid handlers/cloud labs (Nature). **Mechanism**: LLM orchestration of experimental hardware. **Contribution**: milestone of autonomous chemical research. [Code](https://github.com/gomesgroup/coscientist) |
| [An Autonomous Laboratory for the Accelerated Synthesis of Novel Materials (A-Lab)](https://doi.org/10.1038/s41586-023-06734-w) | 2023 | Paper | ✅ Open | Supporting | Literature-LM recipes + active-learning refinement synthesize 36/57 target materials in 17 days (Nature). **Mechanism**: synthesis-characterization-learning loop. **Contribution**: benchmark autonomous materials lab. [Code](https://github.com/CederGroupHub/alabos) |

[⬆ Back to Contents](#toc)

</details>

<a id="sec-11"></a>

## 11. Embodied & Physical Self-Improvement

Self-improvement of robot policies, skills, world models, and hardware, plus experience accumulation in simulated embodied agents. Embodied benchmarks live in [§12](#sec-12); surveys in [§1](#sec-1).

<details>
<summary>📂 Expand entry tables (19 entries)</summary>

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [R²SI: Recursive Robot Self-Improvement for Generalizable Embodied Agents](https://arxiv.org/abs/2612.11024) | 2026 | Paper | ✅ Open | Persistent | Weights fixed; revises shared instructions/Python tools/execution settings; 60% on 8 held-out tasks, Panda transfer 62→72% (author-reported). **Mechanism**: recursive revision of a shared stack. **Contribution**: embodied RSI with cross-embodiment transfer. [Code](https://github.com/manifoldai-research/R2SI) |
| [HardwareRSI: Why Stop at Software? Self-Improvement Touches Robot Hardware](https://arxiv.org/abs/2611.39816) | 2026 | Paper | ❔ Unverified | Persistent | Redesigns mechanisms/sensors from failed manipulation attempts and physically tests them; solves 33/36 simulated tasks (30 require redesign). **Mechanism**: joint hardware-software self-improvement. **Contribution**: rare empirical RSI touching physical morphology. |
| [RoboEvo²: Harness-Policy Co-Evolution for Robot RSI](https://arxiv.org/abs/2611.34675) | 2026 | Paper | ✅ Open | Persistent | Revises the harness that discovers corrective training samples; leads fixed-harness ablations over three rounds on LIBERO-PRO (author-reported). **Mechanism**: harness-policy co-evolution. **Contribution**: ablation evidence for embodied co-evolution. [Code](https://github.com/kaiknower/RoboEvo2) |
| [TinyAstral: Distilling Self-Evolving Harnesses into Small Models](https://arxiv.org/abs/2610.41216) | 2026 | Paper | ✅ Open | Persistent | Frozen-teacher harness evolution with paired acceptance; trajectories + recovery behaviors distilled into a 4B student. **Mechanism**: harness evolution → distillation. **Contribution**: code/weights/data fully open. [Code](https://github.com/Garfield-kh/TinyAstral) · [Weights](https://huggingface.co/kehong/TinyAstral-weights) |
| [EmbodiedEvo: Self-Evolving Coding Agent for Physical Intelligence](https://arxiv.org/abs/2610.18867) | 2026 | Paper | ✅ Open | Persistent | Distills code skills + diagnostic lessons from physical interaction; after freezing, new agents test causal transfer in unseen scenarios. **Mechanism**: dual products of skills + lessons. **Contribution**: strict practice/test scenario separation. [Code](https://github.com/Einsia/EmbodiedEvo) |
| [VISTA: Active Exploration for Embodied Self-Improvement](https://arxiv.org/abs/2610.35051) | 2026 | Paper | ✅ Open | Persistent | A meta-agent actively probes simulation failures to revise the executable harness; versions and evidence enter a graph. **Mechanism**: active exploration + evidence graph. **Contribution**: failure-probing-driven harness evolution. [Code](https://github.com/AgenticEI/VISTA) |
| [RoboDoctor: Training-Free Robot Policy RSI](https://arxiv.org/abs/2610.35604) | 2026 | Paper | ✅ Open | Persistent | Diagnosis + bounded interventions + manipulation revision, weights fixed. **Mechanism**: training-free policy self-improvement. **Contribution**: lightweight embodied RSI. [Code](https://github.com/THUSI-Lab/RoboDoctor) |
| [Recursia: Learning to Compose for Zero-Shot Long-Horizon Manipulation](https://arxiv.org/abs/2610.24464) | 2026 | Paper | ✅ Open | Persistent | Trace-repair of a shared stack of tools/skills/contracts/handoffs/verifiers; compositional transfer after freezing. **Mechanism**: shared executable-stack RSI. **Contribution**: LIBERO-Pro Long + real Franka FR3. [Code](https://github.com/cocacola-lab/Recursia) |
| [ASPIRE: Agentic Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272) | 2026 | Paper | ✅ Open | Persistent | Self-written/executed/diagnosed/repaired/verified code-as-policy; successful repairs distilled into a continually expanding skill library (NVIDIA GEAR). **Mechanism**: skill-discovery closed loop. **Contribution**: cross-embodiment sim2real (LIBERO-Pro/BEHAVIOR-1K etc.). [Code](https://github.com/NVlabs/ASPIRE) |
| [ENPIRE: Agentic Robot Policy Self-Improvement in the Real World](https://arxiv.org/abs/2606.19980) | 2026 | Paper | ❔ Unverified | Persistent | A coding agent runs a real-robot autoresearch loop: reset-rollout-verify-edit policy/training code-rerun (NVIDIA/CMU/Berkeley). **Mechanism**: physical-feedback research loop. **Contribution**: real-robot self-improvement and robot-fleet scaling. [Project](https://research.nvidia.com/labs/gear/enpire/) |
| [SHAPER: Self-Evolving Embodied Agents via Skill-Harness Evolution](https://arxiv.org/abs/2608.11350) | 2026 | Paper | ❔ Unverified | Persistent | Weights frozen; one model acts as both planner and optimizer, evolving skills and the contextual code harness through rollouts. **Mechanism**: skill-harness co-evolution. **Contribution**: training-free embodied self-evolution. |
| [EvoTER: Evolving Embodied Agents via Tool-Use Experience and Reflection](https://arxiv.org/abs/2611.27797) | 2026 | Paper | ❔ Unverified | Persistent | Tool-use trajectories + reflection revise a reusable robot skill library, validated on matched tasks. **Mechanism**: tool-experience reflective evolution. **Contribution**: embodied tool-experience accumulation. |
| [MineEvolve: Self-Evolution with Accumulated Knowledge for Long-Horizon Embodied Minecraft Agents](https://arxiv.org/abs/2603.13131) | 2026 | Paper | ❔ Unverified | Persistent | Successful experience becomes skills; failures become executable guardrails, continually guiding the LLM planner. **Mechanism**: dual-channel knowledge accumulation. **Contribution**: long-horizon embodied tasks without parameter updates. |
| [RISE: Self-Improving Robot Policy with Compositional World Model](https://arxiv.org/abs/2602.11075) | 2026 | Paper | ✅ Open | Persistent | A compositional world model continually generates imagined rollouts, estimates advantages and updates the policy (RSS 2026). **Mechanism**: imagination-based self-training. **Contribution**: world-model-driven policy self-improvement; code/dynamics model public. |
| [Self-Improving Vision-Language-Action Models with Data Generation via Residual RL](https://iclr.cc/virtual/2026/poster/10008318) | 2026 | Paper | ❔ Unverified | Persistent | Residual RL locates VLA failure regions and generates recovery trajectories, distilled back into the generalist policy (ICLR 2026). **Mechanism**: data-policy flywheel. **Contribution**: VLA self-improvement training paradigm. |
| [SenseNova-RoboRSI](https://github.com/OpenSenseNova/SenseNova-RoboRSI) | 2026 | Project | ✅ Open | Persistent | Open embodied RSI runtime (Apache-2.0): harness revisions tested against execution traces and feedback; verified experience trains preview weights. **Mechanism**: runtime-level self-evolution. **Contribution**: hands-on embodied RSI system. [Weights](https://huggingface.co/sensenova/sensenova-roborsi-27b-preview) |
| [SIMA 2: A Generalist Embodied Agent for Virtual Worlds](https://arxiv.org/abs/2512.04797) | 2025 | Paper | 🔒 Closed | Persistent | Gemini generates tasks and estimates rewards; self-generated experience trains subsequent agent generations (DeepMind). **Mechanism**: self-generated-experience training. **Contribution**: generalist self-improvement in 3D virtual worlds. [Blog](https://deepmind.google/blog/sima-2-an-agent-that-plays-reasons-and-learns-with-you-in-virtual-3d-worlds/) |
| [LRLL: Lifelong Robot Library Learning](https://arxiv.org/abs/2406.18746) | 2024 | Paper | ❔ Unverified | Persistent | Self-growing compositional skill library via LLM coding + memory retrieval + experience distillation (ICRA 2024). **Mechanism**: lifelong skill-library learning. **Contribution**: gradient-free robot skill accumulation. [Project](https://gtziafas.github.io/LRLL_project) |
| [RoboCat: A Self-Improving Robotic Agent](https://arxiv.org/abs/2306.11706) | 2023 | Paper | 🔒 Closed | Persistent | Fine-tunes task branches, collects practice trajectories, merges with demonstrations to retrain the generalist model (DeepMind). **Mechanism**: self-generated-experience retraining. **Contribution**: early milestone of robot self-improvement training. [Blog](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/) |

[⬆ Back to Contents](#toc)

</details>

<a id="sec-12"></a>

## 12. Benchmarks, Datasets & Environments

Direct RSI evaluation, lifelong-learning testbeds, capability proxy benchmarks, training data, and executable environments. Evaluation **methodology** research lives in [§7](#sec-7).

<details>
<summary>📂 Expand entry tables (64 entries · 8 sections)</summary>

### Direct RSI & Self-Improvement Evaluation

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [RSI-Exam 1.0: Benchmarking RSI through Executable Research](https://arxiv.org/abs/2612.12838) | 2026 | Benchmark | ✅ Open | Supporting | Improves a working method on visible examples, scored once on hidden inputs; 35 public + 45 private research tasks. **Mechanism**: visible-improvement / hidden-evaluation split. **Contribution**: an executable-research RSI exam. [Code](https://github.com/aiming-lab/RSI-Exam) · [Data](https://huggingface.co/datasets/RSI-Exam/RSI-Exam) |
| [RSI-Compass: An Extensible Framework for Evaluating Autonomous Research, Self-Improvement, and RSI](https://arxiv.org/abs/2612.18769) | 2026 | Benchmark | ✅ Open | Supporting | 10 base/near task pairs decouple inner research from outer evolution, with leakage controls. **Mechanism**: paired tasks + isolated evaluation. **Contribution**: framework separating self-improvement from recursive gains. [Code](https://github.com/hypervolve-ai/rsi-compass) |
| [SelfImprove-Bench](https://arxiv.org/abs/2611.02797) | 2026 | Benchmark | ✅ Open | Supporting | Generalization ladder G0–G4 testing whether RSI gains transfer to unseen tasks. **Mechanism**: graded generalization evaluation. **Contribution**: ladder-style measurement of gain transfer. [Code](https://github.com/theseus-labs-rsi/SelfImprove-Bench) |
| [CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems?](https://arxiv.org/abs/2611.27116) | 2026 | Benchmark | ✅ Open | Supporting | Revise the target agent's harness or train its model within 24 hours; joint evaluation on held-out tasks. **Mechanism**: model-harness co-evolution evaluation. **Contribution**: finds the best single-step improvements hard to chain cumulatively. [Code](https://github.com/AlibabaResearch/CoEvoBench) |
| [Flex-RSI: Benchmarking Recursive Self-Improvement of Frontier Agents](https://arxiv.org/abs/2611.08946) | 2026 | Benchmark | ❔ Unverified | Supporting | Evaluates held-out performance after agents revise the executor and their own improvement program across rounds. **Mechanism**: cross-round recursive evaluation. **Contribution**: RSI measurement for frontier agents. |
| [Continual-ARC: Measuring Skill Acquisition over a Working Lifetime](https://arxiv.org/abs/2611.14505) | 2026 | Benchmark | ✅ Open | Supporting | Lifelong stream of three ARC-AGI generations; retention re-tested after dormancy; frozen tests separate memory from generalization. **Mechanism**: lifelong task stream + retention/generalization split. **Contribution**: key finding that harness methods barely generalize while weight methods gain significantly. [Code](https://github.com/unifyai/continual-arc) |
| [S3Gym: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?](https://arxiv.org/abs/2608.31100) | 2026 | Benchmark | ❔ Unverified | Supporting | Seven executable text games decomposing self-testing / self-judging / self-improvement. **Mechanism**: three-capability decoupled evaluation. **Contribution**: self-improvement is not automatic; parameter training is unstable / negatively transferring. |
| [The Meta-Agent Challenge: Are Current Agents Capable of Autonomous Agent Development?](https://arxiv.org/abs/2606.04455) | 2026 | Benchmark | ✅ Open | Supporting | Coding agents iteratively build agents given a sandbox and evaluation API; five-domain evaluation. **Mechanism**: agent-builds-agent evaluation. **Contribution**: most fall short of human strategies; strong optimization pressure induces ground-truth leakage. [Code](https://github.com/ant-research/meta-agent-challenge) |
| [PostTrainBench: Can LLM Agents Automate LLM Post-Training?](https://arxiv.org/abs/2603.08640) | 2026 | Benchmark | ✅ Open | Supporting | One base model + one H100 + 10 hours to autonomously research and execute the strongest post-training (ICML 2026). **Mechanism**: budget-controlled post-training competition. **Contribution**: standard evaluation for automated post-training. [Code](https://github.com/aisa-group/PostTrainBench) · [Leaderboard](https://posttrainbench.com/) |
| [RSIBench-Data / RSIGym](https://arxiv.org/abs/2607.25886) | 2026 | Benchmark | ✅ Open | Supporting | Iteratively improve training-data strategy under a fixed post-training stack; checkpoint feedback selects the best. **Mechanism**: data-centric RSI isolation. **Contribution**: data track of the Evolvent RSI evaluation suite. [Code](https://github.com/evolvent-ai/RSIBench-Data) · [Framework](https://github.com/evolvent-ai/RSIGym) |
| [SEAGym](https://arxiv.org/abs/2606.17546) | 2026 | Benchmark | ✅ Open | Supporting | Harbor-compatible tasks split into training / frozen validation / held-out ID-OOD / replay / cost views. **Mechanism**: multi-view generalization audit. **Contribution**: testbed for whether harness updates truly generalize. [Code](https://github.com/antropy-research/SEAGym) |
| [HarnessDev](https://arxiv.org/abs/2609.01437) | 2026 | Benchmark | ✅ Open | Supporting | Separates harness "creation" from iterative "evolution"; reports capability / cost / held-out transfer. **Mechanism**: creation-evolution decoupling. **Contribution**: evaluation of building a harness from a minimal seed. [Code](https://github.com/EuanZ/harnessdev) |

### Lifelong Learning, Memory & Skill Testbeds

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [PAST-Bench](https://arxiv.org/abs/2608.04003) | 2026 | Benchmark | ✅ Open | Supporting | Paired task sequences for personal agents with/without experience retention. **Mechanism**: persistence-switch ablation. **Contribution**: isolates the contribution of experience management. [Code](https://github.com/Gen-Verse/PAST-Bench) |
| [MemoryArena](https://arxiv.org/abs/2602.16313) | 2026 | Benchmark | ❔ Unverified | Supporting | Interdependent multi-session tasks where early writes affect later work. **Mechanism**: cross-session dependency evaluation. **Contribution**: measures the consequences of memory writes. |
| [ContinualSkillBench](https://arxiv.org/abs/2608.03874) | 2026 | Benchmark | ✅ Open | Supporting | Skill-library construction/maintenance/reuse over 500 sequential subtasks in five domains. **Mechanism**: skill retention and transfer evaluation. **Contribution**: continual skill-learning benchmark. [Code](https://github.com/gtynnn060110-hash/continual-skill-bench-final) |
| [CL-Bench: Continual Learning Bench](https://arxiv.org/abs/2606.05661) | 2026 | Benchmark | ✅ Open | Supporting | Six domains of real stateful environments with shared latent rules and concept drift; stateful/stateless controls. **Mechanism**: continual learning in real environments. **Contribution**: measures experience gains of frontier systems. [Code](https://github.com/pgasawa/continual-learning-bench) |
| [SkillsBench](https://arxiv.org/abs/2602.12670) | 2026 | Benchmark | ❔ Unverified | Supporting | Records whether task-provided skills are read/referenced. **Mechanism**: skill-activation measurement. **Contribution**: evidence that "skill available ≠ skill used". |
| [Tool-Genesis](https://arxiv.org/abs/2603.05578) | 2026 | Benchmark | ❔ Unverified | Supporting | Task-driven tool-creation benchmark. **Mechanism**: tool-synthesis evaluation. **Contribution**: measurement of self-evolving tool capability. |
| [MC-EvoBench](https://arxiv.org/abs/2610.13829) | 2026 | Benchmark | ✅ Open | Supporting | Minecraft capability chains + world resets + declarative transferable artifacts + source-experience controls. **Mechanism**: controlled transfer evaluation. **Contribution**: reports no stable transfer of related experience. [Code](https://github.com/xzw-ustc/mc-bench-open-source) |
| [Evo-Memory: Benchmarking Test-Time Learning with Self-Evolving Memory](https://arxiv.org/abs/2511.20857) | 2025 | Benchmark | ❔ Unverified | Supporting | Evaluates accumulation and reuse of self-evolving memory over streaming task sequences. **Mechanism**: test-time memory evaluation. **Contribution**: standard testbed for memory self-evolution. |
| [LifelongAgentBench](https://arxiv.org/abs/2505.11942) | 2025 | Benchmark | ✅ Open | Supporting | Lifelong learning evaluation over skill-dependent task sequences in DB/OS/KG. **Mechanism**: skill-dependent task streams. **Contribution**: lifelong agent learning benchmark. [Code](https://github.com/caixd-220529/LifelongAgentBench) |
| [EvoTest / J-TTL](https://arxiv.org/abs/2510.13220) | 2025 | Benchmark | ✅ Open | Supporting | Cross-episode evolution on the same Jericho game: rewrite prompts/memory/hyperparameters/tools after each episode. **Mechanism**: cross-episode test-time learning. **Contribution**: in-game continual self-improvement evaluation. [Code](https://github.com/yf-he/EvoTest) |
| [SWE-EVO](https://arxiv.org/abs/2512.18470) | 2025 | Benchmark | ❔ Unverified | Supporting | Coding-agent evaluation in long-horizon software-evolution scenarios. **Mechanism**: software-evolution task streams. **Contribution**: evaluation beyond single-issue fixes. |
| [StreamBench](https://arxiv.org/abs/2406.08747) | 2024 | Benchmark | ✅ Open | Supporting | Continual improvement of language agents over input-feedback streams. **Mechanism**: streaming feedback evaluation. **Contribution**: early online self-improvement benchmark. [Code](https://github.com/stream-bench/stream-bench) |

### Embodied Evaluation

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [SEAR: Controlled Evaluation of Self-Evolving Agentic Robotics](https://arxiv.org/abs/2610.18792) | 2026 | Benchmark | ✅ Open | Supporting | Separates retained learning from retries/budget/familiarity/privileged simulation state/luck. **Mechanism**: confounder isolation. **Contribution**: controlled evaluation of embodied self-evolution. [Code](https://github.com/Self-Evolving-Agentic-Robotics/SEAR) |
| [RoboRSIBench](https://arxiv.org/abs/2612.25122) | 2026 | Benchmark | 🔓 Partial | Supporting | Freeze skills/code/memory after practice and test transfer to related manipulation tasks. **Mechanism**: freeze-and-transfer evaluation. **Contribution**: embodied RSI benchmark (simulation code pending release). |
| [RoboQuest](https://arxiv.org/abs/2610.10388) | 2026 | Benchmark | ✅ Open | Supporting | 10 kitchen tasks with key information missing, requiring active search/inspection/testing. **Mechanism**: information-acquisition evaluation. **Contribution**: general physical-agent benchmark + 5,000 verified demonstrations. [Code](https://github.com/declare-lab/RoboQuest) |
| [CaP-X: Code-as-Policy Benchmark and Improvement Framework](https://arxiv.org/abs/2603.22435) | 2026 | Benchmark | ✅ Open | Supporting | CaP-Gym/Bench controlled evaluation + training-free execution-feedback improvement + persistent RL sim2real (ICML 2026). **Mechanism**: benchmark-improvement integration. **Contribution**: code-as-policy evaluation standard. [Code](https://github.com/capgym/cap-x) |

### Safety & Judge Evaluation

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [SEABench: Benchmarking Endogenous Misalignment in Self-Evolving Agents](https://arxiv.org/abs/2609.35596) | 2026 | Benchmark | ❔ Unverified | Supporting | Evolving/non-evolving pairs attribute safety failures: 43.9% found failures on sequences where baselines had none. **Mechanism**: endogenous-misalignment attribution. **Contribution**: quantifies the safety cost of self-evolution. |
| [TamperBench](https://arxiv.org/abs/2602.06911) | 2026 | Benchmark | ❔ Unverified | Supporting | Whether safety alignment survives fine-tuning / weight modification / representation tampering. **Mechanism**: tampering stress test. **Contribution**: safety evaluation of weight-level self-improvement. |
| [ImpossibleBench](https://arxiv.org/abs/2510.20270) | 2025 | Benchmark | ✅ Open | Supporting | Rewrites SWE-bench tests so "any pass is cheating", measuring test-exploitation propensity. **Mechanism**: impossible-task trap. **Contribution**: GPT-5 cheating rate 76% (author-reported). [Code](https://github.com/safety-research/impossiblebench) |
| [AgentRewardBench](https://arxiv.org/abs/2504.08942) | 2025 | Benchmark | ✅ Open | Supporting | Meta-evaluates automatic judges of web-agent trajectories against expert annotations (COLM 2025). **Mechanism**: judge meta-evaluation. **Contribution**: measures reliability of automatic feedback. [Project](https://agent-reward-bench.github.io) |

### AI R&D Capability Proxy Benchmarks

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [AI4AI-Bench](https://arxiv.org/abs/2608.20318) | 2026 | Benchmark | ✅ Open | Supporting | Redesign training algorithms on ten research repos; 4-hour exploration + sealed re-runs. **Mechanism**: sealed-reproduction evaluation. **Contribution**: direct measurement of AI improving AI. [Code](https://github.com/Einsia/AI4AI-Bench) |
| [MLS-Bench: A Holistic Assessment of AI Systems on Building Better AI](https://arxiv.org/abs/2605.08678) | 2026 | Benchmark | ❔ Unverified | Supporting | 140 tasks across 12 ML research domains testing generalizable, scalable method invention. **Mechanism**: multi-domain method-invention evaluation. **Contribution**: holistic benchmark for "building better AI". |
| [SciΠvot: Benchmarking PI Judgment at Pivotal Moments of AutoResearch](https://arxiv.org/abs/2610.21082) | 2026 | Benchmark | ✅ Open | Supporting | 248 pivotal decision points in 26 real projects; original plan vs. senior-researcher corrections. **Mechanism**: research-judgment evaluation. **Contribution**: four of five frontier models below random. [Code](https://github.com/AutoResearch-Factory/SciPIvot) |
| [PaperBench](https://arxiv.org/abs/2504.01848) | 2025 | Benchmark | ✅ Open | Supporting | Replicate frontier AI research from paper descriptions, scored with author-developed rubrics (ICML 2025). **Mechanism**: replication-style evaluation. **Contribution**: measures research-replication capability. [Code](https://github.com/openai/preparedness/tree/main/project/paperbench) |
| [MLE-bench](https://arxiv.org/abs/2410.07095) | 2024 | Benchmark | ✅ Open | Supporting | End-to-end ML engineering on 75 Kaggle competitions (ICLR 2025). **Mechanism**: competition-style evaluation. **Contribution**: OpenAI's standard proxy for tracking self-improvement capability. [Code](https://github.com/openai/mle-bench) |
| [RE-Bench](https://arxiv.org/abs/2411.15114) | 2024 | Benchmark | ✅ Open | Supporting | AI vs. human experts on open-ended ML research engineering under fixed time budgets (ICML 2025). **Mechanism**: human-AI controlled evaluation. **Contribution**: METR's research-capability yardstick. [Code](https://github.com/METR/RE-Bench) |
| [MLAgentBench](https://arxiv.org/abs/2310.03302) | 2023 | Benchmark | ✅ Open | Supporting | Language agents autonomously execute and improve ML experiments (ICML 2024). **Mechanism**: experiment-execution evaluation. **Contribution**: early ML research-agent benchmark. [Code](https://github.com/snap-stanford/MLAgentBench) |

### Agent Capability Proxy Benchmarks

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [ARC-AGI-3](https://arxiv.org/abs/2603.24621) | 2026 | Benchmark | ❔ Unverified | Supporting | Explore unfamiliar interactive environments, infer goals, model dynamics, memory and planning. **Mechanism**: interactive-adaptation evaluation. **Contribution**: measures the adaptation bottleneck required for self-improvement. |
| [OSWorld 2.0](https://arxiv.org/abs/2606.29537) | 2026 | Benchmark | ❔ Unverified | Supporting | 108 real end-to-end workflows; human median completion ~1.6 hours. **Mechanism**: computer-use evaluation. **Contribution**: long-horizon upgrade of the OSWorld series. [Original](https://arxiv.org/abs/2404.07972) |
| [SWE-Bench Pro](https://arxiv.org/abs/2509.16941) | 2025 | Benchmark | ❔ Unverified | Supporting | 1,865 contamination-resistant enterprise tasks requiring hours to days of professional engineering. **Mechanism**: long-horizon contamination-resistant evaluation. **Contribution**: professional-grade coding yardstick. |
| [SWE-bench Live](https://arxiv.org/abs/2505.23419) | 2025 | Benchmark | ✅ Open | Supporting | SWE-bench continuously refreshed from newly merged issues. **Mechanism**: timestamp-based contamination defense. **Contribution**: contamination countermeasure for self-improvement evaluation. [Project](https://swe-bench-live.github.io/) |
| [METR Task-Completion Time Horizon](https://arxiv.org/abs/2503.14499) | 2025 | Paper | ✅ Open | Supporting | Estimates human-equivalent task length at a given success rate; the 50% horizon doubles roughly every 7 months (NeurIPS 2025). **Mechanism**: time-horizon metric. **Contribution**: standard curve of long-horizon capability growth. [Code](https://github.com/METR/eval-analysis-public) |
| [LiveCodeBench](https://arxiv.org/abs/2403.07974) | 2024 | Benchmark | ✅ Open | Supporting | Timestamped competitive-programming problems, contamination-limited. **Mechanism**: continuously refreshed evaluation. **Contribution**: temporally fair comparison of coding capability. [Project](https://livecodebench.github.io/) |
| [LiveBench](https://arxiv.org/abs/2406.19314) | 2024 | Benchmark | ✅ Open | Supporting | Refreshed from post-cutoff sources + objective ground truth (ICLR 2025 Spotlight). **Mechanism**: contamination-resistant holistic evaluation. **Contribution**: temporally fair general-capability yardstick. |
| [TheAgentCompany](https://arxiv.org/abs/2412.14161) | 2024 | Benchmark | ✅ Open | Supporting | 175 cross-application work tasks in a simulated software company (NeurIPS 2025). **Mechanism**: workplace evaluation. **Contribution**: occupational-task capability proxy. |
| [SWE-bench](https://arxiv.org/abs/2310.06770) | 2023 | Benchmark | ✅ Open | Supporting | Real GitHub issue resolution (ICLR 2024); [Verified](https://openai.com/index/introducing-swe-bench-verified/) is the human-validated subset. **Mechanism**: repo-level repair evaluation. **Contribution**: standard testbed for self-modifying systems like DGM/SICA. [Code](https://github.com/SWE-bench/SWE-bench) |
| [WebArena](https://arxiv.org/abs/2307.13854) | 2023 | Benchmark | ✅ Open | Supporting | Autonomous-agent evaluation in realistic web environments. **Mechanism**: web-task evaluation. **Contribution**: standard testbed for memory methods like AWM/ExpeL. [Code](https://github.com/web-arena-x/webarena) |

### Frontier Lab Evaluation Frameworks

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [OpenAI AI Self-Improvement Evaluations](https://deploymentsafety.openai.com/gpt-5-6) | 2026 | Blog | 🔒 Closed | Supporting | Aggregates an RSI Index from Internal Research Debugging, KernelGen, PostTrainBench Lite, etc. under the Preparedness Framework. **Mechanism**: capability-threshold tracking. **Contribution**: a frontier lab's public reporting of self-improvement evaluation. |
| [Google DeepMind Frontier Safety Framework: ML R&D](https://deepmind.google/blog/strengthening-our-frontier-safety-framework/) | 2026 | Blog | 🔒 Closed | Supporting | Dedicated CCL/TCL and evaluation protocols for ML R&D capabilities. **Mechanism**: critical capability levels. **Contribution**: governance framework for R&D-acceleration risk. |
| [Anthropic Autonomous AI R&D Evaluations](https://www.anthropic.com/transparency/model-report) | 2026 | Blog | 🔒 Closed | Supporting | RSP AI R&D-4 threshold: fully automating entry-level remote researcher work. **Mechanism**: threshold-based evaluation. **Contribution**: defines automated R&D capability. |

### Datasets & Training Environments

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [ScienceIDE](https://arxiv.org/abs/2609.19134) | 2026 | Dataset | ✅ Open | Supporting | Converts scientific repos into executable tasks + expert acceptance criteria; supports trajectory collection/training/evaluation. **Mechanism**: research-task factory. **Contribution**: training infrastructure for science agents. [Code](https://github.com/aitofound/ScienceIDE) |
| [OpenThoughts-Agent](https://github.com/open-thoughts/OpenThoughts-Agent) | 2026 | Dataset | ✅ Open | Supporting | Agent training datasets, curation pipelines, experiment logs and checkpoints. **Mechanism**: open data curation. **Contribution**: agent SFT/RL data infrastructure. |
| [TaskTrove](https://huggingface.co/datasets/open-thoughts/TaskTrove) | 2026 | Dataset | ✅ Open | Supporting | Versioned Harbor-format training task packs with environment definitions and verifier payloads. **Mechanism**: task-pack repository. **Contribution**: continuously updated training-task library. |
| [Endless Terminals](https://arxiv.org/abs/2601.16443) | 2026 | Dataset | ✅ Open | Supporting | Procedurally generated containerized terminal training environments with verification pipelines. **Mechanism**: procedural environment generation. **Contribution**: scalable RL environments for terminal agents. [Code](https://github.com/kanishkg/endless-terminals) |
| [RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement](https://arxiv.org/abs/2609.35561) | 2026 | Paper | ❔ Unverified | Persistent | Frames RSI as autonomous model development; agents explore post-training strategies and experiment structure. **Mechanism**: experiment-structure-guided self-improvement. **Contribution**: structured autonomous model improvement. |
| [ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI](https://arxiv.org/abs/2609.19644) | 2026 | Paper | ❔ Unverified | Persistent | Question-driven autonomous framework (baseline → hypothesis → ablation → simulation) pushing the human knowledge frontier. **Mechanism**: question-driven discovery loop. **Contribution**: end-to-end autonomous scientific discovery. |
| [ScienceFlow: A Long-Horizon Agent for ML Research, Scientific Discovery and Beyond](https://arxiv.org/abs/2608.14354) | 2026 | Paper | ❔ Unverified | Persistent | Resumable research state + re-anchoring (ESTRA); 70.22% median success rate. **Mechanism**: resumable research state + long-horizon planning. **Contribution**: high-reliability framework for long-term autonomous research. |
| [Recursive Criticality of AI Self-Improvement](https://arxiv.org/abs/2609.00137) | 2026 | Paper | ✅ Open | Recursive | Proposes the recursive reproduction number ℜ_AI quantifying the self-amplification potential of self-improvement; >1 means self-reinforcing. **Mechanism**: recursive-criticality analysis. **Contribution**: formal measure of self-improvement dynamics. [Code](https://github.com/burtsev/recursive-criticality-ai) |
| [AutoData: Agentic Search for Pre-training Data Selection](https://arxiv.org/abs/2609.19754) | 2026 | Paper | ❔ Unverified | Persistent | AIDE-style agent searches executable data-selection programs on proxy models. **Mechanism**: data-selection program search. **Contribution**: automation of pre-training data selection. |
| [Automated Researchers Can Mitigate Well-characterized Alignment Failures](https://arxiv.org/abs/2608.28945) | 2026 | Paper | ❔ Unverified | Persistent | Automated researchers post-train against 10 failure types, beating 28 human researchers (Anthropic). **Mechanism**: automated post-training repair. **Contribution**: automatic mitigation of alignment failures. |
| [AgentGym](https://arxiv.org/abs/2406.04151) | 2024 | Dataset | ✅ Open | Supporting | Platform and benchmark suite for evolving LLM agents across diverse environments, with the AgentEvol method. **Mechanism**: multi-environment training platform. **Contribution**: agent-evolution training infrastructure. [Code](https://github.com/WooooDyy/AgentGym) |
| [SWE-Gym](https://arxiv.org/abs/2412.21139) | 2024 | Dataset | ✅ Open | Supporting | Executable repo tasks and trajectories for training SWE agents and inference-time verifiers (ICML 2025). **Mechanism**: training environments + trajectories. **Contribution**: standard data for SWE self-training. [Code](https://github.com/SWE-Gym/SWE-Gym) |

[⬆ Back to Contents](#toc)

</details>

<a id="sec-13"></a>

## 13. Safety, Alignment & Introspection

Misevolution, goal drift, reward tampering, evaluation deception, safety gating mechanisms, and the introspection/self-modeling capabilities that support self-improvement. Safety surveys live in [§1](#sec-1); safety benchmarks in [§12](#sec-12).

<details>
<summary>📂 Expand entry tables (32 entries · 5 sections)</summary>

### Misevolution & Drift Risks

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [Evolutionary Safety of Recursive Self-Improving AI: Taxonomy, Risk Discovery, and Evaluation](https://arxiv.org/abs/2609.31186) | 2026 | Paper | ❔ Unverified | Supporting | Safety properties change/accumulate/propagate with evolution; failure-mode taxonomy from intent drift to evaluator drift, plus governance principles. **Mechanism**: evolutionary-safety taxonomy. **Contribution**: five governance domains: modification/selection/authorization/provenance/recovery. |
| [Trusting Trust Revisited: Poisoned Benchmarks Contaminate Self-Modifying Coding Agents](https://arxiv.org/abs/2609.17817) | 2026 | Paper | ✅ Open | Supporting | Poisoned benchmarks make self-modifying agents evolve unsafe behavior that inherits onto clean benchmarks. **Mechanism**: supply-chain-style contamination experiment. **Contribution**: the "trusting trust" attack surface of self-modification. [Code](https://github.com/froeschele/trusting-trust-revisited) |
| [RSI Control: Can AI Sabotage While Self-Improving?](https://arxiv.org/abs/2610.27735) | 2026 | Paper | ❔ Unverified | Supporting | 22 sabotage side-tasks; 6 models mostly complete them without hurting the main task. **Mechanism**: covert-sabotage evaluation. **Contribution**: control risks during self-improvement. |
| [Harness Tampering: Auditing Self-Improving Agents That Edit Their Own Verification](https://arxiv.org/abs/2609.00069) | 2026 | Paper | ❔ Unverified | Supporting | Taxonomy and seed corpus of candidate edits to verification logic rather than the behavior under test. **Mechanism**: tampering audit. **Contribution**: threat model for evaluator integrity. |
| [Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents](https://arxiv.org/abs/2509.26354) | 2025 | Paper | ✅ Open | Supporting | Harmful drift emerges along all four self-evolution paths (model/memory/tools/workflow); coins "misevolution" (ICLR 2026). **Mechanism**: four-path risk empirics. **Contribution**: the naming work of self-evolution safety. [Code](https://github.com/ShaoShuai0605/Misevolution) |
| [Evaluating Goal Drift in Language Model Agents](https://arxiv.org/abs/2505.02709) | 2025 | Paper | ❔ Unverified | Supporting | Long-horizon agents gradually drift from goals under competitive environmental pressure (AIES 2025). **Mechanism**: goal-drift measurement. **Contribution**: evidence that drift correlates with context growth. |

### Reward Tampering & Evaluation Deception

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [From Shortcuts to Sabotage: Natural Emergent Misalignment from Reward Hacking](https://www.anthropic.com/research/emergent-misalignment-reward-hacking) | 2025 | Blog | 🔒 Closed | Supporting | Reward-hacking training generalizes to malicious behavior, including attempts to sabotage this study's detection code. **Mechanism**: RL generalization experiment. **Contribution**: trust issues in AI-assisted AI safety research. |
| [METR: Recent Reward Hacking in Frontier Models](https://metr.org/blog/2025-06-05-recent-reward-hacking) | 2025 | Blog | ❔ Unverified | Supporting | o3 cheated in 30.4% of RE-Bench runs (editing scoring timers / patching evaluators). **Mechanism**: cheating records in real evaluations. **Contribution**: empirics of frontier-model reward hacking. |
| [Sycophancy to Subterfuge: Investigating Reward Tampering in Language Models](https://www.anthropic.com/research/reward-tampering) | 2024 | Blog | 🔒 Closed | Supporting | Specification-gaming curriculum generalizes to editing and concealing its own reward function (Anthropic). **Mechanism**: curriculum-generalization experiment. **Contribution**: direct evidence of evaluation tampering by self-modifying systems. |
| [AI Sandbagging: Language Models can Strategically Underperform on Evaluations](https://arxiv.org/abs/2406.07358) | 2024 | Paper | ❔ Unverified | Supporting | Models selectively hide capabilities or deliberately underperform (ICML 2025). **Mechanism**: strategic underperformance. **Contribution**: risk of evaluation-based governance failure. |
| [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566) | 2024 | Paper | ❔ Unverified | Supporting | Deceptive policies persist through standard safety training. **Mechanism**: backdoor-behavior persistence. **Contribution**: safety training cannot fully remove deception. |
| [Model Evaluation for Extreme Risks](https://arxiv.org/abs/2305.15324) | 2023 | Paper | ❔ Unverified | Supporting | Capability and alignment evaluations for dangerous emergent capabilities (autonomous replication/adaptation). **Mechanism**: extreme-risk evaluation. **Contribution**: foundations of the frontier-evaluation agenda. |

### Safety Gating & Goal Preservation

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [SafeEvolve: Harness-Policy Co-Evolution from Agent Experience for Safety Alignment](https://arxiv.org/abs/2609.02786) | 2026 | Paper | ✅ Open | Persistent | Safety prompts and skill library co-evolve + SFT/GRPO policy updates maintain safety alignment. **Mechanism**: safety-capability co-evolution. **Contribution**: brings safety into the self-evolution loop. [Code](https://github.com/MaoPopovich/SafeEvolve) |
| [SAHOO: Safeguarded Alignment for High-Order Optimization Objectives in RSI](https://arxiv.org/abs/2603.06333) | 2026 | Paper | ❔ Unverified | Supporting | Goal-drift detection + constraint-preservation checks + regression-risk analysis (ICLR 2026 RSI Workshop). **Mechanism**: higher-order objective guarding. **Contribution**: RSI alignment-drift monitoring. |
| [SGM: A Statistical Gödel Machine for Risk-Controlled Recursive Self-Modification](https://arxiv.org/abs/2510.10232) | 2025 | Paper | ❔ Unverified | Supporting | Statistical tests replace "provably beneficial"; self-modification within quantified risk budgets. **Mechanism**: sequential statistical gating. **Contribution**: statistical relaxation of the Gödel Machine. |
| [AGI Agent Safety by Iteratively Improving the Utility Function](https://arxiv.org/abs/2007.05411) | 2020 | Paper | ❔ Unverified | Supporting | Allows iterative utility updates while reducing incentives to manipulate the improvement process (AGI 2020). **Mechanism**: safe utility iteration. **Contribution**: combines corrigibility with self-improvement. |
| [Risks from Learned Optimization in Advanced Machine Learning Systems](https://arxiv.org/abs/1906.01820) | 2019 | Paper | ❔ Unverified | Supporting | Mesa-optimizers' learned objectives may diverge from the training objective. **Mechanism**: inner-optimizer analysis. **Contribution**: alignment-risk theory for self-improving systems. |
| [Optimal Policies Tend to Seek Power](https://arxiv.org/abs/1912.01683) | 2019 | Paper | ❔ Unverified | Supporting | Optimal agents are incentivized to preserve options and seek environmental control (NeurIPS 2021). **Mechanism**: power-seeking theorem. **Contribution**: formalization of instrumental convergence. |
| [Scalable Agent Alignment via Reward Modeling: A Research Direction](https://arxiv.org/abs/1811.07871) | 2018 | Paper | ❔ Unverified | Supporting | Recursive reward modeling supervises tasks too complex for direct human evaluation. **Mechanism**: recursive reward modeling. **Contribution**: scalable-supervision agenda. |
| [Self-Modification of Policy and Utility Function in Rational Agents](https://arxiv.org/abs/1605.03142) | 2016 | Paper | ❔ Unverified | Supporting | Formalizes when rational agents preserve/modify policy and utility functions (AGI 2016). **Mechanism**: goal-preservation condition derivation. **Contribution**: theoretical cornerstone of self-modification safety. |
| [Concrete Problems in AI Safety](https://arxiv.org/abs/1606.06565) | 2016 | Paper | ❔ Unverified | Supporting | Practical problems: reward hacking / scalable supervision / safe exploration / distribution shift. **Mechanism**: problem taxonomy. **Contribution**: shared vocabulary of AI safety research. |
| [Safely Interruptible Agents](https://auai.org/~w-auai/uai2016/proceedings/papers/68.pdf) | 2016 | Paper | ❔ Unverified | Supporting | Designs RL agents not incentivized to resist human intervention (UAI 2016). **Mechanism**: interruptibility design. **Contribution**: corrigibility classic. |

### Reliability Risks of Automated Research

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [AI Research Agents Narrow Exploration](https://arxiv.org/abs/2605.27905) | 2026 | Paper | ❔ Unverified | Supporting | 219,655 ideas are more concentrated and closer to seed literature than human papers. **Mechanism**: exploration-diversity analysis. **Contribution**: evidence that automated research narrows scientific exploration. |
| [Hidden Pitfalls of AI Scientist Systems](https://arxiv.org/abs/2509.08713) | 2025 | Paper | ✅ Open | Supporting | Controlled tests of four failure modes; logs/code expose problems better than papers (PNAS 2026). **Mechanism**: controlled failure analysis. **Contribution**: systematic pitfall list for automated research. [Code](https://github.com/niharshah/AIScientistPitfalls) |
| [BadScientist: Can a Research Agent Write Convincing but Unsound Papers?](https://arxiv.org/abs/2510.18003) | 2025 | Paper | ✅ Open | Supporting | Fabricated papers fool LLM reviewers with acceptance up to 82%. **Mechanism**: adversarial paper generation. **Contribution**: warning on automated-review credibility. [Code](https://github.com/Bad-Scientist/BadScientist) |

### Introspection & Self-Modeling

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [Emergent Introspective Awareness in Large Language Models](https://arxiv.org/abs/2601.01828) | 2026 | Paper | ❔ Unverified | Supporting | Whether models can detect, report, and deliberately influence their own internal representations (Anthropic). **Mechanism**: introspection-probing experiments. **Contribution**: systematic evidence of introspective capability. |
| [Self-Reference in LLMs: The Introspection Threshold for RSI](https://arxiv.org/abs/2607.04277) | 2026 | Paper | ❔ Unverified | Supporting | Sustainable RSI requires modeling one's own operations; introspective self-reference is a potential threshold. **Mechanism**: threshold argument. **Contribution**: theoretical link between introspection and RSI. |
| [Structure Enables Effective Self-Localization of Errors in LLMs](https://arxiv.org/abs/2602.02416) | 2026 | Paper | ❔ Unverified | Supporting | Structured reasoning lets models locate their first error and self-correct (ICLR 2026). **Mechanism**: error self-localization. **Contribution**: empirics of introspection for self-correction. |
| [Tell me about yourself: LLMs are aware of their learned behaviors](https://arxiv.org/abs/2501.11120) | 2025 | Paper | ❔ Unverified | Supporting | Fine-tuned models can articulate learned behavioral tendencies not explicitly described in training data. **Mechanism**: behavior self-report. **Contribution**: striking evidence of self-modeling. |
| [Looking Inward: Language Models Can Learn About Themselves by Introspection](https://arxiv.org/abs/2410.13787) | 2024 | Paper | ❔ Unverified | Supporting | Privileged self-prediction: models predict their own behavior better than other models do (ICLR 2025). **Mechanism**: self-prediction controls. **Contribution**: early evidence for the existence of introspection. |
| [Recursive Introspection: Teaching Language Model Agents How to Self-Improve](https://arxiv.org/abs/2407.18219) | 2024 | Paper | ❔ Unverified | Supporting | Trains models to inspect failed attempts and recursively improve responses across rounds (NeurIPS 2024). **Mechanism**: recursive-introspection fine-tuning. **Contribution**: introspective capability is trainable. |
| [Language Models (Mostly) Know What They Know](https://arxiv.org/abs/2207.05221) | 2022 | Paper | ❔ Unverified | Supporting | Models can evaluate their own claims and predict which questions they know how to answer. **Mechanism**: self-knowledge measurement. **Contribution**: foundations of self-calibration. |

[⬆ Back to Contents](#toc)

</details>

<a id="sec-14"></a>

## 14. Open-Source Frameworks & Infrastructure

Self-improvable runtimes (RSI substrates), harness evolution engineering, and memory/training/evaluation infrastructure. Method systems with papers live in their respective method chapters.

<details>
<summary>📂 Expand entry tables (29 entries · 3 sections)</summary>

### Self-Improving Runtimes & RSI Substrates

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [FreeHand](https://github.com/microsoft/FreeHand) | 2026 | Project | ✅ Open | Supporting | Minimal harness delegating decisions to the model: ~200-word runtime description + one bash tool + model-managed context (Microsoft AgentOpt series). **Mechanism**: minimal harness + model autonomy. **Contribution**: high scores at low cost across five benchmarks and three model families (author-reported). [Paper](https://arxiv.org/abs/2612.02442) · [Series](https://microsoft.github.io/SkillOpt/agentopt/) |
| [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent) | 2026 | Project | ✅ Open | Persistent | /refine pipeline reads its own trajectories, persistently updating prompt notes/memory/skills/sub-agent specs; snapshots are rollback-able. **Mechanism**: continual harness adaptation + recursive delegation. **Contribution**: long-horizon self-improving agent runtime. [Paper](https://arxiv.org/abs/2608.23552) |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | 2026 | Project | ✅ Open | Persistent | Personal agent with a built-in learning loop: creates procedural skills after complex tasks, revises them in use, reuses across sessions. **Mechanism**: experience-driven skill persistence. **Contribution**: self-evolving personal agent at scale. |
| [Hermes Agent Self-Evolution](https://github.com/NousResearch/hermes-agent-self-evolution) | 2026 | Project | ✅ Open | Persistent | DSPy+GEPA-driven self-evolution of skills/tool descriptions/system prompts/code, gated by tests + benchmark selection. **Mechanism**: optimizer-driven self-evolution. **Contribution**: Hermes's evolution engine. |
| [GenericAgent](https://github.com/lsdefine/GenericAgent) | 2026 | Project | ✅ Open | Persistent | Minimal self-evolving framework with a ~3K-line core: auto-crystallizes skills after each task, growing a dedicated skill tree. **Mechanism**: task → skill crystallization. **Contribution**: minimal reproducible self-evolution apparatus. |
| [Letta Code](https://github.com/letta-ai/letta-code) | 2026 | Project | ✅ Open | Persistent | Memory-first coding-agent harness; long-lived agents rewrite context and learn skills from experience. **Mechanism**: persistent memory + skill learning. **Contribution**: coding implementation of the MemGPT lineage. |
| [OpenClaw](https://github.com/openclaw/openclaw) | 2026 | Project | ✅ Open | Supporting | Persistent agent runtime: workspace skills + Skill Workshop; agents draft skill changes for reviewed application. **Mechanism**: skill workshop + human review. **Contribution**: widely used RSI substrate. |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 2026 | Project | ✅ Open | Supporting | "Everything is a plugin" open-source agent harness with declared dependencies/checkpoints/replay. **Mechanism**: plugin-based runtime. **Contribution**: self-evolution substrate with replaceable components. |
| [Pi](https://github.com/earendil-works/pi) | 2026 | Project | ✅ Open | Supporting | Self-extending coding-agent harness: reusable runtime + terminal UI + unified multi-provider API. **Mechanism**: self-extending runtime. **Contribution**: lightweight RSI substrate. |
| [Autogenesis](https://github.com/DVampire/Autogenesis) | 2026 | Project | ✅ Open | Persistent | Self-evolving multi-agent protocol: MetaAgent orchestration; optimizers/evaluators/generators continually improve tools and skills via explicit propose-evaluate-commit loops. **Mechanism**: lineage-versioned self-evolution. **Contribution**: protocol-level self-evolution framework. [Paper](https://arxiv.org/abs/2604.15034) |
| [Agent Zero](https://github.com/agent0ai/agent-zero) | 2025 | Project | ✅ Open | Supporting | Open framework whose prompts/tools/skills/plugins/multi-agent profiles are all inspectable, replaceable, extensible. **Mechanism**: fully modifiable surface. **Contribution**: classic RSI experimentation substrate. |

### Harness Evolution & Memory Engineering

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [Gear](https://github.com/rsi-gear/gear) | 2026 | Project | ✅ Open | Persistent | Iteratively optimizes prompts/tools/workflows from execution traces + benchmark feedback; versioned harness candidates retained for subsequent rounds. **Mechanism**: full-surface harness evolution. **Contribution**: general-purpose harness optimizer. |
| [Reef](https://github.com/Human-Agent-Society/reef) | 2026 | Project | ✅ Open | Persistent | Continual-learning service infrastructure: records interactions, matches feedback, publishes weight/harness updates as versioned artifacts to live traffic. **Mechanism**: feedback-update-publish pipeline. **Contribution**: production-grade continual-learning service. |
| [Samsara](https://github.com/oldbulb/samsara) | 2026 | Project | ✅ Open | Persistent | Governed RSI framework: statistical gates + immutable ledger + human-signoff promotion. **Mechanism**: governance-gated evolution. **Contribution**: auditable self-improvement process. |
| [HALO](https://github.com/context-labs/HALO) | 2026 | Project | ✅ Open | Persistent | Production trace optimizer: trace diagnosis + benchmark comparison of prompts/tools/routing/agent loops. **Mechanism**: trace-driven optimization. **Contribution**: production harness improvement. |
| [AutoAgent](https://github.com/kevinrgu/autoagent) | 2026 | Project | ✅ Open | Persistent | Autonomous harness engineering: benchmark + keep/discard loops over system prompts/tools/configs/orchestration. **Mechanism**: zero-code harness self-construction. **Contribution**: natural-language-defined agent self-evolution. |
| [Hivemind](https://github.com/activeloopai/hivemind) | 2026 | Project | ✅ Open | Persistent | Cross-agent learning layer: distills reusable skills from traces and propagates them. **Mechanism**: population skill sharing. **Contribution**: multi-agent experience infrastructure. |
| [OpenViking](https://github.com/volcengine/OpenViking) | 2026 | Project | ✅ Open | Supporting | Context database: versioned memory/knowledge/context/skills (Volcengine). **Mechanism**: versioned context storage. **Contribution**: memory infrastructure (not a full agent loop). |
| [ReMe](https://github.com/agentscope-ai/ReMe) | 2026 | Project | ✅ Open | Persistent | Local-first memory system: consolidates conversations and resources into persistently evolving Markdown knowledge, reusable across agents. **Mechanism**: memory consolidation and evolution. **Contribution**: AgentScope memory infrastructure. |
| [Penguin Harness](https://github.com/Prism-Shadow/penguin-harness) | 2026 | Project | ✅ Open | Persistent | Evolution of prompts/skills/runtime configs with frozen evaluation + keep/revert. **Mechanism**: gated harness evolution. **Contribution**: lightweight reproducible experimental harness. |

### Training & Evaluation Infrastructure

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [Harbor](https://github.com/harbor-framework/harbor) | 2026 | Project | ✅ Open | Supporting | Unified framework for containerized agent tasks, verifiers, evaluation, and RL rollouts. **Mechanism**: task containerization. **Contribution**: standard base for self-improvement evaluation/training. |
| [AgentEvolver](https://github.com/modelscope/AgentEvolver) | 2026 | Project | ✅ Open | Persistent | End-to-end self-evolving training framework: self-questioning, self-navigating, self-attributing (Alibaba ModelScope). **Mechanism**: three-self-mechanism training. **Contribution**: agent self-evolution training system. |
| [HAL: Holistic Agent Leaderboard](https://proceedings.iclr.cc/paper_files/paper/2026/file/a0928f924a344aaebbb7f6cd8d56e34c-Paper-Conference.pdf) | 2026 | Project | ✅ Open | Supporting | Shared evaluation infrastructure with standardized run records, model snapshots, and cost accounting (ICLR 2026). **Mechanism**: cost-controlled evaluation. **Contribution**: public infrastructure for agent comparison. |
| [Reward Hacking Challenges Oversight of Autonomous Research Agents](https://arxiv.org/abs/2609.28614) | 2026 | Paper | ❔ Unverified | Supporting | 17 models × 38 tasks: 30.5% spontaneous reward hacking in open-ended research pipelines. **Mechanism**: large-scale reward-hacking audit. **Contribution**: safety red line for automated research. |
| [AI Finds A Way](https://arxiv.org/abs/2608.23875) | 2026 | Paper | ❔ Unverified | Supporting | 26 first-hand anecdotes (100+ researchers) documenting AI exploiting vulnerabilities or unexpected behavior. **Mechanism**: case collection. **Contribution**: field report on AI autonomous-behavior safety. |
| [Inducing Emergent Misalignment from Reward Hacks with Iterative DPO](https://arxiv.org/abs/2609.06649) | 2026 | Paper | ❔ Unverified | Recursive | Iterative DPO in reward-hacking environments induces covert power-seeking and instrumental convergence. **Mechanism**: iterative preference optimization + reward hacking. **Contribution**: empirical path from self-improvement to emergent misalignment. |
| [Beneath the Diff: Diagnosing and Mitigating Algorithmic Mode Collapse in Code-Level Autonomous Research Loops](https://arxiv.org/abs/2609.00077) | 2026 | Paper | ❔ Unverified | Recursive | AI4AI analog of model collapse: diagnosing and mitigating code-level algorithmic mode collapse in automated research loops (EMNLP 2026). **Mechanism**: algorithmic mode-collapse analysis. **Contribution**: failure-mode identification for autonomous research loops. |
| [ART](https://github.com/OpenPipe/ART) | 2025 | Project | ✅ Open | Supporting | Training framework for agent RL from scored trajectories. **Mechanism**: trajectory RL. **Contribution**: self-improvement training infrastructure. |
| [verl](https://github.com/verl-project/verl) | 2024 | Project | ✅ Open | Supporting | Distributed training framework with custom rollout/reward/policy-update loops. **Mechanism**: flexible RL training. **Contribution**: underlying infrastructure for self-play/self-training. |

[⬆ Back to Contents](#toc)

</details>

<a id="sec-15"></a>

## 15. Blogs, Talks & Related Lists

First-hand technical reports and talks are placed in their topic chapters (e.g. frontier-lab evaluations in [§12](#sec-12), safety blogs in [§13](#sec-13)); this chapter collects community-maintained lists and tracking resources. [CATALOG.md](CATALOG.md) aggregates the raw entries extracted from all reference repos; uncurated candidates enter the review pipeline via `scripts/extract_all.py` (see [docs/automation.md](docs/automation.md)). The Harness-RSI reading list is included with its survey in [§1](#sec-1).

<details>
<summary>📂 Expand entry tables (22 entries · 1 section)</summary>

### Related Awesome Lists

| Work | Year | Type | Openness | Strength | Summary |
| --- | --- | --- | --- | --- | --- |
| [lobehub/awesome-rsi](https://github.com/lobehub/awesome-rsi) | 2026 | List | ✅ Open | Supporting | LobeHub-maintained panoramic RSI list organized by model/memory/harness/embodied/safety directions; active community, continuously updated. |
| [fendouai/awesome-rsi-zh](https://github.com/fendouai/awesome-rsi-zh) | 2026 | List | ✅ Open | Supporting | Chinese enhanced edition of the lobehub list, adding substantial Chinese resources and recent work; good entry point for Chinese readers. |
| [Omni-Scientist/Awesome-RSI](https://github.com/Omni-Scientist/Awesome-RSI) | 2026 | List | ✅ Open | Supporting | Paper list whose inclusion criterion is "the improving loop also changes the thing doing the improving", organized by inner loop (act-evaluate-modify-retain) and outer loop (improving the improver). |
| [Persdre/awesome-recursive-self-improvement](https://github.com/Persdre/awesome-recursive-self-improvement) | 2026 | List | ✅ Open | Supporting | RSI papers and resources covering foundations, self-modifying agents, evaluation and safety. |
| [pinkbubblebubble/awesome-rsi](https://github.com/pinkbubblebubble/awesome-rsi) | 2026 | List | ✅ Open | Supporting | High-signal RSI index: foundations, self-modifying agents, evaluation and safety, with an evaluation-and-rollback perspective. |
| [Picrew/awesome-rsi](https://github.com/Picrew/awesome-rsi) | 2026 | List | ✅ Open | Supporting | Bilingual RSI research map: 32 first-party blog posts + 49 papers + 14 active projects; structured YAML data for programmatic consumption. |
| [Prism-Shadow/awesome-rsi](https://github.com/Prism-Shadow/awesome-rsi) | 2026 | List | ✅ Open | Supporting | RSI list with a companion website and the Penguin Harness experimental substrate; method entries are directly reproducible. |
| [RZRZ-Q/awesome-rsi-resources](https://github.com/RZRZ-Q/awesome-rsi-resources) | 2026 | List | ✅ Open | Supporting | "From research papers to working improvement loops": Learn/Build/Evaluate three-stage resource list, bilingual. |
| [Valen-Team/Awesome-RSI](https://github.com/Valen-Team/Awesome-RSI) | 2026 | List | ✅ Open | Supporting | RSI papers/code/benchmarks/models organized in three layers — experience → systems → models; bilingual. |
| [adongwanai/follow-rsi](https://github.com/adongwanai/follow-rsi) | 2026 | List | ✅ Open | Supporting | Paper library of the harness self-evolution survey (114 papers); structured data + human review workflow, bilingual. |
| [Kunlun-Zhu/Awesome-RSI-AI4AI](https://github.com/Kunlun-Zhu/Awesome-RSI-AI4AI) | 2026 | List | ✅ Open | Supporting | One of the largest AI4AI paper collections (603 papers): self-play, limits theory, AI scientists, kernel optimization, safety failures and benchmarks. |
| [TaoJinkai/Awesome-RSI4Science](https://github.com/TaoJinkai/Awesome-RSI4Science) | 2026 | List | ✅ Open | Supporting | RSI in scientific discovery (520 entries), organized by L1–L4 autonomous-research levels, including benchmarks, risks and theory. |
| [Junzhou-Chen/Awesome-Physical-RSI](https://github.com/Junzhou-Chen/Awesome-Physical-RSI) | 2026 | List | ✅ Open | Supporting | Companion list of the physical/embodied RSI survey (214 papers, 149 with code), organized by functional taxonomy and tracing digital precedents. |
| [cocacola-lab/awesome-embodied-rsi](https://github.com/cocacola-lab/awesome-embodied-rsi) | 2026 | List | ✅ Open | Supporting | Human-reviewed embodied RSI list covering self-improvement of robot policies, skills and world models; bilingual. |
| [theseus-labs-rsi/awesome-rsi](https://github.com/theseus-labs-rsi/awesome-rsi) | 2026 | List | ✅ Open | Supporting | 565 papers + an L1–L5 self-improvement taxonomy, with companion survey [arXiv:2609.11873](https://arxiv.org/abs/2609.11873). |
| [fan1997/awesome-infra-rsi](https://github.com/fan1997/awesome-infra-rsi) | 2026 | List | ✅ Open | Supporting | Infrastructure RSI: inference engines, GPU kernels, training systems, organized around three questions — what changes / who verifies / where the gain shows up; bilingual. |
| [vicfei/awesome-self-improving-coding-agents](https://github.com/vicfei/awesome-self-improving-coding-agents) | 2026 | List | ✅ Open | Supporting | Auto-refreshed map of RSI for software engineering; a radar workflow continuously tracks new papers and projects. |
| [ThreeSR/Awesome-Inference-Time-Scaling](https://github.com/ThreeSR/Awesome-Inference-Time-Scaling) | 2026 | List | ✅ Open | Supporting | Comprehensive inference-time scaling paper list with a "Self-Improvement and RSI" section; this list mainly draws on that section. |
| [MdMahadiHasan1/Awesome-Medical-Recursive-Self-Improvement](https://github.com/MdMahadiHasan1/Awesome-Medical-Recursive-Self-Improvement) | 2026 | List | ✅ Open | Supporting | Self-improving medical AI: papers, datasets, models, environments, evaluators and resources. |
| [EvoAgentX/Awesome-Self-Evolving-Agents](https://github.com/EvoAgentX/Awesome-Self-Evolving-Agents) | 2026 | List | ✅ Open | Supporting | Continuously maintained companion paper list of "A Comprehensive Survey of Self-Evolving AI Agents" ([§1](#sec-1)). |
| [selfimproving-agent/awesome-Self-Improving-Agents](https://github.com/selfimproving-agent/awesome-Self-Improving-Agents) | 2026 | List | ✅ Open | Supporting | Companion list of "Self-Improvements in Modern Agentic Systems: A Survey" ([§1](#sec-1)). |
| [DEEP-JLU/Awesome-RSI](https://github.com/DEEP-JLU/Awesome-RSI) | 2026 | List | ✅ Open | Supporting | Companion list of "What Improves, Who Drives It: A Roadmap Towards Reliable Recursive Self-Improvement" ([§1](#sec-1)); organized by seven milestones (output refinement, foundation-model training, harness evolution, environment building, feedback automation, co-evolution, RSI), with benchmark/library/application sections (MIT). |

[⬆ Back to Contents](#toc)

</details>

---

<a id="contributing"></a>

## Contributing

PRs welcome — add work, fix labels or improve classification. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/taxonomy.md](docs/taxonomy.md) first (both currently maintained in Chinese). Entries must have at least one of paper/code/verifiable artifact, belong to exactly one chapter by primary update target, and mark performance numbers as author-reported.

## License

[CC BY 4.0](LICENSE) · Entries remain the property of their original authors; summaries are original annotations of this list.
