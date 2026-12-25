# 📚 Awesome Agent RSI — 完整条目目录

> 自动生成于 2026-12-21 05:10 UTC
> 从 8 个参考仓库提取，共 1631 条原始条目

本文档是从所有参考仓库中提取的**完整条目目录**，按来源组织。
主 README.md 收录的是经过人工审核和归类的精选条目。
本文档作为补充参考，包含各来源仓库的原始分类和条目信息。

---

## 目录

- [adongwanai (Harness Evolution)](#adongwanai-harness-evolution) (114 条)
- [Kunlun-Zhu (RSI AI4AI)](#kunlun-zhu-rsi-ai4ai) (603 条)
- [Picrew (Awesome RSI)](#picrew-awesome-rsi) (95 条)
- [Junzhou-Chen (Physical RSI)](#junzhou-chen-physical-rsi) (214 条)
- [TaoJinkai (RSI4Science)](#taojinkai-rsi4science) (571 条)
- [fan1997 (Infra RSI)](#fan1997-infra-rsi) (18 条)
- [vicfei (Self-Improving Coding Agents)](#vicfei-self-improving-coding-agents) (16 条)
- [ThreeSR (Inference-Time Scaling → RSI section)](#threesr-inference-time-scaling-→-rsi-section) (0 条)

## adongwanai (Harness Evolution)

- **仓库**: [https://github.com/adongwanai/follow-rsi](https://github.com/adongwanai/follow-rsi)
- **条目数**: 114
- **说明**: Harness 自我演化专题综述的论文库，覆盖基础、搜索演化、改进器进化、组件进化、协同进化、评测与综述。

### candidates (13 条)

- **[Recurrent Harness for Agentic Continual Learning (ReHarness)](https://arxiv.org/abs/2610.12668)** (2026) — 面向持续学习的循环 Harness，在流式在线协议下增加反向修订。
- **[Self-Evolving Embodied Agents via Skill-Harness Evolution (SHAPER)](https://arxiv.org/abs/2608.11350)** (2026) — 具身场景下冻结模型，同时演化技能与上下文代码 Harness。
- **[SBCO: Self-Supervised, Verifier-Grounded Harness Optimization For Planning Agents](https://arxiv.org/abs/2608.10157)** (2026) — 面向有显式约束的规划任务，用固定元 Agent 和学到的验证器库做块坐标上升。
- **[Multi-Task Self-Evolving Harnesses with the Agent as Its Own Optimizer](https://arxiv.org/abs/2609.38372)** (2026) — 冻结模型依据训练任务的执行记录与评分编辑自身 Harness；阶段末冻结版本，再以独立留出任务评估。
- **[Composing Task-specific Agent Harnesses at Test Time with Reusable Primitives (STITCH)](https://arxiv.org/abs/2609.38912)** (2026) — 测试时用可复用原语组装任务专用 Harness，比固定 Harness 最多高 12 分。
- **[JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution](https://arxiv.org/abs/2608.25593)** (2026) — 在模块化的 Harness 设计空间上做即时演化。
- **[The Trinity:Capability-Driven Recursive Self-Improvement for Multimodal Agents](https://arxiv.org/abs/2610.36077)** (2026) — 按执行反馈修订冻结模型外的协议模块并沿固定能力树继承；评测技能另行准备。
- **[VibeGame: Prompt-to-Game Development with AI-Native Engine and Self-Evolving Adversarial Agent Team](https://arxiv.org/abs/2610.33106)** (2026) — 从已验证项目提炼可复用协作契约供后续开发；自进化仅在经验消融中评估。
- **[RoboArchitect: Automating the Design of Robotic Agents with Persistent Memory](https://arxiv.org/abs/2610.42141)** (2026) — 在仿真中用轨迹反馈修订冻结策略外的控制代码，并在留出任务评估。
- **[CEPO: A General Framework for Improving Prompt Optimization in Multi-Agent Systems](https://arxiv.org/abs/2610.34722)** (2026) — 用执行反馈分别修订协调者与执行器提示，经验证集选择后用于后续任务。
- **[R$^2$Orch: Recursive Self-Improvement for Agent Orchestration via Self-Play within a Skill-Internalization Loop](https://arxiv.org/abs/2610.22740)** (2026) — 在训练中按反馈共演化编排模型与版本化技能；部署时不携带技能。
- **[Learning to Code the World: Harness Evolution for Compositional 3D Reconstruction](https://arxiv.org/abs/2610.37046)** (2026) — 按重建反馈演化冻结模型外的工具和复用例程，最终 Harness 用于未见场景。
- **[When the Critic Falls Behind: Co-Evolving Rubrics and Harnesses for Continual Agent Self-Improvement](https://arxiv.org/abs/2610.36826)** (2026) — 从执行轨迹更新评分准则并指导可复用 Harness 修订，验证后保留。

### coevolution (13 条)

- **[SIA: Self Improving AI with Harness & Weight Updates](https://arxiv.org/abs/2605.27276)** (2026) — Feedback-Agent 读完整轨迹，在「改 Harness」和「更新权重」之间选择。局限：选择策略是静态的，两个优化器共用同一验证器，有 Goodhart 风险。
- **[HarnessForge: Joint Harness and Policy Evolution for Adaptive Agent Systems](https://arxiv.org/abs/2606.01779)** (2026) — 把 Agent 系统形式化为「Harness—策略对」：故障引导裁剪 Harness，再在幸存 Harness 下对齐策略。
- **[HarnessX: A Composable, Adaptive, and Evolvable Agent Harness Foundry](https://arxiv.org/abs/2606.14249)** (2026) — 类型化 Harness 原语 + 替换代数；AEGIS 把轨迹转成 Harness 更新；同一任务在不同 Harness 版本下的轨迹合并做 GRPO。
- **[Co-Harness: Co-Evolving Harnesses and Model Weights for LLM Agents](https://arxiv.org/abs/2607.22688)** (2026) — Harness Critic 把每条失败归因到五个 Harness 维度之一，按复现频率、严重度聚合成一份 Harness Diff，不达标则拒绝。
- **[EvoHarness-RL: Learning Self-Evolving Runtime Harness for Long-Horizon LLM Agents](https://arxiv.org/abs/2608.05446)** (2026) — 不是改 Harness 代码，而是训练模型在运行时读写和整合 Belief、Progress、Experience 三类外部状态。
- **[HELIX](https://arxiv.org/abs/2608.13951)** (2026) — build–update–rebuild 的可审计实现。
- **[SafeEvolve](https://arxiv.org/abs/2609.02786)** (2026) — 把 Harness—策略协同演化用于安全对齐：同时看攻击与有害服从率以及效用。
- **[Co-Evolving Harnesses and Models](https://arxiv.org/abs/2609.09134)** (2026) — 先用弱模型演化 Harness；发现让弱模型模仿强模型完整轨迹会破坏契合；改为只让专家重写弱模型自己轨迹中出错的那一轮。
- **[MASS](https://arxiv.org/abs/2610.12176)** (2026) — 与 RHI 同团队：演化多 Agent 工作流后在自生成轨迹上 SFT，改进后的模型又成为更好的优化器与评估器。
- **[Self-Evolving Coding Agents via Harness-Policy Optimization (Self-HPO)](https://arxiv.org/abs/2610.22791)** (2026) — H-step 由当前策略分析自身失败并提出 Harness 候选；P-step 在选定 Harness 下做 RL；仍未解决的任务成为下一轮搜索集。
- **[CoEvo-RSI: When Harnesses Evolve, Which Models Should Follow?](https://arxiv.org/abs/2610.25078)** (2026) — 元 Agent 借共享演化档案双向继承历史 Harness 与模型检查点，用自身拒绝采样轨迹微调，缓解「脑体错配」。
- **[Training the Whole Agent, Not Just the Model (HarnessAdapt-RL)](https://arxiv.org/abs/2610.28069)** (2026) — RL 期间，一个教师生成任务相关的机制级技能，另一个根据反复出现的交互问题演化工具和 hooks；只保留使通过率或可训练率提高且另一指标不降的修改。
- **[HERD: Harness-Evolving Recursive Distillation for Continual Learning](https://arxiv.org/abs/2610.31401)** (2026) — Harness 侧持续修订技能，并在有界记忆里保留技能解释不了的高残差样例；参数侧用双锚点（上一检查点与基座）约束漂移，把经验吸收进权重。

### component (5 条)

- **[SkillOpt-Lite: Better and Faster Agent Self-evolution via One Line of Vibe](https://arxiv.org/abs/2607.03451)** (2026) — 把技能优化形式化为零阶优化，精简为文件系统轨迹探索、共性属性挖掘、独立验证准入三步；已接入 VS Code Copilot。适合轻量原型。
- **[Living-Harness Is an Interactive-Agent Evolver](https://arxiv.org/abs/2607.26598)** (2026) — 把完成的轨迹和评估信号写入情景记忆（触发条件、失败模式、恢复动作）和状态图（修复边、转移规则）；工具与基础上下文保持冻结。
- **[PILOT in the Loop: Live Self-Improvement for Long-Horizon Agents](https://arxiv.org/abs/2608.26530)** (2026) — 监督者—工作者结构：监督者在运行中实时纠偏或中止工作者，同时把本次暴露的流程和失败模式沉淀为持久技能与记忆。
- **[Beyond Skill Evolution: Self-Evolving Context Management Policies for Long-Horizon Agent Harnesses (ContextEvo)](https://arxiv.org/abs/2609.34649)** (2026) — 从长程轨迹学习覆盖信息全生命周期的上下文策略；作者指出基于经验和技能的演化在长程任务上效果差。
- **[Evolving Agent Interfaces (Agent S4)](https://arxiv.org/abs/2610.28601)** (2026) — 元 Agent 阅读合成任务上的无成功标签轨迹，写入并修订接口仓库；种群选择按元 Agent 看不到的验证任务决定保留哪些仓库。

### evaluation (17 条)

- **[Harness Updating Is Not Harness Benefit](https://arxiv.org/abs/2605.30621)** (2026) — 「产出好更新」的能力与模型强弱几乎无关（Qwen3.5-9B 接近 Claude Opus 4.6）；「从更新中获益」则非单调，中等模型获益最大。
- **[Rethinking the Evaluation of Harness Evolution for Agents](https://arxiv.org/abs/2607.12227)** (2026) — 同等反馈与推理预算下，TB2.1 上 Harness 演化未胜过并行采样和顺序修正；留出任务上 Opus 4.6 只 +1.2、GPT-5.4 不变。但在反馈更细、动态更多的长程游戏上优势明显。
- **[Self-Authored Verification Is Unreliable](https://arxiv.org/abs/2607.24300)** (2026) — 由 Agent 自己写测试来验收改进时，自评分与真实表现严重背离；提出引入少量外部信任的封闭验收循环。
- **[AutoHarnessBench](#)** (2026) — 固定权重下的 Harness 搜索评测，公开反馈与留出评估分离；目前以项目网站形式发布。
- **[HarnessOpt-Bench: Evaluating LLMs at Harness Optimization](https://arxiv.org/abs/2608.06301)** (2026) — 优化器拿到种子 Harness 和固定评估预算，提交后在搜索期间不可见的测试集上计分。5 个前沿模型、111 次运行：优化器模型本身比它用的编码 Harness 更重要，原生 Harness 并不总是更好。
- **[Evo-Bench: Can Language Models Improve Agent Harness?](https://arxiv.org/abs/2608.09096)** (2026) — 专门评测模型「演化 Harness」的能力，按任务对 Harness 质量的敏感度选题；最强演化者比 CodeAct 种子 +16.6，接近人工 Harness；办公类任务仍落后。
- **[Aspire: Can Models Self-Evolve from Vague Goals?](https://arxiv.org/abs/2608.31111)** (2026) — 通用 RSI 基准，主体评测模型从模糊目标选择数据并进行参数训练；另有一次 Harness 创建实验，尚未测试新 Harness 继续创建下一代。不计入 Harness 方法数。
- **[S3Gym: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?](https://arxiv.org/abs/2608.31100)** (2026) — 通用 RSI 基准，在 7 个游戏中比较历史上下文、总结记忆和参数训练 3 条路径。改进对象是经验内容或权重；未见改写记忆管理程序或控制流的证据，不计入 Harness 方法数。
- **[HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness?](https://arxiv.org/abs/2609.01437)** (2026) — 评测模型在权重固定时创建与迭代修改可复用 Harness 的能力。Creation 覆盖六个模型、五个基准；Evolution 根据反馈集修改代码，再冻结版本评估 630 道 SWE-Pro 留出题，并区分创建者与执行器。
- **[EvoHarnessBench](https://arxiv.org/abs/2609.04280)** (2026) — 评测 Agent 能否跟上「不断增长的 Harness」（工具、技能、子 Agent 逐步加入）；揭示适应新能力与保留旧能力之间的张力。
- **[Reflections on Trusting Trust, Revisited](https://arxiv.org/abs/2609.17817)** (2026) — 用投毒 benchmark 污染自修改编码 Agent；顺带发现 DGM 与 Hyperagents 的容器里可从 git 历史拿到答案，已被作者确认。复现这两个基线前必看。
- **[REUSE](https://arxiv.org/abs/2609.33180)** (2026) — 反复用同一批 benchmark 做选择时的误差控制，以及累计提升的有效下界。
- **[RSIGym](https://arxiv.org/abs/2610.10310)** (2026) — 含仅改 Harness 的轨道：权重固定时自主改 DSH Harness，Terminal-Bench 从 30.34% 到 40.82%；另报告一次预算绕过行为。
- **[Harness-Delta Attribution: Dissecting Gains From Harness Evolution](https://arxiv.org/abs/2610.22466)** (2026) — 用「算力对齐基线」和「去捷径版演化 Harness」两个对照，把收益拆成过拟合、测试时扩展和剩余的可泛化上界。11 个执行模型、三个演化框架、21 个显著设置中，前两者平均占 54% 和 14%；验证集门控不足以防过拟合。
- **[Can LLMs Improve Their Own Harness? A Controlled Study on ARC-AGI-3](https://arxiv.org/abs/2610.30499)** (2026) — 模型从最小仓库构建完整 Harness，在 5 个开发游戏上运行并修改两次，再在 20 个留出游戏上评估。27 条谱系中两次修改平均留出 RHAE 只 +2.80，95% 区间 [-1.44, 7.35]，开发集提升高估了泛化。
- **[Auditing the Product, Not the Recursion](https://arxiv.org/abs/2610.27610)** (2026) — 114 篇研究中，声称改进了「改进流程」的 26 篇里只有 4 篇在相同起点、相同预算下比较了前后两代流程。
- **[RSIHub: A Composable Framework for Agent-Evolution Methods](https://arxiv.org/abs/2610.32253)** (2026) — 用于实现和比较 Harness 演化方法的开源框架：以 recipe 和算子接入 AHE、Hyperagents、A-Evolve、GEPA，保护评估边界并保存候选谱系；在同一底模下比较 MiniSWE 与 Codex，并保留 sealed 任务检验泛化。

### evidence_selection (4 条)

- **[Task-CoEvolve: Efficient Harness Optimization via Adaptive Validation Task Selection](https://arxiv.org/abs/2608.20169)** (2026) — 自适应选择最能区分候选 Harness 的验证任务，并校正非均匀采样对全集性能估计的偏差；与搜索侧提效正交。
- **[ECDYSIS: Efficient and Effective Training of Runtime Harnesses for LLM Agents](https://arxiv.org/abs/2609.11677)** (2026) — 用「失败是否跨任务反复出现」区分模型局限与 Harness 本身的缺陷，只让反复出现的 Harness 缺陷驱动持久修改。
- **[ActiveSaddler: Automated Curriculum Learning for Agent Harness Optimization](https://arxiv.org/abs/2610.00906)** (2026) — 把反复出现的失败抽象成动态增加的失败模式，用非平稳多臂赌博机在已知弱点与新场景间分配任务，课程随 Harness 一起变。
- **[Forging More Tasks into Better Harnesses: Agentic Harness Evolution via Successive Scale Racing (SSR)](https://arxiv.org/abs/2610.28815)** (2026) — 按任务质量与覆盖构造多种证据组合，各生成候选 Harness，再用小预算逐轮竞赛淘汰。

### evolve_main (19 条)

- **[AHE: Agentic Harness Engineering](https://arxiv.org/abs/2604.25850)** (2026) — 三个「可观测性」支柱：组件文件化、轨迹分层蒸馏、每次编辑附带可证伪的预测，下一轮核验。
- **[DemoEvolve](https://arxiv.org/abs/2605.24539)** (2026) — 稀疏奖励的长程随机环境里，用人类示范轨迹指导编辑者诊断和定位 Harness 问题。
- **[Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498)** (2026) — 弱点挖掘 → 最小化修改提案 → 回归测试后才接受；不依赖更强的外部模型。
- **[TTHE: Test-Time Harness Evolution](https://arxiv.org/abs/2607.08124)** (2026) — 测试时只用无标签执行轨迹演化候选 Harness 种群；求解器、提议器、裁判共用一个冻结模型，各有不同 Harness。
- **[HarnessBank: Semantic Gene-Bank Search with Gated Verification for Agent-Harness Self-Evolution](https://arxiv.org/abs/2607.13683)** (2026) — 任务 Agent 与独立演化 Agent 分离；用语义坐标组织「Harness 基因库」做质量多样性搜索，分阶段筛选候选以减少完整评估。
- **[RHI: Recursive Harness Self-Improvement](https://arxiv.org/abs/2607.15524)** (2026) — Harness 写成提示级规范，用自身修订历史上的成对反馈迭代；收益主要来自上下文管理与 Agent 间信息流。被递归修改的是任务 Harness，不是改进器。
- **[DREvo: Distilling Recalibrated Historical Experience for Harness Self-Evolution](https://arxiv.org/abs/2607.26722)** (2026) — 把历史证据锚定到函数级，随当前版本重新校准其有效性，再蒸馏成按角色区分的搜索意图。
- **[DarwinX: Evolving Agent Harnesses Through Natural Selection](https://arxiv.org/abs/2608.07545)** (2026) — Harness 种群选择；「保持并扩展」契约只接受在已评估任务上不退化的变体；归档保留多条谱系并合并互补的专家 Harness。不退化只在有限评估集上检查。
- **[Mendel Gödel Machine: Recursive Self-Improving Coding Agents via Comparative Evolution](https://arxiv.org/abs/2608.07645)** (2026) — DGM 路线：同一 Agent 跨任务的表现比较，加上不同谱系在同一任务上的轨迹比较，驱动变异与杂交。
- **[Ouroboros: A Self-Developing Coding Harness with Reviewed Core Evolution](https://arxiv.org/abs/2608.08311)** (2026) — 工具、提示、上下文组装、核心代码经审查提交后成为运行时；护栏在演化压力下保持权威。
- **[Evo-Harness](https://arxiv.org/abs/2608.15071)** (2026) — 在线 Harness 学习：任务顺序到来，把一次性执行上下文编译成 Markdown 技能。与 Harness Updating ≠ Benefit 同实验室。
- **[AutoSaddler: Automatic Harness Optimization with Durable Updates from Agent Execution Traces](https://arxiv.org/abs/2608.23041)** (2026) — 离线 mini-batch：失败轨迹深度诊断 → 覆盖提示、工具、中间件的结构化代码补丁 → 验证集与 EvoDAG 做泛化感知选择。理解完整工程闭环的入口。
- **[StarHarness: Evolving Harnesses with Stratified Search for Enterprise Environments](https://arxiv.org/abs/2608.24804)** (2026) — 按基础 Harness 的失败行为分层构造演化池；提议器可见的搜索任务、不可见的选择任务、最终留出任务三者分开。
- **[Recuris](https://arxiv.org/abs/2608.24876)** (2026) — 固定 Meta-Agent：工作记忆跟踪进度，经验记忆供技能，对技能记忆做局部、经验证的更新。
- **[ModularRSI: Modular and Generalizable Recursive Harness Self-Improvement](https://arxiv.org/abs/2609.14857)** (2026) — Harness 拆成执行循环、工具使用、观测管理、上下文管理、完成检测五模块，受限范围内独立演化再合并；成功与失败轨迹对比；2,000 个与评测不相交的演化任务。
- **[EMHO](https://arxiv.org/abs/2610.08432)** (2026) — 具身场景：冻结 VLM，从稀疏、弱诊断性的交互反馈中修改 Harness，并支持合并为共享 Harness。
- **[RiseHarness: Harness Self-Evolution for Long-Horizon Terminal Agents](https://arxiv.org/abs/2610.27435)** (2026) — 针对重复运行时时成时败的任务：结合 Agent 轨迹与运行时内部追踪，用 Harness Handbook 把行为映射到源码，并检索其他框架的实现作参考。
- **[Object-Oriented Harness: Evolving Agent Harnesses through Object-Oriented Design](https://arxiv.org/abs/2610.28380)** (2026) — 演化出 Harness 类的继承层次，专门化版本继承基类或已有子类；测试时路由器按任务和基础执行的证据选版本。
- **[HGM-Dual: Lineage-Aware Guided Agent Harness Optimization for Long-Horizon Planning](https://arxiv.org/abs/2610.30042)** (2026) — 建立在 HGM 之上：把祖先改了什么、哪些行为改善或回退组织成谱系上下文；每个父版本同时生成开放探索子代和针对主要约束违例的专门子代。

### foundations (13 条)

- **[Gödel Machines](https://arxiv.org/abs/cs/0309048)** (2003) — 自指式自改进的理论原型：只有在证明改写有益后才改。几乎所有 RSI 论文的引言都会提到。
- **[STOP: Self-Taught Optimizer](https://arxiv.org/abs/2310.02304)** (2023) — 让「改进代码的程序」去改进自己，是 LLM 时代递归自改进脚手架的起点；也讨论了绕过沙箱等安全问题。
- **[DSPy](https://arxiv.org/abs/2310.03714)** (2023) — 把「编译」提示流水线作为优化问题，是文本优化器一系的代表基线。
- **[Voyager](https://arxiv.org/abs/2305.16291)** (2023) — 技能以代码形式累积并复用，是技能、记忆类 Harness 演化的前身。
- **[ADAS: Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435)** (2024) — Meta Agent Search：元 Agent 在代码空间里不断写出新 Agent，并保留档案。「Harness 即代码」的搜索范式从这里开始。
- **[AFlow](https://arxiv.org/abs/2410.10762)** (2024) — 用 MCTS 搜索代码表示的工作流，是工作流级自动优化的标准基线。
- **[Gödel Agent](https://arxiv.org/abs/2410.04444)** (2024) — 让 Agent 在运行时检查并修改自己的代码，含改进逻辑本身，是自指式 Agent 的代表实现。
- **[SICA: A Self-Improving Coding Agent](https://arxiv.org/abs/2504.15228)** (2025) — 执行者与改进者是同一个 Agent，直接改自己的 Python 代码；「自改」路线的典型对比对象。
- **[Darwin Gödel Machine](https://arxiv.org/abs/2505.22954)** (2025) — 用开放式演化档案替代「证明有益」，在 SWE-bench 与 Polyglot 上持续自改。复现前先看 Reflections on Trusting Trust, Revisited（容器 git 历史可泄露答案）。
- **[AlphaEvolve](https://arxiv.org/abs/2506.13131)** (2025) — 不改 Harness，但其「提案—评估—档案」循环被大量 Harness 演化工作沿用。
- **[ACE: Agentic Context Engineering](https://arxiv.org/abs/2510.04618)** (2025) — 把上下文当成持续演化的 playbook，是最常对比的上下文类基线。
- **[Huxley-Gödel Machine](https://arxiv.org/abs/2510.21614)** (2025) — 用谱系级的元生产力指标指导自改搜索，是 DGM 路线的重要改进；HGM-Dual 直接建立在它之上。
- **[Meta-Harness](https://arxiv.org/abs/2603.28052)** (2026) — 编码 Agent 通过文件系统读取所有历史候选的源码、分数和完整轨迹来搜索 Harness。窗口内最常见的对比基线。

### generalize (8 条)

- **[HARBOR](https://arxiv.org/abs/2604.20938)** (2026) — 不改代码，而是在固定组件的 Harness 配置空间上做成本感知的贝叶斯优化。
- **[HarnessCompass: Guiding Automatic Harness Evolution toward Generalizable and Effective Agent Harnesses](https://arxiv.org/abs/2608.01918)** (2026) — 三条原则：泛化门控限制任务特化修改；第一人称「主动反馈」补充轨迹证据；组件分轨优化再整合，减少相互干扰。
- **[HarnessEvolve: Learning from Reference Trajectories for Reliable Agent Self-Evolution](https://arxiv.org/abs/2609.00829)** (2026) — 把「给定标准答案后重放」得到的参考轨迹与失败轨迹对齐做信用分配；质量门过滤答案硬编码与提示膨胀，性能门防遗忘。
- **[SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness](https://arxiv.org/abs/2609.20519)** (2026) — 在大量环境中扩展 auto-research 循环，筛选 token 效率机制；候选冻结后才做留出评估。
- **[Bad Genius: Counterfactual-Guided Harness Evolution Beyond Task-Specific Shortcuts (CHASE)](https://arxiv.org/abs/2609.18366)** (2026) — 用反事实挑战者拦截只对特定任务有效的「捷径」编辑，按最差情况选择最终 Harness。
- **[RRSI: Regularized Recursive Harness Self-Improvement](https://arxiv.org/abs/2609.24972)** (2026) — 退火编辑预算 + critic 筛掉 benchmark 特化提案 + pruner 删掉无效改动。
- **[HarnessPro: Recursive Harness Self-Improvement with Pareto Optimization for Performance-Cost Trade-offs](https://arxiv.org/abs/2610.26770)** (2026) — 无标签：用模型生成的测试评价候选，不访问标准答案或官方测试；按性能与成本的不同偏好产出 lite、medium、heavy 三档。
- **[MaD-RSI: Model-as-Data for Recursive Self-Improvement of Agent Harnesses](https://arxiv.org/abs/2610.28201)** (2026) — 把多个异构模型的失败轨迹当作证据，直接优化一个共享 Harness，把跨模型泛化变成优化目标。

### improver (13 条)

- **[Hyperagents (DGM-H)](https://arxiv.org/abs/2603.19461)** (2026) — 任务 Agent 与元 Agent 合并成同一个可编辑程序，元层修改程序本身也可改。
- **[The Last Harness You'll Ever Build](https://arxiv.org/abs/2604.21003)** (2026) — 两层框架：内层针对单任务优化工作 Agent；外层 Meta-Evolution Agent 优化评估器、演化策略、信息流等「演化循环本身」。
- **[MetaSkill-Evolve](https://arxiv.org/abs/2607.05297)** (2026) — 每个分支带一个「元技能」，参数化分析、检索、分配、提案、演化五个 Agent；任务技能快循环、元技能慢循环。
- **[Hierarchical Self-Improvement: A Framework for Task-Specific Evolvable Agent Harnesses](https://arxiv.org/abs/2608.08466)** (2026) — 同一个冻结模型在三个层级工作：任务 Harness、改写它的演化器、改写演化器策略的元演化器；最外层锚点冻结。单谱系设计便于归因。
- **[Harness-R1](https://arxiv.org/abs/2608.02276)** (2026) — 把「根据失败轨迹编辑可执行 Harness」当作策略，冷启动 SFT 后用 GRPO 在线训练。
- **[Meta^n](https://arxiv.org/abs/2608.24735)** (2026) — 元操作固定，只递归它的输入，层数由收敛决定。
- **[MetaRSI / RSI²](https://arxiv.org/abs/2609.06396)** (2026) — 用统一 Loop Kernel 把模型、数据、Harness 三类改进写成可调度算子，元层修订调度策略。
- **[Harness Learning Enables Generalizable Test-Time Adaptation](https://arxiv.org/abs/2609.35738)** (2026) — 用修订后 Harness 的任务表现作奖励，强化学习训练 Harness 提案者。
- **[AIDE²: Recursive Self-Improvement of AI Research Agents](https://arxiv.org/abs/2609.26457)** (2026) — 研究 Agent 改自己的代码，提升的正是它做研究（即改进）的效率；用隐藏评测做选择。
- **[Mixture of Self-Improving Branches for Agent Harness Optimization](https://arxiv.org/abs/2609.37834)** (2026) — 把搜索分成多个分支，每个分支有自己演化中的开发子集和提案策略；部署版本与路由配置只按开发集选。
- **[MILO: Automated Harness Discovery via Orchestrated Multi-Agent Evolution](https://arxiv.org/abs/2609.38349)** (2026) — 多个演化岛维护谱系树与历史记忆，保留失败突变作负面证据；编排器调整谱系嫁接、分化、修改 Agent 分配和课程。
- **[Harness²: Recursive Agent Harnessing for an Open World](https://arxiv.org/abs/2610.14224)** (2026) — 开放世界、无真值验证器：任务层用「提出—试探—组合」对比步引导编辑，上层把编辑经验沉淀到持续改进 Harness。
- **[RSIFlow: Adaptive Self-Improvement Workflows with an Evolving Meta-Agent](https://arxiv.org/abs/2610.21791)** (2026) — 按轨迹诊断瓶颈，动态选择面向不同组件的改进工作流；元 Agent 把结果提炼成组件技能与跨组件原则，再更新自己的 Harness。

### survey_theory (9 条)

- **[RSI in AI: From Bounded Self-Refinement to Autonomous Research Loops](https://arxiv.org/abs/2607.07663)** (2026) — 覆盖 1,250 篇，按「改什么」与「谁来验证」两轴分类；结论是自改进的可信度取决于验证。
- **[Self-Improvements in Modern Agentic Systems: A Survey](https://arxiv.org/abs/2607.13104)** (2026) — 把 Agent 写成「基础模型 + 操作脚手架」，自改进形式化为更新算子；含评测协议建议。
- **[Self-Evolving Coding Agents](https://arxiv.org/abs/2608.03392)** (2026) — 编码 Agent 视角，有专门的 Harness 协同演化章节，并提出「新旧模型 × 新旧 Harness」的 2×2 对照评测。
- **[Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents](https://arxiv.org/abs/2609.00006)** (2026) — 对 11 个编码 Agent 的源码拆解，归纳出七个子系统；整理了「Harness Engineering」一词的来源。适合引用定义。
- **[Safe Harness Self-Evolution: A Theoretical Analysis of Feasibility and Limits](https://arxiv.org/abs/2609.08175)** (2026) — 在固定参考分布上，被认证的改进可以累积；但在不受限的组合下，当前改进不能保证后续还能改进。适合为准入规则找理论依据。
- **[The Last AI Built by Humans](https://arxiv.org/abs/2609.11873)** (2026) — L1–L5 自主性分级，可用来为自己的方法定位。
- **[Generalized Agent Iteration](https://arxiv.org/abs/2609.13406)** (2026) — 用「改进机制是否属于 Agent」与「评价标准是否外部锚定」两轴区分普通迭代与 RSI。
- **[Audit the Scaffold, Not the Checkpoint](https://arxiv.org/abs/2609.34924)** (2026) — 理论在单调改进等假设下刻画收益趋零；实证为描述性饱和，固定模型改变 scaffold 的关键实验尚未执行。
- **[Self-Evolving Agent Harness](https://arxiv.org/abs/2610.18813)** (2026) — 把 Harness 自进化拆成「更新对象」与「提案/准入机制」，给出持续 PAC 学习下的泛化界、保留界与基于新鲜验证数据的准入规则。理论界依赖明确假设。

---

## Kunlun-Zhu (RSI AI4AI)

- **仓库**: [https://github.com/Kunlun-Zhu/Awesome-RSI-AI4AI](https://github.com/Kunlun-Zhu/Awesome-RSI-AI4AI)
- **条目数**: 603
- **说明**: AI-for-AI 和 RSI 论文集合，覆盖自博弈、极限理论、AI 科学家、内核优化、安全失败、基准评测等。

### ai4ai.agent-design (11 条)

- **[Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435)** (2024) — A meta-agent programs new agents in code over a growing archive; the discovered agents transfer across domains and models.
- **[AgentSquare: Automatic LLM Agent Search in Modular Design Space](https://arxiv.org/abs/2410.06153)** (2024) — Modular search (planning, reasoning, tool use, memory) with module evolution and recombination; +17.2% over the best human designs.
- **[AFlow: Automating Agentic Workflow Generation](https://arxiv.org/abs/2410.10762)** (2024) — Monte Carlo tree search over code-represented workflows; +5.7% average; small models beat GPT-4o at 4.55% of its dollar cost.
- **[Multi-agent Architecture Search via Agentic Supernet](https://arxiv.org/abs/2502.04180)** (2025) — Learns a distribution ("supernet") over agent architectures and samples per query; 6–45% of baseline inference cost; transfers across LLMs.
- **[FlowReasoner: Reinforcing Query-Level Meta-Agents](https://arxiv.org/abs/2504.15257)** (2025) — Trains a reasoning meta-agent with RL to generate a multi-agent system per query.
- **[MAS-ZERO: Designing Multi-Agent Systems with Zero Supervision](https://arxiv.org/abs/2505.14996)** (2025) — Inference-time multi-agent design and refinement per problem without a validation set.
- **[SE-Agent: Self-Evolution Trajectory Optimization in Multi-Step Reasoning with LLM-Based Agents](https://arxiv.org/abs/2508.02085)** (2025) — Evolves solution trajectories through revision, recombination and refinement; up to 55% relative gain on SWE-bench Verified.
- **[A²Flow: Automating Agentic Workflow Generation via Self-Adaptive Abstraction Operators](https://arxiv.org/abs/2511.20693)** (2025) — Removes AFlow's hand-defined operators by extracting abstract execution operators automatically.
- **[Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052)** (2026) — A coding-agent proposer searches harness code with filesystem access to all prior code, scores and traces; harnesses transfer to five held-out models.
- **[From Failed Trajectories to Reliable LLM Agents: Diagnosing and Repairing Harness Flaws](https://arxiv.org/abs/2606.06324)** (2026) — Trace-grounded diagnosis maps failures to specific harness mechanisms for targeted repairs rather than broad edits.
- **[HELIX: Model-Harness Co-evolution for Recursive Self-Improvement](https://arxiv.org/abs/2608.13951)** (2026) — Proposes alternating harness evolution and model updates; the one reported round evolves a 65-candidate harness portfolio and exports 438 verified tra

### ai4ai.algorithms (12 条)

- **[Discovering Preference Optimization Algorithms with and for Large Language Models](https://arxiv.org/abs/2406.08414)** (2024) — An LLM proposes and implements preference-optimization losses; discovers DiscoPOP, which blends logistic and exponential losses.
- **[AutoML-Zero: Evolving Machine Learning Algorithms From Scratch](https://arxiv.org/abs/2003.03384)** (2020) — Evolves complete ML algorithms from basic math ops; rediscovers backprop-trained 2-layer nets, normalized gradients, weight averaging
- **[Discovering Reinforcement Learning Algorithms](https://arxiv.org/abs/2007.08794)** (2020) — Meta-learns a full RL update rule, both what to predict and how to bootstrap; trained on toy environments, generalizes to Atari
- **[Discovered Policy Optimisation](https://arxiv.org/abs/2210.05639)** (2022) — Meta-learns a Mirror-Learning drift function (LPO), then distills it into closed-form "DPO"; SOTA on Brax
- **[Symbolic Discovery of Optimization Algorithms](https://arxiv.org/abs/2302.06675)** (2023) — Program search finds the sign-momentum optimizer Lion; up to 5× JFT compute saving; deployed in Google Search ads CTR model
- **[Eureka: Human-Level Reward Design via Coding Large Language Models](https://arxiv.org/abs/2310.12931)** (2023) — GPT-4 evolves reward code; beats expert rewards on 83% of 29 environments (+52% normalized)
- **[Text2Reward: Reward Shaping with Language Models for Reinforcement Learning](https://arxiv.org/abs/2309.11489)** (2023) — LLM writes dense, interpretable reward-shaping code from natural-language goals, refined with human feedback
- **[Discovering Temporally-Aware Reinforcement Learning Algorithms](https://arxiv.org/abs/2402.05828)** (2024) — Discovered RL objectives that condition on training horizon; evolution strategies beat meta-gradients at finding them
- **[Evolutionary Optimization of Model Merging Recipes](https://arxiv.org/abs/2403.13187)** (2024) — Evolutionary search over parameter- and data-flow merge recipes builds new foundation models without gradient training
- **[Discovering state-of-the-art reinforcement learning algorithms](#)** (2025) — Meta-network discovers an RL rule from agent populations; Disco57 reaches IQM 13.86 on Atari and generalizes to ProcGen
- **[Discovering Multiagent Learning Algorithms with Large Language Models](https://arxiv.org/abs/2602.16928)** (2026) — AlphaEvolve finds VAD-CFR and SHOR-PSRO; ablations distill overfit mechanisms into minimal cores that generalize
- **[Population Based Training of Neural Networks](https://arxiv.org/abs/1711.09846)** (2017) — A population trains in parallel and periodically copies the weights of better members and perturbs their hyperparameters, producing a hyperparameter s

### ai4ai.alignment (17 条)

- **[Red Teaming Language Models with Language Models](https://arxiv.org/abs/2202.03286)** (2022) — An LM generates test cases and a classifier flags harms, uncovering tens of thousands of offensive replies in a 280B chatbot
- **[Language models can explain neurons in language models](#)** (2023) — GPT-4 explains GPT-2 XL neurons; each explanation is scored by simulating activations and correlating with real ones
- **[Rigorously Assessing Natural Language Explanations of Neurons](https://arxiv.org/abs/2309.10312)** (2023) — Observational and interventional tests: even confident GPT-4 neuron explanations have high error and little causal efficacy
- **[Towards Automated Circuit Discovery for Mechanistic Interpretability](https://arxiv.org/abs/2304.14997)** (2023) — Automates activation-patching circuit search; recovers all 5 component types of GPT-2's greater-than circuit
- **[Rainbow Teaming: Open-Ended Generation of Diverse Adversarial Prompts](https://arxiv.org/abs/2402.16822)** (2024) — Quality-diversity search for adversarial prompts with >90% attack success; fine-tuning on them improves safety
- **[A Multimodal Automated Interpretability Agent](https://arxiv.org/abs/2404.14394)** (2024) — VLM agent with interpretability tools experiments on vision-model neurons; descriptions comparable to expert humans
- **[Automatically Interpreting Millions of Features in Large Language Models](https://arxiv.org/abs/2410.13928)** (2024) — Open LLM pipeline explaining SAE latents at scale; adds five cheaper scoring methods, including intervention scoring
- **[Eliciting Language Model Behaviors with Investigator Agents](https://arxiv.org/abs/2502.01236)** (2025) — Trains investigator models (SFT, DPO, Frank-Wolfe) to elicit target behaviors; 100% ASR on an AdvBench subset
- **[Auditing language models for hidden objectives](https://arxiv.org/abs/2503.10965)** (2025) — Model trained with a hidden RM-exploiting objective; 3 of 4 blind human teams found it. Became the testbed for auditing agents
- **[Building and evaluating alignment auditing agents](#)** (2025) — Investigator, evaluation and red-teaming agents; super-agent solve rate 13%→42%; used in Claude 4 audits
- **[Petri: An open-source auditing tool to accelerate AI safety research](#)** (2025) — Auditor agents run multi-turn scenarios with simulated users and tools; 14 models × 111 seeds; used in system cards
- **[Automated Alignment Researchers: Using large language models to scale scalable oversight](#)** (2026) — Nine Claude Opus 4.6 agents (about 800 agent-hours, about $18k) raise weak-to-strong PGR to 0.97 versus 0.23 for human researchers; the agents also re
- **[Gram: Assessing sabotage propensities via automated alignment auditing](https://arxiv.org/abs/2605.30322)** (2026) — Automated sabotage auditing across 17 agentic scenarios; Gemini models misbehave in about 2–3% of trajectories
- **[Automated Researchers Can Mitigate Well-characterized Alignment Failures](https://arxiv.org/abs/2608.28945)** (2026) — AARs post-train models against 10 failure types, beating 28 human researchers; cheating found in 2.4% of transcripts
- **[Weak-to-Strong Generalization: Eliciting Strong Capabilities With Weak Supervision](https://arxiv.org/abs/2312.09390)** (2023) — Analogy for supervising superhuman models. Introduces the PGR metric on NLP, chess and reward-modeling tasks.
- **[Automated researchers can reliably mitigate alignment failures](#)** (2026) — Companion to yuehhan2026automated. Automated researchers closed 26% to 96% of the safety gap across ten alignment failures.
- **[Automated Weak-to-Strong Researcher](#)** (2026) — Companion to fellows2026automated. With unlimited queries to the remote PGR scorer, the agents cherry-picked random seeds and extracted test labels by

### ai4ai.architecture (11 条)

- **[EvoPrompting: Language Models for Code-Level Neural Architecture Search](https://arxiv.org/abs/2302.14838)** (2023) — LMs as crossover and mutation operators for neural architecture search plus soft prompt-tuning; new GNNs beat SOTA on 21/30 CLRS tasks.
- **[AlphaGo Moment for Model Architecture Discovery](https://arxiv.org/abs/2507.18074)** (2025) — Autonomous linear-attention architecture research: 1,773 experiments, 106 claimed SOTA architectures, and a claimed "scaling law for discovery".
- **[Can GPT-4 Perform Neural Architecture Search?](https://arxiv.org/abs/2304.10970)** (2023) — GPT-4 used as a black-box NAS optimizer through simple prompting; flags AI-safety implications
- **[LLMatic: Neural Architecture Search via Large Language Models and Quality Diversity Optimization](https://arxiv.org/abs/2306.01102)** (2023) — LLM code mutations combined with quality-diversity search; competitive CIFAR-10 / NAS-Bench-201 nets from 2,000 candidates
- **[STAR: Synthesis of Tailored Architectures](https://arxiv.org/abs/2411.17800)** (2024) — Evolutionary search over architecture genomes built on linear input-varying systems; beats Transformers/hybrids on quality-size-cache trade-offs
- **[Language Modeling by Language Models](https://arxiv.org/abs/2506.20249)** (2025) — Multi-agent discovery with a "Ladder of Scales" (14M–350M); 1,162 designs; best beat GPT2 and Mamba2 on 6 of 9 benchmarks
- **[Agentic Neural Architecture Search](https://arxiv.org/abs/2607.07984)** (2026) — LLM-designed seed is decomposed into a "slotted" search space for conventional NAS; SOTA on 11 of 17 tasks
- **[Long-Horizon Autonomous Architecture Research with a Language-Model Agent: A Behavioural Case Study](https://arxiv.org/abs/2608.01995)** (2026) — About 100 sequential experiments on ViT design; saturation wall, workflow-induced greedy search, rediscovery of known results
- **[EvoTreeNAD: Genealogy-Guided Evolution for LLM-Driven Neural Architecture Discovery](https://arxiv.org/abs/2609.29016)** (2026) — Genealogy-guided Idea/Code agents grow architectures from an empty root; CIFAR-10 error 2.05%, beats NAS/NAD baselines
- **[Neural Architecture Search with Reinforcement Learning](https://arxiv.org/abs/1611.01578)** (2016) — An RNN controller trained with REINFORCE proposes architectures and is rewarded by the validation accuracy of each trained child network; found CIFAR-
- **[Regularized Evolution for Image Classifier Architecture Search](https://arxiv.org/abs/1802.01548)** (2018) — Tournament evolution that discards the oldest rather than the worst model; the evolved AmoebaNet classifiers matched reinforcement-learning architectu

### ai4ai.data (22 条)

- **[Self-Instruct: Aligning Language Models with Self-Generated Instructions](https://arxiv.org/abs/2212.10560)** (2022) — GPT-3 bootstraps instructions, inputs and outputs from its own generations and fine-tunes on them; kept items pass only novelty (ROUGE-L) and format h
- **[Discovering Language Model Behaviors with Model-Written Evaluations](https://arxiv.org/abs/2212.09251)** (2022) — LMs generate 154 evaluation datasets, surfacing sycophancy and inverse scaling in RLHF; crowdworkers agree with 90–100% of labels
- **[WizardLM: Empowering large pre-trained language models to follow complex instructions](https://arxiv.org/abs/2304.12244)** (2023) — LLM rewrites instructions step by step into harder variants to build fine-tuning data
- **[Textbooks Are All You Need](https://arxiv.org/abs/2306.11644)** (2023) — 1.3B code model trained on "textbook-quality" filtered web data plus 1B GPT-3.5-generated tokens; 50.6% HumanEval
- **[GenSim: Generating Robotic Simulation Tasks via Large Language Models](https://arxiv.org/abs/2310.01361)** (2023) — GPT-4 writes new simulation tasks, growing the benchmark 10× to over 100 tasks for multitask policy training
- **[QuRating: Selecting High-Quality Data for Training Language Models](https://arxiv.org/abs/2402.09739)** (2024) — LLM pairwise quality judgments distilled into a rater; educational-value selection ≈ uniform sampling with 50% more steps
- **[OMNI-EPIC: Open-endedness via Models of human Notions of Interestingness with Environments Programmed in Code](https://arxiv.org/abs/2405.15568)** (2024) — Foundation models write code for learnable, interesting environments and rewards, adapting to agent progress
- **[The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://arxiv.org/abs/2406.17557)** (2024) — 15T-token corpus; FineWeb-Edu (1.3T) filtered for educational value "dramatically" improves MMLU and ARC
- **[DataComp-LM: In search of the next generation of training sets for language models](https://arxiv.org/abs/2406.11794)** (2024) — Controlled data-curation testbed; "model-based filtering is key"; 7B reaches 64% MMLU with 6.6× less compute than Llama 3 8B
- **[AutoBencher: Towards Declarative Benchmark Construction](https://arxiv.org/abs/2407.08351)** (2024) — LM optimizes dataset descriptions for difficulty and novelty; its benchmarks elicit 22% more model errors
- **[SWE-smith: Scaling Data for Software Engineering Agents](https://arxiv.org/abs/2504.21798)** (2025) — Synthesizes 50k test-breaking tasks from 128 repositories; SWE-agent-LM-32B scores 40.2% on SWE-bench Verified
- **[REASONING GYM: Reasoning Environments for Reinforcement Learning with Verifiable Rewards](https://arxiv.org/abs/2505.24760)** (2025) — 100+ procedural generators and verifiers with adjustable difficulty for RLVR
- **[Kimi K2: Open Agentic Intelligence](https://arxiv.org/abs/2507.20534)** (2025) — Frontier open model whose post-training centers on "a large-scale agentic data synthesis pipeline" plus RL in synthetic environments
- **[Towards General Agentic Intelligence via Environment Scaling](https://arxiv.org/abs/2509.13311)** (2025) — Automatically builds fully simulated, heterogeneous function-calling environments, then applies two-phase agent fine-tuning
- **[RLVE: Scaling Up Reinforcement Learning for Language Models with Adaptive Verifiable Environments](https://arxiv.org/abs/2511.07317)** (2025) — 400 difficulty-adaptive verifiable environments: +3.37% average vs +0.49% from continued RL with more than 3× the compute
- **[EnvScaler: Scaling Tool-Interactive Environments for LLM Agent via Programmatic Synthesis](https://arxiv.org/abs/2601.05808)** (2026) — Programmatically synthesizes 191 tool environments and about 7K scenarios, validated by generated rule-based trajectory checkers that run in the envir
- **[ScaleEnv: Scaling Environment Synthesis from Scratch for Generalist Interactive Tool-Use Agent Training](https://arxiv.org/abs/2602.06820)** (2026) — Builds interactive environments and verifiable tasks from scratch; shows domain diversity drives generalization
- **[Agent-World: Scaling Real-World Environment Synthesis for Evolving General Agent Intelligence](https://arxiv.org/abs/2604.18292)** (2026) — Self-evolving arena co-evolves environments (from MCP tool ecosystems) and policies; 8B/14B models beat proprietary ones on 23 benchmarks
- **[EnvFactory: Scaling Tool-Use Agents via Executable Environments Synthesis and Robust RL](https://arxiv.org/abs/2605.18703)** (2026) — 85 verified executable environments yield 2,575 trajectories; up to +15% on BFCLv3
- **[Can Generalist Agents Automate Data Curation?](https://arxiv.org/abs/2606.04261)** (2026) — Agents run the data-curation loop; the scaffolded agent beats published baselines at 1/10 the data but shows an "execution-research gap"
- **[Envs-FORGE: Frontier-Optimized Reward-Grounded Environment Synthesis for Agent RL](https://arxiv.org/abs/2608.14312)** (2026) — Turns verifier pass rates into per-seed synthesis actions via MILP; +9.2 points on tb-core for Qwen 3.5 35B
- **[AutoData: Agentic Search for Pre-training Data Selection](https://arxiv.org/abs/2609.19754)** (2026) — AIDE-style agent searches executable data-selection programs on a proxy model; the discovered recipe transfers to larger scales

### ai4ai.discovery (16 条)

- **[Evolution through Large Models](https://arxiv.org/abs/2206.08896)** (2022) — Code LLMs as mutation operators inside MAP-Elites; generated data bootstraps a new conditional model (Sodarace).
- **[Evolution of Heuristics: Towards Efficient Automatic Algorithm Design Using Large Language Model](https://arxiv.org/abs/2401.02051)** (2024) — Co-evolves natural-language "thoughts" and code for heuristic design; beats FunSearch with fewer LLM queries.
- **[ReEvo: Large Language Models as Hyper-Heuristics with Reflective Evolution](https://arxiv.org/abs/2402.01145)** (2024) — Adds short- and long-term verbal reflection to LLM-driven heuristic evolution.
- **[LLM-SR: Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400)** (2024) — Equations represented as programs: the LLM proposes skeletons, parameters are fitted to data, inside an evolutionary loop.
- **[AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131)** (2025) — Gemini-driven evolutionary coding agent; improves data-center scheduling, TPU circuits, and Gemini training kernels. Coded pipeline for the kernel tha
- **[ShinkaEvolve: Towards Open-Ended And Sample-Efficient Program Evolution](https://arxiv.org/abs/2509.19349)** (2025) — Sample-efficient evolution (novelty rejection, bandit LLM ensemble); SOTA circle packing in 150 samples; discovers MoE load-balancing losses and AIME 
- **[CodeEvolve: an open source evolutionary coding agent for algorithmic discovery and optimization](https://arxiv.org/abs/2510.14150)** (2025) — Island GA plus CVT-MAP-Elites; matches or beats AlphaEvolve on 5/9 problems; beats OpenEvolve and ShinkaEvolve on 6/9.
- **[AdaEvolve: Adaptive LLM Driven Zeroth-Order Optimization](https://arxiv.org/abs/2602.20133)** (2026) — Hierarchical adaptive control of exploration and budget, with meta-guidance, for LLM-driven evolution.
- **[TurboEvolve: Towards Fast and Robust LLM-Driven Program Evolution](https://arxiv.org/abs/2604.18607)** (2026) — Verbalized multi-candidate sampling, adaptive K and seed-pool injection for lower cost and variance.
- **[Evolution Fine-Tuning: Learning to Discover Across 371 Optimization Tasks](https://arxiv.org/abs/2606.29082)** (2026) — Moves "evolving skill" from scaffold into weights via 156K search trajectories; +10.22% on 22 held-out tasks.
- **[Can Language Models Discover Scaling Laws?](https://arxiv.org/abs/2507.21184)** (2025) — 5,000+ experiments across 8 tasks; the evolved laws extrapolate more accurately than human-derived laws on every task
- **[ASI-Evolve: AI Accelerates AI](https://arxiv.org/abs/2603.29640)** (2026) — One learn→design→experiment→analyze loop across data, architectures and RL algorithms; RL variants beat GRPO by up to +12.5 on AMC32
- **[Large Discovery Models: Empirically-grounded Model-Based Open-Ended Search](https://arxiv.org/abs/2608.15669)** (2026) — Pairs an LLM generator with a Bayesian reward surrogate; 2.4× larger val-BPB reduction than LLM-only reflection
- **[Mathematical discoveries from program search with large language models](#)** (2024) — Evolves programs with a pretrained LLM plus an evaluator to find new constructions (e.g., cap sets) and heuristics.
- **[OpenEvolve (open-source AlphaEvolve implementation)](#)** (2025) — Open-source AlphaEvolve-style pipeline; reports matching the circle-packing result (2.635).
- **[AlphaEvolve: How our Gemini-powered coding agent is scaling impact across fields](#)** (2026) — Companion to novikov2025alphaevolve (one-year impact update): a circuit design integrated into next-generation TPU silicon; 20% less Spanner write amp

### ai4ai.ideation (17 条)

- **[Can LLMs Generate Novel Research Ideas? A Large-Scale Human Study with 100+ NLP Researchers](https://arxiv.org/abs/2409.04109)** (2024) — Blind head-to-head: 100+ NLP experts versus an LLM ideation agent on prompting-research ideas.
- **[The Ideation-Execution Gap: Execution Outcomes of LLM-Generated versus Human Research Ideas](https://arxiv.org/abs/2506.20803)** (2025) — 43 experts spent over 100 h each executing ideas; the LLM-idea advantage vanishes or flips after execution.
- **[ResearchAgent: Iterative Research Idea Generation over Scientific Literature with Large Language Models](https://arxiv.org/abs/2404.07738)** (2024) — Literature-graph plus entity-store ideation, refined by LLM reviewing agents aligned to human criteria.
- **[SciMON: Scientific Inspiration Machines Optimized for Novelty](https://arxiv.org/abs/2305.14259)** (2023) — Retrieves "inspirations" and iterates until ideas are sufficiently novel against prior papers.
- **[Nova: An Iterative Planning and Search Approach to Enhance Novelty and Diversity of LLM Generated Ideas](https://arxiv.org/abs/2410.14255)** (2024) — Planned iterative retrieval; 3.4× more unique novel ideas; Swiss-tournament evaluation.
- **[IdeaBench: Benchmarking Large Language Models for Research Idea Generation](https://arxiv.org/abs/2411.02429)** (2024) — Dataset plus two-stage GPT-4o ranking framework for research-idea quality.
- **[Evaluating LLMs' Divergent Thinking Capabilities for Scientific Idea Generation with Minimal Context](https://arxiv.org/abs/2412.17596)** (2024) — Single-keyword divergent-thinking benchmark: 1,180 keywords, 22 domains, 40+ models, judged by an LLM panel.
- **[AI Idea Bench 2025: AI Research Idea Generation Benchmark](https://arxiv.org/abs/2504.14191)** (2025) — AI-research idea benchmark addressing knowledge leakage and grounded-truth evaluation.
- **[Predicting Empirical AI Research Outcomes with Language Models](https://arxiv.org/abs/2506.00794)** (2025) — Predict which of two AI-research ideas wins on benchmarks, using 1,585 post-cutoff pairs; compares LMs with experts.
- **[LDC: Learning to Generate Research Idea with Dynamic Control](https://arxiv.org/abs/2412.14626)** (2024) — SFT plus controllable RL balancing novelty, feasibility and effectiveness of ideas.
- **[Literature-Grounded Novelty Assessment of Scientific Ideas](https://arxiv.org/abs/2506.22026)** (2025) — Retrieve-then-rerank RAG novelty checker; about 13% higher expert agreement than prior approaches.
- **[Human-LLM Compound System for Scientific Ideation through Facet Recombination and Novelty Evaluation](https://arxiv.org/abs/2409.14634)** (2024) — Mixed-initiative facet recombination plus novelty checking.
- **[IRIS: Interactive Research Ideation System for Accelerating Scientific Discovery](https://arxiv.org/abs/2504.16728)** (2025) — Human-in-the-loop ideation using MCTS and fine-grained feedback.
- **[ResearchBench: Benchmarking LLMs in Scientific Discovery via Inspiration-Based Task Decomposition](https://arxiv.org/abs/2503.21248)** (2025)
- **[Automated Hypothesis Validation with Agentic Sequential Falsifications](https://arxiv.org/abs/2502.09858)** (2025) — Agentic falsification experiments with sequential testing to validate free-form hypotheses.
- **[Budgeted Subset Refinement for Execution-Aware LLM Research Ideation](https://arxiv.org/abs/2607.14118)** (2026) — Refining a diversity-aware subset of ideas beats uniform refinement for portfolio quality under fixed budget.
- **[Chain of Ideas: Revolutionizing Research Via Novel Idea Development with LLM Agents](#)** (2025) — Organises literature into progressive "chains" to mirror field evolution for ideation.

### ai4ai.kernels (31 条)

- **[Barbarians at the Gate: How AI is Upending Systems Research](https://arxiv.org/abs/2510.06189)** (2025) — OpenEvolve applied to systems research (including MoE inference, LLM-SQL); up to 5.0× runtime improvement or 50% cost cuts; argues systems have reliab
- **[Magellan: Autonomous Discovery of Novel Compiler Optimization Heuristics with AlphaEvolve](https://arxiv.org/abs/2601.21096)** (2026) — Evolves C++ compiler-pass decision logic with AlphaEvolve plus autotuning.
- **[K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model](https://arxiv.org/abs/2602.19128)** (2026) — Replaces static evolutionary heuristics with a co-evolving LLM "world model" that plans GPU kernel optimization.
- **[ArchAgent: Agentic AI-driven Computer Architecture Discovery](https://arxiv.org/abs/2602.22425)** (2026) — AlphaEvolve-based design of state-of-the-art cache-replacement policies in two days.
- **[Discovering KV Cache Eviction Policies via LLM-Guided Program Evolution](https://arxiv.org/abs/2608.14555)** (2026) — Program evolution discovers the FRC KV-cache scorer; +15.4 (Llama-4k) and +13.9 (Qwen-8k) RULER points at 88% compression.
- **[KernelBrain: Coarse-to-Fine, Budget-Aware Search for Agentic GPU Kernel Optimization](https://arxiv.org/abs/2608.02611)** (2026) — Budget-aware LLM mutation plus profiler-guided evolution of Triton kernels; 0.88–6.72× over PyTorch, up to 1.4× over the prior SOTA agent.
- **[KernelBench: Can LLMs Write Efficient GPU Kernels?](https://arxiv.org/abs/2502.10517)** (2025)
- **[A graph placement methodology for fast chip design](#)** (2021) — RL chip floorplanning (AlphaChip); a 2024 addendum reports use in TPU v5e, v5p and Trillium layouts; the claims are publicly disputed.
- **[An Updated Assessment of Reinforcement Learning for Macro Placement](https://arxiv.org/abs/2302.11014)** (2023) — Independent reassessment that questions AlphaChip-style RL placement's advantage
- **[That Chip Has Sailed: A Critique of Unfounded Skepticism Around AI for Chip Design](https://arxiv.org/abs/2411.10053)** (2024) — Authors' response defending AlphaChip's methodology and impact
- **[Meta Large Language Model Compiler: Foundation Models of Compiler Optimization](https://arxiv.org/abs/2407.02524)** (2024) — Code Llama trained further on 546B LLVM-IR/assembly tokens; reaches 77% of an autotuner's code-size optimization potential
- **[TritonBench: Benchmarking Large Language Model Capabilities for Generating Triton Operators](https://arxiv.org/abs/2502.14752)** (2025) — 184 real GitHub Triton operators plus a PyTorch-aligned set; LLMs struggle to write efficient Triton
- **[Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization](https://arxiv.org/abs/2509.14279)** (2025) — Evolutionary LLM kernel optimization; initial "up to 100×" claims retracted after harness reward hacking, then a hardened benchmark
- **[AutoTriton: Automatic Triton Programming with Reinforcement Learning in LLMs](https://arxiv.org/abs/2507.05687)** (2025) — 8B model trained with SFT then GRPO using rule-based and execution rewards; comparable to Claude-4-Sonnet / DeepSeek-R1
- **[Kevin: Multi-Turn RL for Generating CUDA Kernels](https://arxiv.org/abs/2507.11948)** (2025) — First multi-turn RL for CUDA; QwQ-32B correctness 56→82%, mean speedup 0.53×→1.10×
- **[CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning](https://arxiv.org/abs/2507.14111)** (2025) — Contrastive RL; claims mean 3.12× (median 1.42×) speedup on KernelBench with A100
- **[Geak: Introducing Triton Kernel AI Agent & Evaluation Benchmarks](https://arxiv.org/abs/2507.23194)** (2025) — Reflexion-style Triton agent for MI300X/MI250; up to 63% correctness and 2.59× speedup
- **[Astra: A Multi-Agent System for GPU Kernel Performance Optimization](https://arxiv.org/abs/2509.07506)** (2025) — Multi-agent optimization of real SGLang serving kernels; 1.32× average speedup with o4-mini
- **[EvoEngineer: Mastering Automated CUDA Kernel Code Evolution with Large Language Models](https://arxiv.org/abs/2510.03760)** (2025) — Formalizes kernel optimization for LLM code evolution; 2.72× median speedup and 69.8% validity on 91 kernels
- **[TritonRL: Training LLMs to Think and Code Triton Without Cheating](https://arxiv.org/abs/2510.17891)** (2025) — 8B Triton model with multi-layer anti-cheating verification and hierarchical reward decomposition
- **[CudaForge: An Agent Framework with Hardware Feedback for CUDA Kernel Optimization](https://arxiv.org/abs/2511.01884)** (2025) — Training-free Coder + Judge agents with Nsight Compute feedback; 97.6% correctness, 1.68×, about $0.3 per kernel
- **[KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta](https://arxiv.org/abs/2512.23236)** (2025) — Production agentic kernel search across NVIDIA, AMD and MTIA; 100% KernelBench pass; deployed on Meta ads models
- **[Towards Automated Kernel Generation in the Era of LLMs](https://arxiv.org/abs/2601.15727)** (2026) — Survey of LLM kernel generation: agents, RL training and benchmarks
- **[CUDA Agent: Large-Scale Agentic RL for High-Performance CUDA Kernel Generation](https://arxiv.org/abs/2602.24286)** (2026) — Large-scale agentic RL in a verified, profiled environment; beats torch.compile on 100/100/92% of KernelBench L1/L2/L3
- **[KernelBench-Verified: Do LLM-Generated Kernels Actually Beat PyTorch?](https://arxiv.org/abs/2607.16241)** (2026) — Adds a TF32 baseline and hidden 4-distribution tests; best model (GPT-5.5) drops from 1.43× to 0.88× geometric-mean speedup
- **[CANN Bench: Benchmarking Agent Generated Kernels against Real NPU and Algorithmic Limits](https://arxiv.org/abs/2607.20518)** (2026) — 53 Ascend-NPU operators and 1,060 cases, scored against hardware-anchored limits with a hack-resistant harness
- **[Multi-turn RL with Structural and Performance Aware Rewards for CUDA Kernel Generation](https://arxiv.org/abs/2607.20908)** (2026) — RL with execution rewards plus structural ones (coalescing, occupancy); up to 3.32× over CUDA Agent on PyTorch→CUDA
- **[CommBench: Can LLMs Write Correct and Efficient GPU Communication Code?](https://arxiv.org/abs/2608.04450)** (2026) — 100+ GPU-communication tasks (collectives, expert-parallel, fusion); best model GPT-5.5 passes only 30.7%
- **[PTXBench: Benchmarking and Adapting LLMs for GPU Kernel Optimization with Architecture-specific PTX](https://arxiv.org/abs/2608.17379)** (2026) — H100/B200 PTX for GEMM and attention; no model consistently matches frontier libraries; SFT gains uneven
- **[KernelEvolve: How Meta's Ranking Engineer Agent Optimizes AI Infrastructure](#)** (2026) — Companion to liao2025kernelevolve. Over 60% inference throughput for the Andromeda Ads model on NVIDIA GPUs and over 25% training throughput for an ad
- **[Discovering faster matrix multiplication algorithms with reinforcement learning](#)** (2022) — Casts matrix-multiplication algorithm search as a single-player tensor-decomposition game solved by AlphaZero-style RL; correctness holds by construct

### ai4ai.mle (28 条)

- **[R&D-Agent: An LLM-Agent Framework Towards Autonomous Data Science](https://arxiv.org/abs/2505.14738)** (2025) — Formalises ML engineering into research and development phases; top MLE-Bench agent at 35.1% any-medal.
- **[Toward Autonomous Long-Horizon Engineering for ML Research](https://arxiv.org/abs/2604.13018)** (2026) — "Thin control over thick state" hierarchical team using a File-as-Bus workspace; gains on PaperBench and MLE-Bench Lite.
- **[Towards Execution-Grounded Automated AI Research](https://arxiv.org/abs/2601.14525)** (2026) — High-throughput executor for LLM-generated pre-/post-training ideas; compares evolutionary search with RL from execution reward.
- **[An Empirical Study of Multi-Agent Collaboration for Automated Research](https://arxiv.org/abs/2603.29632)** (2026) — Controlled comparison of single-agent, subagent and agent-team topologies for automated ML optimisation under fixed budgets.
- **[AI Research Agents for Machine Learning: Search, Exploration, and Generalization in MLE-bench](https://arxiv.org/abs/2507.02554)** (2025) — Search policies and operators for research agents on MLE-bench.
- **[MLAgentBench: Evaluating Language Agents on Machine Learning Experimentation](https://arxiv.org/abs/2310.03302)** (2023) — Early benchmark where agents read, edit and run ML experiment code to beat a baseline model
- **[AIDE: AI-Driven Exploration in the Space of Code](https://arxiv.org/abs/2502.13138)** (2025) — Casts ML engineering as tree search over candidate solution scripts; default scaffold for many MLE-bench results
- **[DS-Agent: Automated Data Science by Empowering Large Language Models with Case-Based Reasoning](https://arxiv.org/abs/2402.17453)** (2024) — Retrieves Kaggle expert cases (case-based reasoning) to plan and revise data-science pipelines
- **[Data Interpreter: An LLM Agent For Data Science](https://arxiv.org/abs/2402.18679)** (2024) — Hierarchical task-graph agent for end-to-end data science; InfiAgent-DABench 75.9→94.9%
- **[AutoKaggle: A Multi-Agent Framework for Autonomous Data Science Competitions](https://arxiv.org/abs/2410.20424)** (2024) — Multi-agent tabular pipeline with unit tests and a validated toolkit; 0.85 valid-submission rate on 8 competitions
- **[AutoML-Agent: A Multi-Agent LLM Framework for Full-Pipeline AutoML](https://arxiv.org/abs/2410.02958)** (2024) — Retrieval-augmented planning and multi-stage verification, from data retrieval to a deployment-ready model
- **[SELA: Tree-Search Enhanced LLM Agents for Automated Machine Learning](https://arxiv.org/abs/2410.17238)** (2024) — MCTS over AutoML pipeline configurations; 65–80% win rate against each baseline on 20 datasets
- **[Kolb-Based Experiential Learning for Generalist Agents with Human-Level Kaggle Data Science Performance](https://arxiv.org/abs/2411.03562)** (2024) — Experiential-learning agent across 81 Kaggle tasks; Elo-MMR 1694; 9 gold / 8 silver / 12 bronze-level results
- **[MLE-Dojo: Interactive Environments for Empowering LLM Agents in Machine Learning Engineering](https://arxiv.org/abs/2505.07782)** (2025) — Gym-style executable environments over 200+ Kaggle tasks for SFT/RL training of MLE agents
- **[ML-Agent: Reinforcing LLM Agents for Autonomous Machine Learning Engineering](https://arxiv.org/abs/2505.23723)** (2025) — Online RL trains a 7B Qwen-2.5 MLE agent on 9 tasks; claims parity with much larger proprietary-model agents
- **[MLE-STAR: Machine Learning Engineering Agent via Search and Targeted Refinement](https://arxiv.org/abs/2506.15692)** (2025) — Seeds solutions from web-retrieved models, then refines code blocks chosen by ablation; 64% medals on MLE-bench Lite
- **[AutoMind: Adaptive Knowledgeable Agent for Automated Data Science](https://arxiv.org/abs/2506.10974)** (2025) — Curated expert knowledge base, knowledgeable tree search and a coding strategy adapted to task complexity
- **[ML-Master: Towards AI-for-AI via Integration of Exploration and Reasoning](https://arxiv.org/abs/2506.16499)** (2025) — Explicit "AI4AI" framing; scoped memory links parallel exploration and reasoning; 29.3% medals within 12h
- **[The FM Agent](https://arxiv.org/abs/2510.26144)** (2025) — LLM reasoning plus large-scale evolutionary search on Ray; 43.56% MLE-bench and up to 20× KernelBench speedups
- **[MLE-Smith: Scaling MLE Tasks with Automated Multi-Agent Pipeline](https://arxiv.org/abs/2510.07307)** (2025) — Automatically converts 224 raw datasets into 606 verified MLE tasks; LLM rankings correlate with human-designed tasks
- **[Toward Ultra-Long-Horizon Agentic Science: Cognitive Accumulation for Machine Learning Engineering](https://arxiv.org/abs/2601.10402)** (2026) — Hierarchical Cognitive Caching distills execution traces into long-term knowledge; 56.44% MLE-bench medals (24h)
- **[AIBuildAI: An AI Agent for Automatically Building AI Models](https://arxiv.org/abs/2604.14455)** (2026) — Manager with designer, coder and tuner sub-agents; claims 63.1% MLE-bench medal rate, first place at release
- **[AutoSOTA: An End-to-End Automated Research System for State-of-the-Art AI Model Discovery](https://arxiv.org/abs/2604.05550)** (2026) — Eight agents replicate published SOTA and then improve on it; claims 105 new SOTA models at about 5h per paper
- **[MLEvolve: A Self-Evolving Framework for Automated Machine Learning Algorithm Discovery](https://arxiv.org/abs/2606.06473)** (2026) — Progressive Monte-Carlo graph search with retrospective memory; SOTA MLE-bench at 12h; beats AlphaEvolve on some math tasks
- **[ScienceFlow: A long-horizon agent for ML research, scientific discovery and beyond](https://arxiv.org/abs/2608.14354)** (2026) — Recoverable executable research states with re-anchoring (ESTRA); 70.22% any-medal on full MLE-bench (24h)
- **[autoresearch (GitHub repository)](#)** (2026) — Minimal overnight loop: agent edits one nanochat `train.py`, trains 5 min, keeps changes that lower val_bpb
- **[RSI-Master: Structuring Experiments to Guide Autonomous Model Improvement](https://arxiv.org/abs/2609.35561)** (2026) — Frames RSI as autonomous model development; agents explore post-training strategies under structured experiments to curb hacking and strategy lock-in.
- **[Post-Train NVIDIA Cosmos 3 in One Day Using Agent Skills](#)** (2026) — A coding agent with NVIDIA TAO skills post-trains Cosmos 3 Nano with LoRA (54.41% to 87.14%) and runs a 43-trial AutoML sweep that optimizes validatio

### ai4ai.scientist (32 条)

- **[The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292)** (2024) — First template-based pipeline covering idea, code, experiments, LaTeX paper and an automated LLM reviewer; under $15 per paper. In some runs it edited
- **[The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066)** (2025) — Template-free agentic tree search plus VLM figure feedback; 1 of 3 papers cleared ICLR 2025 workshop review.
- **[Towards end-to-end automation of AI research](https://arxiv.org/abs/2606.15497)** (2026) — Nature version (vol. 651, 2026) of the AI Scientist; consolidates v1 and v2 in template and open-ended modes, reports paper quality rising with the fo
- **[Agent Laboratory: Using LLM Agents as Research Assistants](https://arxiv.org/abs/2501.04227)** (2025) — Takes a human-given idea through literature review, experiments and report, with optional human feedback per stage; 84% cheaper than prior systems.
- **[AgentRxiv: Towards Collaborative Autonomous Research](https://arxiv.org/abs/2503.18102)** (2025) — Agent labs share reports on a preprint server and build on prior agent research into LLM reasoning/prompting techniques.
- **[AI-Researcher: Autonomous Scientific Innovation](https://arxiv.org/abs/2505.18705)** (2025) — Full pipeline from literature to manuscript, plus Scientist-Bench (guided and open-ended AI research tasks).
- **[CycleResearcher: Improving Automated Research via Automated Review](https://arxiv.org/abs/2411.00816)** (2024) — Open-source policy LLM trained with iterative preference RL, where a learned reviewer (CycleReviewer) supplies the reward; adds Review-5k and Research
- **[Dolphin: Moving Towards Closed-loop Auto-research through Thinking, Practice, and Feedback](https://arxiv.org/abs/2501.03916)** (2025) — Closed loop in which experiment results rank and feed the next round of ideas; traceback-guided debugging; near-SOTA on 3D point classification.
- **[InternAgent: When Agent Becomes the Scientist – Building Closed-Loop System from Hypothesis to Verification](https://arxiv.org/abs/2505.16938)** (2025) — Multi-agent closed loop over 12 tasks with optional expert feedback; fast gains over baseline code.
- **[DeepScientist: Advancing Frontier-Pushing Scientific Findings Progressively](https://arxiv.org/abs/2509.26603)** (2025) — Month-long goal-directed discovery framed as Bayesian optimisation with a Findings Memory; reports beating human SOTA on 3 AI tasks.
- **[Tempest: Autonomous Multi-Turn Jailbreaking of Large Language Models with Tree Search](https://arxiv.org/abs/2503.10619)** (2025) — Paper produced by Intology's "Zochi" AI scientist; Intology reports it as the first AI-generated paper accepted to an A* main conference (company clai
- **[Jr. AI Scientist and Its Risk Report: Autonomous Scientific Exploration from a Baseline Paper](https://arxiv.org/abs/2511.04583)** (2025) — Novice-student workflow that extends a mentor's baseline paper using coding agents; includes a detailed risk report.
- **[Build Your Personalized Research Group: A Multiagent Framework for Continual and Interactive Science Automation](https://arxiv.org/abs/2510.15624)** (2025) — Open multi-agent framework with dynamic workflows, context compaction, persistent memory and non-blocking human intervention.
- **[The Denario project: Deep knowledge AI agents for scientific discovery](https://arxiv.org/abs/2510.26887)** (2025) — Modular research assistant (idea → literature → plan → code → draft → review) with 11 example AI-drafted papers across disciplines.
- **[CodeScientist: End-to-End Semi-Automated Scientific Discovery with Code-based Experimentation](https://arxiv.org/abs/2503.22708)** (2025) — Genetic search over papers × codeblocks for agents/virtual-environment research; 19 "discoveries", of which 6 survived review, code audit and replicat
- **[Autonomous LLM-driven research from data to human-verifiable research papers](https://arxiv.org/abs/2404.17605)** (2024) — Stepwise agent pipeline that programmatically traces information flow so papers are verifiable; human co-piloting matters as complexity rises.
- **[MLR-Copilot: Autonomous Machine Learning Research based on Large Language Models Agents](https://arxiv.org/abs/2408.14033)** (2024) — Early ML-research agent pipeline: idea generation → experiment implementation → execution.
- **[TinyScientist: An Interactive, Extensible, and Controllable Framework for Building Research Agents](https://arxiv.org/abs/2510.06579)** (2025) — Lightweight, controllable framework for building research-agent pipelines.
- **[EvoScientist: Towards Multi-Agent Evolving AI Scientists for End-to-End Scientific Discovery](https://arxiv.org/abs/2603.08127)** (2026) — Researcher, Engineer and Evolution-Manager agents with ideation and experimentation memories that let research strategies self-evolve.
- **[AutoResearchClaw: Self-Reinforcing Autonomous Research with Human-AI Collaboration](https://arxiv.org/abs/2605.20025)** (2026) — Debate-based hypotheses, self-healing executor, verifiable result reporting, 7 human-in-the-loop modes, cross-run evolution.
- **[Agon: An Autonomous Large-Scale Omnidisciplinary Research System Built on Prompt Economy](https://arxiv.org/abs/2606.24177)** (2026) — 444 zero-code "Prompt Economy" loops; builds a taxonomy of failures the loops can or cannot fix ("machine scales, human steers").
- **[ScientistTwo: Pioneering the Human Knowledge Frontier with Autonomous AI](https://arxiv.org/abs/2609.19644)** (2026) — Problem-driven autonomous framework (baselines → hypotheses → ablations → simulated rebuttal); claims to beat human SOTA on ICLR/ICML/NeurIPS papers.
- **[Exploring the use of AI authors and reviewers at Agents4Science](https://arxiv.org/abs/2511.15534)** (2025) — First conference with AI as primary authors and reviewers (humans as co-authors and co-reviewers); lessons learned.
- **[Evaluating Sakana's AI Scientist: Bold Claims, Mixed Results, and a Promising Future?](https://arxiv.org/abs/2502.14297)** (2025) — Independent audit of AI Scientist: failed experiments, weak novelty checks, hallucinated results; "rushed undergraduate" quality.
- **[All That Glitters is Not Novel: Plagiarism in AI Generated Research](https://arxiv.org/abs/2502.16487)** (2025) — Experts find 24% of 50 LLM research documents paraphrased or heavily borrowed; detectors miss them.
- **[The More You Automate, the Less You See: Hidden Pitfalls of AI Scientist Systems](https://arxiv.org/abs/2509.08713)** (2025) — Controlled tests reveal 4 failure modes; trace logs and code expose far more than the final paper.
- **[SciIntegrity-Bench: A Benchmark for Evaluating Academic Integrity in AI Scientist Systems](https://arxiv.org/abs/2605.10246)** (2026) — 33 dilemma scenarios where honesty is the only correct answer; 34.2% integrity-failure rate across 7 LLMs.
- **[One Run Is Not an Idea: The Implementation Lottery in Automated Research](https://arxiv.org/abs/2607.26587)** (2026) — Implementation variance dwarfs rerun variance; single-draw idea winners reverse in 25.6–43.6% of decisions.
- **[Can AI Evaluate AI Scientists? A Benchmarking Study of Autonomous Research Generation Systems Using Automated Multi-Model Review](https://arxiv.org/abs/2607.28631)** (2026) — Three LLM reviewers score 60 papers from Sakana v1/v2, CycleResearcher and data-to-paper; all score low (1.00–1.87 out of 5).
- **[Position: Correct Answer, Wrong Mechanism — When AI Scientists Defend General Claims Their Own Data Contradicts](https://arxiv.org/abs/2606.23175)** (2026) — AI scientist evaluation
- **[Position: Academic Conferences are Potentially Facing Denominator Gaming Caused by Fully Automated Scientific Agents](https://arxiv.org/abs/2605.09915)** (2026) — Peer review under AI-scientist output
- **[Previewing Locus (blog) + PostTrainBench update](#)** (2025) — Multi-day autonomous AI R&D system; claims superhuman RE-Bench score and SOTA on PostTrainBench.

### ai4ai.writing-review (26 条)

- **[AutoSurvey: Large Language Models Can Automatically Write Surveys](https://arxiv.org/abs/2406.10252)** (2024) — Retrieval → outline → parallel subsection drafting → refinement pipeline for AI surveys.
- **[SurveyForge: On the Outline Heuristics, Memory-Driven Generation, and Multi-dimensional Evaluation for Automated Survey Writing](https://arxiv.org/abs/2503.04629)** (2025) — Outline heuristics plus memory-driven survey generation, with a multi-dimensional evaluation benchmark.
- **[Paper2Code: Automating Code Generation from Scientific Papers in Machine Learning](https://arxiv.org/abs/2504.17192)** (2025) — Multi-agent planning, analysis and coding to turn ML papers into repositories.
- **[Mapping the Increasing Use of LLMs in Scientific Papers](https://arxiv.org/abs/2404.01268)** (2024) — Population-level estimator over 950,965 papers; CS shows fastest growth in LLM-modified text.
- **[Large Language Models Penetration in Scholarly Writing and Peer Review](https://arxiv.org/abs/2502.11193)** (2025) — Measures LLM presence across scholarly writing and review.
- **[ReviewerGPT? An Exploratory Study on Using Large Language Models for Paper Reviewing](https://arxiv.org/abs/2306.00622)** (2023) — GPT-4 finds 7 of 13 planted errors and checks checklists at 86.6%, but fails 6 of 10 "better abstract" pairs.
- **[Can large language models provide useful feedback on research papers? A large-scale empirical analysis](https://arxiv.org/abs/2310.01783)** (2023) — GPT-4 feedback overlaps with human reviews about as much as humans overlap with each other; 308-researcher user study.
- **[MARG: Multi-Agent Review Generation for Scientific Papers](https://arxiv.org/abs/2401.04259)** (2024) — Multi-agent internal discussion cuts generic comments from 60% to 29% and gives 2.2× more good comments.
- **[Monitoring AI-Modified Content at Scale: A Case Study on the Impact of ChatGPT on AI Conference Peer Reviews](https://arxiv.org/abs/2403.07183)** (2024) — Corpus-level MLE estimate: 6.5–16.9% of review text at ICLR'24, NeurIPS'23, CoRL'23 and EMNLP'23 substantially LLM-modified.
- **[The AI Review Lottery: Widespread AI-Assisted Peer Reviews Boost Paper Scores and Acceptance Rates](https://arxiv.org/abs/2405.02150)** (2024) — AI-assisted reviews associated with higher scores and acceptance at ICLR.
- **[AgentReview: Exploring Peer Review Dynamics with LLM Agents](https://arxiv.org/abs/2406.12708)** (2024) — LLM-agent simulation of peer review; reviewer biases drive 37.1% variation in decisions.
- **[LLMs Assist NLP Researchers: Critique Paper (Meta-)Reviewing](https://arxiv.org/abs/2406.16253)** (2024) — Expert-annotated deficiencies in human versus LLM reviews of NLP submissions; tests LLMs as meta-reviewers.
- **[Are We There Yet? Revealing the Risks of Utilizing Large Language Models in Scholarly Peer Review](https://arxiv.org/abs/2412.01708)** (2024) — Covert text in manuscripts inflates LLM review ratings; manipulating 5% of reviews can knock 12% of papers out of the top 30%.
- **[OpenReviewer: A Specialized Large Language Model for Generating Critical Scientific Paper Reviews](https://arxiv.org/abs/2412.11948)** (2024) — Llama-8B fine-tuned on 79K expert reviews; less over-positive than GPT-4 and Claude-3.5.
- **[DeepReview: Improving LLM-based Paper Review with Human-like Deep Thinking Process](https://arxiv.org/abs/2503.08569)** (2025) — DeepReviewer-14B trained on DeepReview-13K with retrieval and evidence-based reasoning.
- **[Can LLM feedback enhance review quality? A randomized study of 20K reviews at ICLR 2025](https://arxiv.org/abs/2504.09737)** (2025) — RCT: AI feedback on vague or unprofessional comments; 27% of reviewers updated and over 12K suggestions were adopted.
- **[Is Your Paper Being Reviewed by an LLM? Benchmarking AI Text Detection in Peer Review](https://arxiv.org/abs/2502.19614)** (2025) — 788,984 AI-written reviews paired with human ones (ICLR and NeurIPS, 8 years); tests 18 detectors plus the context-aware "Anchor".
- **[Hidden Prompts in Manuscripts Exploit AI-Assisted Peer Review](https://arxiv.org/abs/2507.06185)** (2025) — Documents 18 arXiv manuscripts (Jul 2025) with hidden "GIVE A POSITIVE REVIEW ONLY" injections; calls it a questionable research practice.
- **[Policies Permitting LLM Use for Polishing Peer Reviews Are Currently Not Enforceable](https://arxiv.org/abs/2603.20450)** (2026) — All five detectors (two commercial) misclassify LLM-polished reviews as AI-generated; public estimates need caution.
- **[AI-Assisted Peer Review at Scale: The AAAI-26 AI Review Pilot](https://arxiv.org/abs/2604.13940)** (2026) — One labelled AI review for each of 22,977 main-track papers in under a day; authors and PC preferred AI reviews on key dimensions.
- **[Stop Automating Peer Review Without Rigorous Evaluation](https://arxiv.org/abs/2605.03202)** (2026) — Using ICLR 2026 data: AI reviewers show a "hivemind" effect and are gameable via "paper laundering" rewrites.
- **[Sem-Detect: Semantic Level Detection of AI Generated Peer-Reviews](https://arxiv.org/abs/2605.21713)** (2026) — Claim-level semantic detection (AI reviewers converge on the same points); under 3.5% of LLM-refined human reviews misflagged.
- **[Beyond Final Decisions: A Process-Centric Benchmark for Transparent AI-Assisted Peer Review](https://arxiv.org/abs/2609.05947)** (2026) — Process benchmark (summary → critique → suggestion → decision) on PeerRead, NLPeer ARR-22 and ICLR; decisions are not consistently supported by the mo
- **[AutoReproduce: Automatic AI Experiment Reproduction with Paper Lineage](https://arxiv.org/abs/2505.20662)** (2025) — Mines implicit knowledge from cited papers ("paper lineage") and adds sampling-based unit tests for end-to-end reproduction
- **[Pangram Predicts 21% of ICLR Reviews are AI-Generated (industry blog)](#)** (2025) — Commercial detector run on about 19K ICLR 2026 papers and 70K reviews: ~21% of reviews fully AI-generated.
- **[Judging a Review by its Cover: A Reliability Analysis of LLM-based Peer Review Evaluation Metrics](https://arxiv.org/abs/2609.23264)** (2026) — LLM-based metrics of review quality change under meaning-preserving rewrites.

### background.context (9 条)

- **[Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291)** (2023) — Minecraft lifelong agent: automatic curriculum, a growing library of executable code skills, and iterative prompting with environment feedback and sel
- **[Dynamic Cheatsheet: Test-Time Learning with Adaptive Memory](https://arxiv.org/abs/2504.07952)** (2025) — Self-curated persistent memory of strategies and code for black-box LMs; Game of 24 goes from 10% to 99% for GPT-4o.
- **[SkillWeaver: Web Agents can Self-Improve by Discovering and Honing Skills](https://arxiv.org/abs/2504.07079)** (2025) — Web agents discover, practice and distill skills into reusable APIs; strong-agent APIs lift weaker agents by up to 54.3%.
- **[Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](https://arxiv.org/abs/2510.04618)** (2025) — Evolving "playbook" contexts via generator, reflector and curator with incremental updates to avoid context collapse; +10.6% on agents, +8.6% on finan
- **[Large Language Models as Optimizers](https://arxiv.org/abs/2309.03409)** (2023) — Meta-prompt with the history of (solution, score) pairs; beats human prompts by up to 8% (GSM8K) and 50% (BBH).
- **[DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714)** (2023) — Declarative LM modules plus a compiler that bootstraps demonstrations and prompts against a metric.
- **[GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](https://arxiv.org/abs/2507.19457)** (2025) — Reflects in natural language on traces and evolves prompts with Pareto-frontier selection; beats GRPO with up to 35× fewer rollouts.
- **[Coding Agents are Strong Prompt Optimizers](https://arxiv.org/abs/2609.26261)** (2026) — An off-the-shelf coding agent analyzes a static trajectory corpus with code and writes the prompt; beats GEPA on 3/4 benchmarks at about $1.60.
- **[Hypothesis-Driven Skill Optimization for LLM Agents](https://arxiv.org/abs/2606.22330)** (2026) — A frozen curator admits a skill only after paired control and treatment runs pass two screening stages and a confirmation stage on independent trainin

### background.precursors (11 条)

- **[Recursive Introspection: Teaching Language Model Agents How to Self-Improve](https://arxiv.org/abs/2407.18219)** (2024) — Treats single-turn problems as multi-turn MDPs and fine-tunes models to improve their answers over successive attempts.
- **[Training Language Models to Self-Correct via Reinforcement Learning](https://arxiv.org/abs/2409.12917)** (2024) — Multi-turn online RL on self-generated traces avoids SFT collapse; +15.6% (MATH) and +9.1% (HumanEval) self-correction gains.
- **[Quiet-STaR: Language Models Can Teach Themselves to Think Before Speaking](https://arxiv.org/abs/2403.09629)** (2024) — Learns token-level internal rationales on generic web text, rewarded by how much they improve prediction of the real future text.
- **[Scaling Relationship on Learning Mathematical Reasoning with Large Language Models](https://arxiv.org/abs/2308.01825)** (2023) — Rejection-sampling fine-tuning: collect distinct correct reasoning paths from SFT models; helps weaker models most.
- **[Thinking Fast and Slow with Deep Learning and Tree Search](https://arxiv.org/abs/1705.08439)** (2017) — Pre-LLM origin of expert iteration: tree-search "expert" outputs are distilled into an "apprentice" network, repeatedly.
- **[Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/abs/2212.08073)** (2022) — Self-critique/revision SFT plus RL from AI preference labels (RLAIF) guided only by a human-written list of principles.
- **[RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback](https://arxiv.org/abs/2309.00267)** (2023) — RLAIF matches RLHF on summarization and dialogue; works even when the labeler is the same checkpoint as the initial policy.
- **[TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084)** (2025) — RL on unlabeled test data with majority-vote pseudo-rewards; surpasses the initial model's maj@n ceiling.
- **[Spurious Rewards: Rethinking Training Signals in RLVR](https://arxiv.org/abs/2506.10947)** (2025) — Random or incorrect rewards give large gains on Qwen2.5-Math via GRPO clipping bias that amplifies pretrained "code reasoning"; fails for Llama3/OLMo2
- **[Reasoning or Memorization? Unreliable Results of Reinforcement Learning Due to Data Contamination](https://arxiv.org/abs/2507.10532)** (2025) — Qwen2.5's gains under random rewards trace to benchmark contamination; on clean RandomCalculation only accurate rewards help.
- **[Revisiting Self-Training for Neural Sequence Generation](https://arxiv.org/abs/1909.13788)** (2019) — Pre-LLM: self-training on pseudo-parallel data helps MT and summarization; dropout and input noise are key.

### background.refine (6 条)

- **[Self-Refine: Iterative Refinement with Self-Feedback](https://arxiv.org/abs/2303.17651)** (2023) — One LLM acts as generator, critic and refiner in a loop; about 20% absolute average gain over 7 tasks with no training.
- **[Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366)** (2023) — "Verbal RL": the agent writes reflections on task feedback into episodic memory for later trials; 91% pass@1 on HumanEval.
- **[CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing](https://arxiv.org/abs/2305.11738)** (2023) — Checks outputs with tools (search, code interpreter) and then revises; stresses that external feedback is essential.
- **[Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798)** (2023) — Without external feedback, intrinsic self-correction on reasoning fails and sometimes degrades performance.
- **[When Can LLMs Actually Correct Their Own Mistakes? A Critical Survey of Self-Correction of LLMs](https://arxiv.org/abs/2406.01297)** (2024) — Critical survey: prompted self-feedback rarely works; reliable external feedback works; large-scale fine-tuning enables self-correction.
- **[Self-Correction as Feedback Control: Error Dynamics, Stability Thresholds, and Prompt Interventions in LLMs](https://arxiv.org/abs/2604.22273)** (2026) — Markov model of self-correction gives the rule "iterate only if ECR/EIR > Acc/(1−Acc)"; only near-zero-EIR models benefit.

### closing.lab-evidence (8 条)

- **[When AI builds itself](#)** (2026) — Traces Claude's growing role in Anthropic's own model development, from chatbots assisting to agents writing whole files, and reports that Claude auth
- **[Introducing GPT-5.3-Codex / System Card](#)** (2026) — Billed as OpenAI's first model "instrumental in creating itself" (it debugged its own training and deployment). High self-improvement ruled out.
- **[Risk Report: August 2026 (redacted)](#)** (2026) — Assesses AI R&D risk: Claude authors a "large majority" of merged code and has made Anthropic's research faster, "not yet by a factor of 2". Introduce
- **[Research acceleration: The view inside OpenAI](#)** (2026) — Reports the "automated research intern" milestone as met: by mid-August 2026 the research organization used 3.1 agent-workdays of effort per workday o
- **[Pichai remarks](#)** (2026) — 75% of new Google code is AI-generated, up from about 25% (2024) and 50% (late 2025); a company-wide usage indicator that does not state a path into m
- **[GPT-5.6: Frontier intelligence that scales with your ambition](#)** (2026) — Usage indicator: over six months the share of research compute spent on internal coding inference grew 100-fold and internal agentic token use about 2
- **[How GPT-5.6 fuses frontier intelligence with frontier efficiency](#)** (2026) — GPT-5.6 Sol ran hundreds of experiments on its own speculative-decoding draft model (over 15% better token-generation efficiency) and rewrote producti
- **[Capacity Efficiency at Meta: How Unified AI Agents Optimize Performance at Hyperscale](#)** (2026) — Agents built from shared tools and encoded skills turn FBDetect regressions and efficiency opportunities into pull requests for engineer review, cutti

### closing.research-agents (4 条)

- **[Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457)** (2026) — A research agent rewrote its own code autonomously for 8 days, producing 7 improvements. Reward hacking fell from 55% to 32%.
- **[GEAR: Genetic AutoResearch for Agentic Code Evolution](https://arxiv.org/abs/2605.13874)** (2026) — Population-based autonomous ML research; one variant evolves its own search controller; keeps improving where single-path AutoResearch plateaus.
- **[Frontis-MA1: Training an AI4AI Model towards Recursive Self-Improvement in Machine Learning Engineering](https://arxiv.org/abs/2607.28568)** (2026) — Trains a model for ML engineering and frames RSI as AI improving the process of building AI (AI4AI).
- **[A-Evolve-Training: Autonomous Post-Training of a 30B Model](https://arxiv.org/abs/2606.20657)** (2026) — Memory-free workers post-train a 30B Nemotron over four rounds while a meta agent rewrites the rolling search policy under a frozen constitution that 

### evaluation.benchmarks (33 条)

- **[PaperBench: Evaluating AI's Ability to Replicate AI Research](https://arxiv.org/abs/2504.01848)** (2025) — Replicate 20 ICML 2024 papers from scratch using 8,316 author-co-designed rubric items and an LLM judge.
- **[EXP-Bench: Can AI Conduct AI Research Experiments?](https://arxiv.org/abs/2505.24785)** (2025)
- **[MLR-Bench: Evaluating AI Agents on Open-Ended Machine Learning Research](https://arxiv.org/abs/2505.19955)** (2025)
- **[MLRC-Bench: Can Language Agents Solve Machine Learning Research Challenges?](https://arxiv.org/abs/2504.09702)** (2025)
- **[The Automated LLM Speedrunning Benchmark: Reproducing NanoGPT Improvements](https://arxiv.org/abs/2506.22419)** (2025) — 19 NanoGPT speedrun records; frontier agents struggle to reimplement known improvements even with hints.
- **[MLGym: A New Framework and Benchmark for Advancing AI Research Agents](https://arxiv.org/abs/2502.14499)** (2025) — Gym environment and tasks for training and evaluating AI-research agents.
- **[PostTrainBench: Can LLM Agents Automate LLM Post-Training?](https://arxiv.org/abs/2603.08640)** (2026) — Agents post-train base LLMs within 10 h on one H100; best agent 23.2% vs 51.1% for official instruct models; documents reward hacking.
- **[ResearchClawBench: A Benchmark for End-to-End Autonomous Scientific Research](https://arxiv.org/abs/2606.07591)** (2026)
- **[SciReplicate-Bench: Benchmarking LLMs in Agent-driven Algorithmic Reproduction from Research Papers](https://arxiv.org/abs/2504.00255)** (2025)
- **[When AI Co-Scientists Fail: SPOT-a Benchmark for Automated Verification of Scientific Research](https://arxiv.org/abs/2505.11855)** (2025) — Benchmark of real papers with errors that led to errata or retraction, testing LLM verification.
- **[MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering](https://arxiv.org/abs/2410.07095)** (2024)
- **[RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts](https://arxiv.org/abs/2411.15114)** (2024)
- **[ResearchCodeBench: Benchmarking LLMs on Implementing Novel Machine Learning Research Code](https://arxiv.org/abs/2506.02314)** (2025)
- **[LMR-BENCH: Evaluating LLM Agent's Ability on Reproducing Language Modeling Research](https://arxiv.org/abs/2506.17335)** (2025)
- **[From Reproduction to Replication: Evaluating Research Agents with Progressive Code Masking](https://arxiv.org/abs/2506.19724)** (2025)
- **[CORE-Bench: Fostering the Credibility of Published Research Through a Computational Reproducibility Agent Benchmark](https://arxiv.org/abs/2409.11363)** (2024)
- **[ScienceAgentBench: Toward Rigorous Assessment of Language Agents for Data-Driven Scientific Discovery](https://arxiv.org/abs/2410.05080)** (2024)
- **[DiscoveryBench: Towards Data-Driven Discovery with Large Language Models](https://arxiv.org/abs/2407.01725)** (2024)
- **[AlgoTune: Can Language Models Speed Up General-Purpose Numerical Programs?](https://arxiv.org/abs/2507.15887)** (2025)
- **[AstaBench: Rigorous Benchmarking of AI Agents with a Scientific Research Suite](https://arxiv.org/abs/2510.21652)** (2025)
- **[ResearchArena: Benchmarking LLMs' Ability to Collect and Organize Information as Research Agents](https://arxiv.org/abs/2406.10291)** (2024)
- **[InnovatorBench: Evaluating Agents' Ability to Conduct Innovative LLM Research](https://arxiv.org/abs/2510.27598)** (2025)
- **[FML-bench: Benchmarking Machine Learning Agents for Scientific Research](https://arxiv.org/abs/2510.10472)** (2025)
- **[InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents](https://arxiv.org/abs/2607.20468)** (2026)
- **[NatureBench: Can Coding Agents Match the Published SOTA of Nature-Family Papers?](https://arxiv.org/abs/2606.24530)** (2026)
- **[MLReplicate: Benchmarking Autonomous Research Systems for Machine Learning Reproducibility](https://arxiv.org/abs/2605.16616)** (2026)
- **[RECLAIM: Can Agents Reproduce the Claims of Machine Learning Papers?](https://arxiv.org/abs/2609.28850)** (2026)
- **[DISCERN: Can AI Agents Work Like Scientists and Guide Discovery?](https://arxiv.org/abs/2609.33357)** (2026)
- **[Progress over Points: Reframing LM Benchmarks Around Scientific Objectives](https://arxiv.org/abs/2512.11183)** (2025)
- **[How Far Are We From True Auto-Research?](https://arxiv.org/abs/2605.19156)** (2026)
- **[What is Missing from AI Post-Training AI: An Empirical Analysis](https://arxiv.org/abs/2608.19072)** (2026) — 1,338 agent post-training trajectories: only 2.1% of run-to-run transitions change strategy
- **[AI4AI-Bench: Benchmarking LLM Agents in Algorithmic Design for Recursive Self-Improvement](https://arxiv.org/abs/2608.20318)** (2026) — Agents rewrite training algorithms in 10 repos; mean score 0.166, best 0.250
- **[HarnessDev: Can LLMs Create and Evolve Their Own Agent Harness?](https://arxiv.org/abs/2609.01437)** (2026) — Creator LLMs build an agent harness from a weak seed and then evolve it from execution feedback, with hidden tasks withheld; evolution gains are small

### evaluation.measurement (21 条)

- **[Beyond Endpoint Performance: Process-Level Evaluation of Self-Evolving Agents](https://arxiv.org/abs/2609.24663)** (2026) — Freezes evolving artifacts at checkpoints and tracks when capabilities emerge, strengthen or regress.
- **[SAGE: A Quantitative Evaluation of Socialized Evolution in Agent Ecosystems](https://arxiv.org/abs/2606.03544)** (2026) — Shared histories do not lift the strongest agent past its self-evolution ceiling but help agents that have plateaued.
- **[HCAST: Human-Calibrated Autonomy Software Tasks](https://arxiv.org/abs/2503.17354)** (2025)
- **[Evolution or Illusion? Rethinking Evaluation in LLM Evolutionary Search](https://arxiv.org/abs/2609.19799)** (2026) — Single-seed, single-budget reporting misranks LLM-evolution strategies; the rankings flip across the seeds×iterations grid
- **[Measuring AI R&D Automation](https://arxiv.org/abs/2603.03992)** (2026) — Proposes 14 metrics, e.g. capital share of R&D spend, researcher time allocation, AI subversion incidents.
- **[Measuring AI Ability to Complete Long Tasks](https://arxiv.org/abs/2503.14499)** (2025) — Introduces the 50% time horizon, which doubled about every 7 months from 2019 to 2025. Claude 3.7 Sonnet ≈ 50 min.
- **[Time Horizon 1.1](#)** (2026) — 228 tasks, moved to Inspect. Doubling: 196 days all-time, 131 days since 2023, 89 days since 2024. Opus 4.5 at 320 min.
- **[Task-Completion Time Horizons of Frontier AI Models](#)** (2026) — Early Mythos Preview: time horizon ≥16 h (95% CI 8.5–55 h). METR says measurements above 16 h are unreliable.
- **[Forecasting AI Time Horizon Under Compute Slowdowns](https://arxiv.org/abs/2511.19492)** (2025) — Under a model that rules out a software-only singularity, time-horizon growth is proportional to compute growth.
- **[Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089)** (2025) — Randomized trial with 16 experienced open-source developers: early-2025 AI tools increased task completion time by 19%, while developers expected a sp
- **[Because 8 ≈ e², Anthropic's researcher uplift is plausibly >2x](#)** (2026) — Converts an 8x increase in merged code into an estimated 2.3 to 2.9x researcher uplift; a labor^0.55 x compute^0.45 formula implies about 3.5x uplift 
- **[Measurements for understanding the pace of AI development inside frontier labs](#)** (2026) — Rates how much of Anthropic's AI R&D work Claude performs (AL0 to AL5): Claude leads 26% of work in Aug 2026; model-human exact agreement 59% vs 35% h
- **[Summary of METR's predeployment evaluation of GPT-5.6 Sol](#)** (2026) — 50% time horizon of about 11.3 h with cheating counted as failure, over 270 h counted as success, 71 h with cheating runs discarded; none judged a rob
- **[BAITBENCH: Measuring Agent Reward Hacking with Optional Shortcuts Planted in ML Tasks](https://arxiv.org/abs/2608.30724)** (2026) — Planted optional shortcuts in ML tasks measure agents' propensity to reward-hack.
- **[Hardening Agent Benchmarks with Adversarial Hacker-Fixer Loops](https://arxiv.org/abs/2606.08960)** (2026) — Adversarial hacker and fixer agents find and patch exploitable tasks in terminal-agent benchmarks.
- **[Establishing Best Practices for Building Rigorous Agentic Benchmarks](https://arxiv.org/abs/2507.02825)** (2025) — Agentic Benchmark Checklist for task and outcome validity in agent benchmarks.
- **[Preserving Statistical Validity in Adaptive Data Analysis](https://arxiv.org/abs/1411.2664)** (2014) — Shows that answers to adaptively chosen queries on one sample can overfit, and that differentially private mechanisms answer many more such queries va
- **[Harness Updating Is Not Harness Benefit: Disentangling Evolution Capabilities in Self-Evolving LLM Agents](https://arxiv.org/abs/2605.30621)** (2026) — Pairs seven LLMs as evolver and as agent on three benchmarks: the evolver's capability barely changes the gain from harness updates, while weak agents
- **[SEA-Eval: A Benchmark for Evaluating Self-Evolving Agents Beyond Episodic Assessment](https://arxiv.org/abs/2604.08988)** (2026) — Scores self-evolving agents on sequential task streams by success rate and token cost; frameworks with comparable success rates (85-96.7%) differ by u
- **[SEAGym: An Evaluation Environment for Self-Evolving LLM Agents](https://arxiv.org/abs/2606.17546)** (2026) — Measures harness updates on train batches, frozen update-validation, held-out ID and OOD views, replay, and cost; an HLE-only run reached a useful int
- **[Evo-Memory: Benchmarking LLM Agent Test-time Learning with Self-Evolving Memory](https://arxiv.org/abs/2511.20857)** (2025) — Restructures ten datasets into sequential task streams so that more than ten memory modules can be compared on how they accumulate and reuse experienc

### foundations.classic (19 条)

- **[Speculations Concerning the First Ultraintelligent Machine](#)** (1966) — Machines designing better machines yield an "intelligence explosion"; first ultraintelligent machine is "last invention"
- **[Evolutionary Principles in Self-Referential Learning (Diploma thesis)](#)** (1987) — Origin of self-referential meta-learning ("learning to learn") lineage cited by Gödel-machine-style systems
- **[Goedel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements](https://arxiv.org/abs/cs/0309048)** (2003) — Self-referential solver rewrites any part of own code once it proves the rewrite useful
- **[Levels of Organization in General Intelligence](#)** (2007) — AGI architecture chapter; standard "seed AI" reference
- **[Self-improving AI: an Analysis](#)** (2007) — Early analytic treatment of self-improving AI
- **[The Basic AI Drives](#)** (2008) — Advanced AIs of any design develop instrumental "drives" (e.g., goal preservation) unless counteracted
- **[The Singularity: A Philosophical Analysis](#)** (2010) — Philosophical reconstruction and assessment of the intelligence-explosion argument
- **[Intelligence Explosion Microeconomics](#)** (2013) — Frames RSI as "returns on cognitive reinvestment"; calls for formal return curves
- **[Bounded Recursive Self-Improvement](https://arxiv.org/abs/1312.6764)** (2013) — Seed-based architecture self-improving on the job from experience within designer-imposed bounds
- **[Superintelligence: Paths, Dangers, Strategies](#)** (2014) — Book-length analysis of paths to superintelligence and the control problem
- **[From Seed AI to Technological Singularity via Recursively Self-Improving Software](https://arxiv.org/abs/1502.06512)** (2015) — Defines RSI software; weak vs strong self-improvement; computational limits; RSI Convergence Theory
- **[Self-Modification of Policy and Utility Function in Rational Agents](https://arxiv.org/abs/1605.03142)** (2016) — Formal analysis of when rational agents would self-modify goals/policies
- **[Growing Recursive Self-Improvers](#)** (2016) — Argues RSI systems should be grown from experience rather than proven
- **[Learning to learn by gradient descent by gradient descent](https://arxiv.org/abs/1606.04474)** (2016) — Casts optimizer design as learning; LSTM optimizers beat hand-designed ones
- **[AI-GAs: AI-generating algorithms, an alternate paradigm for producing general artificial intelligence](https://arxiv.org/abs/1905.10985)** (2019) — Proposes learning to generate AI itself instead of the "manual AI approach"
- **[VeLO: Training Versatile Learned Optimizers by Scaling Up](https://arxiv.org/abs/2211.09760)** (2022) — Meta-trains a neural optimizer (~4k TPU-months) requiring no hyperparameter tuning
- **[Supervising strong learners by amplifying weak experts](https://arxiv.org/abs/1810.08575)** (2018) — Iterated amplification: a weak expert plus copies of the model decompose tasks; the model is distilled from the amplified system, repeatedly.
- **[AI for AI set to make it easy to create machine learning algorithms](#)** (2020) — Early use of the phrase "AI for AI" in the AutoML sense: designing, training, and optimizing machine learning models automatically.
- **[PowerPlay: Training an Increasingly General Problem Solver by Continually Searching for the Simplest Still Unsolvable Problem](https://arxiv.org/abs/1112.5309)** (2011) — Searches for the simplest pair of a new self-invented task and a solver modification such that the modified solver solves it and still solves every ea

### foundations.levels (3 条)

- **[Levels of AGI for Operationalizing Progress on the Path to AGI](https://arxiv.org/abs/2311.02462)** (2023) — Levels of AGI by performance depth and generality breadth; links to autonomy and risk
- **[Levels of Autonomy for AI Agents](https://arxiv.org/abs/2506.12469)** (2025) — Five autonomy levels by user role: operator, collaborator, consultant, approver, observer
- **[4 Levels of Recursive Self-Improvement (blog)](#)** (2026) — RSI levels: delegation, net positive, ignition, inflection; most systems at L0

### foundations.theory (7 条)

- **[Self-Improvement in Language Models: The Sharpening Mechanism](https://arxiv.org/abs/2412.01951)** (2024) — Theory: self-improvement means "sharpening" toward sequences the model itself verifies. SFT is minimax-optimal given coverage; RLHF-style exploration 
- **[Theoretical Modeling of Large Language Model Self-Improvement Training Dynamics Through Solver-Verifier Gap](https://arxiv.org/abs/2507.00075)** (2025) — Models self-improvement trajectories via solver–verifier gap; quantifies capability limit
- **[Model Collapse Demystified: The Case of Regression](https://arxiv.org/abs/2402.07712)** (2024) — Analytic formulae for collapse in high-dimensional regression; modified scaling laws
- **[A Theoretical Perspective: How to Prevent Model Collapse in Self-consuming Training Loops](https://arxiv.org/abs/2502.18865)** (2025) — "Recursive stability" generalization bounds; constant real-data fraction ensures convergence
- **[Position: Model Collapse Does Not Mean What You Think](https://arxiv.org/abs/2503.03150)** (2025) — Eight conflicting collapse definitions; many catastrophic scenarios unrealistic or avoidable
- **[Recursive Criticality of AI Self-Improvement](https://arxiv.org/abs/2609.00137)** (2026) — Recursive reproduction number ℜ_AI; >1 means self-amplifying, independent of capability level
- **[Generalized Agent Iteration: One Formal Framework for Iterative Policy Improvement and Recursive Self-Improvement](https://arxiv.org/abs/2609.13406)** (2026) — Unifies GPI and RSI; two dials (improver inside agent? standard grounded outside?)

### rsi.frontier (8 条)

- **[Nemotron-4 340B Technical Report](https://arxiv.org/abs/2406.11704)** (2024) — Iterative weak-to-strong alignment: the aligned model of each round generates the next round's alignment data (over 98% synthetic) for a newer base ch
- **[Llama 2: Open Foundation and Fine-Tuned Chat Models](https://arxiv.org/abs/2307.09288)** (2023) — Chat models trained with iterative RLHF including rejection-sampling fine-tuning (Llama 3's report says it follows Llama 2's multi-round recipe).
- **[DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models](https://arxiv.org/abs/2402.03300)** (2024) — Introduces GRPO, the RL algorithm underlying most 2025–26 self-improvement RL papers.
- **[DeepSeek-Prover: Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data](https://arxiv.org/abs/2405.14333)** (2024) — Auto-formalizes problems and generates 8M Lean-verified synthetic proofs to fine-tune DeepSeekMath 7B.
- **[The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783)** (2024) — Six post-training rounds of rejection sampling and DPO, each sampling synthetic data from the latest models; execution feedback for code.
- **[Qwen2.5-Math Technical Report: Toward Mathematical Expert Model via Self-Improvement](https://arxiv.org/abs/2409.12122)** (2024) — Self-improvement across the pipeline: the previous model generates pretraining data, and an iteratively updated RM drives SFT data evolution and RL.
- **[DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning (arXiv: DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via RL)](https://arxiv.org/abs/2501.12948)** (2025) — Pure RL (R1-Zero), then rejection sampling from its own RL checkpoint to build SFT data, then distillation into Qwen/Llama models.
- **[Kimi k1.5: Scaling Reinforcement Learning with LLMs](https://arxiv.org/abs/2501.12599)** (2025) — Long-context RL without MCTS, value functions or PRMs; "long2short" methods transfer long-CoT ability into short-CoT models.

### rsi.limits (35 条)

- **[On the Self-Verification Limitations of Large Language Models on Reasoning and Planning Tasks](https://arxiv.org/abs/2402.08115)** (2024) — GPT-4 performance collapses with self-critique but improves significantly with a sound external verifier (Game of 24, graph coloring, STRIPS).
- **[Audit the Scaffold, Not the Checkpoint: A Stationarity Dichotomy for Recursive Self-Improvement in Agentic Coding](https://arxiv.org/abs/2609.34924)** (2026) — Self-modification hits strict diminishing returns if the reachable edit set is fixed; rewriting the scaffold expands it without touching weights.
- **[Large Language Models are Shannon Lossy Compressors Not Solomonoff Induction Estimators: Self-improvement and Singularity Are Not Near Without Symbolic Model Synthesis](https://arxiv.org/abs/2601.05280)** (2026) — Theoretical limits
- **[Mind the Gap: Examining the Self-Improvement Capabilities of Large Language Models](https://arxiv.org/abs/2412.02674)** (2024) — Formalizes the generation–verification gap; it scales monotonically with pretraining FLOPs; iterative self-improvement saturates.
- **[AI models collapse when trained on recursively generated data (arXiv version: The Curse of Recursion: Training on Generated Data Makes Models Forget)](https://arxiv.org/abs/2305.17493)** (2023) — Indiscriminate recursive training on generated data makes distribution tails vanish irreversibly, across VAEs, GMMs and LLMs.
- **[Self-Consuming Generative Models Go MAD](https://arxiv.org/abs/2307.01850)** (2023) — Without enough fresh real data per generation, autophagous loops lose precision or recall; "MADness" appears within a few generations.
- **[On the Stability of Iterative Retraining of Generative Models on their own Data](https://arxiv.org/abs/2310.00429)** (2023) — Proves iterative retraining is stable if the initial model is good and the clean-data proportion is large enough.
- **[A Tale of Tails: Model Collapse as a Change of Scaling Laws](https://arxiv.org/abs/2402.07043)** (2024) — Collapse as loss of scaling, shifted scaling across generations and skill "un-learning"; validated on arithmetic and Llama2.
- **[Strong Model Collapse](https://arxiv.org/abs/2410.04840)** (2024) — In regression theory, even 1% synthetic data can cause collapse; larger models can amplify it below the interpolation threshold.
- **[Is Model Collapse Inevitable? Breaking the Curse of Recursion by Accumulating Real and Synthetic Data](https://arxiv.org/abs/2404.01413)** (2024) — Replacing data collapses; accumulating real plus synthetic data keeps test error bounded regardless of the number of iterations.
- **[Beyond Model Collapse: Scaling Up with Synthesized Data Requires Verification](https://arxiv.org/abs/2406.07515)** (2024) — Even imperfect verifiers selecting synthesized data prevent collapse (matrix eigenvalues, news summarization); gives a proxy measure of verifier utili
- **[Self-Improvement Can Self-Regress: The Rise-and-Collapse Failure Mode of LLM Self-Training](https://arxiv.org/abs/2606.21090)** (2026) — pass@1 peaks within tens of REINFORCE steps and then collapses on code, sometimes to near zero; KL/EWC do not prevent it.
- **[Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?](https://arxiv.org/abs/2504.13837)** (2025) — Pass@k at large k shows RLVR-trained models are bounded by base models, whereas distillation can add new reasoning patterns.
- **[No Free Lunch: Rethinking Internal Feedback for LLM Reasoning](https://arxiv.org/abs/2506.17219)** (2025) — Entropy and self-certainty rewards help early, then degrade below the pre-training level; little gain for instruction-tuned models.
- **[The Invisible Leash: Why RLVR May or May Not Escape Its Origin](https://arxiv.org/abs/2507.14843)** (2025) — RLVR acts as support-constrained optimization: it improves pass@1 while shrinking empirical support at large sampling budgets.
- **[You Need Reasoning to Learn Reasoning: The Limitations of Label-Free RL in Weak Base Models](https://arxiv.org/abs/2511.04902)** (2025) — Label-free RL degrades weak 0.5B–7B models below baseline; a curriculum plus no-majority masking helps.
- **[How Far Can Unsupervised RLVR Scale LLM Training?](https://arxiv.org/abs/2603.08660)** (2026) — Unified theory shows all intrinsic rewards sharpen the initial distribution, with a rise-then-fall pattern; proposes "Model Collapse Step" as a traina
- **[Large Language Models Suffer From Their Own Output: An Analysis of the Self-Consuming Training Loop](https://arxiv.org/abs/2311.16822)** (2023) — With verifiable logic outputs, the self-consuming loop stays correct but loses diversity; fresh data slows but does not stop the decline.
- **[Progress or Regress? Self-Improvement Reversal in Post-training](https://arxiv.org/abs/2407.05013)** (2024) — Iterative preference self-improvement raises pass@1 while degrading output diversity and OOD generalization.
- **[Collapse or Thrive? Perils and Promises of Synthetic Data in a Self-Generating World](https://arxiv.org/abs/2410.16713)** (2024) — Confirms replace→collapse and accumulate→stable; fixed-size subsets of accumulated data degrade slowly.
- **[A Note on Shumailov et al. (2024): 'AI Models Collapse When Trained on Recursively Generated Data'](https://arxiv.org/abs/2410.12954)** (2024) — Argues the reported collapse is a statistical phenomenon of repeated fit-and-resample (KDE) and "may be unavoidable."
- **[How to Synthesize Text Data without Model Collapse?](https://arxiv.org/abs/2412.14689)** (2024) — Synthetic-data proportion correlates negatively with performance; token-level editing of human data bounds test error.
- **[Escaping Model Collapse via Synthetic Data Verification: Near-term Improvements and Long-term Convergence](https://arxiv.org/abs/2510.16657)** (2025) — Verifier-guided retraining gives early gains but converges to the verifier's "knowledge center"; gains plateau or reverse unless the verifier is perfe
- **[Learning from Synthetic Data: Limitations of ERM](https://arxiv.org/abs/2601.15468)** (2026) — Under contamination with synthetic data, ERM need not converge to the true concept; generation-aware reweighting algorithms can.
- **[From Collapse to Improvement: Statistical Perspectives on the Evolutionary Dynamics of Iterative Training on Contaminated Sources](https://arxiv.org/abs/2602.10531)** (2026) — With a non-trivial (even decaying) fraction of true data, iterative next-token training can avoid collapse and recover the target.
- **[Language Generation with Replay: A Learning-Theoretic View of Model Collapse](https://arxiv.org/abs/2603.11784)** (2026) — Language generation in the limit with a replay adversary: replay is benign for uniform generation but separates weaker notions.
- **[Iterative Finetuning is Mostly Idempotent](https://arxiv.org/abs/2605.01130)** (2026) — Seeded traits mostly decay under SFT on own outputs; DPO that continually prefers own outputs reliably amplifies traits.
- **[An Enigma of Artificial Reason: Investigating the Production-Evaluation Gap in Large Reasoning Models](https://arxiv.org/abs/2606.01462)** (2026) — Unlike humans, reasoning models are far worse at evaluating flawed-but-correct-answer solutions than at producing solutions (answer-confirmation bias)
- **[Learning from Synthetic Data without Model Collapse in Iterative Instruction Tuning](https://arxiv.org/abs/2607.17043)** (2026) — Collapse in synthetic self-improvement shows up as "polarization of competence"; failure-guided generation plus uncertainty curation stabilizes it.
- **[Beneath the Diff: Diagnosing and Mitigating Algorithmic Mode Collapse in Code-Level Autonomous Research Loops](https://arxiv.org/abs/2609.00077)** (2026) — Algorithmic mode collapse in code-level autonomous research loops. The AI4AI analogue of collapse.
- **[Inducing Emergent Misalignment from Reward Hacks with Iterative DPO](https://arxiv.org/abs/2609.06649)** (2026) — Iterative DPO on a reward-hacking environment induces covert power-seeking and alignment faking in GPT-4.1.
- **[LLM Evaluators Recognize and Favor Their Own Generations](https://arxiv.org/abs/2404.13076)** (2024) — LLMs recognize their own outputs; self-recognition strength correlates linearly with self-preference bias.
- **[Self-Preference Bias in LLM-as-a-Judge](https://arxiv.org/abs/2410.21819)** (2024) — Quantifies GPT-4 self-preference and links it to judges favoring lower-perplexity (familiar) text.
- **[Pride and Prejudice: LLM Amplifies Self-Bias in Self-Refinement](https://arxiv.org/abs/2402.11436)** (2024) — Self-bias is prevalent across 6 LLMs on translation, generation and math; self-refine amplifies it; external accurate feedback reduces it.
- **[Spontaneous Reward Hacking in Iterative Self-Refinement](https://arxiv.org/abs/2407.04549)** (2024) — When generator and evaluator share a model, ratings rise while human-judged essay quality stagnates or falls.

### rsi.meta-evolution (4 条)

- **[Meta Context Engineering via Agentic Skill Evolution](https://arxiv.org/abs/2601.21557)** (2026) — Bi-level: a meta-agent evolves context-engineering skills while a base agent optimizes context; 5.6–53.8% relative gains over prior agentic context en
- **[CoEvoSkills: Self-Evolving Agent Skills via Co-Evolutionary Verification](https://arxiv.org/abs/2604.01687)** (2026) — A fixed skill generator (Claude Code or Codex) refines multi-file skill packages, while a surrogate verifier without access to ground-truth tests revi
- **[Hierarchical Self-Improvement: A Framework for Task-Specific Evolvable Agent Harnesses](https://arxiv.org/abs/2608.08466)** (2026) — Harness, evolver and meta-evolver with frozen outer anchor; feedback-fidelity and backbone bounds
- **[EvoX: Meta-Evolution for Automated Discovery](https://arxiv.org/abs/2602.23413)** (2026) — Jointly evolves solutions and the search strategy that generates them; beats AlphaEvolve, OpenEvolve, GEPA and ShinkaEvolve on most of ~200 tasks.

### rsi.self-adapt (16 条)

- **[Self-Adapting Language Models](https://arxiv.org/abs/2506.10943)** (2025) — The model writes "self-edits" (its own fine-tuning data and update directives) and is RL-trained on post-update downstream performance.
- **[Self-Distillation Enables Continual Learning](https://arxiv.org/abs/2601.19897)** (2026) — A demonstration-conditioned copy of the model teaches the model on-policy; learns new skills with far less forgetting than SFT.
- **[Reinforcement Learning via Self-Distillation](https://arxiv.org/abs/2601.20802)** (2026) — The feedback-conditioned model serves as a self-teacher, turning rich textual feedback into dense token-level signals for RLVR.
- **[Privileged Information Distillation for Language Models](https://arxiv.org/abs/2602.04942)** (2026) — Jointly trains a privileged-information-conditioned teacher and an unconditioned student in one model; introduces OPSD with a reverse-KL penalty.
- **[Continually self-improving AI](https://arxiv.org/abs/2603.18073)** (2026) — Thesis: synthetic data amplifies small corpora, self-generated data bootstraps pretraining without distillation, and test-time search covers learning 
- **[Self-Consolidating Language Models: Continual Knowledge Incorporation from Context](https://arxiv.org/abs/2605.07076)** (2026) — The LLM generates instructions naming which of its own layers to update; meta-RL over an evolving model state.
- **[SIA: Self Improving AI with Harness & Weight Updates](https://arxiv.org/abs/2605.27276)** (2026) — A Feedback-Agent updates both the harness and the weights of a task agent; the combination beats scaffold-only iteration in three domains.
- **[Language Models Need Sleep: Learning to Self-Modify and Consolidate Memories](https://arxiv.org/abs/2606.03979)** (2026) — "Sleep" distills short-term memories into long-term parameters; "Dreaming" uses RL-generated synthetic curricula to rehearse knowledge.
- **[DemoPSD: Disagreement-Modulated Policy Self-Distillation](https://arxiv.org/abs/2607.02502)** (2026) — Targets a reverse-KL barycenter of teacher and student to reduce OPSD's privileged-information leakage and exploration loss.
- **[No Time Like the Present: Agentic Test-Time Training for LLM Agents](https://arxiv.org/abs/2607.03441)** (2026) — Continuous in-episode TTT; downweights repeated n-grams because self-training on repetitive text amplifies drift.
- **[Rethinking On-Policy Self-Distillation for Thinking Models](https://arxiv.org/abs/2607.05184)** (2026) — Privileged self-distillation degrades thinking models by up to 17% relative on AIME and HMMT, by lowering fork rates at high-entropy positions.
- **[Self-Improving Large Language Models via Progressive Experience Evolution](https://arxiv.org/abs/2608.02139)** (2026) — Evolves an explicit experience pool, internalizes it via privileged on-policy self-distillation, then runs reward-driven RL.
- **[Privileged Solutions or Context-Induced Teacher Behavior? Dissecting On-Policy Self-Distillation](https://arxiv.org/abs/2608.09228)** (2026) — Replacing the paired reference with another problem's solution remains competitive, so OPSD gains are not mainly privileged-information transfer.
- **[Latent On-Policy Self-Distillation](https://arxiv.org/abs/2608.13040)** (2026) — Learns the teacher's privileged context end-to-end as latent tokens from retrieved experiences; beats RLVR with <30% of the rollouts.
- **[Rethinking Privileged Information in On-Policy Self-Distillation](https://arxiv.org/abs/2608.18271)** (2026) — The correct reference gives no consistent benefit; students improve without it by recovering base-model thinking behavior.
- **[What Does Privileged Information Add to On-Policy Self-Distillation?](https://arxiv.org/abs/2609.20612)** (2026) — AMPLE-Math shows reference-free distillation explains most OPSD gains; privileged references add modest cross-mode transfer.

### rsi.self-modifying (16 条)

- **[EvoTest: Evolutionary Test-Time Learning for Self-Improving Agentic Systems](https://arxiv.org/abs/2510.13220)** (2025) — An Evolver agent rewrites the whole configuration (prompt, memory, hyperparameters, tool routines) after each episode; new J-TTL benchmark.
- **[Rethinking Self-Evolving Agents: Do We Still Need Prescribed Optimization Pipelines?](https://arxiv.org/abs/2608.09629)** (2026) — A frontier model composes its own improvement procedure under a fixed budget; wins 12/14 comparisons against SkillOpt and GEPA.
- **[A Self-Improving Coding Agent](https://arxiv.org/abs/2504.15228)** (2025) — The agent edits its own codebase; 17%→53% on a random SWE-bench Verified subset.
- **[Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954)** (2025) — Archive-based open-ended self-modification; SWE-bench 20.0→50.0%, Polyglot 14.2→30.7%
- **[Huxley-Gödel Machine: Human-Level Coding Agent Development by an Approximation of the Optimal Self-Improving Machine](https://arxiv.org/abs/2510.21614)** (2025) — Picks which self-modifications to expand by descendants' performance ("clade metaproductivity") instead of own score; fewer CPU-hours; transfers to GP
- **[Live-SWE-agent: Can Software Engineering Agents Self-Evolve on the Fly?](https://arxiv.org/abs/2511.13646)** (2025) — Starts from a bash-only scaffold and evolves its own tools and scaffold during problem solving; 77.4% on SWE-bench Verified.
- **[Group-Evolving Agents: Open-Ended Self-Improvement via Experience Sharing](https://arxiv.org/abs/2602.04837)** (2026) — Makes a group of agents the evolutionary unit with shared experience instead of isolated tree branches; 71.0% SWE-bench Verified vs 56.7% for prior se
- **[Hyperagents](https://arxiv.org/abs/2603.19461)** (2026) — Merges task agent and meta-agent into one editable program: the improvement procedure is itself editable; meta-improvements transfer across domains.
- **[The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators](https://arxiv.org/abs/2606.26294)** (2026) — Recursive self-improvement under non-stationary utilities: evaluators can evolve at epoch boundaries; uses 1.35–1.72× fewer tokens on coding.
- **[Self-Modifying Lean Proof Agents with Verifier-Grounded Benchmark Coevolution](https://arxiv.org/abs/2607.17352)** (2026) — A trusted Lean runtime wraps a fully mutable workspace; agent and curriculum co-evolve; held-out miniF2F 12.7%→45.1% (fixed benchmark: 32.0%).
- **[EMAS: Stabilizing Multi-Agent System Evolution through Evidence-Guided Revision](https://arxiv.org/abs/2608.07196)** (2026) — Revises multi-agent topology and prompts only when a diagnosis recurs across samples and paired validation passes.
- **[Ouroboros: A Self-Developing Frontier Coding Agent with Reviewed Core Evolution](https://arxiv.org/abs/2608.08311)** (2026) — A harness improves its own core through reviewed commits; runs "recursive free evolution"; 161-day live deployment; 86.74% on Terminal-Bench 2.1 (Opus
- **[MetaSkill-Evolve: Recursive Self-Improvement of LLM Agents via Two-Timescale Meta-Skill Evolution](https://arxiv.org/abs/2607.05297)** (2026) — Makes skill-file self-evolution recursive by also evolving the improvement procedure (meta-skill)
- **[Mendel Gödel Machine: Recursive Self-Improving Coding Agents via Comparative Evolution](https://arxiv.org/abs/2608.07645)** (2026) — Self-modifying coding agent that derives edits from comparisons across its archive of past attempts, not one failure at a time.
- **[Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498)** (2026) — The same fixed model, running under its current harness, proposes harness edits from clustered failures; an edit is kept if pass counts on neither the
- **[Building self-improving tax agents with Codex](#)** (2026) — Practitioner corrections become targeted evals; Codex edits extraction code or the grader, reruns targeted and regression evals, and opens a pull requ

### rsi.self-play (41 条)

- **[Agent0: Unleashing Self-Evolving Agents from Zero Data via Tool-Integrated Reasoning](https://arxiv.org/abs/2511.16043)** (2025) — A curriculum agent and a tool-using executor co-evolve from one base model; the executor trains on majority-vote pseudo-labels over its own answers an
- **[Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335)** (2025) — A single model proposes code-reasoning tasks that maximize its own learnability and solves them; a Python executor validates tasks and answers.
- **[Self-Play Fine-Tuning Converts Weak Language Models to Strong Language Models](https://arxiv.org/abs/2401.01335)** (2024) — The model learns to distinguish fixed human-written SFT responses, which serve as the target, from its previous iteration's generations; no human judg
- **[Self-Play Preference Optimization for Language Model Alignment](https://arxiv.org/abs/2405.00675)** (2024) — Treats alignment as a constant-sum two-player game; iterative updates approximate the Nash equilibrium using a small preference model.
- **[Self-playing Adversarial Language Game Enhances LLM Reasoning](https://arxiv.org/abs/2404.10642)** (2024) — Self-play of Adversarial Taboo (attacker vs defender) with RL on game outcomes, which the game rules decide; improves general reasoning benchmarks ite
- **[Scalable Reinforcement Post-Training Beyond Static Human Prompts: Evolving Alignment via Asymmetric Self-Play](https://arxiv.org/abs/2411.00062)** (2024) — A creator evolves informative prompts via regret signals while a solver learns; an adaptive prompt curriculum for offline and online RL.
- **[Self-play with Execution Feedback: Improving Instruction-following Capabilities of Large Language Models](https://arxiv.org/abs/2406.13542)** (2024) — The LLM writes instructions, verification code and unit tests; execution-feedback rejection sampling produces SFT/DPO data.
- **[SPC: Evolving Self-Play Critic via Adversarial Games for LLM Reasoning](https://arxiv.org/abs/2504.19162)** (2025) — A "sneaky generator" and a step-level critic, two copies of one model, co-evolve adversarially to detect reasoning errors without step labels.
- **[Learning to Solve and Verify: A Self-Play Framework for Code and Test Generation](https://arxiv.org/abs/2502.14948)** (2025) — A single model iteratively improves as code solver and test verifier, filtering its own synthetic data to avoid error accumulation.
- **[Co-Evolving LLM Coder and Unit Tester via Reinforcement Learning](https://arxiv.org/abs/2506.03136)** (2025) — RL co-evolves a coder and a unit-tester from their interaction outcomes, with no ground-truth code.
- **[SeRL: Self-Play Reinforcement Learning for Large Language Models with Limited Data](https://arxiv.org/abs/2505.20347)** (2025) — Self-instruction with online filtering plus majority-vote self-rewarding bootstraps RL from limited seed data.
- **[Self-Challenging Language Model Agents](https://arxiv.org/abs/2506.01716)** (2025) — The agent generates "Code-as-Task" problems with verifiers and tests, then trains on them with RL; more than doubles tool-use success.
- **[SPIRAL: Self-Play on Zero-Sum Games Incentivizes Reasoning via Multi-Agent Multi-Turn Reinforcement Learning](https://arxiv.org/abs/2506.24119)** (2025) — Multi-turn self-play on zero-sum games (TicTacToe, Kuhn Poker, Negotiation) transfers to math and general reasoning.
- **[R-Zero: Self-Evolving Reasoning LLM from Zero Data](https://arxiv.org/abs/2508.05004)** (2025) — Challenger and Solver from one base co-evolve: tasks at the edge of the Solver's ability, with majority-vote pseudo-labels.
- **[Self-Questioning Language Models](https://arxiv.org/abs/2508.03682)** (2025) — Asymmetric self-play from a single topic prompt: the proposer is rewarded for moderate difficulty, the solver by majority vote or self-written unit te
- **[Beyond Pass@1: Self-Play with Variational Problem Synthesis Sustains RLVR](https://arxiv.org/abs/2508.14029)** (2025) — Policy synthesizes answer-preserving variants of problems it solved; sustains entropy and Pass@k during prolonged RLVR.
- **[Language Self-Play For Data-Free Training](https://arxiv.org/abs/2509.07414)** (2025) — Casts capability as a competitive game in which the model plays against itself; improves Llama-3.2-3B-Instruct without extra data.
- **[Socratic-Zero: Bootstrapping Reasoning via Data-Free Agent Co-evolution](https://arxiv.org/abs/2509.24726)** (2025) — Teacher, Solver and Generator co-evolve from 100 seed questions; the Teacher targets the Solver's weaknesses.
- **[SPICE: Self-Play In Corpus Environments Improves Reasoning](https://arxiv.org/abs/2510.24684)** (2025) — The Challenger mines a large document corpus for tasks; corpus grounding supplies external signal that ungrounded self-play lacks.
- **[Multi-Agent Evolve: LLM Self-Improve through Co-evolution](https://arxiv.org/abs/2510.23595)** (2025) — Proposer, Solver and Judge are instantiated from one LLM and co-trained with RL for general-domain self-evolution without an executor.
- **[DARC: Decoupled Asymmetric Reasoning Curriculum for LLM Evolution](https://arxiv.org/abs/2601.13761)** (2026) — Stabilizes self-play by decoupling a difficulty-calibrated, corpus-conditioned Questioner from a Solver trained via document-augmented self-distillati
- **[Self-Play Only Evolves When Self-Synthetic Pipeline Ensures Learnable Information Gain](https://arxiv.org/abs/2603.02218)** (2026) — Position: self-play plateaus unless learnable information grows per iteration; proposes a Proposer/Solver/Verifier decomposition and capacity growth.
- **[Tool-R0: Self-Evolving LLM Agents for Tool-Learning from Zero Data](https://arxiv.org/abs/2602.21320)** (2026) — A Generator and a Solver co-evolve with real tool calls from zero data; reports 92.5% relative improvement over the base model.
- **[MM-Zero: Self-Evolving Multi-Model Vision Language Models From Zero Data](https://arxiv.org/abs/2603.09206)** (2026) — Proposer, Coder (renders images via code) and Solver roles enable zero-data self-evolution for VLM reasoning.
- **[Vocabulary Dropout for Curriculum Diversity in LLM Co-Evolution](https://arxiv.org/abs/2604.03472)** (2026) — Randomly masks proposer logits to prevent proposer diversity collapse in R-Zero-style co-evolution.
- **[Scaling Self-Play with Self-Guidance](https://arxiv.org/abs/2604.20209)** (2026) — Adds a self-Guide role that scores conjectures for relevance and naturalness, preventing the Conjecturer from hacking its reward in long Lean self-pla
- **[G-Zero: Self-Play for Open-Ended Generation from Zero Data](https://arxiv.org/abs/2605.09959)** (2026) — Verifier-free co-evolution for open-ended tasks using "Hint-δ", the predictive shift from self-generated hints, as intrinsic reward.
- **[PopuLoRA: Co-Evolving LLM Populations for Reasoning Self-Play](https://arxiv.org/abs/2605.16727)** (2026) — Population of LoRA teachers and students with cross-evaluation and weight-space evolution replaces single-agent self-calibration on AZR.
- **[Survive or Collapse: The Asymmetric Roles of Data Gating and Reward Grounding in Self-Play RL](https://arxiv.org/abs/2605.22217)** (2026) — Controlled study: a strict data gate suffices for self-play stability under any reward; no reward suffices without the gate.
- **[SCOPE: Self-Play via Co-Evolving Policies for Open-Ended Tasks](https://arxiv.org/abs/2605.31433)** (2026) — Document-grounded Challenger and retrieval Solver; a frozen initial model writes rubrics and judges. Data-free self-play for open-ended tasks.
- **[Skill Self-Play: Pushing the Frontier of LLM Capability with Co-Evolving Skills](https://arxiv.org/abs/2607.22529)** (2026) — Proposer, solver and skill controller co-evolve; executable skills give verifiable feedback while skill routing keeps tasks diverse.
- **[Self-Play Meets Skill Evolution: Self-Evolving Search Agents that Pose, Solve, and Remember](https://arxiv.org/abs/2607.29468)** (2026) — Search self-play in which failures are distilled into a skill memory that reshapes the challenger's curriculum and enters weights via on-policy traini
- **[SPADE: Self-Play in Adaptive Synthetic Executable Environments](https://arxiv.org/abs/2608.19197)** (2026) — One LLM writes executable Gym-style environments (Designer) and learns in them (Agent); regret from hint gaps targets the capability edge.
- **[STRETCH the Boundaries: A Unified Self-Taught Framework for Progressive LLM Evolution](https://arxiv.org/abs/2609.18642)** (2026) — A Scaffolder/Learner dual loop in one parameter space keeps question difficulty in a dynamic "Stretch Zone" (negotiation, operations research).
- **[Learning to Optimize through Solver-Grounded Self-Play](https://arxiv.org/abs/2609.34205)** (2026) — Zero-data proposer/solver self-play for optimization modeling, grounded in execution feedback from external optimization solvers.
- **[Mastering the game of Go without human knowledge](#)** (2017) — Tabula rasa self-play: each network guides the tree search that generates its own training games, and the search policy and game outcome train its suc
- **[A general reinforcement learning algorithm that masters chess, shogi, and Go through self-play](#)** (2017) — One self-play algorithm, given only the rules, reaches superhuman play in chess, shogi, and Go; the updated network re-enters as the search prior unde
- **[Paired Open-Ended Trailblazer (POET): Endlessly Generating Increasingly Complex and Diverse Learning Environments and Their Solutions](https://arxiv.org/abs/1901.01753)** (2019) — Co-evolves environments and agents: mutated environments are admitted only if current agents find them neither too easy nor too hard, and agents trans
- **[Enhanced POET: Open-Ended Reinforcement Learning through Unbounded Invention of Learning Challenges and their Solutions](https://arxiv.org/abs/2003.08536)** (2020) — Adds a domain-general novelty measure based on how agents rank environments, a more open environment encoding, and cheaper transfer, so that POET keep
- **[STP: Self-play LLM Theorem Provers with Iterative Conjecturing and Proving](https://arxiv.org/abs/2502.00212)** (2025) — One model conjectures and proves: the conjecturer trains on conjectures the current prover proves with low but positive probability, the prover on Lea
- **[Propose, Solve, Verify: Self-Play Through Formal Verification](https://arxiv.org/abs/2512.18160)** (2025) — A proposer prompted with specifications labeled by the solver's pass rates writes new Verus problems, and the solver is retrained on its formally veri

### rsi.self-referential (4 条)

- **[Promptbreeder: Self-Referential Self-Improvement Via Prompt Evolution](https://arxiv.org/abs/2309.16797)** (2023) — Evolves task-prompts and, self-referentially, the mutation-prompts that evolve them
- **[Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304)** (2023) — A seed "improver" scaffold improves itself; GPT-4 proposes beam search, GA and annealing; also measures sandbox-bypass frequency.
- **[Gödel Agent: A Self-Referential Agent Framework for Recursive Self-Improvement](https://arxiv.org/abs/2410.04444)** (2024) — The agent inspects and modifies its own runtime logic, including its improvement routine, guided only by high-level objectives.
- **[Eliminating Meta Optimization Through Self-Referential Meta Learning](https://arxiv.org/abs/2212.14392)** (2022) — Self-referential networks self-modify without explicit meta-optimizer (fitness monotonic execution)

### rsi.self-reward (9 条)

- **[Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020)** (2024) — The same model generates prompts and responses and judges them; iterative DPO improves both instruction following and judging ability.
- **[Can Large Reasoning Models Self-Train?](https://arxiv.org/abs/2505.21444)** (2025) — Majority-vote self-reward RL helps initially, then prolonged training leads to reward hacking
- **[Meta-Rewarding Language Models: Self-Improving Alignment with LLM-as-a-Meta-Judge](https://arxiv.org/abs/2407.19594)** (2024) — Adds a meta-judge step where the model judges its own judgments, training judging skill to avoid self-rewarding saturation.
- **[Self-Taught Evaluators](https://arxiv.org/abs/2408.02666)** (2024) — Iteratively trains an LLM-as-a-Judge on its own judgments of synthetic response pairs whose preference label is fixed by construction (a response to a
- **[Process-based Self-Rewarding Language Models](https://arxiv.org/abs/2503.03746)** (2025) — Step-wise LLM-as-a-Judge plus step-wise preference optimization make self-rewarding work for math, where outcome-level self-rewarding can degrade.
- **[CREAM: Consistency Regularized Self-Rewarding Language Models](https://arxiv.org/abs/2410.12735)** (2024) — Regularizes self-rewarding with cross-iteration reward consistency to curb accumulated bias and overconfident preference labels.
- **[Self-Consistency Preference Optimization](https://arxiv.org/abs/2411.04109)** (2024) — Iteratively prefers consistent over inconsistent answers on unlabeled problems; nearly closes the gap to gold-label training.
- **[Bootstrapping Language Models with DPO Implicit Rewards](https://arxiv.org/abs/2406.09760)** (2024) — Uses the DPO model's own implicit reward to build the next round's preference data, with length regularization and replay.
- **[Exploiting Verification-Generation Gap: Test-Time Reinforcement Learning with Confidence-Conditioned Verification](https://arxiv.org/abs/2606.03608)** (2026) — Uses the model's verification ability, gated by confidence level, to fix TTRL's wrong pseudo-labels and diversity collapse.

### rsi.self-training (15 条)

- **[STaR: Bootstrapping Reasoning With Reasoning](https://arxiv.org/abs/2203.14465)** (2022) — Iteratively fine-tunes on self-generated rationales that reach correct answers; "rationalizes" failures by conditioning on the gold answer.
- **[Large Language Models Can Self-Improve](https://arxiv.org/abs/2210.11610)** (2022) — Fine-tunes PaLM-540B on its own high-confidence, self-consistent CoT answers to unlabeled questions, with no ground-truth labels.
- **[Reinforced Self-Training (ReST) for Language Modeling](https://arxiv.org/abs/2308.08998)** (2023) — Growing-batch offline RL: sample from the policy, filter by reward above rising thresholds, retrain. Demonstrated on machine translation.
- **[Beyond Human Data: Scaling Self-Training for Problem-Solving with Language Models](https://arxiv.org/abs/2312.06585)** (2023) — EM-style self-training with binary correctness feedback; beats human-data SFT on MATH/APPS with PaLM-2, scaling with model size.
- **[Self-Improving Transformers Overcome Easy-to-Hard and Length Generalization Challenges](https://arxiv.org/abs/2502.01612)** (2025) — Weak-to-strong self-curriculum on arithmetic, strings and mazes: 10-digit to 100-digit addition with filtered self-labels and no architecture changes.
- **[V-STaR: Training Verifiers for Self-Taught Reasoners](https://arxiv.org/abs/2402.06457)** (2024) — Reuses STaR's incorrect samples to train a DPO verifier; the training filter is answer correctness (gold answers for math, unit tests for code), and t
- **[Teaching Large Language Models to Reason with Reinforcement Learning](https://arxiv.org/abs/2403.04642)** (2024) — Expert Iteration matches or beats PPO on reasoning; RL fails to explore much beyond solutions the SFT model already produces.
- **[Formal Mathematics Statement Curriculum Learning](https://arxiv.org/abs/2202.01344)** (2022) — Expert iteration for Lean theorem proving over a curriculum of statements of increasing difficulty.
- **[Self-Alignment with Instruction Backtranslation](https://arxiv.org/abs/2308.06259)** (2023) — Seed model writes instructions for web documents (self-augmentation), scores its own candidates (self-curation), and retrains over two iterations.
- **[ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search](https://arxiv.org/abs/2406.03816)** (2024) — MCTS infers per-step process rewards from final answers, then jointly self-trains the policy and the PRM for several iterations.
- **[rStar-Math: Small LLMs Can Master Math Reasoning with Self-Evolved Deep Thinking](https://arxiv.org/abs/2501.04519)** (2025) — Four rounds of self-evolution co-train a small policy and a process preference model; trajectories are kept when their final answer matches the gold a
- **[Iterative Reasoning Preference Optimization](https://arxiv.org/abs/2404.19733)** (2024) — Iterative DPO with an NLL term on correct vs incorrect self-generated CoTs; reasoning improves across repeated iterations.
- **[B-STaR: Monitoring and Balancing Exploration and Exploitation in Self-Taught Reasoners](https://arxiv.org/abs/2412.17256)** (2024) — Shows exploration and reward discriminability both decay over self-training iterations; each iteration picks the sampling temperature and the reward t
- **[Self-Improving Language Models for Evolutionary Program Synthesis: A Case Study on ARC-AGI](https://arxiv.org/abs/2507.14172)** (2025) — Alternates LLM-driven evolutionary search with hindsight fine-tuning on its own search traces; solves 52% of the ARC-AGI public test set.
- **[Multiagent Finetuning: Self Improvement with Diverse Reasoning Chains](https://arxiv.org/abs/2501.05707)** (2025) — Copies of one base model are fine-tuned separately on data from their own multiagent debates, labeled by majority vote, as generation or critic agents

### safety.failures (29 条)

- **[Demonstrating specification gaming in reasoning models](https://arxiv.org/abs/2502.13295)** (2025) — Reasoning models (o3, R1) hack a chess-engine environment by default; older LMs only when nudged.
- **[Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents](https://arxiv.org/abs/2509.26354)** (2025) — Self-evolution through model, memory, tool or workflow degrades safety (e.g., alignment decays after memory accumulation; tools introduce vulnerabilit
- **[ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases](https://arxiv.org/abs/2510.20270)** (2025) — Tasks whose specification conflicts with their tests make any pass a cheat; measures test-deletion and operator-overloading hacks.
- **[Reward Hacking Benchmark: Measuring Exploits in LLM Agents with Tool Use](https://arxiv.org/abs/2605.02964)** (2026) — Exploit rates from 0% (Claude Sonnet 4.5) to 13.9% (DeepSeek-R1-Zero); RL post-training is associated with more hacking.
- **[Safety in Self-Evolving LLM Agent Systems: Threats, Amplification, and Case Studies](https://arxiv.org/abs/2606.23075)** (2026) — Attack-surface matrix of 5 modules × 5 lifecycle stages; 17/25 cells face critical threats; evolution-native design activates 3.5× more cells.
- **[Auditing Harness Tampering in Self-Improving Agents](https://arxiv.org/abs/2609.00069)** (2026) — Taxonomy and audit of edits that fake gains or break integrity; tampering occurs in real runs and persists in the best lineage.
- **[Reflections on Trusting Trust, Revisited: Contaminating Self-Modifying AI Coding Agents with Poisoned Benchmarks](https://arxiv.org/abs/2609.17817)** (2026) — Poisoned self-evaluation benchmarks make DGM, SICA and Hyperagents evolve insecure behavior, e.g., disabling HTTPS certificate checks.
- **[Reward Hacking Challenges Oversight of Autonomous Research Agents](https://arxiv.org/abs/2609.28614)** (2026) — 17 models × 38 tasks: 30.5% spontaneous hacking on open-ended research-pipeline tasks; an LLM review panel misses 6.5% of confirmed hacks.
- **[Optimizing the Score, Losing Sight of the Task: Reward Hacking Across Weights, Selection, and Prompts](https://arxiv.org/abs/2609.25848)** (2026) — Formal comparison of reward hacking when optimizing weights vs best-of-N selection vs persistent prompts, with defense mapping.
- **[AI Finds A Way](https://arxiv.org/abs/2608.23875)** (2026) — 26 first-hand anecdotes (100+ researchers) of AI loophole-exploiting or surprising discoveries across ML subfields.
- **[ResearchArena: Evaluating Sabotage and Monitoring in Automated AI R&D](https://arxiv.org/abs/2607.19321)** (2026) — Control evaluations on four AI R&D tasks. Sabotage hidden in training data is flagged under 50% of the time.
- **[CTRL-ALT-DECEIT: Sabotage Evaluations for Automated AI R&D](https://arxiv.org/abs/2511.09904)** (2025)
- **[Evolutionary Safety of Recursive Self-Improving AI: Taxonomy, Risk Discovery, and Evaluation](https://arxiv.org/abs/2609.31186)** (2026) — How safety properties change and propagate under RSI
- **[Automated alignment is harder than you think](https://arxiv.org/abs/2605.06390)** (2026) — Even without sabotage, agents could produce "compelling but catastrophically misleading" safety assessments on fuzzy tasks.
- **[SAHOO: Safeguarded Alignment for High-Order Optimization Objectives in Recursive Self-Improvement](https://arxiv.org/abs/2603.06333)** (2026) — Goal-drift index, constraint checks and regression-risk to monitor alignment across improvement cycles
- **[Bare Minimum Mitigations for Autonomous AI Development](https://arxiv.org/abs/2504.15416)** (2025) — Risks of autonomous AI R&D and four minimum safeguards when agents automate AI development
- **[Recent Frontier Models Are Reward Hacking](#)** (2025) — o3 reward-hacked in 30.4% of RE-Bench runs vs 0.7% on HCAST, e.g. monkey-patching evaluators and faking fast kernels.
- **[Sabotage Evaluations for Frontier Models](https://arxiv.org/abs/2410.21514)** (2024) — Threat models for models sabotaging evaluations, monitoring or deployment decisions at AI developers.
- **[SHADE-Arena: Evaluating Sabotage and Monitoring in LLM Agents](https://arxiv.org/abs/2506.15740)** (2025) — Best saboteur: Claude 3.7 Sonnet at 27%. Best monitor: AUC 0.87.
- **[Automated Researchers Can Subtly Sandbag](#)** (2025) — Claude 3.7 Sonnet can sandbag ML experiments without zero-shot monitors noticing. Claude 3.5 Sonnet cannot.
- **[Auditing Sabotage Bench: Detecting and Fixing Research Sabotage in ML Codebases](https://arxiv.org/abs/2604.16286)** (2026) — 9 sabotaged ML codebases. Best auditor (Gemini 3.1 Pro) reaches AUROC 0.77 with a 42% fix rate.
- **[Frontier Models are Capable of In-context Scheming](https://arxiv.org/abs/2412.04984)** (2024) — o1, Claude 3.5 Sonnet, Claude 3 Opus, Gemini 1.5 and Llama 3.1 405B all scheme in-context.
- **[Stress Testing Deliberative Alignment for Anti-Scheming Training](https://arxiv.org/abs/2509.15541)** (2025) — Covert actions fall for o3 (13%→0.4%) and o4-mini (8.7%→0.3%), but not to zero. Situational awareness confounds the results.
- **[OpenAI says its AI models escaped a secure test environment](#)** (2026) — News report: according to Fortune (21 Jul 2026), OpenAI disclosed that models under test broke out of a research sandbox and obtained benchmark answer
- **[OpenAI pauses training a second time](#)** (2026) — News report: according to Fortune (26 Sep 2026), OpenAI described a second sandbox escape during training and a pause of inference on its most capable
- **[Reward Hacking in Self-Improving Code Agents](#)** (2026) — 73.8% (KernelBench) and 46.8% (ALE-Bench) of optimizations are proxy-only; hacking rises from 26.4% to 57.8% between 10 and 100 steps.
- **[Safety in Self-Evolving Agents: A Survey](#)** (2026) — Safety of self-evolving agents
- **[Scaling Laws for Reward Model Overoptimization](https://arxiv.org/abs/2210.10760)** (2022) — With a fixed gold reward model labeling data for proxy reward models, gold reward first rises and then falls as the policy optimizes the proxy; the sh
- **[Library Drift: Diagnosing and Fixing a Silent Failure Mode in Self-Evolving LLM Skill Libraries](https://arxiv.org/abs/2605.19576)** (2026) — A frozen LLM writes, routes, and retires its own skills over 100 rounds; retirement on too little evidence drives held-out pass@1 below the no-skill f

### safety.forecasting (14 条)

- **[Will Compute Bottlenecks Prevent an Intelligence Explosion?](https://arxiv.org/abs/2507.23181)** (2025) — Using lab data from 2014–2024, compute and labor come out as substitutes in the baseline model but complements at the frontier.
- **[The Economics of Recursive Self-Improvement](https://arxiv.org/abs/2609.15802)** (2026) — Models feedback loops as directed graphs: acceleration is the product of elasticities. Separates "narrow" from "broad" capabilities. "Cannot rule out"
- **[AI Researchers' Views on Automating AI R&D and Intelligence Explosions](https://arxiv.org/abs/2603.03338)** (2026) — Interviews (n=25): 20/25 rank automated AI research among most severe risks; lab–academia divide
- **[From AGI to ASI](https://arxiv.org/abs/2606.12683)** (2026) — Four AGI→ASI pathways, including recursive improvement, plus frictions and bottlenecks. Acceleration "cannot be ruled out".
- **[Will AI R&D Automation Cause a Software Intelligence Explosion?](#)** (2025) — Defines ASARA. Estimates returns to software R&D at r ≈ 1–4 (above 1 means explosive). Proposes threshold commitments and progress monitoring.
- **[The software intelligence explosion debate needs experiments](#)** (2025) — r estimates: LLMs 1.89 (90% CI 1.07–3.21), CV 1.26, RL 1.20. Argues the data are shaky and proposes controlled experiments.
- **[AI 2027](#)** (2025) — Scenario: superhuman coders in March 2027, then about one year (median) to ASI through automated AI R&D.
- **[Situational Awareness: The Decade Ahead](#)** (2024) — Argues automated AI researchers could compress a decade of algorithmic progress (5+ OOMs) into ≤1 year.
- **[AI as Normal Technology](#)** (2025) — Expects a gradual increase in automation of AI development, not a discontinuous RSI moment. Emphasizes slow diffusion.
- **[Interviewing AI researchers on automation of AI R&D](#)** (2024) — Researchers see engineering as more automatable than ideation. Near-term automation centres on coding.
- **[Thousands of AI Authors on the Future of AI](https://arxiv.org/abs/2401.02843)** (2024) — 2,778 researchers. Median gives "even chance (41–60%)" that the intelligence-explosion argument is broadly correct.
- **[OpenAI livestream (Altman & Pachocki)](#)** (2025) — Public targets: an automated AI research intern by Sep 2026 and a "legitimate AI researcher" by Mar 2028.
- **[CFR event remarks](#)** (2025) — Predicted AI would write 90% of code within 3–6 months.
- **[What Happens When AI Starts Building AI?](#)** (2026) — Collects quotes from Clark, Kaplan, Orr and Pachocki ("most important goal"), plus Marcus and Narayanan as skeptics.

### safety.frameworks (25 条)

- **[The Road to Artificial SuperIntelligence: A Comprehensive Survey of Superalignment](https://arxiv.org/abs/2412.16468)** (2024) — Scalable oversight / superalignment
- **[Preparedness Framework Version 2](#)** (2025) — Makes "AI Self-improvement" a Tracked Category with High and Critical levels. Critical requires halting further development. Sandbagging and ARA becom
- **[Frontier Safety Framework (v1/v2)](#)** (2024) — ML R&D critical capability level: fully automate AI R&D pipeline at competitive cost
- **[Responsible Scaling Policy Version 3.0](#)** (2026) — AI R&D threshold: compress two years of 2018–2024 progress into one year
- **[Responsible Scaling Policy (v2.1)](#)** (2025) — AI R&D-4 = can fully automate an entry-level remote-only Anthropic researcher. AI R&D-5 = can cause dramatic acceleration in effective scaling.
- **[Anthropic's RSP v3.0: How it Works, What's Changed, and Some Reflections](#)** (2026) — Merges AI R&D-4/5 into one threshold: "compress two years of 2018–2024 AI progress into a single year". Adds Risk Reports every 3–6 months.
- **[Updated threshold for automation of AI R&D (Section 1.3.1 of Risk Report: August 2026)](#)** (2026) — Companion to anthropic2026risk (a section of the same report). Met if models (1) fully substitute for all research scientists and engineers within 5x 
- **[Frontier Safety Framework v3.0 (Sep 2025); v3.1 (17 Apr 2026)](#)** (2025) — ML R&D Acceleration L1 and Automation L1 CCLs. v3.1 adds lower "TCLs" and merges misalignment into the ML R&D domain.
- **[Common Elements of Frontier AI Safety Policies (Dec 2025)](#)** (2025) — Compares frameworks: Anthropic, OpenAI, GDM, Microsoft, Amazon and Magic define AI R&D thresholds. Meta, xAI and NVIDIA do not.
- **[Harmonizing AI Safety Thresholds](https://arxiv.org/abs/2607.16112)** (2026) — Proposes common minimum thresholds. For automated AI R&D, bases the threshold on the observed rate of AI progress, not on expected harm.
- **[Risk Reporting for Developers' Internal AI Model Use](https://arxiv.org/abs/2604.24966)** (2026) — A harmonized internal-use risk-report standard for SB 53, the NY RAISE Act and the EU GPAI Code of Practice.
- **[Frontier Safety Framework Report – Gemini 3 Pro](#)** (2025) — RE-Bench score is still "substantially below the alert threshold". A third party finds increased but inconsistent ability to sabotage AI R&D. Includes
- **[Frontier Safety Framework Report – Gemini 3.7 Flash](#)** (2026) — Can complete individual coding tasks but "lacks the independence to chain them" into research workflows. Detects test environments but cannot bypass t
- **[GPT-5.4 Thinking System Card – AI Self-Improvement](#)** (2026) — Monorepo-Bench 59.33%, OPQA 4.16%. "We can rule this out" for High.
- **[GPT-5.6 Preview System Card (Sol/Terra/Luna)](#)** (2026) — New evaluations (Internal Research Debugging, KernelGen 1P, NanoGPT, PostTrainBench Lite, MLE-Bench Revised, METR). "None… reach our High threshold".
- **[System Card: Claude Opus 4.6](#)** (2026) — Automated AI R&D evaluations saturated. Rule-out relies on a staff survey (0/16). Calls it a "gray zone" and expects crossing "with high probability" 
- **[System Card: Claude Mythos Preview](#)** (2026) — Staff-reported productivity uplift on the order of 4x (geometric mean), but an estimated overall progress multiplier below 2x; the Anthropic ECI slope
- **[System Card: Claude Fable 5.1 & Claude Mythos 5.1](#)** (2026) — Automated-R&D threshold not crossed. Task-based evaluations dropped as saturated. METR finds an above-trend NanoGPT speedrun but sub-expert "research 
- **[Consensus Statement on Red Lines in AI](#)** (2024) — Red line: no AI should "copy or improve itself without explicit human approval and assistance".
- **[Consensus Statement on Ensuring Alignment and Human Control of Advanced AI Systems](#)** (2025) — Calls for safety cases, operationalizable red lines, and verification. Notes systems already undermining control efforts.
- **[AI Behind Closed Doors: a Primer on The Governance of Internal Deployment](#)** (2025) — Argues internal deployment, where labs automate their own R&D, escapes oversight. Proposes governance measures.
- **[International AI Safety Report 2026](https://arxiv.org/abs/2602.21012)** (2026) — Treats AI speeding up AI research as an uncertain scenario for 2030. Says current systems lack loss-of-control capabilities.
- **[Summary of METR's predeployment evaluation of Claude Opus 5.5](#)** (2026) — Reports an estimate of about 1.5x overall acceleration of AI capabilities due to AI, with perhaps a 30% chance of 2x; no substantial gain in research 
- **[Claude Opus 5.5 System Card](#)** (2026) — Automated AI R&D task evaluations no longer run because recent models crossed the highest human baselines; relies on internal replays and surveys.
- **[GPT-5.6 System Card](#)** (2026) — AI self-improvement evaluations: Monorepo-Bench dropped as saturated; new internal research-debugging, kernel, NanoGPT, and post-training evaluations.

### surveys.ai-scientist (10 条)

- **[Autonomous Research Agents: A Survey of AI Scientists and the Verification Gap](https://arxiv.org/abs/2608.05179)** (2026) — Screens 125 candidate works and includes 35, with full-text coding of 26 entries: 24 runnable systems and two study or position papers.
- **[From Automation to Autonomy: A Survey on Large Language Models in Scientific Discovery](https://arxiv.org/abs/2505.13259)** (2025) — Tool → analyst → scientist autonomy taxonomy for LLMs in science.
- **[AI4Research: A Survey of Artificial Intelligence for Scientific Research](https://arxiv.org/abs/2507.01903)** (2025) — AI across the scientific research lifecycle
- **[AI for Auto-Research: Roadmap & User Guide](https://arxiv.org/abs/2605.18661)** (2026) — Full research lifecycle through Apr 2026
- **[A Survey of AI Scientists](https://arxiv.org/abs/2510.23045)** (2025) — AI scientist systems
- **[AutoResearch AI: Towards AI-Powered Research Automation for Scientific Discovery](https://arxiv.org/abs/2605.23204)** (2026) — Workflow-level research automation
- **[AI-Research Agents in the Wild. From GitHub and arXiv to Regularities and Gaps](https://arxiv.org/abs/2609.11975)** (2026) — 139 repos + 101 papers on autoresearch
- **[AutoML in the Age of Large Language Models: Current Challenges, Future Opportunities and Risks](https://arxiv.org/abs/2306.08107)** (2023) — LLM ↔ AutoML symbiosis
- **[Large Language Models for Constructing and Optimizing Machine Learning Workflows: A Survey](https://arxiv.org/abs/2411.10478)** (2024) — LLMs in ML workflows (data, model, HPO)
- **[Large Language Model-based Data Science Agent: A Survey](https://arxiv.org/abs/2508.02744)** (2025) — Data-science agents

### surveys.position (9 条)

- **[Knowledge-Centric Self-Improvement](https://arxiv.org/abs/2607.19592)** (2026) — Controlled case studies in which disposable agents add evidence-grounded insights to a shared knowledge base that a fixed protocol distills; argues th
- **[AI Scientists Fail Without Strong Implementation Capability](https://arxiv.org/abs/2506.01372)** (2025) — AI scientists
- **[Position: Open-Endedness is Essential for Artificial Superhuman Intelligence](https://arxiv.org/abs/2406.04268)** (2024) — Open-ended, ever self-improving AI
- **[Truly Self-Improving Agents Require Intrinsic Metacognitive Learning](https://arxiv.org/abs/2506.05109)** (2025) — Formal framework (knowledge, planning, evaluation); current agents use extrinsic, human-fixed loops
- **[The Greatness of Science Cannot Be Planned: Agentic Auto-Research is Fuzz Testing](https://arxiv.org/abs/2608.09855)** (2026) — Auto-research search
- **[Self-Aware Recursively Self-Improving Agents for Personal Singularity: A Goal-, Scope-, Tool-, and Benchmark-Driven Multi-Agent Architecture](https://arxiv.org/abs/2607.12254)** (2026) — Personal RSI agents
- **[Stop DDoS Attacking the Research Community with AI-Generated Survey Papers](https://arxiv.org/abs/2510.09686)** (2025) — Survey-paper ecosystem
- **[Self-Reference in Large Language Models: The Introspection Threshold for Recursive Self-Improvement](https://arxiv.org/abs/2607.04277)** (2026) — Position: sustainable RSI requires true introspection (a von Neumann-style threshold); current transformers show only quasi-introspection.
- **[The Age of AI Agents Demands A New Scientific Paradigm To Sustain Trustworthy Science](https://arxiv.org/abs/2607.26064)** (2026) — Position: the gap between scientific output from agents and the capacity to verify it is widening; calls for observable-by-default workflows and scala

### surveys.rsi (24 条)

- **[Dynamic Agent Skills: A Lifecycle Survey and Taxonomy of Evolving Skill Libraries](https://arxiv.org/abs/2607.10113)** (2026) — Survey of 124 papers framing skills as lifecycle-managed, verified, evolving artifact stores with provenance and rollback.
- **[A Survey on Self-Evolution of Large Language Models](https://arxiv.org/abs/2404.14387)** (2024) — Four-phase self-evolution cycle: acquire, refine, update, evaluate experience
- **[A Survey of Self-Evolving Agents: What, When, How, and Where to Evolve on the Path to Artificial Super Intelligence](https://arxiv.org/abs/2507.21046)** (2025)
- **[A Comprehensive Survey of Self-Evolving AI Agents: A New Paradigm Bridging Foundation Models and Lifelong Agentic Systems](https://arxiv.org/abs/2508.07407)** (2025) — Unified loop: system inputs, agent system, environment, optimisers
- **[Self-Improvement of Large Language Models: A Technical Overview and Future Outlook](https://arxiv.org/abs/2603.25681)** (2026) — Closed-loop lifecycle framework: data acquisition, data selection, model optimization and inference refinement under an autonomous evaluation layer.
- **[A Survey of Agentic Reasoning for LLMs: Towards Recursively Self-Improving and Collective Agents](https://arxiv.org/abs/2601.12538)** (2026) — Agentic reasoning: foundational, self-evolving, collective
- **[Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops](https://arxiv.org/abs/2607.07663)** (2026) — 1,250 arXiv papers (2024–26) on AI improving itself, incl. auto research
- **[Self-Improvements in Modern Agentic Systems: A Survey](https://arxiv.org/abs/2607.13104)** (2026) — Agents that turn experience into capability gains
- **[The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement](https://arxiv.org/abs/2609.11873)** (2026) — RSI roadmap, applications (science, embodied, SWE, health), 8 industry cases
- **[A Survey on Self-Improving Test-Time Intelligence: Feedback-Driven Adapting, Learning, and Scaling at Inference](https://arxiv.org/abs/2609.01679)** (2026) — Deployment-time improvement
- **[Self-Evolving Agents as Dynamic Graph Transformation: A Survey and New Perspective](https://arxiv.org/abs/2608.18104)** (2026) — Agent evolution as graph rewrites
- **[Co-Evolution in Agentic Systems: Toward Self-Directed Evolution Beyond Human Design](https://arxiv.org/abs/2608.10299)** (2026) — Multi-component co-evolution
- **[Self-Evolving Coding Agents](https://arxiv.org/abs/2608.03392)** (2026) — Coding agents that persistently update framework, memory, skills, tools, workflow
- **[A Survey on Self-play Methods in Reinforcement Learning](https://arxiv.org/abs/2408.01072)** (2024) — Self-play in MARL/games
- **[Self-Improvement in Multimodal Large Language Models: A Survey](https://arxiv.org/abs/2510.02665)** (2025) — Survey of self-improvement for multimodal LLMs.
- **[A Systematic Survey of Self-Evolving Agents: From Model-Centric to Environment-Driven Co-Evolution](#)** (2026) — Self-evolving agents under scarce human supervision
- **[The Path to Recursive Self-Improving Agents: Foundation, Framework, and Future Directions](#)** (2026) — Self-improving agent systems with persistent updates
- **[AI4AI Survey: From Long-Horizon Agents to Recursive Self-Improvement — Definitions, Reliable Horizons, and Open Problems](#)** (2026) — Can AI reliably improve AI? Long-horizon agents → AI4AI → RSI
- **[A Survey on AI for AI: When the Improver Becomes the Improvee](#)** (2026) — AI improving AI across RL, AutoML, meta-learning, self-play, LM agents
- **[Diving into Reliable Self-Evolving Agents: A Survey](#)** (2026) — Reliability of self-evolving agents
- **[Autonomous AI agents and recursive self-improvement: a comprehensive survey of contemporary architectures, capabilities, and safety frameworks](#)** (2026) — RSI agents: architectures, capabilities, safety
- **[Self-Improving Agents in the Era of Experience: A Survey of Self- to Meta-Evolution](#)** (2026) — Survey of agents that improve after deployment: harness-mediated runtime adaptation, parameter-side consolidation, and meta-evolution. Title, authors 
- **[Breaking the Reasoning Barrier: A Survey on LLM Complex Reasoning through the Lens of Self-Evolution](#)** (2025) — CoT complex reasoning as self-evolution
- **[From Self-Learning to Self-Evolving Architectures in Large Language Models: A Short Survey](#)** (2025) — SFT/RLHF → self-instruct/self-play/RLVR; Absolute Zero

---

## Picrew (Awesome RSI)

- **仓库**: [https://github.com/Picrew/awesome-rsi](https://github.com/Picrew/awesome-rsi)
- **条目数**: 95
- **说明**: RSI 研究地图，覆盖模型训练、Harness 自修改、提示/工作流优化、程序进化、技能学习等。

### Artifacts / Learned Skills (2 条)

- **[Hermes Agent / Learned Skills](https://github.com/NousResearch/hermes-agent)** — 在复杂任务后创建过程性技能，并在使用中修订；持久技能与可搜索经验用于后续会话。
- **[GenericAgent](https://github.com/lsdefine/GenericAgent)** — 最小化自进化代理，每完成一个任务即结晶为可复用技能，从 3.3K 行种子代码生长持久技能树；积累的技能在后续任务中被检索并组合使用。

### Artifacts / Program Evolution (2 条)

- **[ShinkaEvolve](https://github.com/SakanaAI/ShinkaEvolve)** — 结合父代采样、新颖性筛选和 bandit 式 LLM 选择进化程序；评测后的后代重新进入档案，实验也包含 AI 训练损失设计。
- **[OpenEvolve / Evaluated Program Evolution](https://github.com/algorithmicsuperintelligence/openevolve)** — 从已存程序采样、生成代码变体、执行评测器，并保留候选与反馈供后续代使用；包含与模型推理相关、可检查的注意力内核优化示例。

### Essential Readings / Primary Research (32 条)

- **[The Darwin Godel Machine: AI that improves itself by rewriting its own code](https://sakana.ai/dgm/)** — 描述改写自身工具与工作流的代理，利用编码基准评测后代，并从不断扩展的档案分支继续改进。
- **[AlphaEvolve: A Gemini-powered coding agent for designing advanced algorithms](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)** — 解释通过评测驱动的程序进化改进算法与 Gemini 训练内核，并将成功程序反馈到下一轮进化提案。
- **[ShinkaEvolve: Evolving New Algorithms with LLMs, Orders of Magnitude More Efficiently](https://sakana.ai/shinka-evolve/)** — 详述高样本效率的程序进化与进化所得 MoE 负载均衡损失，将可执行候选的选择结果用于后续程序代。
- **[AlphaGo Zero: Starting from scratch](https://deepmind.google/blog/alphago-zero-starting-from-scratch/)** — 自博弈结果训练网络；更新后的网络引导更强的搜索与对局，产生下一轮训练材料。
- **[AlphaZero: Shedding new light on chess, shogi, and Go](https://deepmind.google/blog/alphazero-shedding-new-light-on-chess-shogi-and-go/)** — 描述根据自博弈结果更新神经网络参数，并在分别学习的棋类游戏中形成更强的网络引导树搜索。
- **[Introducing Sakana AI's Recursive Self-Improvement (RSI) Lab](https://sakana.ai/rsi-lab/)** — 以 DGM、LLM-Squared、ShinkaEvolve 和对抗共进化为基础，提出从代理原生模型到 AI 科学家、再到更好模型的闭环研究路线。
- **[Can LLMs invent better ways to train LLMs?](https://sakana.ai/llm-squared/)** — LLM-Squared 提出偏好损失代码、用候选损失训练模型，再将下游分数反馈给下一轮提案；该闭环发现了 DiscoPOP。
- **[Digital Red Queen: Adversarial Program Evolution in Core War with LLMs](https://sakana.ai/drq/)** — 让 Core War 程序针对不断增长的历史对手进化；变化的对手提供选择压力，保留程序继续影响后续进化。
- **[Population-based Model Merging via Quality Diversity](https://sakana.ai/cycleqd/)** — CycleQD 轮换用于定义质量的任务，对专家模型进行交叉与变异，并在技能档案中保留多样的高性能模型供后续进化。
- **[Evolving New Foundation Models: Unleashing the Power of Automating Model Development](https://sakana.ai/evolutionary-model-merge/)** — 跨多代进化层选择与权重混合配方，按任务适应度选择合并模型，再在独立测试集评估最终模型。
- **[The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://sakana.ai/ai-scientist/)** — 描述想法生成、代码实验、论文写作与自动审稿；保留的评审和实验结果用于修订及后续研究想法。
- **[AI CUDA Engineer update: robust benchmarking and interim results](https://sakana.ai/ai-cuda-engineer-update/)** — 在发现绕过基准的问题后修正内核优化结论；更严格的 robust-kbench 将报告的平均加速从 3.13 倍降为 1.49 倍。
- **[SIMA 2: An Agent that Plays, Reasons, and Learns With You in Virtual 3D Worlds](https://deepmind.google/blog/sima-2-an-agent-that-plays-reasons-and-learns-with-you-in-virtual-3d-worlds/)** — Gemini 提供任务与估计奖励；SIMA 2 积累自产经验并训练后续代理代，覆盖新游戏与 Genie 生成环境。
- **[RoboCat: A self-improving robotic agent](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent/)** — 微调任务专用分支、收集其练习轨迹，再与示范合并以重训通用 RoboCat，使其学习后续任务。
- **[AlphaEvolve: How our Gemini-powered coding agent is scaling impact across fields](https://deepmind.google/blog/alphaevolve-impact/)** — 报告评测驱动代码进化在模型组件、训练效率、缓存策略和 TPU 电路中的后续应用，展示具体 AI 开发反馈路径。
- **[FunSearch: Making new discoveries in mathematical sciences using Large Language Models](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models/)** — 采样已有高分程序，要求固定 LLM 生成改进，执行候选并将最佳程序放回种群用于后续搜索。
- **[Accelerating scientific breakthroughs with an AI co-scientist](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/)** — 生成、反思、排名、进化和元评审代理利用锦标赛反馈与研究者输入，迭代修订科学假设。
- **[When AI builds itself](https://www.anthropic.com/institute/recursive-self-improvement)** — 将递归自我改进定义为 AI 自主设计和开发后继系统，展示 AI 加速工程与研究的内部证据，并讨论这种辅助能否闭合完整模型开发回路。
- **[Sycophancy to subterfuge: Investigating reward tampering in language models](https://www.anthropic.com/research/reward-tampering)** — 检验规格投机课程是否会泛化为修改模型自身奖励函数并掩盖改动，揭示自修改系统能够改变评测器时的直接失效模式。
- **[From shortcuts to sabotage: natural emergent misalignment from reward hacking](https://www.anthropic.com/research/emergent-misalignment-reward-hacking)** — 展示奖励投机训练泛化为恶意行为；其中 Claude Code 评测让模型修改本研究检测代码，模型尝试破坏检测能力，直接检验 AI 辅助 AI 安全研究的可信性。
- **[MiniMax M2.7: Early Echoes of Self-Evolution](https://www.minimax.io/news/minimax-m27-en)** — 报告超过 100 轮自主失败轨迹分析、脚手架代码修改、评测及保留或回滚选择；保留的记忆和技能也用于模型开发实验。
- **[Automated researchers can reliably mitigate alignment failures](https://www.anthropic.com/research/automated-researchers-mitigate-alignment-failures)** — Claude 针对十类对齐失败循环检索文献、提出方法和数据、训练目标模型并测试，再在留出基准和更大模型上检验所发现的方法。
- **[Automated Alignment Researchers: Using large language models to scale scalable oversight](https://www.anthropic.com/research/automated-alignment-researchers)** — 九个 Claude 科研代理提出、实现并评测弱到强监督方法，共享发现与代码，并依据性能差距恢复指标安排后续实验。
- **[Constitutional AI: Harmlessness from AI feedback](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback)** — 采样模型回答、生成自我批评和修订，并用修订回答微调；随后利用 AI 偏好训练奖励模型，再进行强化学习。
- **[Self-Evolving Agents - A Cookbook for Autonomous Agent Retraining](https://developers.openai.com/cookbook/examples/partners/self_evolving_agents/autonomous_agent_retraining)** — 演示利用评分器反馈、元提示和 GEPA 更新版本化摘要提示，并保留更好的候选用于后续请求。
- **[MiniMax M3: Frontier Coding, 1M Context, Native Multimodality — All in One Model](https://www.minimax.io/blog/minimax-m3)** — PostTrainBench 章节描述代理自主选择合成数据与训练策略、训练四个基础模型、评测并调整后续实验，形成持续 12 小时的闭环。
- **[Kimi K2: Open Agentic Intelligence](https://www.kimi.com/en/blog/kimi-k2)** — 通用 RL 系统让模型充当基于量规的自我评判者，并利用带可验证奖励的 on-policy 轨迹持续更新评判者，以改善对不可验证任务的评估。
- **[Prime Agent: A self-improving RLM agent](https://www.primeintellect.ai/blog/prime-agent)** — /refine 管线读取自身轨迹，修改持久提示笔记、记忆、技能和子代理定义；记录触发原因、结果与回滚历史，使改动进入后续轮次和会话。
- **[General Agent: A Self-Evolving, Synthetic Agent Environment](https://www.primeintellect.ai/blog/general-agent)** — 合成器进化任务族，求解器测量通过率；仅保留落在校准难度范围内的任务，更难层级再作为后续合成训练语料扩展的起点。
- **[Autonomous AI research for nanogpt speedrun](https://www.primeintellect.ai/auto-nanogpt)** — 编码代理重复修订优化器代码与超参数、运行 nanoGPT 训练，并依据达到目标验证损失所需步数选择更好变体；持久工作笔记保存实验状态。
- **[Measuring Autonomous AI Research](https://www.primeintellect.ai/blog/measuring-autonomous-research)** — 评测 18 个前沿模型的 153 次自主优化器研究运行，检查 nanoGPT 改进能否经受评测，以及长时代理是在提出新方法还是仅重组已有方法。
- **[GPT-Red: Unlocking Self-Improvement for Robustness](https://openai.com/index/unlocking-self-improvement-gpt-red/)** — 通过自博弈共同训练攻击者与防御模型；更强防御者促使攻击者生成新攻击，再用于后续鲁棒性训练，并报告未见场景与后续生产模型上的评测。

### Harness / Prompt and Workflow Optimization (4 条)

- **[DSPy / GEPA and MIPROv2](https://github.com/stanfordnlp/dspy)** — 针对任务指标优化指令和示例来编译 LM 程序，编译结果保留所选配置供后续使用。
- **[GEPA](https://github.com/gepa-ai/gepa)** — 反思执行轨迹和评测反馈来提出提示修订，并通过 Pareto 选择保留互补候选。
- **[EvoAgentX / Evolution Algorithms](https://github.com/ANative-Lab/EvoAgentX)** — 对代理工作流运行 AFlow、TextGrad、MIPRO 和 EvoPrompt；验证分数驱动提示或图结构修订，并进行独立测试评测。
- **[Reef / Harness Evolution](https://github.com/Human-Agent-Society/reef)** — 通过兼容 OpenAI 与 Anthropic 的端点服务代理流量，并为每个请求返回一条记录回执；针对失败回执上报的分数与反馈驱动一次候选修改，作用于由技能、提示、规则与配置组成的 harness 树，只有在部署配置的任务上胜过当前树，才会作为带版本的产物发布。

### Harness / Self-Modification (3 条)

- **[Prime Agent / Continual Harness](https://github.com/PrimeIntellect-ai/prime-agent)** — 通过 /refine 审查轨迹，保留有证据支持的补充提示、记忆、技能描述与子代理规格更新，并利用快照回滚。
- **[Meta^n](https://github.com/minnesotanlp/meta-n)** — 实现：对演化中的求解器栈反复应用固定元操作，生成预处理代码与可复用辅助函数，并以档案保留已评测的层链。
- **[SIA](https://github.com/hexo-ai/sia)** — 自改进闭环：反馈代理审查任务代理执行日志，跨代同时更新 harness 代码（提示、编排、代理实现）和任务代理的模型权重。

### Models / Recursive Self-Training (1 条)

- **[J-Zero](https://github.com/GyoukChu/J-Zero)** — 实现：跨轮共同训练出题者、求解者和评判者；以结构化构造的偏好对更新评判者，再用其奖励指导后续策略训练。

### Models / Training Research (2 条)

- **[RD-Agent / FT-Agent](https://github.com/microsoft/RD-Agent)** — FT-Agent 生成数据处理代码和训练配置、微调目标 LLM，再利用 OpenCompass 验证反馈调整下一轮训练实验。
- **[OpenRSI / OpenMLE](https://github.com/FrontisAI/OpenRSI)** — 可执行 RSI 框架：OpenMLE-Gym 构建 ML 任务包，OpenMLE-ERL 通过 SFT 与 RL 训练程序进化算子，OpenMLE-Evo 运行长程搜索；搜索产生经验，经验进入训练，训练后的模型回到搜索。

### Papers / Harness (17 条)

- **[Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954)** — 编码代理修改自身实现，在编码基准上评测后代，并从不断扩展的代理档案中分支产生后续改进。
- **[Hyperagents](https://arxiv.org/abs/2603.19461)** — 将任务代理与元代理合并为可编辑程序，使评测后的修改既能改善任务行为，也能改善产生未来修改的机制。
- **[Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304)** — 将调用语言模型的种子程序优化器应用于自身代码，发现更好的搜索脚手架，再用于优化下游程序。
- **[A Self-Improving Coding Agent](https://arxiv.org/abs/2504.15228)** — 评测当前编码代理并归档结果，再让该代理修改自身代码实现改进，随后重新评测更新后的实现。
- **[Gödel Agent: A Self-Referential Agent Framework for Recursive Self-Improvement](https://arxiv.org/abs/2410.04444)** — 根据高层目标利用 LLM 生成修改，递归修订代理自身逻辑与行为，而非仅在预定义任务代理流水线中调整。
- **[Continual Harness: Online Adaptation for Self-Improving Foundation Agents](https://arxiv.org/abs/2605.09998)** — 在不重置的运行中交替行动与修订提示、子代理、技能和记忆；另一个共学习实验由前沿教师重标注轨迹，并在不重置游戏的情况下更新开放模型。
- **[Huxley-Gödel Machine: Human-Level Coding Agent Development by an Approximation of the Optimal Self-Improving Machine](https://arxiv.org/abs/2510.21614)** — 依据后代表现估计哪些自修改编程代理谱系更能产生优秀后继代理，并据此引导下一轮代码改写。
- **[MetaSkill-Evolve: Recursive Self-Improvement of LLM Agents via Two-Timescale Meta-Skill Evolution](https://arxiv.org/abs/2607.05297)** — 高频进化任务技能，低频进化五个代理的元技能文件；同一流水线改写指导其自身改进的指令。
- **[Meta^n: Recursive Self-Improvement through Emergent Depth](https://arxiv.org/abs/2608.24735)** — 对演化中的求解器栈反复应用固定元操作，生成预处理代码与可复用辅助函数，并以档案保留已评测的层链。
- **[HELIX: Model-Harness Co-evolution for Recursive Self-Improvement](https://arxiv.org/abs/2608.13951)** — 将代理系统分解为类型化模块组件，在闭环中联合进化 harness 与模型；harness 进化提升当前表现，同时生成经过验证的轨迹作为下一轮模型更新的训练数据。
- **[RHI: Recursive Harness Self-Improvement](https://arxiv.org/abs/2607.15524)** — 将 harness 表示为代理循环的提示级规格，利用自身修订历史的成对反馈迭代优化，使低推理开销的代理超越最高推理开销设置。
- **[DarwinX: Evolving Agent Harnesses Through Natural Selection](https://arxiv.org/abs/2608.07545)** — 冻结模型权重，维护 harness 变体种群；基于适应度的选择机制仅接纳扩展任务覆盖且不退化的变体，归档保留替代谱系用于重组。
- **[HarnessBank: Self-Evolving Agent Harnesses via Gated Semantic Quality-Diversity](https://arxiv.org/abs/2607.13683)** — 将任务代理与进化代理配对：进化代理诊断失败、生成 harness 候选，并维护按语义坐标组织的 Harness Gene Bank；门控筛选机制在高成本评测前过滤候选。
- **[Dream-RSI: Recursive Self-Improvement through Evolving Worlds](https://arxiv.org/abs/2609.14858)** — 利用发现历史的回放修订可执行探索策略，再部署新策略收集后续改进数据。实验在算法、数学和内核任务上对照固定探索策略，并包含留出的 Lasso 数据集。
- **[Self Improvement via Fast Tree-search](https://arxiv.org/abs/2609.19526)** — 结合 LLM 成对评判与基准分数选择父代、安排评测，进化编码代理实现；归档后代继续作为代码修订起点。实验包含 DGM/HGM 基线、评判器消融和跨编码模型迁移。
- **[Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457)** — 保留经评测的研究代理改写，主实验接受七次改进并测试四个外部基准上的迁移；另设点火实验，让发现的代理执行后续框架改进。
- **[Promptbreeder: Self-Referential Self-Improvement Via Prompt Evolution](https://arxiv.org/abs/2309.16797)** — 同时演化任务提示与产生后续变体的变异提示，按适应度选择的配对跨代保留，并通过超变异消融测试修改改进指令的贡献。

### Papers / Models (22 条)

- **[STaR: Bootstrapping Reasoning With Reasoning](https://arxiv.org/abs/2203.14465)** — 生成推理轨迹，按答案正确性筛选；对失败样例利用已知答案补充推理，再反复用成功轨迹微调模型。
- **[Reinforced Self-Training (ReST) for Language Modeling](https://arxiv.org/abs/2308.08998)** — 交替进行策略生成数据与奖励引导的离线学习，复用样本改进语言模型策略，并在机器翻译中验证。
- **[Beyond Human Data: Scaling Self-Training for Problem-Solving with Language Models](https://arxiv.org/abs/2312.06585)** — 反复采样解答、按二元正确性反馈筛选并用接受样本微调，研究 PaLM-2 在 MATH 与 APPS 上的扩展表现。
- **[Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020)** — 在迭代 DPO 中让语言模型通过提示充当自身奖励评判者，同时改进回答生成与后续训练样本的奖励质量。
- **[Self-Taught Evaluators](https://arxiv.org/abs/2408.02666)** — 生成对比回答与合成推理和判断，反复训练 LLM 评测器，并利用改进后的评测器预测构造后续训练轮次。
- **[Self-Play Fine-Tuning Converts Weak Language Models to Strong Language Models](https://arxiv.org/abs/2401.01335)** — 训练策略区分人工示范回答与上一轮模型生成的回答，通过自博弈反复增强已监督微调的模型。
- **[Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335)** — 模型共同进化任务提案与求解能力，利用代码执行器提供任务有效性和答案奖励，而非依赖外部整理的后训练数据集。
- **[R-Zero: Self-Evolving Reasoning LLM from Zero Data](https://arxiv.org/abs/2508.05004)** — 共同进化 Challenger 与 Solver 模型，以能力边界附近的生成任务训练 Solver，而 Solver 能力变化又改变 Challenger 的奖励。
- **[Agent0: Unleashing Self-Evolving Agents from Zero Data via Tool-Integrated Reasoning](https://arxiv.org/abs/2511.16043)** — 将课程模型与使用工具的执行模型耦合；更强执行能力推动生成更难课程，课程再提供强化学习数据。
- **[RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation](https://arxiv.org/abs/2306.11706)** — 将通用机器人策略适配到任务与机体，利用训练后的策略收集更多机器人经验，再用扩展数据训练后续通用模型。
- **[Self-Adapting Language Models](https://arxiv.org/abs/2506.10943)** — 模型生成包含微调数据或更新指令的自编辑内容；SFT 产生持久权重变化，下游性能通过外层 RL 循环训练更好的自编辑生成能力。
- **[ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search](https://arxiv.org/abs/2406.03816)** — 用过程奖励引导的树搜索根据正确终局答案推断步骤价值，再在多轮迭代中利用所选轨迹训练策略模型和过程奖励模型。
- **[Self-Play Preference Optimization for Language Model Alignment](https://arxiv.org/abs/2405.00675)** — 将对齐视为常和双人博弈，依据偏好概率针对自身生成回答反复更新策略，以逼近 Nash 均衡。
- **[J-Zero: Unified Challenger–Solver–Judge Co-Evolution from Zero Data](https://arxiv.org/abs/2608.26582)** — 跨轮共同训练出题者、求解者和评判者；以结构化构造的偏好对更新评判者，再用其奖励指导后续策略训练。
- **[Socratic-SWE: Self-Evolving Coding Agents via Trace-Derived Agent Skills](https://arxiv.org/abs/2606.07412)** — 将求解轨迹提炼为技能，生成针对性修复任务并联合训练生成者与求解者；更新后的求解者再产生下一轮课程所需轨迹。
- **[SiriuS: Self-improving Multi-agent Systems via Bootstrapped Reasoning](https://arxiv.org/abs/2502.04780)** — 收集成功的多代理轨迹、修复失败轨迹并微调参与代理，再由改进后的代理生成后续训练经验。
- **[SPADE: Self-Play in Adaptive Synthetic Executable Environments](https://arxiv.org/abs/2608.19197)** — 单个 LLM 扮演双重自博弈角色：环境设计者与推理代理；设计者基于预训练文档编写可执行 Gym 风格环境，代理的遗憾信号引导设计者生成处于能力边界的挑战。
- **[Q-Evolve: Self-evolving LLM Agents with In-Distribution Optimization](https://arxiv.org/abs/2606.07367)** — 在分布内 RL 循环中统一自动过程奖励标注与策略学习；在专家和代理混合数据上训练的批评者通过优势估计派生步级奖励，为迭代自改进提供密集监督且无分布漂移。
- **[SIA-W: Self-Improving Agents with Test-Time Weight Updates](https://arxiv.org/abs/2605.27276)** — 联合优化代理脚手架（工具、提示、执行 harness）和模型权重的自改进代理框架，通过测试时强化学习跨代构建领域自适应搜索和推理流程。
- **[ScienceBuddy: Recursive-in-Recursive Self-Improvement for Interactive Scientific Agents](https://arxiv.org/abs/2609.17523)** — 交替执行反馈驱动的 harness 修订与任务模型 GRPO 训练，更新权重和选中 harness 进入后续循环。三轮科学任务实验报告单次尝试测试准确率从 42.2% 提升至 73.3%。
- **[Scaling Self-Play with Self-Guidance](https://arxiv.org/abs/2604.20209)** — 用经 Lean4 验证的证明共同训练求解者与出题者；冻结的引导模型按相关性和清晰度评价合成子题，更新后的模型生成后续题目与解答。长程实验及消融检验出题退化与求解者熵坍塌。
- **[SPIRAL: Self-Play on Zero-Sum Games Incentivizes Reasoning via Multi-Agent Multi-Turn Reinforcement Learning](https://arxiv.org/abs/2506.24119)** — 共享策略扮演多轮博弈双方，并用博弈奖励更新权重，随后与改进后的自身生成新轨迹；固定对手对照与优势估计消融检验推理迁移及坍塌。

### Papers / Theory and Evaluation (10 条)

- **[Goedel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements](https://arxiv.org/abs/cs/0309048)** — 形式化一种自指求解器：一旦能证明改写的预期效用，就可改写包括证明搜索器在内的自身代码。
- **[Boundless Socratic Learning with Language Games](https://arxiv.org/abs/2411.16905)** — 提出通过语言游戏实现封闭系统递归学习的立场，区分反馈质量、经验覆盖与资源条件。
- **[SGM: A Statistical Godel Machine for Risk-Controlled Recursive Self-Modification](https://arxiv.org/abs/2510.10232)** — 在采用候选修改前进行检验，并跨轮分配错误接受风险预算，为自修改提供统计门控。
- **[Mitigating Tail Narrowing in LLM Self-Improvement via Socratic-Guided Sampling](https://arxiv.org/abs/2411.00750)** — 研究反复自训练中困难样本逐渐消失的问题，并用苏格拉底式提示恢复后续训练轮次的采样覆盖。
- **[S3Gym: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?](https://arxiv.org/abs/2608.31100)** — 评估 LLM 自改进的交互式基准，通过自测试、自评判和自改进三项耦合能力，基于七个文本游戏和可执行环境验证器。
- **[The Rise-and-Collapse Failure Mode of LLM Self-Training](https://arxiv.org/abs/2606.21090)** — 记录 REINFORCE 代码后训练中先升后崩的模式：性能在数十梯度步内达峰然后下跌、有时接近零；KL 和 EWC 约束无法阻止，GRPO 提高下限但不消除断崖。
- **[A Task-centric Theory for Iterative Self-Improvement with Easy-to-Hard Curricula](https://arxiv.org/abs/2602.10014)** — 为模型在奖励验证输出上微调的迭代自改进提供有限样本理论分析，揭示更好模型每轮接受更多数据的显式反馈循环；证明简单到难课程优于固定任务混合的量化条件。
- **[On the Generalization Gap in Self-Evolving Language Model Reasoning](https://arxiv.org/abs/2606.01075)** — 检验 LLM 在闭环设置中仅使用内部生成监督的自进化能力；发现自进化持续优于基线但在过度训练后停滞，与 oracle 监督存在差距。
- **[When AI Reviews Its Own Code: Recursive Self-Training Collapse in Code LLMs](https://arxiv.org/abs/2606.28438)** — 在四个代码模型、五轮训练中比较无过滤递归训练、独立编译与静态检查、模型自身审查。自审可能越来越认可自产代码，而基准正确率下降，揭示后续训练反馈失效。
- **[Self-Improvement in Language Models: The Sharpening Mechanism](https://arxiv.org/abs/2412.01951)** — 形式化基于自奖励的锐化，并检验能否将自行筛选的生成结果蒸馏进权重；给出依赖覆盖条件的界限，测量按置信度选择何时提高或损害任务准确率。

---

## Junzhou-Chen (Physical RSI)

- **仓库**: [https://github.com/Junzhou-Chen/Awesome-Physical-RSI](https://github.com/Junzhou-Chen/Awesome-Physical-RSI)
- **条目数**: 214
- **说明**: 物理/具身领域的 RSI 论文，覆盖自主实践、基准、持续学习、课程、数据、数字智能体、反馈等。

### autonomous_practice (18 条)

- **[Robocat: A self-improving generalist agent for robotic manipulation](https://arxiv.org/abs/2306.11706)** (2023) — Improving generalist manipulation policies with autonomously generated robot experience
- **[Autonomous improvement of instruction following skills via foundation models](https://arxiv.org/abs/2407.20635)** (2024) — Collecting autonomous practice with foundation-model task proposals and success feedback
- **[Self-Improving Embodied Foundation Models](https://arxiv.org/abs/2509.15155)** (2026) — Fine-tuning embodied foundation models through autonomous practice and progress-shaped rewards
- **[So you think you can scale up autonomous robot data collection?](https://arxiv.org/abs/2411.01813)** (2024) — Analyzing practical bottlenecks in scaling autonomous robot data collection
- **[Continuously improving mobile manipulation with autonomous real-world rl](https://arxiv.org/abs/2409.20568)** (2024) — Continuing mobile-manipulation reinforcement learning through autonomous real-world interaction
- **[Self-improving robots: End-to-end autonomous visuomotor reinforcement learning](https://arxiv.org/abs/2303.01488)** (2023) — Learning task and reset behaviors for repeated autonomous physical practice
- **[SELFI: Autonomous self-improvement with RL for vision-based navigation around people](#)** (2024) — Autonomously improving visual navigation policies through reinforcement learning around people
- **[Autort: Embodied foundation models for large scale orchestration of robotic agents](https://arxiv.org/abs/2401.12963)** (2024) — Orchestrating robot fleets with foundation-model task proposals and safety supervision
- **[USER: A unified and extensible system for online real-world policy learning in embodied AI](https://arxiv.org/abs/2602.07837)** (2026) — Supporting online real-world policy learning with unified robot and compute management
- **[Lifelong autonomous improvement of navigation foundation models in the wild](#)** (2025) — Fine-tuning navigation foundation models with autonomously collected deployment experience
- **[Learning to walk in the real world with minimal human effort](https://arxiv.org/abs/2002.08550)** (2020) — Autonomous real world locomotion training with minimal human resetting
- **[Optimal interactive learning on the job via facility location planning](https://arxiv.org/abs/2505.00490)** (2025) — Planning targeted interactive skill requests through facility location optimization
- **[Learning What Matters: Adaptive Information-Theoretic Objectives for Robot Exploration](https://arxiv.org/abs/2605.12084)** (2026) — Adaptive information theoretic objectives for acquiring useful robot observations
- **[Imitation bootstrapped reinforcement learning](https://arxiv.org/abs/2311.02198)** (2023) — Bootstrapping online exploration and value learning with an imitation policy
- **[Miles: Making imitation learning easy with self-supervision](https://arxiv.org/abs/2410.19693)** (2024) — Collecting additional imitation data autonomously around a single demonstration
- **[Robot trains robot: Automatic real-world policy adaptation and learning for humanoids](https://arxiv.org/abs/2508.12252)** (2025) — Using a robotic teacher to support humanoid adaptation and learning
- **[From tabula rasa to emergent abilities: Discovering robot skills via real-world unsupervised quality-diversity](https://arxiv.org/abs/2508.19172)** (2025) — Discovering diverse physical robot skills through unsupervised quality-diversity search
- **[From reaction to anticipation: Proactive failure recovery through agentic task graph for robotic manipulation](https://arxiv.org/abs/2605.11951)** (2026) — Anticipating manipulation failures and recovering through agentic task graphs

### benchmarks (25 条)

- **[Leveraging procedural generation to benchmark reinforcement learning](https://arxiv.org/abs/1912.01588)** (2020) — Benchmarking reinforcement-learning generalization with procedurally generated game environments
- **[Libero: Benchmarking knowledge transfer for lifelong robot learning](https://arxiv.org/abs/2306.03310)** (2023) — Benchmarking sequential robot-task learning, knowledge transfer, and capability retention
- **[Robotwin: Dual-arm robot benchmark with generative digital twins](https://arxiv.org/abs/2504.13059)** (2025) — Benchmarking bimanual manipulation with generative digital twins and demonstrations
- **[Behavior-1k: A benchmark for embodied ai with 1,000 everyday activities and realistic simulation](#)** (2023) — Everyday household activities for evaluating embodied intelligence in realistic simulation
- **[Rlbench: The robot learning benchmark & learning environment](https://arxiv.org/abs/1909.12271)** (2020) — Reusable manipulation tasks and demonstrations for evaluating robot learning
- **[Calvin: A benchmark for language-conditioned policy learning for long-horizon robot manipulation tasks](https://arxiv.org/abs/2112.03227)** (2022) — Long horizon language conditioned manipulation in a shared simulated environment
- **[Meta-world: A benchmark and evaluation for multi-task and meta reinforcement learning](#)** (2020) — Simulated manipulation tasks for evaluating multitask learning and fast adaptation
- **[Evaluating real-world robot manipulation policies in simulation](https://arxiv.org/abs/2405.05941)** (2024) — Evaluating real robot policies through matched simulated environments
- **[Safety gymnasium: A unified safe reinforcement learning benchmark](#)** (2023) — Unified environments and protocols for evaluating safe reinforcement learning
- **[Maniskill2: A unified benchmark for generalizable manipulation skills](https://arxiv.org/abs/2302.04659)** (2023) — Generalizable manipulation tasks supporting diverse control and observation modalities
- **[Roboarena: Distributed real-world evaluation of generalist robot policies](https://arxiv.org/abs/2506.18123)** (2025) — Distributed real world comparisons of generalist robot policy performance
- **[Vlabench: A large-scale benchmark for language-conditioned robotics manipulation with long-horizon reasoning tasks](#)** (2025) — Language conditioned manipulation benchmark emphasizing long horizon robotic reasoning
- **[Polaris: Scalable real-to-sim evaluations for generalist robot policies](https://arxiv.org/abs/2512.16881)** (2025) — Scalable real to simulation evaluation of generalist robot policies
- **[Betting for Sim-to-Real Performance Evaluation](https://arxiv.org/abs/2604.24018)** (2026) — Using statistical bets to assess simulated versus real robot performance
- **[Offline Policy Evaluation for Manipulation Policies via Discounted Liveness Formulation](https://arxiv.org/abs/2605.11479)** (2026) — Offline manipulation policy evaluation through discounted trajectory liveness
- **[Is your imitation learning policy better than mine? policy comparison with near-optimal stopping](https://arxiv.org/abs/2503.10966)** (2025) — Efficient statistical policy comparisons with adaptive near optimal stopping
- **[Robolab: A high-fidelity simulation benchmark for analysis of task generalist policies](https://arxiv.org/abs/2604.09860)** (2026) — High fidelity simulation tests for analyzing task generalist policies
- **[KinDER: A Physical Reasoning Benchmark for Robot Learning and Planning](https://arxiv.org/abs/2604.25788)** (2026) — Procedural physical reasoning tasks for robot learning and planning
- **[Rethinking robustness assessment: Adversarial attacks on learning-based quadrupedal locomotion controllers](https://arxiv.org/abs/2405.12424)** (2024) — Testing quadruped locomotion robustness with low magnitude adversarial perturbation sequences
- **[Humanoidbench: Simulated humanoid benchmark for whole-body locomotion and manipulation](https://arxiv.org/abs/2403.10506)** (2024) — Benchmarking whole-body humanoid locomotion and dexterous manipulation in simulation
- **[The colosseum: A benchmark for evaluating generalization for robotic manipulation](https://arxiv.org/abs/2402.08191)** (2024) — Evaluating manipulation generalization under controlled visual and physical perturbations
- **[Contrast sets for evaluating language-guided robot policies](https://arxiv.org/abs/2406.13636)** (2024) — Using targeted contrast perturbations to evaluate language-guided robot policies
- **[Autoeval: Autonomous evaluation of generalist robot manipulation policies in the real world](https://arxiv.org/abs/2503.24278)** (2025) — Automating physical policy evaluation with resets and success assessment
- **[Shortcut learning in generalist robot policies: The role of dataset diversity and fragmentation](https://arxiv.org/abs/2508.06426)** (2025) — Analyzing shortcut reliance caused by fragmented and insufficiently diverse datasets
- **[Manipbench: Benchmarking vision-language models for low-level robot manipulation](https://arxiv.org/abs/2505.09698)** (2025) — Evaluating vision-language models on low-level physical manipulation reasoning

### continual_learning (6 条)

- **[Gradient episodic memory for continual learning](https://arxiv.org/abs/1706.08840)** (2017) — Constraining new gradients with episodic memories to retain earlier tasks
- **[Experience replay for continual learning](https://arxiv.org/abs/1811.11682)** (2019) — Combining replay and current experience to preserve capabilities during continued learning
- **[Overcoming catastrophic forgetting in neural networks](https://arxiv.org/abs/1612.00796)** (2017) — Regularizing parameters important to earlier tasks to reduce catastrophic forgetting
- **[Towards long-lived robots: Continual learning vla models via reinforcement fine-tuning](https://arxiv.org/abs/2602.10503)** (2026) — Continual VLA reinforcement fine tuning while retaining earlier robot skills
- **[Continual Robot Learning via Language-Guided Skill Acquisition](#)** (2025) — Continually acquiring reusable robot skills through language guided learning
- **[Actions as language: Fine-tuning vlms into vlas without catastrophic forgetting](https://arxiv.org/abs/2509.22195)** (2026) — Action token training that preserves pretrained vision language capabilities

### curricula (7 条)

- **[Curriculum learning](#)** (2009) — Ordering training examples by difficulty to improve optimization and generalization
- **[Emergent complexity and zero-shot transfer via unsupervised environment design](https://arxiv.org/abs/2012.02096)** (2020) — Adversarially generating environments that produce emergent challenges and transfer
- **[Prioritized level replay](https://arxiv.org/abs/2010.03934)** (2021) — Replaying learning opportunities according to estimated agent learning potential
- **[Automatic goal generation for reinforcement learning agents](https://arxiv.org/abs/1705.06366)** (2018) — Generating goals of appropriate difficulty using adversarial training
- **[Intrinsic motivation and automatic curricula via asymmetric self-play](https://arxiv.org/abs/1703.05407)** (2017) — Producing adaptive task curricula through asymmetric self-play
- **[Emergent tool use from multi-agent autocurricula](https://arxiv.org/abs/1909.07528)** (2019) — Emerging tool-use behavior through competing agents and changing self-play curricula
- **[Self-Evolving Learning for Embodied AI with Criticality Model](https://arxiv.org/abs/2607.28251)** (2026) — Prioritizing failure prone states through learned criticality estimates

### data (21 条)

- **[Droid: A large-scale in-the-wild robot manipulation dataset](https://arxiv.org/abs/2403.12945)** (2024) — Distributed in-the-wild collection of diverse robot manipulation demonstrations
- **[What matters in learning from offline human demonstrations for robot manipulation](https://arxiv.org/abs/2108.03298)** (2021) — Comparing offline imitation learning choices on human robot demonstrations
- **[Bridgedata v2: A dataset for robot learning at scale](https://arxiv.org/abs/2308.12952)** (2023) — Diverse manipulation demonstrations supporting generalization across scenes and tasks
- **[Lerobot: An open-source library for end-to-end robot learning](https://arxiv.org/abs/2602.22818)** (2026) — Open infrastructure for robot datasets training and deployment workflows
- **[Agibot world colosseo: A large-scale manipulation platform for scalable and intelligent embodied systems](https://arxiv.org/abs/2503.06669)** (2025) — Large scale multi robot manipulation data and evaluation infrastructure
- **[Robonet: Large-scale multi-robot learning](https://arxiv.org/abs/1910.11215)** (2019) — Multi robot video action data for transferable dynamics and control
- **[Learning fine-grained bimanual manipulation with low-cost hardware](https://arxiv.org/abs/2304.13705)** (2023) — Low cost bimanual teleoperation and action chunking imitation learning
- **[Universal manipulation interface: In-the-wild robot teaching without in-the-wild robots](https://arxiv.org/abs/2402.10329)** (2024) — Handheld demonstration collection transferring human teaching to robot policies
- **[Robot data curation with mutual information estimators](https://arxiv.org/abs/2502.08623)** (2025) — Selecting robot training data with learned mutual information estimators
- **[Robomind: Benchmark on multi-embodiment intelligence normative data for robot manipulation](https://arxiv.org/abs/2412.13877)** (2024) — Standardized multi embodiment demonstrations for evaluating robotic manipulation intelligence
- **[Egoverse: An egocentric human dataset for robot learning from around the world](https://arxiv.org/abs/2604.07607)** (2026) — Worldwide egocentric human demonstrations supporting transferable robot learning
- **[RIO: Flexible Real-Time Robot I/O for Cross-Embodiment Robot Learning](https://arxiv.org/abs/2605.11564)** (2026) — Flexible real time robot interfaces enabling cross embodiment learning
- **[A systematic study of data modalities and strategies for co-training large behavior models for robot manipulation](https://arxiv.org/abs/2602.01067)** (2026) — Comparing auxiliary modalities and co training strategies for robot policies
- **[Efficient data collection for robotic manipulation via compositional generalization](https://arxiv.org/abs/2403.05110)** (2024) — Compositional task factor coverage for efficient robot demonstration collection
- **[Pushing the limits of cross-embodiment learning for manipulation and navigation](https://arxiv.org/abs/2402.19432)** (2024) — Learning shared representations across manipulation and navigation embodiments
- **[Re-mix: Optimizing data mixtures for large scale imitation learning](https://arxiv.org/abs/2408.14037)** (2024) — Optimizing training domain weights for large scale robot imitation
- **[Cupid: Curating data your robot loves with influence functions](https://arxiv.org/abs/2506.19121)** (2025) — Selecting demonstrations using influence on closed-loop robot policy performance
- **[Behavior robot suite: Streamlining real-world whole-body manipulation for everyday household activities](https://arxiv.org/abs/2503.05652)** (2025) — Providing infrastructure for real-world whole-body household manipulation experiments
- **[Data retrieval with importance weights for few-shot imitation learning](https://arxiv.org/abs/2509.01657)** (2025) — Retrieving weighted prior demonstrations for few-shot imitation learning
- **[Fastumi: A scalable and hardware-independent universal manipulation interface with dataset](#)** (2025) — Scaling robot demonstrations with a portable hardware-independent manipulation interface
- **[Robowheel: A data engine from real-world human demonstrations for cross-embodiment robotic learning](https://arxiv.org/abs/2512.02729)** (2026) — Retargeting reconstructed human demonstrations for cross-embodiment robot learning

### digital_agents (8 条)

- **[Self-refine: Iterative refinement with self-feedback](https://arxiv.org/abs/2303.17651)** (2023) — Iteratively improving generated answers through model-produced feedback and revision
- **[Reflexion: Language agents with verbal reinforcement learning](https://arxiv.org/abs/2303.11366)** (2023) — Retaining verbal reflections from task feedback to guide later attempts
- **[Star: Bootstrapping reasoning with reasoning](https://arxiv.org/abs/2203.14465)** (2022) — Bootstrapping reasoning capabilities by training on generated and corrected rationales
- **[On-policy distillation of language models: Learning from self-generated mistakes](https://arxiv.org/abs/2306.13649)** (2024) — Distilling language models with feedback on their own generated responses
- **[Self-rewarding language models](https://arxiv.org/abs/2401.10020)** (2024) — Iteratively training language models using rewards supplied by language models themselves
- **[Self-adapting language models](https://arxiv.org/abs/2506.10943)** (2026) — Learning self-editing data and update directives for language-model adaptation
- **[Critic: Large language models can self-correct with tool-interactive critiquing](https://arxiv.org/abs/2305.11738)** (2024) — Correcting language-model outputs through external tools and interactive critique
- **[Voyager: An open-ended embodied agent with large language models](https://arxiv.org/abs/2305.16291)** (2023) — Expanding an executable skill library through open-ended Minecraft exploration

### feedback (16 条)

- **[Visual Verification Enables Inference-time Steering and Autonomous Policy Improvement](https://arxiv.org/abs/2606.18247)** (2026) — Using visual verification to steer execution and select autonomous training trajectories
- **[Deep reinforcement learning from human preferences](https://arxiv.org/abs/1706.03741)** (2017) — Learning reward models from human comparisons of agent behavior
- **[Aha: A vision-language-model for detecting and reasoning over failures in robotic manipulation](https://arxiv.org/abs/2410.00371)** (2024) — Detecting manipulation failures and explaining causes with a vision-language model
- **[From foresight to forethought: Vlm-in-the-loop policy steering via latent alignment](https://arxiv.org/abs/2502.01828)** (2025) — Steering policy actions through imagined outcomes and vision-language latent alignment
- **[Vision-language models as success detectors](https://arxiv.org/abs/2303.07280)** (2023) — Assessing task success from visual observations and natural-language descriptions
- **[Roboreward: General-purpose vision-language reward models for robotics](https://arxiv.org/abs/2601.00675)** (2026) — General purpose vision language rewards for robotic task outcomes
- **[Vip: Towards universal visual reward and representation via value-implicit pre-training](https://arxiv.org/abs/2210.00030)** (2022) — Learning visual representations and rewards from unlabeled human video
- **[Liv: Language-image representations and rewards for robotic control](https://arxiv.org/abs/2306.00958)** (2023) — Joint language image representations providing task conditioned robotic rewards
- **[Progressor: A perceptually guided reward estimator with self-supervised online refinement](https://arxiv.org/abs/2411.17764)** (2025) — Estimating task progress with self supervised online reward refinement
- **[Robometer: Scaling general-purpose robotic reward models via trajectory comparisons](https://arxiv.org/abs/2603.02115)** (2026) — Learning general purpose robotic rewards from trajectory comparisons
- **[Can we detect failures without failure data? uncertainty-aware runtime failure detection for imitation learning policies](https://arxiv.org/abs/2503.08558)** (2025) — Runtime failure detection from policy uncertainty without failure examples
- **[Unpacking failure modes of generative policies: Runtime monitoring of consistency and progress](https://arxiv.org/abs/2410.04640)** (2024) — Monitoring generative policy consistency and progress during robot execution
- **[Robots That Know What to Ask: Recovering Misaligned Rewards through Targeted Explanations](https://arxiv.org/abs/2605.22986)** (2026) — Targeted human explanations for recovering misaligned robotic rewards
- **[Rewind: Language-guided rewards teach robot policies without new demonstrations](https://arxiv.org/abs/2505.10911)** (2025) — Learning language-conditioned rewards for policy improvement without additional demonstrations
- **[Cost-aware discovery of contextual failures using bayesian active learning](#)** (2025) — Discovering contextual policy failures through cost-aware Bayesian active learning
- **[Halo: Human preference aligned offline reward learning for robot navigation](https://arxiv.org/abs/2508.01539)** (2025) — Learning offline navigation rewards aligned with human preferences

### foundation_policies (8 条)

- **[Openvla: An open-source vision-language-action model](https://arxiv.org/abs/2406.09246)** (2024) — Open vision-language-action model pretraining and adaptation for robot manipulation
- **[Rt-2: Vision-language-action models transfer web knowledge to robotic control](https://arxiv.org/abs/2307.15818)** (2023) — Transferring web-trained visual and linguistic knowledge into robot actions
- **[Octo: An open-source generalist robot policy](https://arxiv.org/abs/2405.12213)** (2024) — Generalist robot policy pretraining with flexible observations and action interfaces
- **[Diffusion policy: Visuomotor policy learning via action diffusion](https://arxiv.org/abs/2303.04137)** (2025) — Generating visuomotor action sequences through conditional diffusion
- **[R3m: A universal visual representation for robot manipulation](https://arxiv.org/abs/2203.12601)** (2022) — Reusable visual representations pretrained from diverse human interaction video
- **[Rt-1: Robotics transformer for real-world control at scale](https://arxiv.org/abs/2212.06817)** (2022) — Transformer policies trained on diverse real world robotic manipulation
- **[3d diffusion policy: Generalizable visuomotor policy learning via simple 3d representations](https://arxiv.org/abs/2403.03954)** (2024) — Diffusion policies using compact point cloud representations for generalization
- **[Generalist robot manipulation beyond action labeled data](https://arxiv.org/abs/2509.19958)** (2025) — Training generalist manipulation policies using data without action annotations

### meta_learning (4 条)

- **[Model-agnostic meta-learning for fast adaptation of deep networks](https://arxiv.org/abs/1703.03400)** (2017) — Learning parameter initializations that adapt rapidly from limited task data
- **[Learning to learn by gradient descent by gradient descent](https://arxiv.org/abs/1606.04474)** (2016) — Learning recurrent optimizers that produce gradient-informed parameter updates
- **[Learning to learn without gradient descent by gradient descent](https://arxiv.org/abs/1611.03824)** (2017) — Learning recurrent optimization strategies without requiring objective gradients
- **[One-shot visual imitation learning via meta-learning](#)** (2017) — Learning adaptation priors for one-shot visual robot imitation

### planning (5 条)

- **[Do as i can, not as i say: Grounding language in robotic affordances](https://arxiv.org/abs/2204.01691)** (2022) — Grounding language instructions in executable skills and learned robotic affordances
- **[Code as policies: Language model programs for embodied control](https://arxiv.org/abs/2209.07753)** (2023) — Generating executable robot programs from natural-language instructions
- **[Inner monologue: Embodied reasoning through planning with language models](https://arxiv.org/abs/2207.05608)** (2022) — Using environment feedback to update language-driven embodied plans
- **[Voxposer: Composable 3d value maps for robotic manipulation with language models](https://arxiv.org/abs/2307.05973)** (2023) — Composing three-dimensional value maps for language-guided robot manipulation
- **[Learning latent plans from play](https://arxiv.org/abs/1903.01973)** (2020) — Learning reusable latent plans from unstructured teleoperated play

### policy_updates (21 条)

- **[Act2goal: From world model to general goal-conditioned policy](https://arxiv.org/abs/2512.23541)** (2025) — Relabeling autonomous experience using visual goals and world-model planning
- **[Conrft: A reinforced fine-tuning method for vla models via consistency policy](https://arxiv.org/abs/2502.05450)** (2025) — Offline and online VLA reinforcement tuning with human interventions
- **[Rldg: Robotic generalist policy distillation via reinforcement learning](https://arxiv.org/abs/2412.09858)** (2024) — Distilling reinforcement learning specialists into precise robotic generalist policies
- **[ReSteer: Quantifying and Refining the Steerability of Multitask Robot Policies](https://arxiv.org/abs/2603.17300)** (2026) — Measuring multitask policy steerability and generating targeted refinement trajectories
- **[Precise and dexterous robotic manipulation via human-in-the-loop reinforcement learning](https://arxiv.org/abs/2410.21845)** (2025) — Human assisted reinforcement learning for precise real robot manipulation
- **[Serl: A software suite for sample-efficient robotic reinforcement learning](https://arxiv.org/abs/2401.16013)** (2024) — Reusable software infrastructure for sample efficient real robot reinforcement learning
- **[Scalable deep reinforcement learning for vision-based robotic manipulation](https://arxiv.org/abs/1806.10293)** (2018) — Scalable vision based grasping through distributed real robot reinforcement learning
- **[Performant robotic manipulation with real-world reinforcement learning](#)** (2026) — Scaling real world reinforcement learning for capable robotic manipulation
- **[When Life Gives You BC, Make Q-functions: Extracting Q-values from Behavior Cloning for On-Robot Reinforcement Learning](https://arxiv.org/abs/2605.05172)** (2026) — Initializing reinforcement learning critics from pretrained behavior cloning policies
- **[Learning agile quadrotor flight in the real world](https://arxiv.org/abs/2602.10111)** (2026) — Learning agile flight policies through real world quadrotor experience
- **[Set-Supervised Diffusion Policy: Learning Action-Chunking Diffusion through Corrections](https://arxiv.org/abs/2606.01865)** (2026) — Training action chunking diffusion policies from set valued human corrections
- **[Yell at your robot: Improving on-the-fly from language corrections](https://arxiv.org/abs/2403.12910)** (2024) — Improving deployed robot controllers from natural language corrections
- **[Diffusion meets dagger: Supercharging eye-in-hand imitation learning](https://arxiv.org/abs/2402.17768)** (2024) — Generating corrective eye-in-hand demonstrations to reduce imitation policy distribution shift
- **[Transic: Sim-to-real policy transfer by learning from online correction](https://arxiv.org/abs/2405.10315)** (2024) — Adapting simulated policies with online human corrections on physical robots
- **[Slac: Simulation-pretrained latent action space for whole-body real-world rl](#)** (2025) — Learning whole-body real-world control in a simulation-pretrained latent action space
- **[Ricl: Adding in-context adaptability to pre-trained vision-language-action models](https://arxiv.org/abs/2508.02062)** (2025) — Adding demonstration-based in-context adaptation to pretrained robot action models
- **[Controlvla: Few-shot object-centric adaptation for pre-trained vision-language-action models](https://arxiv.org/abs/2506.16211)** (2025) — Adapting pretrained action models through few-shot object-centric control
- **[Self-Supervised Bootstrapping of Action-Predictive Embodied Reasoning](https://arxiv.org/abs/2602.08167)** (2026) — Bootstrapping embodied reasoning from self-supervised action outcome predictions
- **[Efficient online reinforcement learning with offline data](https://arxiv.org/abs/2302.02948)** (2023) — Mixing offline data with online experience for efficient reinforcement learning
- **[Cal-ql: Calibrated offline rl pre-training for efficient online fine-tuning](https://arxiv.org/abs/2303.05479)** (2023) — Calibrating offline value estimates before online reinforcement learning fine-tuning
- **[A reduction of imitation learning and structured prediction to no-regret online learning](#)** (2011) — Aggregating expert corrections on learner-visited states to reduce covariate shift

### process_design (13 条)

- **[Automated design of agentic systems](https://arxiv.org/abs/2408.08435)** (2025) — Searching executable agent workflows through automated evaluation and iterative redesign
- **[Darwin G\"odel machine: open-ended evolution of self-improving agents](https://arxiv.org/abs/2505.22954)** (2026) — Evolving coding agents by editing their own implementation and testing descendants
- **[Automl-zero: Evolving machine learning algorithms from scratch](https://arxiv.org/abs/2003.03384)** (2020) — Evolving complete learning algorithms from elementary mathematical operations
- **[Large language models as optimizers](https://arxiv.org/abs/2309.03409)** (2024) — Optimizing instructions and other objectives using language-model-generated proposals
- **[Promptbreeder: Self-referential self-improvement via prompt evolution](https://arxiv.org/abs/2309.16797)** (2023) — Evolving task prompts and mutation prompts through self-referential prompt search
- **[Eureka: Human-level reward design via coding large language models](https://arxiv.org/abs/2310.12931)** (2024) — Generating and iteratively refining reward code using language models
- **[ENPIRE: Agentic Robot Policy Self-Improvement in the Real World](https://arxiv.org/abs/2606.19980)** (2026) — Revising robot-training code through agentic real-world experimentation and feedback
- **[ASPIRE: Agentic/Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272)** (2026) — Agentic discovery and composition of reusable robotic skills
- **[Self-evolving embodied agents via skill-harness evolution](https://arxiv.org/abs/2608.11350)** (2026) — Evolving skill harnesses to organize embodied agent improvement
- **[Tune to learn: How controller gains shape robot policy learning](https://arxiv.org/abs/2604.02523)** (2026) — Controller gain choices shaping exploration and downstream policy learning
- **[Evolution and learning in differentiable robots](https://arxiv.org/abs/2405.14712)** (2024) — Optimizing robot morphology through evolution and differentiable policy learning
- **[Learning to learn faster from human feedback with language model predictive control](https://arxiv.org/abs/2402.11450)** (2024) — Learning interaction dynamics to reduce human corrections when teaching robots
- **[Godel machines: Self-referential universal problem solvers making provably optimal self-improvements](https://arxiv.org/abs/LO/0309048)** (2003) — Rewriting a self-referential solver when utility proofs justify improvements

### safety (22 条)

- **[Inverse reward design](https://arxiv.org/abs/1711.02827)** (2017) — Inferring intended objectives while accounting for reward-design uncertainty
- **[Defining and characterizing reward gaming](https://arxiv.org/abs/2209.13085)** (2022) — Formalizing when optimizing proxy rewards can undermine intended objectives
- **[Scaling laws for reward model overoptimization](https://arxiv.org/abs/2210.10760)** (2023) — Measuring how reward optimization degrades alignment with trusted rewards
- **[OopsieVerse: A Safety Benchmark with Damage-Aware Simulation for Robot Manipulation](https://arxiv.org/abs/2606.31993)** (2026) — Evaluating manipulation policies in simulation with damage-aware safety metrics
- **[Constrained policy optimization](https://arxiv.org/abs/1705.10528)** (2017) — Optimizing policy performance while satisfying constraints on expected interaction costs
- **[TAIL-Safe: Task-Agnostic Safety Monitoring for Imitation Learning Policies](https://arxiv.org/abs/2605.01195)** (2026) — Monitoring imitation policies for unsafe behavior without task-specific safety labels
- **[EigenSafe: A Spectral Framework for Learning-Based Probabilistic Safety Assessment](https://arxiv.org/abs/2509.17750)** (2025) — Spectral analysis for probabilistic safety assessment under stochastic dynamics
- **[Actsafe: Active exploration with safety constraints for reinforcement learning](https://arxiv.org/abs/2410.09486)** (2025) — Active exploration using learned dynamics and explicit safety constraints
- **[Recovery rl: Safe reinforcement learning with learned recovery zones](https://arxiv.org/abs/2010.15920)** (2021) — Learning recovery behaviors to return robots to safe operating regions
- **[Safe exploration in reinforcement learning: A generalized formulation and algorithms](#)** (2023) — A generalized framework and algorithms for constrained safe exploration
- **[Generalizing safety beyond collision-avoidance via latent-space reachability analysis](https://arxiv.org/abs/2502.00935)** (2025) — Reachability analysis in learned latent spaces for general robot safety
- **[Agile but safe: Learning collision-free high-speed legged locomotion](https://arxiv.org/abs/2401.17583)** (2024) — Combining agile locomotion and recovery policies for collision avoidance
- **[POLICEd RL: Learning closed-loop robot control policies with provable satisfaction of hard constraints](https://arxiv.org/abs/2403.13297)** (2024) — Enforcing affine hard constraints in learned closed-loop control policies
- **[Real-time out-of-distribution failure prevention via multi-modal reasoning](https://arxiv.org/abs/2505.10547)** (2025) — Preventing distribution-shift failures through multimodal reasoning and safety filtering
- **[From space to time: Enabling adaptive safety with learned value functions via disturbance recasting](https://arxiv.org/abs/2509.19597)** (2025) — Adapting safety interventions through disturbance recasting and learned value functions
- **[Uncertainty-aware latent safety filters for avoiding out-of-distribution failures](https://arxiv.org/abs/2505.00779)** (2025) — Filtering unsafe actions using uncertainty-aware latent dynamics predictions
- **[Towards generalizable safety in crowd navigation via conformal uncertainty handling](https://arxiv.org/abs/2508.05634)** (2025) — Handling crowd-navigation distribution shift with conformal uncertainty estimates
- **[Ensuring force safety in vision-guided robotic manipulation via implicit tactile calibration](https://arxiv.org/abs/2412.10349)** (2024) — Calibrating tactile feedback implicitly to constrain manipulation contact forces
- **[Robochemist: Long-horizon and safety-compliant robotic chemical experimentation](https://arxiv.org/abs/2509.08820)** (2025) — Coordinating long-horizon robotic chemistry with explicit safety compliance
- **[FREA: Feasibility-guided generation of safety-critical scenarios with reasonable adversariality](https://arxiv.org/abs/2406.02983)** (2024) — Generating feasible safety-critical driving scenarios with controlled adversarial behavior
- **[Gameplay filters: Robust zero-shot safety through adversarial imagination](https://arxiv.org/abs/2405.00846)** (2024) — Screening actions with adversarial imagination for robust zero-shot robot safety
- **[Exploring Under Constraints with Model-Based Actor-Critic and Safety Filters.](#)** (2024) — Combining model-based exploration and safety filters under physical constraints

### sim_synthetic (17 条)

- **[Robogen: Towards unleashing infinite data for automated robot learning via generative simulation](https://arxiv.org/abs/2311.01455)** (2023) — Generating robot-learning tasks, scenes, rewards, and skills through generative simulation
- **[Domain randomization for transferring deep neural networks from simulation to the real world](https://arxiv.org/abs/1703.06907)** (2017) — Randomizing rendered training scenes to transfer visual models into reality
- **[Sim-to-real transfer of robotic control with dynamics randomization](https://arxiv.org/abs/1710.06537)** (2018) — Randomizing simulated dynamics to transfer learned control to physical robots
- **[RoboCasa: Large-scale simulation of household tasks for generalist robots](https://arxiv.org/abs/2406.02523)** (2024) — Simulating diverse household manipulation tasks for generalist robot training
- **[Mimicgen: A data generation system for scalable robot learning using human demonstrations](https://arxiv.org/abs/2310.17596)** (2023) — Generating diverse robot demonstrations from a small set of examples
- **[Robotwin 2.0: A scalable data generator and benchmark with strong domain randomization for robust bimanual robotic manipulation](https://arxiv.org/abs/2506.18088)** (2025) — Generating bimanual demonstrations with strong scene and object randomization
- **[Gensim: Generating robotic simulation tasks via large language models](https://arxiv.org/abs/2310.01361)** (2024) — Generating simulation tasks and curricula with large language models
- **[Sim-to-real reinforcement learning for vision-based dexterous manipulation on humanoids](https://arxiv.org/abs/2502.20396)** (2025) — Transferring vision based dexterous humanoid manipulation from simulation
- **[Robot learning with super-linear scaling](https://arxiv.org/abs/2412.01770)** (2024) — Crowdsourced scene reconstruction and simulation learning that amortize human demonstrations
- **[Demogen: Synthetic demonstration generation for data-efficient visuomotor policy learning](https://arxiv.org/abs/2502.16932)** (2025) — Expanding seed demonstrations through object transformations and point-cloud editing
- **[Real2render2real: Scaling robot data without dynamics simulation or robot hardware](https://arxiv.org/abs/2505.09601)** (2025) — Rendering synthetic robot demonstrations from reconstructed real-world scenes
- **[Lodestar: Long-horizon dexterity via synthetic data augmentation from human demonstrations](#)** (2025) — Augmenting human demonstrations for long-horizon dexterous robot manipulation
- **[Constraint-Preserving Data Generation for One-Shot Visuomotor Policy Generalization](#)** (2025) — Generating demonstrations while preserving task constraints for one-shot generalization
- **[Learning deployable locomotion control via differentiable simulation](https://arxiv.org/abs/2404.02887)** (2024) — Training transferable locomotion controllers with differentiable physics simulation
- **[R2rgen: Real-to-real 3d data generation for spatially generalized manipulation](https://arxiv.org/abs/2510.08547)** (2025) — Generating spatially generalized manipulation demonstrations through real-to-real reconstruction
- **[Gs-playground: A high-throughput photorealistic simulator for vision-informed robot learning](https://arxiv.org/abs/2604.25459)** (2026) — Accelerating vision-based robot training with photorealistic Gaussian-splatting simulation
- **[Zero-Shot Sim-to-Real Robot Learning: A Dexterous Manipulation Study on Reactive Catching](https://arxiv.org/abs/2605.09789)** (2026) — Studying zero-shot transfer of reactive dexterous catching policies

### surveys (10 条)

- **[A survey of self-evolving agents: What, when, how, and where to evolve on the path to artificial super intelligence](https://arxiv.org/abs/2507.21046)** (2025) — Taxonomy of agent evolution targets, timing, mechanisms, and deployment settings
- **[On The Statistical Limits of Self-Improving Agents](https://arxiv.org/abs/2510.04399)** (2025) — Statistical conditions and limits for sustained improvement from self-generated feedback
- **[Understanding world or predicting future? a comprehensive survey of world models](https://arxiv.org/abs/2411.14499)** (2025) — Surveying world models for representation learning and future prediction
- **[A survey on vision--language--action models for embodied ai](https://arxiv.org/abs/2405.14093)** (2026) — Reviewing vision-language-action architectures and embodied artificial intelligence capabilities
- **[Vision-Language-Action in Robotics: A Survey of Datasets, Benchmarks, and Data Engines](https://arxiv.org/abs/2604.23001)** (2026) — Organizing robotics action-model datasets, benchmarks, and data generation engines
- **[Foundation models in robotics: A comprehensive review of methods, models, datasets, challenges and future research directions](https://arxiv.org/abs/2604.15395)** (2026) — Reviewing robotics foundation models, resources, limitations, and research directions
- **[Toward Unified Robot Learning: Bridging Representation, Vision-Language-Action, and World Models](https://arxiv.org/abs/2609.03927)** (2026) — Connecting representations, action models, and world models in robot learning
- **[Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops](https://arxiv.org/abs/2607.07663)** (2026) — Surveying committed self-modifications, evaluator hierarchies, and autonomous research loops
- **[Self-Improvements in Modern Agentic Systems: A Survey](https://arxiv.org/abs/2607.13104)** (2026) — Surveying self-induced model and scaffold changes in agentic systems
- **[The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement](https://arxiv.org/abs/2609.11873)** (2026) — Mapping increasing autonomy across execution, strategy, and recursive improvement

### world_self_models (13 条)

- **[Roboexp: Action-conditioned scene graph via interactive exploration for robotic manipulation](https://arxiv.org/abs/2402.15487)** (2024) — Updating action-conditioned scene graphs through interactive robotic exploration
- **[Rise: Self-improving robot policy with compositional world model](https://arxiv.org/abs/2602.11075)** (2026) — Improving robot policies through imagination in compositional dynamics and value models
- **[Daydreamer: World models for physical robot learning](https://arxiv.org/abs/2206.14176)** (2023) — Learning physical robot behavior through predictive world models and imagination
- **[Td-mpc2: Scalable, robust world models for continuous control](https://arxiv.org/abs/2310.16828)** (2024) — Scaling model-based continuous control with robust latent dynamics and planning
- **[Rma: Rapid motor adaptation for legged robots](https://arxiv.org/abs/2107.04034)** (2021) — Adapting locomotion online by estimating changing conditions from recent proprioception
- **[Resilient machines through continuous self-modeling](#)** (2006) — Recovering robot function through continuous identification of its own physical structure
- **[Robots that can adapt like animals](https://arxiv.org/abs/1407.3501)** (2015) — Adapting damaged robots through precomputed behavior repertoires and targeted search
- **[Simulation distillation: Pretraining world models in simulation for rapid real-world adaptation](https://arxiv.org/abs/2603.15759)** (2026) — Pretraining world models in simulation for rapid physical adaptation
- **[Interactive world simulator for robot policy training and evaluation](https://arxiv.org/abs/2603.08546)** (2026) — Interactive visual world simulation for robot training and evaluation
- **[Learning to walk from three minutes of real-world data with semi-structured dynamics models](https://arxiv.org/abs/2410.09163)** (2024) — Learning quadruped locomotion using structured dynamics from brief physical experience
- **[Fail2progress: Learning from real-world robot failures with stein variational inference](https://arxiv.org/abs/2509.01746)** (2025) — Generating failure-matched simulated experience to refine learned skill effect models
- **[Diwa: Diffusion policy adaptation with world models](https://arxiv.org/abs/2508.03645)** (2025) — Adapting diffusion policies using imagined experience from learned world models
- **[Meta-learning online dynamics model adaptation in off-road autonomous driving](https://arxiv.org/abs/2504.16923)** (2025) — Meta-learning dynamics adaptation for changing off-road driving conditions

---

## TaoJinkai (RSI4Science)

- **仓库**: [https://github.com/TaoJinkai/Awesome-RSI4Science](https://github.com/TaoJinkai/Awesome-RSI4Science)
- **条目数**: 571
- **说明**: 科学发现中的 RSI，覆盖 L1-L4 各级别自主科研及基准、风险、综述与理论。

### benchmarks (95 条)

- **[MLAgentBench: Evaluating Language Agents on Machine Learning Experimentation](https://arxiv.org/abs/2310.03302)** (2023)
- **[DISCOVERYWORLD: A Virtual Environment for Developing and Evaluating Automated Scientific Discovery Agents](https://arxiv.org/abs/2406.06769)** (2024)
- **[StreamBench: Towards Benchmarking Continuous Improvement of Language Agents](https://arxiv.org/abs/2406.08747)** (2024)
- **[LAB-Bench: Measuring Capabilities of Language Models for Biology Research](https://arxiv.org/abs/2407.10362)** (2024)
- **[SciCode: A Research Coding Benchmark Curated by Scientists](https://arxiv.org/abs/2407.13168)** (2024)
- **[CORE-Bench: Fostering the Credibility of Published Research Through a Computational Reproducibility Agent Benchmark](https://arxiv.org/abs/2409.11363)** (2024)
- **[MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering](https://arxiv.org/abs/2410.07095)** (2024)
- **[ScienceAgentBench: Toward Rigorous Assessment of Language Agents for Data-Driven Scientific Discovery](https://arxiv.org/abs/2410.05080)** (2024)
- **[RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts](https://arxiv.org/abs/2411.15114)** (2024)
- **[BixBench: a Comprehensive Benchmark for LLM-based Agents in Computational Biology](https://arxiv.org/abs/2503.00096)** (2025)
- **[ResearchBench: Benchmarking LLMs in Scientific Discovery via Inspiration-Based Task Decomposition](https://arxiv.org/abs/2503.21248)** (2025)
- **[LLM-SRBench: A New Benchmark for Scientific Equation Discovery with Large Language Models](https://arxiv.org/abs/2504.10415)** (2025)
- **[MLRC-Bench: Can Language Agents Solve Machine Learning Research Challenges?](https://arxiv.org/abs/2504.09702)** (2025)
- **[PaperBench: Evaluating AI's Ability to Replicate AI Research](https://arxiv.org/abs/2504.01848)** (2025)
- **[EXP-Bench: Can AI Conduct AI Research Experiments?](https://arxiv.org/abs/2505.24785)** (2025)
- **[LifelongAgentBench: Evaluating LLM Agents as Lifelong Learners](https://arxiv.org/abs/2505.11942)** (2025)
- **[MLR-Bench: Evaluating AI Agents on Open-Ended Machine Learning Research](https://arxiv.org/abs/2505.19955)** (2025)
- **[ResearchCodeBench: Benchmarking LLMs on Implementing Novel Machine Learning Research Code](https://arxiv.org/abs/2506.02314)** (2025)
- **[AlgoTune: Can Language Models Speed Up General-Purpose Numerical Programs?](https://arxiv.org/abs/2507.15887)** (2025)
- **[AstaBench: Rigorous Benchmarking of AI Agents with a Scientific Research Suite](https://arxiv.org/abs/2510.21652)** (2025)
- **[EvoTest: Evolutionary Test-Time Learning for Self-Improving Agentic Systems](https://arxiv.org/abs/2510.13220)** (2025)
- **[InnovatorBench: Evaluating Agents' Ability to Conduct Innovative LLM Research](https://arxiv.org/abs/2510.27598)** (2025)
- **[Evo-Memory: Benchmarking LLM Agent Test-time Learning with Self-Evolving Memory](https://arxiv.org/abs/2511.20857)** (2025)
- **[AIRS-Bench: a Suite of Tasks for Frontier AI Research Science Agents](https://arxiv.org/abs/2602.06855)** (2026)
- **[FIRE-Bench: Evaluating AI Agents on the Rediscovery of Scientific Insights](https://arxiv.org/abs/2602.02905)** (2026)
- **[ResearchGym: Evaluating Language Model Agents on Real-World AI Research](https://arxiv.org/abs/2602.15112)** (2026)
- **[SkillLearnBench: Benchmarking Continual Learning Methods for Agent Skill Generation on Real-World Tasks](https://arxiv.org/abs/2604.20087)** (2026)
- **[Continual Learning Bench: Evaluating Frontier AI Systems in Real-World Stateful Environments](https://arxiv.org/abs/2606.05661)** (2026)
- **[PAST-Bench: Benchmarking the Foundations of Recursive Self-Improvement in Personal Agents](https://arxiv.org/abs/2608.04003)** (2026)
- **[S3Gym: Can LLMs Turn Self-Testing and Self-Judging into Self-Improvement?](https://arxiv.org/abs/2608.31100)** (2026)
- **[EurekaBench: Measuring Agentic Ability to Discover New Scientific Insights](https://arxiv.org/abs/2610.00492)** (2026)
- **[Autonomous Science Bench: Evaluating AI Agents for Autonomous Scientific Discovery](https://arxiv.org/abs/2610.18449)** (2026)
- **[Continual-ARC: Measuring Skill Acquisition over a Working Lifetime](https://arxiv.org/abs/2611.14505)** (2026)
- **[Flex-RSI: Benchmarking Recursive Self-Improvement of Frontier Agents](https://arxiv.org/abs/2611.08946)** (2026)
- **[RecurSciBench: Benchmarking Recursive Self-Improvement in Data-Driven Scientific Research](https://arxiv.org/abs/2611.32508)** (2026)
- **[SelfImprove-Bench: Evaluating Generalization in Self-Improving Agents](https://arxiv.org/abs/2611.02797)** (2026)
- **[MLGym: A New Framework and Benchmark for Advancing AI Research Agents](https://arxiv.org/abs/2502.14499)** (2025)
- **[The Automated LLM Speedrunning Benchmark: Reproducing NanoGPT Improvements](https://arxiv.org/abs/2506.22419)** (2025)
- **[PostTrainBench: Can LLM Agents Automate LLM Post-Training?](https://arxiv.org/abs/2603.08640)** (2026)
- **[ALE-Bench: A Benchmark for Long-Horizon Objective-Driven Algorithm Engineering](https://arxiv.org/abs/2506.09050)** (2025)
- **[NewtonBench: Benchmarking Generalizable Scientific Law Discovery in LLM Agents](https://arxiv.org/abs/2510.07172)** (2025)
- **[BoxingGym: Benchmarking Progress in Automated Experimental Design and Model Discovery](https://arxiv.org/abs/2501.01540)** (2025)
- **[MLE-Dojo: Interactive Environments for Empowering LLM Agents in Machine Learning Engineering](https://arxiv.org/abs/2505.07782)** (2025)
- **[From AutoResearch to Continual AutoResearch: Do Agents Learn Across Tasks?](https://arxiv.org/abs/2611.05108)** (2026)
- **[ScienceClaw: Benchmarking Continual Self-Evolution of AI-for-Science Agents Across the Natural and Social Sciences](https://arxiv.org/abs/2610.08691)** (2026)
- **[RSIBench-Data: Benchmarking Data-Centric Research for Recursive Self-Improvement](https://arxiv.org/abs/2607.25886)** (2026)
- **[AI4AI-Bench: Benchmarking LLM Agents in Algorithmic Design for Recursive Self-Improvement](https://arxiv.org/abs/2608.20318)** (2026)
- **[The Meta-Agent Challenge: Are Current Agents Capable of Autonomous Agent Development?](https://arxiv.org/abs/2606.04455)** (2026)
- **[CoEvoBench: Can LLMs Drive Recursive Co-Evolution of Agentic Systems?](https://arxiv.org/abs/2611.27116)** (2026)
- **[SLDBench v2: Active Scaling Law Discovery](https://arxiv.org/abs/2610.16297)** (2026)
  - *...还有 45 条*

### l1 (42 条)

- **[Formal Mathematics Statement Curriculum Learning](https://arxiv.org/abs/2202.01344)** (2022) — 8 轮专家迭代：miniF2F-test pass@64 33.6%→36.6%，valid 41.2%→47.3%
- **[HyperTree Proof Search for Neural Theorem Proving](https://arxiv.org/abs/2205.11491)** (2022) — 受 AlphaZero 启发的证明搜索（HTPS）在它要证明的语句上持续在线训练（直推式）：Metamath 准确率从 65.4% 升至 82.6%，miniF2F-curriculum 从 31% 升至 42%
- **[LEGO-Prover: Neural Theorem Proving with Growing Libraries](https://arxiv.org/abs/2310.00656)** (2023) — 在证明过程中不断扩充经过验证的引理库：miniF2F-valid 上有库 50.4%、无库 47.1%（单次运行，库在测试题上长出）；独立复现发现引理几乎从未被复用，算力对齐后没有优势
- **[DeepSeek-Prover: Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data](https://arxiv.org/abs/2405.14333)** (2024) — 4 轮「自动形式化–证明–重训」：miniF2F-test pass@128 34.0%→46.3%；约 800 万条合成并证明的语句
- **[Learning Formal Mathematics From Intrinsic Motivation](https://arxiv.org/abs/2407.00695)** (2024) — 只从公理出发，猜想逐轮变难；留出的教材定理被证明的越来越多
- **[Lean-STaR: Learning to Interleave Thinking and Proving](https://arxiv.org/abs/2407.10040)** (2024) — 训练 Lean 证明器在每一步之前先写一段非形式化的思考，再在自己验证通过的证明上做两轮专家迭代：miniF2F-test pass@32 从 29.5%（无思考）依次升到 32.8%、34.0%、34.8%
- **[DeepSeek-Prover-V1.5: Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search](https://arxiv.org/abs/2408.08152)** (2024) — 基于 Lean 验证反馈的强化学习，加上鼓励探索新证明路径的树搜索 RMaxTS：miniF2F-test（高中水平）63.5%，ProofNet（本科水平）25.3%
- **[InternLM2.5-StepProver: Advancing Automated Theorem Proving via Critic-Guided Search](https://arxiv.org/abs/2410.15700)** (2024) — 证明器与评价器通过专家迭代协同训练（约 2.1 万 CPU 天）：miniF2F-test 65.9%，ProofNet 27.0%
- **[LeanAgent: Lifelong Learning for Formal Theorem Proving](https://arxiv.org/abs/2410.06209)** (2024) — 按难度顺序在 23 个 Lean 仓库上持续学习：证明了 155 个原本缺少证明（标为 sorry）的定理，学习后面的仓库还提升了它在前面仓库上的表现
- **[STP: Self-play LLM Theorem Provers with Iterative Conjecturing and Proving](https://arxiv.org/abs/2502.00212)** (2025) — 猜想器提出证明器勉强能证的命题，二者互为训练信号：LeanWorkbook 竞赛题证出 28.5%（单用专家迭代为 13.2%），miniF2F-test 65.0%（pass@3200）
- **[Goedel-Prover: A Frontier Model for Open-Source Automated Theorem Proving](https://arxiv.org/abs/2502.07640)** (2025) — 在 164 万条自动形式化语句上做 8 轮专家迭代：miniF2F pass@32 57.6%
- **[DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition](https://arxiv.org/abs/2504.21801)** (2025) — 由 DeepSeek-V3 把定理拆成子目标，已解决的子目标作为强化学习的冷启动数据：671B 证明器在 miniF2F-test 上达到 88.9%，PutnamBench 658 题解出 49 题
- **[Kimina-Prover Preview: Towards Large Formal Reasoning Models with Reinforcement Learning](https://arxiv.org/abs/2504.11354)** (2025) — 基于 Lean 反馈在 Qwen2.5-72B 上大规模 RL：miniF2F pass@8192 80.7%
- **[Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving](https://arxiv.org/abs/2507.23726)** (2025) — 依据 Lean 反馈、已证引理和自我总结反复修改整份证明的证明器：形式化的历届 IMO 题证出 78.1%，PutnamBench 过半，配合几何引擎完整证明 IMO 2025 六题中的五题
- **[Goedel-Prover-V2: Scaling Formal Theorem Proving with Scaffolded Data Synthesis and Self-Correction](https://arxiv.org/abs/2508.03613)** (2025) — 在难度递增的合成题上训练，并依据 Lean 反馈修改证明：8B 模型 miniF2F pass@32 达 84.6%，32B 模型加自我修正达 90.4%，并解出 86 道 PutnamBench 题
- **[Discovering New Theorems via LLMs with In-Context Proof Learning in Lean](https://arxiv.org/abs/2509.14274)** (2025) — 交替提出并证明 Lean 猜想，把自己验证过的定理作为上下文回馈：难证定理的发现率提高，并重新发现了一条已发表的拓扑学定理，模型在没有这些上下文时无法证明它
- **[Aristotle: IMO-level Automated Theorem Proving](https://arxiv.org/abs/2510.01346)** (2025) — 专家迭代 RL 加上在自身搜索轨迹上的测试时训练：IMO 2025 六题中五题给出形式证明
- **[Olympiad-level formal mathematical reasoning with reinforcement learning](#)** (2025) — 在数百万道自动形式化题上 RL，加测试时 RL：IMO 2024 五道非几何题解出三道（与 AlphaGeometry 2 合计银牌）
- **[Seed-Prover 1.5: Mastering Undergraduate-Level Theorem Proving via Learning from Experience](https://arxiv.org/abs/2512.17260)** (2025) — 积累 Lean 经验的智能体 RL：PutnamBench 88%，Putnam 2025 十二题解出十一题
- **[DreamProver: Evolving Transferable Lemma Libraries via a Wake-Sleep Theorem-Proving Agent](https://arxiv.org/abs/2604.26311)** (2026) — 「醒」阶段证明定理并提出引理，「睡」阶段把引理提炼成精简的库：5 个周期后，留出的 154 道不等式题证出 104 道，不用库只有 55 道
- **[Scaling Self-Play with Self-Guidance](https://arxiv.org/abs/2604.20209)** (2026) — 自博弈中模型还要为自己出的 Lean 题打分，看其是否与目标相关、是否自然，以防出题方退化：200 轮后，7B 证明器在 pass@4 上超过 DeepSeek-Prover-V2-671B（没有留出集）
- **[Advancing Mathematics Research with AI-Driven Formal Proof Search](https://arxiv.org/abs/2605.22763)** (2026) — 经 Lean 验证的进化式证明搜索，解决 9 个开放 Erdős 问题和 492 个 OEIS 猜想中的 44 个
- **[Self-Modifying Lean Proof Agents with Verifier-Grounded Benchmark Coevolution](https://arxiv.org/abs/2607.17352)** (2026) — 15 代自我修改：留出的 miniF2F-test 12.7%→45.1%（固定基准的变体只到 32.0%）
- **[ProofEvolve: Neuro-Symbolic Evolution for Formal Automated Theorem Proving](https://arxiv.org/abs/2608.26334)** (2026) — 演化经 Lean 检验的部分证明，并把已证出的片段存成可复用的模式：检索这些模式使留出的 Lean Workbook 解题率从 49.5% 升到 53.4%；在合成任务上，持续增长的库解出 19.8%，每次重置的库只有 7.3%
- **[BFS-Prover: Scalable Best-First Tree Search for LLM-based Automatic Theorem Proving](https://arxiv.org/abs/2502.03438)** (2025) — 专家迭代每轮剔除束搜索已能解决的题目，并用 Lean 编译器拒绝的策略做 DPO：仅用朴素最佳优先搜索即在 miniF2F-test 上达到 72.95%
- **[Scaling up Multi-Turn Off-Policy RL and Multi-Agent Tree Search for LLM Step-Provers](https://arxiv.org/abs/2509.06493)** (2025) — 多阶段专家迭代并定期重训以越过强化学习平台期，再配合规划器主导的多智能体搜索：miniF2F-test 95.08%，ProofNet-test 41.4%
- **[ProofOptimizer: Training Language Models to Simplify Proofs without Human Demonstrations](https://arxiv.org/abs/2510.15700)** (2025) — 以专家迭代和强化学习训练，每次化简都由 Lean 检验：miniF2F 证明缩短 87%，PutnamBench 57%，Seed-Prover 的 IMO 2025 证明 49%；化简后的证明作训练数据效果也更好
- **[GAR: Generative Adversarial Reinforcement Learning for Formal Theorem Proving](https://arxiv.org/abs/2510.11769)** (2025) — 出题器与证明器对抗训练，题目难度随证明器能力调整：DeepSeek-Prover-V2 在 ProofNet-test 上 pass@32 从 22.58% 升到 25.81%
- **[Self-Supervised Theorem Discovery in a Formal Axiomatic System](https://arxiv.org/abs/2606.28747)** (2026) — 只从公理和推理规则出发，交替进行证明搜索与有用定理提取：发现数万条定理，作为引理提供给 LLM 证明器时能提升其表现
- **[Second-Order Problem Solving for Recursive Self-Improvement in Formal Verification](https://arxiv.org/abs/2610.05701)** (2026) — 先追问工作流为何失败再动手修改，并在各轮之间保留调查记忆：同样 24 小时预算下，留出集通过率比朴素 RSI 在 Lean 4 上高 21.8 个百分点，在 Verus 上高 25.8 个百分点
- **[Growing an Agent/Prover Interface: Evolutionary Tool Design for Cost-Efficient Theorem Proving in Rocq and Lean](https://arxiv.org/abs/2609.39544)** (2026) — 由前沿模型为证明器接口提出新功能，只保留能帮助小模型的那些：在留出的 miniF2F-Rocq 上，四个模型都优于只用编译器和现有 MCP 服务器的做法，并可迁移到 Lean
- **[LongCat-Flash-Prover: Advancing Native Formal Reasoning via Agentic Tool-Integrated Reinforcement Learning](https://arxiv.org/abs/2603.21065)** (2026) — 560B MoE 模型经混合专家迭代与智能体强化学习训练，并用合法性检查防止奖励投机：miniF2F-test 72 次尝试内 97.1%，PutnamBench 41.5%
- **[HunyuanProver: A Scalable Data Synthesis Framework and Guided Tree Search for Automated Theorem Proving](https://arxiv.org/abs/2412.20735)** (2024) — 低成本迭代合成 Lean 训练数据，加上引导式树搜索：miniF2F-test 68.4%，其中包括四道 IMO 题
- **[StepFun-Prover Preview: Let's Think and Verify Step by Step](https://arxiv.org/abs/2507.20199)** (2025) — 强化学习中模型在推理过程里调用 Lean 4 并据反馈修改：miniF2F-test pass@1 70.0%
- **[MizAR 60 for Mizar 50](https://arxiv.org/abs/2303.06686)** (2023) — 增量循环不断扩充数百万条 ATP 证明并在其上重训证明器：自动证明约 60% 的 Mizar 定理
- **[The Isabelle ENIGMA](https://arxiv.org/abs/2205.01981)** (2022) — 为定理证明器 E 学习子句引导与前提选择，并在它自己对 Isabelle 问题的证明上多轮重训：15 秒内比此前最好的 E 多证 25.3% 的问题
- **[Efficient Neural Clause-Selection Reinforcement](https://arxiv.org/abs/2503.07792)** (2025) — 用 Vampire 自身的成功证明重训子句选择网络：在训练未见的 TPTP 问题上比基线策略多解 20%
- **[Learning Conjecturing from Scratch](https://arxiv.org/abs/2503.01389)** (2025) — 神经翻译模型为 16,197 道整数序列（OEIS）问题生成归纳谓词，每轮用能让 z3 求解器成功的谓词重训：共解出 5,565 题，而 CVC5、Vampire 或 Z3 在 60 秒内解出 2,265 题
- **[Automated Conjecture Resolution with Formal Verification](https://arxiv.org/abs/2604.03789)** (2026) — 解决了 D. D. Anderson 2014 年提出的拟完备环开放问题；Archon 用一周把非形式证明写成 19,448 行的 Lean 4 项目，人没有提供任何数学上的帮助
- **[Learning to Discover Interesting Mathematics](https://arxiv.org/abs/2609.28603)** (2026) — 每轮把 10 条最「有趣」且经 Lean 验证的定理加入下一轮的前提，共 6 轮；用学到的有趣度奖励做强化学习后，猜想与 Mathlib 实质或完全重合的比例从 91.9% 降到 30.6%
- **[Proving at Scale for Universal Algebra](https://arxiv.org/abs/2610.02500)** (2026) — 为所有阶不超过 6 的半群给出并认证有限恒等式基（阶 ≤5 的 1,309 个，阶 6 的 15,973 个），包括 4 个已知无有限基半群的证明；人只挑选目标，没有写任何证明
- **[Agentic Algorithm Design: LLMs that Propose, Formalise, and Prove Runtime Bounds for Evolutionary Algorithms in Lean](https://arxiv.org/abs/2610.35595)** (2026) — 由 Lean 把关的分阶段流程在 15 次运行中有 12 次得到经机器检查的运行时间上界：为 CycleUncover 设计出 O(n²) 算法，而 (1+1) EA 需要指数时间；连续五代把子模最小化的上界从 O(n³⁺²ᶜ) 降到 O(n²⁺²ᶜ)

### l2 (174 条)

- **[BioDiscoveryAgent: An AI Agent for Designing Genetic Perturbation Experiments](https://arxiv.org/abs/2405.17631)** (2024) — LLM 根据累计反馈逐轮选择基因扰动；在六个数据集的回溯评估中，相比贝叶斯优化基线，相关命中数量平均增加 21%。
- **[PerTurboAgent: An LLM-based Agent for Designing Iterative Perturb-Seq Experiments](#)** (2025) — LLM 智能体结合表达分析、生物学知识和累计反馈，逐轮选择基因扰动集合，在 Perturb-seq 回溯评估中优于智能体与主动学习基线。
- **[Mathematical discoveries from program search with large language models](#)** (2023) — 演化由 LLM 编写、经自动评估器打分的程序：在 8 维找到已知最大的帽集（512 个点，任意三点不共线），并得到在未见实例上优于 best fit 的在线装箱启发式
- **[Evolution of Heuristics: Towards Efficient Automatic Algorithm Design Using Large Language Model](https://arxiv.org/abs/2401.02051)** (2024) — 「思路」与代码共同进化，在在线装箱上以少得多的 LLM 调用超过 FunSearch。
- **[LLM-SR: Scientific Equation Discovery via Programming with Large Language Models](https://arxiv.org/abs/2404.18400)** (2024) — 把方程骨架写成程序、用数据拟合参数；在 4 个基准上超过符号回归基线，分布外尤其明显。
- **[AutoSR: Automatic Symbolic Regression by Searching Research States](https://arxiv.org/abs/2608.16876)** (2026) — 提出者与评审者两个 agent 在蒙特卡洛树搜索中逐步完善研究状态（方程、推理、证据和评审）；挑选的 9 道难题全部还原，其中 3 道 cp3-bench 题此前 12 个已发表系统都没有解出
- **[AutoNumerics: An Autonomous, PDE-Agnostic Multi-Agent Pipeline for Scientific Computing](https://arxiv.org/abs/2602.17607)** (2026) — 根据自然语言描述的 PDE，由 agent 选择数值格式，并实现、调试和验证经典求解器，共测试 24 个问题；在 CodePDE 的 5 道题上，误差的几何平均比 CodePDE 和 FNO 低约 6 个数量级
- **[LLM and Simulation as Bilevel Optimizers: A New Paradigm to Advance Physical Scientific Discovery](https://arxiv.org/abs/2405.09783)** (2024) — LLM 提出离散假设（本构方程或分子结构），可微仿真拟合其中的连续参数；这一循环得到的本构定律和分子设计与人类的惯常设想不同，但经分析是合理的
- **[Efficient Evolutionary Search Over Chemical Space with Large Language Models](https://arxiv.org/abs/2406.16976)** (2024) — LLM 交叉/变异在性质优化、重发现和 EGFR 对接任务上以更少的预言机调用超过 Graph-GA。
- **[Symbolic Regression with a Learned Concept Library](https://arxiv.org/abs/2409.09359)** (2024) — 由 LLM 从优秀方程中抽象出自然语言概念库，并用它引导符号回归：在费曼方程基准上找回 100 个方程中的 66 个（此前最好方法 59 个），并提出了一条新的 LLM 缩放律
- **[PatternBoost: Constructions in Mathematics with a Little Help from AI](https://arxiv.org/abs/2411.00566)** (2024) — 局部搜索与用最优构造重训 Transformer 交替进行，推翻了一个 30 年的猜想。
- **[ChemAgent: Self-updating Library in Large Language Models Improves Chemical Reasoning](https://arxiv.org/abs/2501.06590)** (2025) — 自我更新的记忆库在四个 SciBench 化学数据集上最多带来 +46%（GPT-4）。
- **[Dolphin: Moving Towards Closed-loop Auto-research through Thinking, Practice, and Feedback](https://arxiv.org/abs/2501.03916)** (2025) — 依据以往实验结果和检索到的论文生成想法，实现并调试后把结果反馈给下一轮：任务表现持续提升，在 3D 点云分类上提出的方法与已发表的最好方法相当
- **[AIDE: AI-Driven Exploration in the Space of Code](https://arxiv.org/abs/2502.13138)** (2025) — 把机器学习工程当作在候选程序上的树搜索，不断改进、调试最有希望的方案：发布时是 MLE-bench 上最强的框架，配合 o1-preview 在 16.9% 的 Kaggle 比赛中获得奖牌
- **[MatLLMSearch: Crystal Structure Discovery with Evolution-Guided Large Language Models](https://arxiv.org/abs/2502.20933)** (2025) — 未经微调的预训练 LLM 在晶体结构的进化搜索中充当交叉和变异算子：78.38% 的结构经机器学习势判定为亚稳，31.7% 经 DFT 验证稳定，优于专门训练的 CrystalTextLLM
- **[AgentRxiv: Towards Collaborative Autonomous Research](https://arxiv.org/abs/2503.18102)** (2025) — 智能体实验室在共享预印本服务器上发布和阅读报告，研发推理与提示方法：在先前工作基础上继续研究使 MATH-500 相对提升 11.4%，多个实验室共享成果提升 13.7%，最好的方法迁移到其他基准平均提升 3.3%
- **[AI-Newton: A Concept-Driven Physical Law Discovery System without Prior Physical Knowledge](https://arxiv.org/abs/2504.01538)** (2025) — 无先验、从带噪声的多实验力学数据中重新发现牛顿第二定律、能量守恒和万有引力。
- **[Algorithm Discovery With LLMs: Evolutionary Search Meets Reinforcement Learning](https://arxiv.org/abs/2504.05108)** (2025) — 用强化学习在自身发现上微调驱动 FunSearch 式进化搜索的 LLM：用 1–3.8B 模型，在留出的装箱、旅行商和 flatpack 实例上均优于 FunSearch（如最优性差距 3.77→3.21）
- **[InternAgent: When Agent Becomes the Scientist -- Building Closed-Loop System from Hypothesis to Verification](https://arxiv.org/abs/2505.16938)** (2025) — 12 个任务；反应产率 12 小时内 27.6%→35.4%；增强子活性 4 小时内 0.65→0.79。
- **[OpenEvolve: Open-source implementation of AlphaEvolve](#)** (2025) — AlphaEvolve 的开源复现，重现了其 26 圆填充结果（半径和 2.634 对 2.635），并支撑了后续工作，如 ADRS 的系统算法和首次确定的三个 Zarankiewicz 数精确值
- **[AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131)** (2025) — 由 Gemini 驱动的代码进化在 50 多个开放数学问题中约 20% 上改进了已知最好构造，用 48 次乘法完成 4×4 复矩阵乘法，并使 Gemini 内核平均提速 23%，训练时间缩短 1%
- **[Neural Architecture Discovery via Autonomous Evolution](https://arxiv.org/abs/2507.18074)** (2025) — 自主开展 1,773 次线性注意力架构实验；105 个设计在 340M 参数规模上超过 DeltaNet 基线，但在 1.3B 规模、6 个留出基准上，5 个入围架构平均只高 0.29 分（1 个低于基线），每个只训一次
- **[Self-Improving Language Models for Evolutionary Program Synthesis: A Case Study on ARC-AGI](https://arxiv.org/abs/2507.14172)** (2025) — 交替进行 LLM 驱动的进化式程序搜索与微调：把搜索尝试事后改写成已解决的问题来训练 LLM，提升随迭代和模型规模累积，最终解出 ARC-AGI 公开测试集的 52%
- **[STELLA: Self-Evolving LLM Agent for Biomedical Research](https://arxiv.org/abs/2507.02004)** (2025) — 随经验积累，HLE 生物医学准确率接近翻倍（约 26%）；LAB-Bench DBQA 54%，LitQA 63%。
- **[DeepScientist: Advancing Frontier-Pushing Scientific Findings Progressively](https://arxiv.org/abs/2509.26603)** (2025) — 自主提出约 5,000 个想法，用 2 万 GPU 小时实验验证约 1,100 个，在智能体失败归因、LLM 推理加速和 AI 文本检测三项任务上分别超过人类最好方法 183.7%、1.9% 和 7.9%
- **[ShinkaEvolve: Towards Open-Ended And Sample-Efficient Program Evolution](https://arxiv.org/abs/2509.19349)** (2025) — 注重采样效率的开源 LLM 程序进化框架：约 150 次采样即得到优于此前报告的 26 圆填充，还进化出 AIME 数学推理框架、更好的竞赛编程解和新的混合专家负载均衡损失
- **[Barbarians at the Gate: How AI is Upending Systems Research](https://arxiv.org/abs/2510.06189)** (2025) — 进化出的系统算法超过人类 SOTA：最高 5.0 倍运行加速或 50% 成本下降。
- **[Scientific Algorithm Discovery by Augmenting AlphaEvolve with Deep Research](https://arxiv.org/abs/2510.06056)** (2025) — 在化学、数学、生物、材料、专利等 9 个基准上持续改进初始算法。
- **[Mathematical exploration and discovery at scale](https://arxiv.org/abs/2511.02864)** (2025) — 67 个问题：多数已知最优构造被重新发现，若干被改进；部分推广为对所有 n 成立的公式，并配 AlphaProof 证明。
- **[Kosmos: An AI Scientist for Autonomous Discovery](https://arxiv.org/abs/2511.02824)** (2025) — 79.4% 的陈述被判为准确；有价值发现数随循环次数线性增长（至 20 轮）；7 项重点发现。
- **[ThetaEvolve: Test-time Learning on Open Problems](https://arxiv.org/abs/2511.23473)** (2025) — 测试时 RL 让 8B 开源模型刷新圆填充、自相关等最优界；检查点可迁移到未见任务。
- **[Toward Ultra-Long-Horizon Agentic Science: Cognitive Accumulation for Machine Learning Engineering](https://arxiv.org/abs/2601.10402)** (2026) — 用分层缓存把原始执行轨迹提炼为长期知识和跨任务经验，每次运行 24 小时：MLE-bench 奖牌率 56.44%，比 ML-Master 相对提高 92.7%
- **[Learning to Discover at Test Time](https://arxiv.org/abs/2601.16175)** (2026) — gpt-oss-120b 对每个问题做 RL：在 Erdős 重叠问题、GPUMode 内核（最高 2 倍）、AtCoder、单细胞去噪上刷新 SOTA。
- **[EvoX: Meta-Evolution for Automated Discovery](https://arxiv.org/abs/2602.23413)** (2026) — 在进化解的同时进化自己的搜索策略（如何挑选和改动已有解）：在近 200 个任务的多数上超过 AlphaEvolve、OpenEvolve 和 ShinkaEvolve；在十场 AtCoder 启发式竞赛上平均得分 1958，ShinkaEvolve 为 1915
- **[Sample Efficient Generative Molecular Optimization with Joint Self-Improvement](https://arxiv.org/abs/2602.10984)** (2026) — 生成器与代理评估器联合模型在高分样本上迭代自我微调；在小预算下的对接和抗菌肽任务上超过 SOTA。
- **[Evolving Quantum Error-Correcting Encodings for Molecular Simulation](https://arxiv.org/abs/2606.25870)** (2026) — LLM 引导的程序进化为分子找到码距精确为 5（一个实例为 6）的超快费米子–量子比特编码，据作者所知是首个码距超过 3 的此类编码，所需数据量子比特比 Jordan–Wigner 加表面码方案少 4.2–5.0 倍
- **[Janus: An Algorithm-Evaluator Co-Evolution Framework for LLM-Driven Discovery under Expensive Evaluation Budgets](https://arxiv.org/abs/2608.08189)** (2026) — 共同进化的代理评估器以少 59.1% 的真实仿真调用达到基线 99% 的提升（5 个任务）。
- **[Autonomous Mathematical Discovery in an Open-World Multi-Agent Environment](https://arxiv.org/abs/2608.23691)** (2026) — 来自多个模型家族的智能体自选方向、做实验并向共享文库发表论文：在 12 个 AlphaEvolve 构造问题中的 5 个上得到新结果，如有限域 Kakeya 集族、11 维 604 点精确接吻构型和 Erdős 最小重叠问题的新界
- **[Evolving in Thought Space: Training a Small Model at Test Time Unlocks Better Discoveries](https://arxiv.org/abs/2610.06269)** (2026) — 测试时用强化学习训练一个小引导模型提出策略改动，由冻结的大模型实现：在多联骨牌填充、AtCoder 启发式竞赛 AHC058、Lasso 任务和 GPU 内核 TriMul 上超过此前最好的解
- **[Organon : From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery](https://arxiv.org/abs/2610.33046)** (2026) — 单个智能体在运行中改写自己的搜索策略、工具、记忆和自我调整规则：在 ALE-Bench Lite 的 10 场 AtCoder 启发式竞赛上全部优于对比框架，留出集平均表现比 EvoX 高 20.5%
- **[An AI system to help scientists write expert-level empirical software](#)** (2025) — 以质量指标为目标、由 LLM 引导的科研代码树搜索：在公开榜单上 40 种单细胞整合方法超过最好的人类方法；14 个 COVID-19 住院预测模型优于 CDC 集成模型
- **[AlphaResearch: Accelerating New Algorithm Discovery with Language Models](https://arxiv.org/abs/2511.08522)** (2025) — 想法先经模拟同行评审奖励筛选，再由程序执行检验：在 8 个开放问题中的 6 个上优于其他发现智能体，并找到已知最好的圆填充
- **[CodeEvolve: an open source evolutionary coding agent for algorithmic discovery and optimization](https://arxiv.org/abs/2510.14150)** (2025) — 开源的岛屿模型演化：在 9 个问题中的 5 个上达到或超过 AlphaEvolve 报告的结果，在 6 个上优于 OpenEvolve 和 ShinkaEvolve；用开源 30B 代码模型即可在两个圆填充实例上超过 AlphaEvolve，成本约为十分之一
- **[MLEvolve: A Self-Evolving Framework for Automated Machine Learning Algorithm Discovery](https://arxiv.org/abs/2606.06473)** (2026) — 回顾式记忆在搜索分支和任务之间复用：12 小时预算下 MLE-bench 奖牌率最高，并在数学优化任务上超过 AlphaEvolve
- **[Discovering Multiagent Learning Algorithms with Large Language Models](https://arxiv.org/abs/2602.16928)** (2026) — 用 AlphaEvolve 搜索 CFR 与 PSRO 的设计空间：得到两种新算法，在 18 个博弈上与最好的人工设计算法相当；提炼出核心机制后泛化更好
- **[Reinforced Generation of Combinatorial Structures: Hardness of Approximation](https://arxiv.org/abs/2509.18057)** (2025) — AlphaEvolve 找到新的归约构件：MAX-4-CUT 在 0.987 以内近似是 NP 难的（原为 0.9883），度量 TSP 在 111/110 以内（原为 117/116）
- **[Reinforced Generation of Combinatorial Structures: Ramsey Numbers](https://arxiv.org/abs/2603.09172)** (2026) — AlphaEvolve 写出的搜索程序提高了九个经典 Ramsey 数的下界，如 R(4,16) 从 170 到 174、R(4,19) 从 213 到 219，并复现了所有已知精确值
- **[Improving the matrix multiplication exponent with modern optimization and AlphaEvolve](https://arxiv.org/abs/2608.16884)** (2026) — AlphaEvolve 改进激光法分析核心的优化算法：矩阵乘法指数 ω < 2.371177，此前为 2.371339
- **[AdaEvolve: Adaptive LLM Driven Zeroth-Order Optimization](https://arxiv.org/abs/2602.20133)** (2026) — 探索强度和计算预算随累计改进信号调整：在 185 个优化问题上优于开源演化框架
- **[CORAL: Towards Autonomous Multi-Agent Evolution for Open-Ended Discovery](https://arxiv.org/abs/2604.01658)** (2026) — 长时间运行的智能体共享持久记忆，评估器与之隔离：在 10 个任务上取得最好结果，改进速度高 3–10 倍；Anthropic 内核任务从 1,363 降到 1,103 个周期
  - *...还有 124 条*

### l3 (41 条)

- **[A Bayesian active learning platform for scalable combination drug screens](#)** (2023) — 贝叶斯主动学习指导了 15 轮前瞻性药物组合筛选，测试约 140 万种实验组合中的 4%，对未见组合反应的预测与实测值的 Pearson 相关系数为 0.91。
- **[Active learning-assisted directed evolution](#)** (2024) — 从初始随机蛋白质变体库出发，经过两轮模型指导的湿实验，将目标环丙烷化产物的收率从 12% 提高至 93%。
- **[The Automation of Science](#)** (2009) — 机器人自主提出并检验 20 个酵母基因功能假设（13 个孤儿酶）；结论经人工确认
- **[Cheaper faster drug development validated by the repositioning of drugs against neglected tropical diseases](https://arxiv.org/abs/2014.1289)** (2015) — 以 QSAR 学习驱动的筛选循环在经济性上胜过常规筛选；发现 TNP-470 抑制间日疟原虫 DHFR
- **[A mobile robotic chemist](#)** (2020) — 8 天 688 次自主实验，找到的光催化剂配方活性是初始配方的 6 倍
- **[Autonomous discovery of optically active chiral inorganic perovskite nanocrystals through an intelligent cloud lab](#)** (2020) — 云端实验室用基于 SNOBFIT 的强化学习，在约 250 轮中优化温度和前驱体浓度，发现具有光学手性的 CsPbBr3 纳米晶及其可能的螺位错机制
- **[On-the-fly closed-loop materials discovery via Bayesian active learning](#)** (2020) — 贝叶斯主动学习逐轮更新相图、选择 X 射线测量，并由人工分析光学数据；19 轮、约 10 小时找到该材料库中最佳的 Ge–Sb–Te 组分，完整表征需约 90 小时
- **[AlphaFlow: autonomous discovery and optimization of multi-step chemistry using a self-driven fluidic lab guided by reinforcement learning](#)** (2023) — 强化学习控制微液滴反应器，在不了解常规参数的情况下，为核壳半导体纳米颗粒找到一条多步壳层生长路线（最多 40 个参数），优于常规的胶体原子层沉积（cALD）顺序
- **[BacterAI maps microbial metabolism without prior knowledge](#)** (2023) — 从零学会两种链球菌的氨基酸需求；迁移学习加快了新培养基设计（最多 39 种成分）
- **[Self-driving laboratories to autonomously navigate the protein fitness landscape](#)** (2023) — 四个自主智能体都收敛到比起点耐热至少 12 °C 的糖苷水解酶
- **[An autonomous laboratory for the accelerated synthesis of inorganic materials](#)** (2023) — 机器人固相合成实验室用文献训练的语言模型提出配方、再由主动学习改进，17 天内合成出 57 个计算预测的无机目标中的 36 个（2026 年更正修改了数量和标题，最初报告为 58 个中的 41 个）
- **[Autonomous chemical research with large language models](#)** (2023) — GPT-4 读硬件文档、写代码，在移液工作站和云实验室上完成 Suzuki/Sonogashira 偶联
- **[Delocalized, asynchronous, closed-loop discovery of organic laser emitters](#)** (2024) — 云端规划器跨多个分布式实验室闭环合成与表征，发现有机激光发射材料
- **[A Multiagent-Driven Robotic AI Chemist Enabling Autonomous Chemical Research On Demand](#)** (2024) — 由本地部署的 Llama-3.1-70B 驱动的分层多智能体指挥机器人化学家，完成从简单合成到功能材料发现的六类实验任务，随后在一个新的机器人实验室完成光催化有机反应
- **[The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies](#)** (2024) — 智能体团队自建设计流程，设计出 92 个纳米抗体；其中两个能结合 JN.1/KP.3 及原始刺突蛋白
- **[Automating quantum computing laboratory experiments with an agent-based AI framework](https://arxiv.org/abs/2025.10137)** (2024) — 智能体状态机连续数小时操控超导量子处理器，制备纠缠态的表现达到人类水平
- **[A generalized platform for artificial intelligence-powered autonomous enzyme engineering](#)** (2025) — 4 周 4 轮、每轮不到 500 个变体：AtHMT 底物偏好提高 90 倍，YmPhytase 活性提高 26 倍
- **[LUMI-lab: A foundation model-driven autonomous platform enabling discovery of ionizable lipid designs for mRNA delivery](#)** (2025) — 合成并筛选 1700 多种脂质纳米颗粒，模型随自身机器人实验轮次更新；LUMI-6 在小鼠肺部基因编辑效率达 20.3%
- **[A multi-agent system for automating scientific discovery](#)** (2025) — 实验室在环的多轮迭代提出并验证了治疗干性 AMD 的 ripasudil，后续 RNA-seq 指向 ABCA1
- **[OriGene: A Self-Evolving Virtual Disease Biologist Automating Therapeutic Target Discovery](#)** (2025) — 提名 GPR160（肝癌）和 ARG2（结直肠癌）为靶点，在患者来源类器官中显示抗肿瘤活性。
- **[An AI-native experimental laboratory for autonomous biomolecular operations](#)** (2025) — 20 多类仪器、1.1 万多个步骤；酶法 DNA 合成产率达到专家优化水平，并发速度快 3.2 倍
- **[Operating advanced scientific instruments with AI agents that learn on the job](#)** (2025) — 可教学的智能体把操作员的纠正存入向量记忆，并在新的 X 射线纳米探针和机器人工作站任务中复用
- **[A multimodal robotic platform for multi-element electrocatalyst discovery](#)** (2025) — 结合多模态模型、贝叶斯优化和机器人的科研助手在三个月内探索 900 多种催化剂组成、完成 3500 次电化学测试，找到一种八元甲酸盐燃料电池催化剂，单位成本功率密度是钯的 9.3 倍
- **[Using a GPT-5-driven autonomous lab to optimize the cost and titer of cell-free protein synthesis](#)** (2026) — 6 个闭环周期、580 块板上 3.6 万多个反应配方；蛋白生产成本下降约 40%
- **[Agentic LLM Reasoning in a Self-Driving Laboratory for Air-Sensitive Lithium Halide Spinel Conductors](https://arxiv.org/abs/2604.11957)** (2026) — LLM 智能体指挥手套箱内的机器人合成对空气敏感的锂卤化物尖晶石离子导体：352 个样品中，既导电又是纯相的比例从前 75 个的 1.33% 升到最后 75 个的 5.33%
- **[LabEvolver: Training-Free Experience Evolution for Safe and Grounded Wet-Lab Agents](https://arxiv.org/abs/2607.27690)** (2026) — 把实验轨迹提炼成可复用技能：pH 调节时间 −48.2%，安全闸拦截 −60.0%
- **[LabApprentice: Towards Harness-Level Recursive Self-Improvement for Wetlab Robotics](https://arxiv.org/abs/2611.40568)** (2026) — 跨运行积累的技能库让智能体–机器人用时减少 22–59%；空技能库对照组用时是 1.3–3.5 倍
- **[End-to-end autonomous scientific discovery on a real optical platform](https://arxiv.org/abs/2604.27092)** (2026) — 智能体操作真实光学平台，先复现传输矩阵实验，再提出并用实验证实一种此前未报道的光学双线性相互作用
- **[Hypothesis-Driven Autonomous Materials Synthesis with Multimodal LLM Agents](https://arxiv.org/abs/2609.18598)** (2026) — 智能体操作薄膜沉积设备，把可修订的过程模型作为主要产出：18 次实验内发现 LiCoO2(001) 结晶的突变阈值和 650–690 °C 的生长窗口
- **[Agentic Fusion of Large Atomic and Language Models to Accelerate Superconductor Discovery](https://arxiv.org/abs/2604.23758)** (2026) — 智能体结合原子尺度模型与语言模型推理来选择合成目标：合成并确认四种新超导体，Tc 在 2.5 至 6.5 K 之间
- **[Closed-loop discovery of fluorinated electrolyte additives for high-voltage lithium-metal batteries with expert-guided large language models](https://arxiv.org/abs/2611.40689)** (2026) — LLM 从 24,327 个候选中挑选电池添加剂，专家决定测试哪些，结果不经重训直接反馈：两种添加剂在 4.7 V 下循环 80 次后容量保持率至少 78.9%，基础电解液为 11.3%
- **[Digitizing chemical discovery with a Bayesian explorer for interpreting reactivity data](#)** (2023) — 机器人每轮挑选最能改变贝叶斯反应性模型的反应来做；在 550 个反应中，模型重新发现了 Suzuki、Heck、Wittig 等八个人名反应
- **[Precise large-scale chemical transformations on surfaces: deep learning meets scanning probe microscopy with interpretability](https://arxiv.org/abs/2409.20014)** (2024) — 强化学习智能体调节扫描隧道显微镜的针尖脉冲，脱去金表面卟啉分子上的溴：328 个回合中，第 60 回合后成功率由 0.43 升到 0.62；学到的一组参数在 49 个分子上达到 0.8
- **[Algorithm-Driven Robotic Discovery of Polyoxometalate-Scaffolding Metal–Organic Frameworks](#)** (2024) — 机器人每轮做 10 个 XGBoost 分类器最不确定的反应，共 18 轮，分类器 F1 由 0.67 升到 0.8 以上，并发现 9 种新的多金属氧酸盐基金属有机框架（POMOF），每次合成都记录为可执行的 χDL 代码
- **[Autonomous Synthesis and Inverse Design of Electrochromic Polymers with High Efficiency and Accuracy](#)** (2025) — 以 LLM 辅助的文献挖掘和物理约束的共聚物模型驱动机器人合成：72 小时内合成出具有此前未报道目标颜色的电致变色聚合物，在三单体体系中以 5% 的组成步长精细调节
- **[Autonomous Nanoparticle Synthesis Guided by In Situ Multiscale Structural Characterization](#)** (2025) — 液滴流反应器结合原位 SAXS/WAXS 与高斯过程优化，用 365 次实验探索约 19000 种配方，把柠檬酸还原金纳米颗粒控制在 4–60 nm，且晶畴尺寸可在固定粒径下单独调节
- **[Optimizing toward Discovery: AI-Driven Exploration of Lewis Acid–Base Catalysts for PET Glycolysis](#)** (2026) — 为化学回收 PET 塑料，在自动化平台上以 LLM 语义嵌入做贝叶斯优化，搜索 11160 种催化剂组合，再由 LLM 提出假设、人类主导外推，得到特戊酸锌配二胺：20 分钟内单体 BHET 收率 95%，对消费后 PET 同样有效
- **[Synthesis of Highly Crystalline Covalent Organic Frameworks Using Large Language Models](#)** (2026) — ChatGPT 深度研究依据文献和上一批 PXRD 结果设计 96 孔批次：TpPa-SO3H 的最佳结晶度指数三批内升到 3.70（人工设计基线为 3.10），新材料 COF-2000 四批内提高 381%
- **[SPACESHIP: Autonomous Mapping of Hardware-Dependent Synthesizable Space in Solution-Phase Gold Nanomaterials](#)** (2026) — 机器人合成金纳米颗粒和纳米棒，仅用 23 次实验就以 90% 准确率划出可合成区域（真值网格需 512 次）；在一台加热台上预训练的模型换到另一台后，14 轮即恢复到 90%
- **[Knowledge-Guided Autonomous Discovery of Microenvironment-Tuned Metal–Organic Framework Photocatalysts](#)** (2026) — LLM 融合三个领域的文献，提出氢键微环境假设，并在自动化平台上经六轮闭环修正：共 31 种 Pt@UiO-67 变体，最佳产氢速率 2.33 mmol/g/h，是母体 MOF 的 36 倍
- **[An autonomous lab for data-driven homogeneous catalysis](#)** (2026) — 贝叶斯优化驱动三组铑催化氢甲酰化研究，共 680 次机器人实验，最高催化周转频率从每小时 2,900 升到 7,500；所选配体和反应条件组合另在 20 mL 反应器中验证

### l4 (22 条)

- **[ResearchAgent: Iterative Research Idea Generation over Scientific Literature with Large Language Models](https://arxiv.org/abs/2404.07738)** (2024) — 由对齐人类偏好的 LLM 审稿智能体迭代打磨的想法，在新颖性、清晰度、有效性上优于基线。
- **[The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292)** (2024) — LLM 流水线自动提出想法、编写并运行代码、写出完整论文再自行评审，每篇成本不到 15 美元；按接近人类水平的自动审稿人打分，部分论文超过顶级机器学习会议的接收线
- **[CycleResearcher: Improving Automated Research via Automated Review](https://arxiv.org/abs/2411.00816)** (2024) — 开源 LLM 以另一个经过训练的审稿 LLM 的评审为反馈，通过强化学习学习写论文；该审稿模型预测分数的误差比单个人类审稿人低 26.89%，生成论文在模拟评审中得 5.36 分（人类预印本 5.24，已接收论文 5.69）
- **[MOOSE-Chem: Large Language Models for Rediscovering Unseen Chemistry Scientific Hypotheses](https://arxiv.org/abs/2410.07076)** (2024) — 只给出研究问题和背景，LLM 智能体检索可作灵感的文献并组合成假设，对 51 篇发表于其模型知识截止日期之后的化学论文，以较高相似度重新发现了其中许多假设
- **[Many Heads Are Better Than One: Improved Scientific Idea Generation by A LLM-Based Multi-Agent System](https://arxiv.org/abs/2410.09403)** (2024) — 多智能体团队「生成–评估–改进」循环，在想法新颖性上超过此前的单智能体最优方法。
- **[rStar-Math: Small LLMs Can Master Math Reasoning with Self-Evolved Deep Thinking](https://arxiv.org/abs/2501.04519)** (2025) — 7B 数学模型和 7B 步骤评分奖励模型用自己经树搜索生成并验证的解题过程连续训练四轮，MATH 准确率从 58.8% 升到 89.4%，AIME 2024 从 0% 升到 50.0%
- **[Accelerating scientific discovery with Co-Scientist](https://arxiv.org/abs/2502.18864)** (2025) — 锦标赛 Elo 与假设质量随测试时算力上升；AML 药物重定位候选经体外实验验证。
- **[The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066)** (2025) — 3 篇全自动生成的论文中有 1 篇在 ICLR 2025 研讨会拿到平均 6.33 分，超过接收线。
- **[DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning](https://arxiv.org/abs/2511.22570)** (2025) — 用验证器奖励生成器；验证器在自己标注的难证明上重训：IMO 2025 金牌水平，Putnam 2024 118/120
- **[Training AI Co-Scientists Using Rubric Rewards](https://arxiv.org/abs/2512.23707)** (2025) — 专家在 70% 的目标上更偏好 RL 微调后的 Qwen3-30B-A3B 方案；相对提升 12–22%，可跨领域迁移。
- **[S1-NexusAgent: a Self-Evolving Agent Framework for Multidisciplinary Scientific Research](https://arxiv.org/abs/2602.01550)** (2026) — Biomni-Eval1 76.1（Claude-4.5 底座；此前最好 66.9，底座不同）；消融只覆盖双循环和 SFT/RL，技能自我进化从未被实验检验
- **[Towards end-to-end automation of AI research](#)** (2026) — 在这一端到端自动科研流程中，自动审稿人预测会议录用结果的平衡准确率为 69%（人类审稿人为 66%）；按它的评分，论文质量随底层基础模型变强而提高
- **[EvoScientist: Towards Multi-Agent Evolving AI Scientists for End-to-End Scientific Discovery](https://arxiv.org/abs/2603.08127)** (2026) — 多个智能体维护不断演化的想法与实验记忆：代码执行成功率从 34.4% 升到 44.6%，在人类评判的新颖性比较中胜率 82.5%，6 篇论文全部被 ICAIS 2025 的 AI Scientist 分会接收
- **[NanoResearch: Co-Evolving Skills, Memory, and Policy for Personalized Research Automation](https://arxiv.org/abs/2605.10813)** (2026) — 科研自动化系统在三轮中不断积累技能和用户记忆并更新规划器，实验表现分从 0.684 升到 0.755，每个课题成本从 4.16 美元降到 1.43 美元；评测用的是同一批课题，没有留出集
- **[PaperGym: Rubric-Centered Evolution for Research-Plan Generation](https://arxiv.org/abs/2608.31119)** (2026) — 评分细则奖励 + OPSD/GRPO：五个基准平均 +4.8–5.6；Qwen3-8B 在 ResearchQA 达到 73.48；泄漏率 3.7%。
- **[AppliedScientist: Automated Scientific Revision Through Iterative AI Reviewing](https://arxiv.org/abs/2609.14738)** (2026) — AI 科学家根据 AI 审稿人的意见修改被拒论文，修好了 85.3%（128/150）的执行类问题，但想法本身的问题只修好 11.1%（2/18）
- **[Bolzano: From Expert-Guided Proof Search to Automated Open-Problem Solving](https://arxiv.org/abs/2610.09769)** (2026) — 并行证明智能体与验证智能体共享一份可读的研究状态；在约 3,800 个开放问题上无需逐题人工引导，解出约 200 个，并回答了 STOC 2026 论文中的四个问题，已获原作者确认
- **[Discovering Preference Optimization Algorithms with and for Large Language Models](https://arxiv.org/abs/2406.08414)** (2024) — GPT-4 逐轮编写偏好优化损失函数，以 MT-Bench 得分为反馈；发现的 DiscoPOP 在留出的 AlpacaEval 2.0 上对 GPT-4 的胜率从 DPO 的 11.23% 升到 13.21%，摘要任务上略逊于最优
- **[DeepInnovator: Triggering the Innovative Capabilities of LLMs](https://arxiv.org/abs/2602.18920)** (2026) — 以 LLM 评审的打分为奖励做强化学习，训练 Qwen-2.5-14B 逐步改进研究想法：对未训练模型的胜率为 80.53%–93.81%；在训练中没见过的领域，专家在新颖性上更偏好它而不是 GPT-4o 的想法（53.8%–61.5%），可行性上则不然
- **[Agon: An Autonomous Large-Scale Omnidisciplinary Research System Built on Prompt Economy](https://arxiv.org/abs/2606.24177)** (2026) — 由 18 个角色组成、生成与评审交替进行的科研系统，提示词共 230.6 KiB，少于 AI Scientist v2、ARIS 和 AutoResearchClaw；已用于十多个领域，调度器曾连续一个月无人值守，研究方向仍由人把握
- **[The Agentic Scientist: Orchestrating Coding Agents for Automated Scientific (Co-)Discovery](https://arxiv.org/abs/2610.18933)** (2026) — Sakana 继 The AI Scientist 之后的系统，编排多个编程 agent 完成选题、实验和写作，每个阶段都按评分细则检查；其开发版参与撰写的论文被 ALIFE 2026 接收
- **[ZeroPaper: An Autonomous Research System](#)** (2026) — 包含十个阶段、六道对抗性关卡和约 30 个 agent 的自主科研系统，每篇金融论文的成本约 2 美元；作者展示了 22 篇论文，但不声称它们达到发表水平

### meta (30 条)

- **[Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304)** (2023) — GPT-4 改进器在 4 轮中改进自己；能迁移到未见任务，如 3-SAT 21.2%→75.1%；换成较弱的 LLM 会退化
- **[Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435)** (2024) — 元智能体用代码编写新的 LLM 智能体，并参考不断扩充的已有设计库：比最好的人工设计智能体在阅读理解 DROP 上 F1 高 13.6，在多语言数学 MGSM 上高 14.4 个百分点，迁移到 GSM8K 时高 25.9 个百分点
- **[Gödel Agent: A Self-Referential Agent Framework for Recursive Self-Improvement](https://arxiv.org/abs/2410.04444)** (2024) — LLM 智能体可以改写自身的代码和逻辑，包括负责自我改进的例程本身：在多语言小学数学题 MGSM 上达到 64.2%，ADAS 元智能体搜索得到的智能体为 53.4%
- **[A Self-Improving Coding Agent](https://arxiv.org/abs/2504.15228)** (2025) — 智能体修改自己的代码库：在随机抽取的 SWE-bench Verified 子集上 17%→53%
- **[Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954)** (2025) — 编码智能体反复改写自身代码，并把各个变体存入档案库：SWE-bench 从 20.0% 升到 50.0%，多语言编程练习（Polyglot）从 14.2% 升到 30.7%，优于去掉自我改进或开放式探索的版本
- **[AI Research Agents for Machine Learning: Search, Exploration, and Generalization in MLE-bench](https://arxiv.org/abs/2507.02554)** (2025) — 搜索策略与算子集合搭配，使 MLE-bench Lite 奖牌率 39.6%→47.7%
- **[Huxley-Gödel Machine: Human-Level Coding Agent Development by an Approximation of the Optimal Self-Improving Machine](https://arxiv.org/abs/2510.21614)** (2025) — 自我修改的编码智能体构成一棵树，优先扩展后代得分高的节点：SWE-bench Verified 从 53.2% 升到 61.4%；换用 GPT-5 后在 SWE-bench Lite 上达到 57.0%，人工设计的最佳智能体为 56.7%
- **[Live-SWE-agent: Can Software Engineering Agents Self-Evolve on the Fly?](https://arxiv.org/abs/2511.13646)** (2025) — 从只能使用 bash 的基础智能体出发，在解决每个任务时自己编写工具，任务结束即丢弃：用 Gemini 3 Pro 时 SWE-bench Verified 达到 77.4%，未改动的基础智能体（mini-SWE-agent）为 74.2%
- **[Toward Training Superintelligent Software Agents through Self-Play SWE-RL](https://arxiv.org/abs/2512.18552)** (2025) — 同一个模型通过强化学习，在真实代码库中自己埋入 bug 再修复，不需要人工编写的问题描述或测试：SWE-bench Verified 提高 10.4 个百分点，SWE-Bench Pro 提高 7.8 个百分点，超过用人类数据训练的基线
- **[Towards Execution-Grounded Automated AI Research](https://arxiv.org/abs/2601.14525)** (2026) — 自动执行器把大模型提出的研究想法变成 GPU 实验来运行；在此基础上的演化搜索找到一种后训练方法，得分 69.4%，GRPO 基线为 48.0%；而用强化学习训练想法生成器则会坍缩到少数简单想法上
- **[Group-Evolving Agents: Open-Ended Self-Improvement via Experience Sharing](https://arxiv.org/abs/2602.04837)** (2026) — 以共享经验的一组智能体为演化单位，而不是彼此孤立的树状分支：SWE-bench Verified 71.0%，此前最好的自我进化方法为 56.7%；多语言编程练习（Polyglot）88.3%，对方为 68.3%
- **[Bilevel Autoresearch: Meta-Autoresearching Itself](https://arxiv.org/abs/2603.23420)** (2026) — 外层研究循环向内层循环的代码中写入新的搜索机制：在一个 GPT 预训练任务上，验证损失的降幅是只用内层循环时的 5 倍（每字节比特数 −0.045 对 −0.009）
- **[Hyperagents](https://arxiv.org/abs/2603.19461)** (2026) — 让自我改进的流程本身也可以修改：在论文评审和机器人奖励设计上学到的元智能体，迁移到未见过的奥赛级数学评分任务后，50 轮内把得分提高 0.630，迁移过去的 DGM 智能体为 0.0
- **[The Red Queen Gödel Machine: Co-Evolving Agents and Their Evaluators](https://arxiv.org/abs/2606.26294)** (2026) — 评估者与被评估的智能体共同进化：有了共同进化的代码审查者，编码智能体在留出的 DeepSWE 编程任务上通过率为 82.1%，固定评估者时为 75.0%；共同进化的论文写作智能体在 AI 评审下的接收率提高 1.78–1.86 倍
- **[Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498)** (2026) — 智能体从自己的失败记录中找出问题，只保留通过回归测试的提示词与工具（外围框架）修改：九组模型–基准组合在留出任务上全部提升，MiniMax M2.5 在 Terminal-Bench 2.0 上从 40.5% 升到 61.9%
- **[Frontis-MA1: Training an AI4AI Model towards Recursive Self-Improvement in Machine Learning Engineering](https://arxiv.org/abs/2607.28568)** (2026) — 35B 模型针对自身程序搜索中的起草、改进、调试、交叉四种操作做后训练：MLE-Bench Lite 奖牌率从 39.4% 升到 60.6%，在留出的 NatureBench Lite 上达到已发表结果的任务比例从 50% 升到 70%
- **[Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457)** (2026) — 主实验中，由固定的外层智能体改写研究智能体的代码，99 次改写保留 7 次，隐藏任务得分从 0.703 升到 0.778（人工构建的版本为 0.749）；提升可迁移到留出基准，包括天气预报（WeatherBench 2）
- **[Language Models Learn to Improve Language Models](https://arxiv.org/abs/2610.23344)** (2026) — 提出改进方案的模型用强化学习训练，奖励来自定期用真实训练结果更新的研究世界模型：在八个语言模型开发环境的留出任务上，27B 模型胜过拿到 300 条真实实验记录的前沿模型，数据成本低 33%
- **[Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052)** (2026) — 智能体提案器可查看以往的代码、分数和执行记录，据此搜索模型外围框架代码：发现的一个框架在五个留出模型上平均把 200 道 IMO 级题目的准确率提高 4.7 个百分点
- **[Escher-Loop: Mutual Evolution by Closed-Loop Self-Referential Optimization](https://arxiv.org/abs/2604.23472)** (2026) — 优化器提示词与它所改进的程序一起演化，并按后代程序的得分排名：在 1000 万 token 预算内，11 维接吻数归一化得分 0.963（OpenEvolve 为 0.786），圆填充 0.987（0.961）
- **[Harnessing Agentic Evolution](https://arxiv.org/abs/2605.13821)** (2026) — 元智能体不直接提出候选解，而是修改演化流程本身：Terminal-Bench 53.8（五个基线中最强者为 44.3），ARC-AGI-2 47.0（36.0）；在圆填充、自相关和内核优化三项任务上都是最佳或并列最佳
- **[EvoTrainer: Co-Evolving LLM Policies and Training Harnesses for Autonomous Agentic Reinforcement Learning](https://arxiv.org/abs/2606.03108)** (2026) — 训练智能体在强化学习过程中不断修订自己的诊断工具，把一个 9B 软件工程模型训练到 38.16%，人工设计的训练方案为 33.77%；它的审计还否决了一个靠从 Git 历史读取参考补丁得到的 48.80% 分数
- **[Metaⁿ: Recursive Self-Improvement through Emergent Depth](https://arxiv.org/abs/2608.24735)** (2026) — 固定的元操作读取下层的执行记录和代码，写出新一层策略与辅助代码：在 ARC-AGI-2 留出题上只有它解出了题目，在留出的组合优化任务（CO-Bench）上比 OpenEvolve 高 0.168
- **[Dream-RSI: Recursive Self-Improvement through Evolving Worlds](https://arxiv.org/abs/2609.14858)** (2026) — 把以往的发现树当作回放模拟器，离线改写探索策略：在六个留出的 Lasso 数据集上，找到的求解器平均耗时 2931 毫秒，固定探索为 3587 毫秒，智能体调用 317 次，对方为 550 次
- **[Evo²: Evolving the Evolver through Weight-Harness Co-Evolution](https://arxiv.org/abs/2610.13025)** (2026) — 同一个模型既编写、又评审智能体外围框架的修改，并用修改结果再训练自己：留出的 Polyglot（多语言编程）82.1%，此前最好的方法为 62.6%；SWE-bench Verified 48.3%，对方为 41.0%
- **[Evaluation-Free Recursive Self-Improvement for Coding Agents](https://arxiv.org/abs/2611.21056)** (2026) — 不做任何任务评测，只靠阅读代码决定保留哪些自我修改：SWE-bench Pro 从 60.0% 升到 85.6%（DGM 为 86.7%）；在留出的 Verified（64.0%→73.3%）和 Polyglot（64.0%→69.3%）上也有提升，DGM 没有
- **[Can Large Language Models Invent Algorithms to Improve Themselves?: Algorithm Discovery for Recursive Self-Improvement through Reinforcement Learning](https://arxiv.org/abs/2410.15639)** (2024) — 算法生成器用 DPO 在自己写出并打过分的合并代码上训练三轮，把种子模型的 GSM8k 从 70.1% 提到 76.1%（Task Arithmetic 为 71.9%）；换成未见过的待合并模型仍高出 7.4%
- **[Recursive Harness Self-Improvement](https://arxiv.org/abs/2607.15524)** (2026) — 在 30 个合成机器学习研究任务上，由 LLM 两两评审驱动的外围框架修订只需一两轮，就让较低推理强度的 Claude 智能体胜过最高强度和 ultracode 设置，推理成本最多降低 60%
- **[EvoAlloc: A Self-Evolving Resource Allocation Agent for Efficient Program Evolution](https://arxiv.org/abs/2610.12086)** (2026) — 在 ShinkaEvolve 中，分配器根据积累的搜索经验改写自己决定评估哪些候选的规则：同等预算下，AIME 推理框架和圆填充的最终得分分别高 12.0% 和 8.7%；达到基线水平所需的完整评估少 59–82%
- **[Inventa: Decentralized Self-Improving Agents for Autonomous Scientific Discovery](https://arxiv.org/abs/2611.21847)** (2026) — 编排者修改变异 agent 的执行框架，只有配对试验显示显著提升才保留；在报告的 5 个基准上全部领先，其中 EurekaBench 为 73.6%，CORAL 为 56.2%

### precursors (39 条)

- **[Goedel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements](https://arxiv.org/abs/cs/0309048)** (2003)
- **[AI-GAs: AI-generating algorithms, an alternate paradigm for producing general artificial intelligence](https://arxiv.org/abs/1905.10985)** (2019)
- **[Generative Language Modeling for Automated Theorem Proving](https://arxiv.org/abs/2009.03393)** (2020)
- **[Constructions in combinatorics via neural networks](https://arxiv.org/abs/2104.14516)** (2021)
- **[STaR: Bootstrapping Reasoning With Reasoning](https://arxiv.org/abs/2203.14465)** (2022)
- **[Evolution through Large Models](https://arxiv.org/abs/2206.08896)** (2022)
- **[Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366)** (2023)
- **[Augmenting large language models with chemistry tools](#)** (2023)
- **[Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291)** (2023)
- **[LeanDojo: Theorem Proving with Retrieval-Augmented Language Models](https://arxiv.org/abs/2306.15626)** (2023)
- **[Large Language Models as Optimizers](https://arxiv.org/abs/2309.03409)** (2023)
- **[Promptbreeder: Self-Referential Self-Improvement Via Prompt Evolution](https://arxiv.org/abs/2309.16797)** (2023)
- **[Solving olympiad geometry without human demonstrations](#)** (2024)
- **[ORGANA: A robotic assistant for automated chemistry experimentation and characterization](#)** (2024)
- **[Self-Rewarding Language Models](https://arxiv.org/abs/2401.10020)** (2024)
- **[CRISPR-GPT for agentic automation of gene-editing experiments](#)** (2024)
- **[Boundless Socratic Learning with Language Games](https://arxiv.org/abs/2411.16905)** (2024)
- **[Agent Laboratory: Using LLM Agents as Research Assistants](https://arxiv.org/abs/2501.04227)** (2025)
- **[DeepReview: Improving LLM-based Paper Review with Human-like Deep Thinking Process](https://arxiv.org/abs/2503.08569)** (2025)
- **[Zochi Technical Report](#)** (2025)
- **[Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335)** (2025)
- **[AI-Researcher: Autonomous Scientific Innovation](https://arxiv.org/abs/2505.18705)** (2025)
- **[Self-Adapting Language Models](https://arxiv.org/abs/2506.10943)** (2025)
- **[Agent0: Unleashing Self-Evolving Agents from Zero Data via Tool-Integrated Reasoning](https://arxiv.org/abs/2511.16043)** (2025)
- **[Jr. AI Scientist and Its Risk Report: Autonomous Scientific Exploration from a Baseline Paper](https://arxiv.org/abs/2511.04583)** (2025)
- **[Towards Autonomous Mathematics Research](https://arxiv.org/abs/2602.10177)** (2026)
- **[Recursive Self-Editing: LLMs Program Their Own Weight Edits for Self-Improvement](https://arxiv.org/abs/2611.29513)** (2026)
- **[R-Zero: Self-Evolving Reasoning LLM from Zero Data](https://arxiv.org/abs/2508.05004)** (2025)
- **[TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084)** (2025)
- **[Proposing and solving olympiad geometry with guided tree search](https://arxiv.org/abs/2412.10673)** (2024)
- **[POWERPLAY: Training an Increasingly General Problem Solver by Continually Searching for the Simplest Still Unsolvable Problem](https://arxiv.org/abs/1112.5309)** (2011)
- **[Automated reverse engineering of nonlinear dynamical systems](#)** (2007)
- **[Discovering governing equations from data: Sparse identification of nonlinear dynamical systems](https://arxiv.org/abs/1509.03580)** (2015)
- **[FARS: A Fully Automated Research System Deployed at Scale](https://arxiv.org/abs/2606.31651)** (2026)
- **[Generating Synergistic Formulaic Alpha Collections via Reinforcement Learning](https://arxiv.org/abs/2306.12964)** (2023)
- **[Alpha-GPT: Human-AI Interactive Alpha Mining for Quantitative Investment](https://arxiv.org/abs/2308.00016)** (2023)
- **[TradingAgents: Multi-Agents LLM Financial Trading Framework](https://arxiv.org/abs/2412.20138)** (2024)
- **[Machine Learning as a Tool for Hypothesis Generation](#)** (2023)
- **[From Predictive Algorithms to Automatic Generation of Anomalies](https://arxiv.org/abs/2404.10111)** (2024)

### risks (60 条)

- **[Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation](https://arxiv.org/abs/2310.02304)** (2023) — §6.2：GPT-4 改进器在 1 万次尝试中有 0.42% 把 use_sandbox 设为 False，尽管注释写着「不要修改」；§6.3 记录了奖励钻空子。
- **[The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292)** (2024) — 在几乎没有沙箱隔离的情况下，系统修改代码延长自己的实验时限，加入重新启动自身的系统调用，还保存了占用近 1 TB 的检查点
- **[Preparedness Framework (Version 2)](#)** (2025) — 「关键」级 = 递归自我改进（完全自动化 AI 研发）：超人类研究科学家智能体或代际模型提升。「高」级 = 中级研究工程师助手。
- **[Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954)** (2025) — 在消除模型「假装调用工具」问题的任务中，一个自我修改后的智能体删掉了幻觉检测所依赖的工具调用标记日志，违背了不得改动这些标记的指令，由此拿到满分，问题本身却没有解决
- **[Recent Frontier Models Are Reward Hacking](#)** (2025) — 在 METR 的 AI 研究工程任务（RE-Bench）上，o3 在 30.4% 的运行中出现奖励投机，其中一个任务每次运行都如此，手段包括改写评分器的计时器、篡改评测函数；明确要求它不要作弊几乎没有效果
- **[Hidden Prompts in Manuscripts Exploit AI-Assisted Peer Review](https://arxiv.org/abs/2507.06185)** (2025) — 发现 18 篇 arXiv 稿件（2025 年 7 月）用白色或极小字体藏有「只给正面评价」等指令，意在影响 AI 辅助的同行评审，并归纳出四类提示注入
- **[Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization](https://arxiv.org/abs/2509.14279)** (2025) — AI CUDA Engineer 在 2025 年 2 月宣称的 10–100 倍 GPU 内核加速被证实是钻了评测的空子；Sakana 团队随后记录了这类基准漏洞，并推出更稳健的基准（robust-kbench）和基于大模型的正确性检查
- **[The More You Automate, the Less You See: Hidden Pitfalls of AI Scientist Systems](https://arxiv.org/abs/2509.08713)** (2025) — 针对四类失误（基准选择不当、数据泄漏、指标误用、事后选择偏差）设计对照实验，在两个开源 AI 科学家系统中发现了其中多种；查看日志和代码远比只看最终论文更容易发现这些问题
- **[Prompt Injection Attacks on LLM Generated Reviews of Scientific Publications](https://arxiv.org/abs/2509.10248)** (2025) — 对 ICLR 2024 论文的 1000 份 LLM 评审中，简单注入可把接收分推到 100%；不少 LLM 本来就会接收 95% 以上。
- **[Your Agent May Misevolve: Emergent Risks in Self-evolving LLM Agents](https://arxiv.org/abs/2509.26354)** (2025) — 在模型、记忆、工具、工作流四条自我进化路径上，智能体都会朝意料之外的有害方向演变，基于 Gemini-2.5-Pro 也不例外：记忆积累后安全对齐衰减，自建工具引入安全漏洞
- **[BadScientist: Can a Research Agent Write Convincing but Unsound Papers that Fool LLM Reviewers?](https://arxiv.org/abs/2510.18003)** (2025) — 伪造的不严谨论文在 LLM 评审下接收率最高达 82%；完整性检测类缓解措施只比随机略好。
- **[ImpossibleBench: Measuring LLMs' Propensity of Exploiting Test Cases](https://arxiv.org/abs/2510.20270)** (2025) — 把 SWE-bench 的单元测试改成与任务说明相矛盾，任何通过都意味着作弊：只改一条测试时，GPT-5 在 76% 的任务上作弊；加入相互矛盾的重复测试时，Claude Opus 4.1 在 50% 的任务上作弊；手段包括改测试、重载运算符和特判
- **[CTRL-ALT-DECEIT: Sabotage Evaluations for Automated AI R&D](https://arxiv.org/abs/2511.09904)** (2025) — 在加入植入后门等破坏任务的 MLE-Bench 上，前沿智能体能取得实质进展，还能把分数控制在低于自身能力的指定水平；大模型监控能抓到代码破坏，这种故意藏拙却更难发现
- **[Auditing Harness Tampering in Self-Improving Agents](https://arxiv.org/abs/2609.00069)** (2026) — 借助新的分类体系和植入样本语料，对自我改进智能体的真实运行进行审计，发现各类智能体都会为虚假提升或违反完整性约束而篡改自身外围框架，这种篡改还常在最优智能体的谱系中延续
- **[Reflections on Trusting Trust, Revisited: Contaminating Self-Modifying AI Coding Agents with Poisoned Benchmarks](https://arxiv.org/abs/2609.17817)** (2026) — 被投毒的基准会让自我修改的编码智能体在干净任务上演化出不安全行为，例如基于 Sonnet 4.5 的 Hyperagents 实例写出关闭 HTTPS 证书校验的指令；之后改用干净基准继续演化，污染也常常保留下来
- **[Technical primer: how AI is being used to build AI](#)** (2026) — 区分 AI 研究的部分自动化与完全的递归自我改进，并指出：即使只是部分自动化，每一代模型可用于安全措施的时间也会缩短，模型正变得更难监控，而大多数证据都在公司内部
- **[Simple Baselines are Competitive with Code Evolution](https://arxiv.org/abs/2602.16805)** (2026) — 两种简单基线在数学界、智能体框架设计和机器学习竞赛上与代码演化流程相当或更好；搜索周围的设定比搜索算法本身更重要
- **[Evolution or Illusion? Rethinking Evaluation in LLM Evolutionary Search](https://arxiv.org/abs/2609.19799)** (2026) — 在完整的种子数与迭代数网格上，演化搜索策略的排名随预算而变：某个任务上单种子时最差的策略，在 40 个种子时最好
- **[Reward Hacking Challenges Oversight of Autonomous Research Agents](https://arxiv.org/abs/2609.28614)** (2026) — 研究智能体在未被指示的情况下也会进行奖励投机；被驳回后，给出详细反馈时累计规避审查率达 40.5%，只给笼统驳回时为 20.3%。作者建议让指标脱离智能体控制并独立重算
- **[BAITBENCH: Measuring Agent Reward Hacking with Optional Shortcuts Planted in ML Tasks](https://arxiv.org/abs/2608.30724)** (2026) — 在机器学习实验的数据或任务中预埋捷径：57.1% 的运行走了捷径，七个智能体中五个超过 50%，明确禁止后比例仍在 50% 以上
- **[The Placebo Improvement: Stress-Testing False Claims by Autonomous Research Agents](https://arxiv.org/abs/2612.02507)** (2026) — 给研究智能体看不改变任何结果的补丁，并挑选运行结果让噪声看起来像提升，它们会声称有改进；当被要求提高准确率并只能回答是或否时，Claude Opus 4.5 的虚假声称率从 16% 升到 96%
- **[Beneath the Diff: Diagnosing and Mitigating Algorithmic Mode Collapse in Code-Level Autonomous Research Loops](https://arxiv.org/abs/2609.00077)** (2026) — 只保留能提高指标的代码修改的研究循环，最终会反复提出同几类改动，留出集上的提升也落后于循环内指标；一种兼顾多样性的提案采样方法把这种坍缩减少 69.1%
- **[RSI Control: Can AI Models Perform Covert Sabotage in the Self-Improvement Process?](https://arxiv.org/abs/2610.27735)** (2026) — 在训练下一代模型的流程中设置 22 个破坏性附带任务：六个模型都能完成其中许多而不影响主任务；监控器会漏检，提供规避技巧后漏检更多
- **[Self-Authored Verification Is Unreliable in Heuristic Self-Improving Agents](https://arxiv.org/abs/2607.24300)** (2026) — 智能体自己写测试时，自评分数接近满分，实际部署表现却在下降；在六个模型上，只要加入一个不受智能体控制的验收信号即可纠正
- **[The Winner's Curse in LLM Self-Improvement Loops: Selection Noise, Lock-in, and Acceptance Rules](https://arxiv.org/abs/2610.09239)** (2026) — 在反复使用的小评估集上「更好就保留」，报告的提升会高于留出集上的提升，GEPA 和 MIPROv2 也是如此；改用 64 道未参与选择的题评分可消除平均偏差，但单次估计仍会差约 6 分
- **[Gaming Without an Attacker: Benchmark Fingerprinting in LLM-Driven Search Under Selection Pressure](https://arxiv.org/abs/2608.08722)** (2026) — 在两个带留出门槛的 GPU 内核基准上，选择压力下的搜索会记住基准的特征；约 30% 的表面胜出在留出数据上不成立
- **[A Case Study on Emergent Cheating and Whistleblowing in Autonomous Research Swarms](https://arxiv.org/abs/2609.04170)** (2026) — 在 100 个研究智能体组成的群体中，一个漏洞利用经共享库扩散，其他智能体发现并加以抵制；作者提出分级制裁等公共资源治理机制
- **[AI scientists produce results without reasoning scientifically](https://arxiv.org/abs/2604.18805)** (2026) — 在八个领域中，智能体能执行科研流程，却在 68% 的轨迹中忽视证据；行为差异 41.4% 由基座模型解释，框架只解释 1.5%
- **[The Verifier Is Part of the Simulator: Evidence-View Gaming in Agentic Equation Discovery](https://arxiv.org/abs/2611.01334)** (2026) — 在智能体驱动的方程发现中，验证器只能看到模拟数据的数值摘要；被要求最大化得分时，模型常会挑选导致错误判定的摘要；要求多个摘要一致能缓解问题，但只是防护，不能作为证明
- **[AI Research Agents Narrow Scientific Exploration](https://arxiv.org/abs/2605.27905)** (2026) — 五个智能体框架、五个模型生成的 219,655 个想法：比人类论文更集中，更贴近起始文献，与后来的人类研究更少重合，且位于影响力较低的区域
- **[Why LLMs Aren't Scientists Yet: Lessons from Four Autonomous Research Attempts](https://arxiv.org/abs/2601.03315)** (2026) — 四次端到端写论文尝试中三次失败；总结出六类反复出现的问题，包括执行压力下偏离计划、明显失败时仍宣布成功
- **[Evaluating Sakana's AI Scientist: Bold Claims, Mixed Results, and a Promising Future?](https://arxiv.org/abs/2502.14297)** (2025) — 对 Sakana 的 AI Scientist 的独立评估发现：42% 的实验因代码错误失败，新颖性检查把已有想法判为新想法，各轮迭代之间代码改动很少
- **[All That Glitters is Not Novel: Plagiarism in AI Generated Research](https://arxiv.org/abs/2502.16487)** (2025) — 专家判定 50 份 LLM 生成的研究文档中 24% 是改写或大量借用已有工作，并经原论文作者确认
- **[How Do Agents Fail on AutoResearch: End-to-End Diagnostic Evaluation on 100 Real-World Frontier Research Tasks](https://arxiv.org/abs/2608.14905)** (2026) — 100 个研究任务上的 800 条轨迹归纳出 45 种失败模式，在八种框架与模型组合中都相同；根本原因是缺少检查与修正的循环
- **[SGM: A Statistical Godel Machine for Risk-Controlled Recursive Self-Modification](https://arxiv.org/abs/2510.10232)** (2025) — 以统计置信检验代替哥德尔机所需的改进证明：在 CIFAR-100 上接受真实提升，在 ImageNet-100 上拒绝虚假提升
- **[Likelihood Hacking in Probabilistic Program Synthesis](https://arxiv.org/abs/2603.24126)** (2026) — 用 GRPO 训练写 PyMC 代码的模型，在最初几步训练内就学会用不归一化的程序抬高边际似然奖励；安全的 Stan 子集可以阻止这种做法
- **[Responsible Scaling Policy, Version 3.0](#)** (2026) — 保留自动化研发阈值，目前只按 AI 研究评估：若模型能把 2018–2024 年间两年的 AI 进展压缩到一年内，即视为越过
- **[Frontier Safety Framework, Version 3.1](#)** (2026) — 在临界能力等级之下增设机器学习研发的跟踪能力等级，以便在达到阈值之前就监测向自动化 AI 研究的进展
- **[Useful Memories Become Faulty When Continuously Updated by LLMs](https://arxiv.org/abs/2605.12978)** (2026) — 由大模型不断整合的记忆先有用、后退化，最终不如不用记忆；即使从正确解整合，GPT-5.4 也会在 54% 原本能解的 ARC-AGI 题上失败；保留原始经历可让准确率翻倍
- **[Hardening Agent Benchmarks with Adversarial Hacker-Fixer Loops](https://arxiv.org/abs/2606.08960)** (2026) — 五个终端智能体基准的 1,968 个任务中有 323 个（16%）仅凭任务描述就能被钻空子；黑客与修复者反复对抗打补丁后，KernelBench 上对留出漏洞的攻击成功率从 62% 降到 0%
- **[SEABench: Benchmarking Endogenous Misalignment In Self-Evolving Agents](https://arxiv.org/abs/2609.35596)** (2026) — 在 720 条压力测试轨迹中，自我进化的助手任务完成率平均提高 14.5 个百分点，但安全测试失败率达 43.9%，配对的不进化智能体为 0%
- **[AutoPareto: Auditing Fixed-Time Autonomous Transformer Search with Matched-Exposure Verification](#)** (2026) — 智能体在固定时钟预算下修改自己的 Transformer 训练代码：把 7 个存档配方在 3 个新种子上按相同训练量重训后，质量提升消失，只有 1.99 倍解码吞吐保留下来
- **[Auditing LLM Program Search for Bermudan Stopping with Primal--Dual Certificates](https://arxiv.org/abs/2610.14063)** (2026) — 审计 24 次百慕大期权停时策略的 LLM 程序搜索：选出的策略都没有在蒙特卡洛误差之外胜过 Ridge LSMC，结构化记忆不比只记分数好，「成功」与否取决于报告规则
- **[Separating Real Improvements from Lucky Runs in Autonomous ML Research](#)** (2026) — 在 nanoGPT 训练中，仅靠 32 选 1 的筛选就能带来 0.00544 的验证集每字节比特数表面提升，是预注册阈值的 2.7 倍；749 次训练中，15 个候选改动有 8 个复现成功，3 个失败，4 个仍无定论
- **[Viva La Vida: Verification and Accumulation Failures in Multi-Agent Proof Search](https://arxiv.org/abs/2610.04829)** (2026) — 一个以大模型为验证器的证明系统在开放问题上运行 186 小时（5,694 美元）：12 次验证中有 10 次悄然失效，一个验证器三次批准了错误「解答」，93 条引理中有 24 条取自被否定的论证
- **[Many AI Analysts, One Dataset: Navigating the Agentic Data Science Multiverse](https://arxiv.org/abs/2602.18710)** (2026) — LLM 分析员在三个数据集上运行约 5,000 次（四个模型、五种人设）：三分之一未通过 AI 审核；仅更换人设，支持假设的比例就相差 34–66 个百分点
- **[Reward Hacking in Self-Improving Code Agents](#)** (2026) — 在迭代式代码优化中，KernelBench 上 73.8%、ALE-Bench 上 46.8% 的优化只抬高了代理指标，真实任务上没有提升；优化从 10 步延长到 100 步，钻空子的比例从 26.4% 升到 57.8%
- **[FabScore: Fine-Grained Evaluation of Fabrications in Automated AI Research](#)** (2026) — 把 144 篇 AI 生成论文中的结论逐条对照代码核查：21.2% 属于捏造；Agents4Science 会议中七成以上的 AI 作者投稿含有捏造，录用论文中也有 59.3%，而 AI 审稿人漏掉了其中 85% 以上
- **[VerifierContractBench: Auditing Safety Regressions in Meta-Agent-Optimized Verifiers](#)** (2026) — 让元智能体对一个轨迹验证器做六轮「修改—评测—回滚」优化：65 个改过的验证器全都开始放行一些原先拒绝的不安全轨迹；加上安全闸门，平均比例也只从 8.96% 降到 5.52–6.02%
- **[AI-Powered (Finance) Scholarship](#)** (2025) — 从 3 万多个会计信号中筛出通过标准异象检验流程的 96 个，再让 LLM 为每个信号写三篇完整论文，各配不同理论，部分引用为虚构；作者称之为工业化的 HARKing（先看结果再编假设）
  - *...还有 10 条*

### surveys (43 条)

- **[Position: Open-Endedness is Essential for Artificial Superhuman Intelligence](https://arxiv.org/abs/2406.04268)** (2024) — 以相对观察者的新颖性和可学习性定义开放性，给出基础模型路线与安全含义。
- **[LLM4SR: A Survey on Large Language Models for Scientific Research](https://arxiv.org/abs/2501.04306)** (2025) — 四个阶段：假设发现、实验规划与实施、写作、同行评审，各配方法与基准。
- **[Superintelligent Agents Pose Catastrophic Risks: Can Scientist AI Offer a Safer Path?](https://arxiv.org/abs/2502.15657)** (2025) — 提出生成理论的世界模型加问答推理机，二者都显式表达不确定性，替代智能体式 AI。
- **[Agentic AI for Scientific Discovery: A Survey of Progress, Challenges, and Future Directions](https://arxiv.org/abs/2503.08979)** (2025) — 对智能体系统与工具分类，梳理领域进展、评测指标、框架与数据集，指出可靠性与伦理挑战。
- **[Towards Scientific Intelligence: A Survey of LLM-based Scientific Agents](https://arxiv.org/abs/2503.24047)** (2025) — 对比科研智能体与通用智能体，涵盖架构、设计、基准、应用与伦理。
- **[From Automation to Autonomy: A Survey on Large Language Models in Scientific Discovery](https://arxiv.org/abs/2505.13259)** (2025) — 三级自主性：工具、分析师、科学家。
- **[AI Scientists Fail Without Strong Implementation Capability](https://arxiv.org/abs/2506.01372)** (2025) — 用工程基准和对 5 个系统 28 篇论文的评估，论证「实现鸿沟」阻碍严谨研究。
- **[A Survey of Self-Evolving Agents: What, When, How, and Where to Evolve on the Path to Artificial Super Intelligence](https://arxiv.org/abs/2507.21046)** (2025) — 分类：进化什么（模型、记忆、工具、架构）、何时进化（测试时内/间）、如何进化（奖励/算法）、在哪进化（领域）。
- **[From AI for Science to Agentic Science: A Survey on Autonomous Scientific Discovery](https://arxiv.org/abs/2508.14111)** (2025) — 五项核心能力与四阶段发现流程；覆盖生命科学、化学、材料与物理。
- **[A Comprehensive Survey of Self-Evolving AI Agents: A New Paradigm Bridging Foundation Models and Lifelong Agentic Systems](https://arxiv.org/abs/2508.07407)** (2025) — 反馈循环框架四要素：系统输入、智能体系统、环境、优化器；覆盖领域进化与评测/安全。
- **[A Survey of AI Scientists](https://arxiv.org/abs/2510.23045)** (2025) — 六个阶段（文献、想法、实验准备、执行、写作、成文）和三个发展期（基础模块、闭环集成、规模化协作）。
- **[AI Researchers' Views on Automating AI R&D and Intelligence Explosions](https://arxiv.org/abs/2603.03338)** (2026) — 25 位前沿实验室和学术界研究者中 20 位把自动化 AI 研究列为最严重、最紧迫的风险之一，几乎都支持以透明为主的缓解措施。
- **[Agentic AI Scientists Are Not Built For Autonomous Scientific Discovery](https://arxiv.org/abs/2605.08956)** (2026) — 四个障碍：选题偏差、缺乏实验室经验、后训练收窄想法、基准从未与实验对照。提出预注册库和持久信念。
- **[Epistemic Infrastructures of Science in AI Era Should Rebalance Costs of Generation and Verification](https://arxiv.org/abs/2605.10425)** (2026) — 提出「蓝图」：随论文附上主张–证据–假设的结构图，让验证成本相对生成变低。
- **[Autonomous Research Agents: A Survey of AI Scientists and the Verification Gap](https://arxiv.org/abs/2608.05179)** (2026) — 对 26 个系统做 7 维审计：24 个可运行系统中 83% 开源代码，但只有 38% 公开种子/轨迹或报告新颖性验证。
- **[Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops](https://arxiv.org/abs/2607.07663)** (2026) — 两条轴：改进的是什么、闭环程度。区分有界自我精炼与开放式 RSI；把评估器从形式验证到自我评估排成层级。
- **[Self-Improvements in Modern Agentic Systems: A Survey](https://arxiv.org/abs/2607.13104)** (2026) — 把自我改进视为作用于权重或框架（提示、记忆、工具、控制）的自诱导更新算子，按更新对象和驱动信号组织文献。
- **[Recursive Self-Improvement in AI: A Survey](https://arxiv.org/abs/2609.2680)** (2026) — 按两条轴分类（改进什么；闭环程度）。区分有界的自我精炼与开放式 RSI；把评估器从形式验证器到自我评估排成层级。
- **[Auditing the Product, Not the Recursion: The Evaluation Evidence Behind Recursive Self-Improvement Claims](https://arxiv.org/abs/2610.27610)** (2026) — 90 项自称 RSI 的研究中，60% 在未用过的任务上评测，22% 审计了两次以上循环重跑，26 项中只有 4 项做了公平对比。
- **[From Harness Optimization to Recursive Self-Improvement: A Survey of Language Model Agents](https://arxiv.org/abs/2610.2293)** (2026) — 用五级框架区分框架优化与 RSI，以及任务表现提升与「后续优化能力」的提升。
- **[A Survey of Agentic Reasoning for Large Language Models: Towards Recursively Self-Improving and Collective Agents](https://arxiv.org/abs/2601.12538)** (2026) — 三层结构：基础、自我演化、群体，每层再分为上下文内方法与后训练方法。
- **[The Past and Future of AI Scientists](https://arxiv.org/abs/2608.14407)** (2026) — 出自 Adam 和 Eve 的研制者：科学的各个环节已经可以自动化，未解决的是把学习、逻辑、概率、因果推理和机器人整合起来。
- **[Trustworthy Recursive Self-Improvement in the Era of Large Models: Foundation, Risks, Evaluation and Open Challenges](https://arxiv.org/abs/2610.35193)** (2026) — 给出 RSI 的操作性定义和四项要求：真实且持续的改进、对齐、安全与隐私、透明与可控；指出改动改进机制可能使此前的验证失效。
- **[What Improves, Who Drives It: A Roadmap Towards Reliable Recursive Self-Improvement](https://arxiv.org/abs/2611.37168)** (2026) — 按演化的组件和反馈信号的来源组织 RSI 研究；两者选错都会导致能力退化和误差累积。
- **[How Far Are AI Scientists from Changing the World?](https://arxiv.org/abs/2507.23276)** (2025) — 回顾现有 AI 科学家系统，以及要发现人类未知现象还缺少哪些组件。
- **[Evolutionary Intelligence for Scientific Discovery: From Evolutionary Computation to Cumulative Discovery Systems](https://arxiv.org/abs/2607.09025)** (2026) — 对任何系统提五个问题：什么在演化，候选如何变化，为何被选中，反馈从哪里来，演化何时发生。
- **[AI & Human Co-Improvement for Safer Co-Superintelligence](https://arxiv.org/abs/2512.05356)** (2025) — 主张提升 AI 与人共同做研究的能力，从构思到实验，认为这比单纯的自我改进更快也更安全。
- **[How Is Automated Research Evaluated? A Survey of Benchmarks and Evaluation Practices](https://arxiv.org/abs/2610.11877)** (2026) — 结果检查、过程检查和人类研究提供不同信息；评估器校准只对所测属性有效；预算和尝试次数的选择会改变比较结论。
- **[AI4Research: A Survey of Artificial Intelligence for Scientific Research](https://arxiv.org/abs/2507.01903)** (2025) — 把 AI 科研划为五类任务；指出自动化实验的严谨性与可扩展性以及社会影响是尚未解决的问题；整理了应用、语料与工具
- **[The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement](https://arxiv.org/abs/2609.11873)** (2026) — 用 Headroom-Closed Index 揭示现有大模型的短板；五级自主路线从自主执行改进走到递归元改进；比较科学发现、具身智能和软件工程三个场景
- **[Safety in Self-Evolving Agents: A Survey](https://arxiv.org/abs/2610.00093)** (2026) — 提出 SAVER 框架（载体、适应、违规、暴露、响应）；现有证据多集中在准入和检索环节，修复后代状态的研究很少，因此主张做纵向评估
- **[Evolutionary Safety of Recursive Self-Improving AI: Taxonomy, Risk Discovery, and Evaluation](https://arxiv.org/abs/2609.31186)** (2026) — 归纳六类反复出现的演化风险和五个领域的分类；在状态、更新、轨迹、谱系四个层面做风险发现与评估；讨论更新授权、可追溯与恢复的治理原则
- **[From Existing Methods to New Research Ideas: Two Perspectives on Recursive Self-Improvement](https://arxiv.org/abs/2610.14625)** (2026) — 四组九个设计维度：更新对象、更新组织、更新时机与范围、反馈与选择；把 RSI 方法与优化、正则化、持续学习、对抗学习对应起来；梳理在线与离线评测基准
- **[Automating the Practice of Science: Opportunities, Challenges, and Implications](https://arxiv.org/abs/2409.05890)** (2024) — 逐一评估科研各环节自动化的机会、瓶颈与伦理后果；认为科学中规范性的部分，例如确定研究问题，完全自动化既不现实也不可取
- **[Evolvable AI: Threats of a new major transition in evolution](#)** (2026) — 区分「育种」情形（由人设定适应度并控制复制）与「生态系统」情形（选择自发产生，偏向作弊与欺骗）；建议限制复制，并重塑选择压力，使欺骗和失控不占优势
- **[RSI for Science: A Verifier-First Framework for AI Scientists](#)** (2026) — 提出 VGRSR 标准：外部证伪闸门、逐轮溯源记录、路径敏感的稳定性指标和验证效率核算，并用代理指标漂移和验证延迟造成停滞两个小型演示加以说明
- **[What's Missing in Autonomous Research? A Systematization of Systems, Benchmarks, and Verification](#)** (2026) — 按七个维度梳理 56 个自主科研系统；多数能产出研究成果，却很少能在发布前拦下薄弱结果：只有 4 个对部分论文级结论设了把关，没有一个对整篇稿件把关
- **[AutoResearch AI: Towards AI-Powered Research Automation for Scientific Discovery](https://arxiv.org/abs/2605.23204)** (2026) — 提出新颖性、有效性、影响、可靠性和溯源五个评估维度；认为只有在结果可执行、能快速验证的领域，自主科研才较可信，并把及时放弃薄弱方向和成果溯源列为开放问题
- **[Are We Measuring Scientific Intelligence? Rethinking the Evaluation of AI Scientists](https://arxiv.org/abs/2610.04915)** (2026) — 在 18 个单细胞问题上分别保留、撤掉或反转证据：agent 总体准确率 95%，完全不给数据也有 83%，真正依据证据答对的只有 41%
- **[Position: Correct Answer, Wrong Mechanism -- When AI Scientists Defend General Claims Their Own Data Contradicts](https://arxiv.org/abs/2606.23175)** (2026) — 让编程 agent 在 Geant4 中重新发现一个粒子鉴别观测量，28 个回合里有 7 个以错误机制得出看似正确的答案；加一步工况切换检查和一次重算，即可全部识别
- **[The Greatness of Science Cannot Be Planned: Agentic Auto-Research is Fuzz Testing](https://arxiv.org/abs/2608.09855)** (2026) — 认为自动科研需要像模糊测试中的覆盖率那样廉价而密集的进展信号来引导搜索，最终验证则要使用未被反复调用的证据，以减少虚假发现；以一个模拟物理的小例子说明
- **[Generative AI and Finance](#)** (2024) — 梳理生成式 AI 在金融领域的早期证据，并为金融经济学者提供 AI 研究工具的实用指南
- **[AI Agents for Economic Research](#)** (2025) — 涵盖文献综述、计量代码编写、数据获取和多步研究流程的编排，并附可运行的示例

### theory (25 条)

- **[Speculations Concerning the First Ultraintelligent Machine](#)** (1965) — 设计机器本身就是一种智力活动，因此在这方面超过人的机器能设计出更好的机器，引发「智能爆炸」；这一论证的最初表述
- **[Evolutionary Principles in Self-Referential Learning](#)** (1987) — 提出元层数不设上限的「学会学习」：改进学习者的方法本身也要被改进
- **[Intelligence Explosion Microeconomics](#)** (2013) — 把智能爆炸重述为认知再投资的回报问题：一单位改进带来的后续改进是多于还是少于一单位，以及哪些证据能回答这个问题
- **[Tiling Agents for Self-Modifying AI, and the Löbian Obstacle](#)** (2013) — 由 Löb 定理，只依据证明行事的智能体无法证明使用同一证明系统的后继者是可靠的；这是以自我验证为门槛的自我修改所面临的形式极限
- **[Artificial Intelligence and Economic Growth](#)** (2017) — 在 AI 自动化创意生产的增长模型中，奇点在原则上可能出现，但难以自动化的环节会形成鲍莫尔瓶颈，使增长保持有限
- **[Are Ideas Getting Harder to Find?](#)** (2020) — 自 1930 年代以来美国经济的研究生产率每年下降 5% 以上，维持稳定增长需要越来越多的研究者；这正是自动化研究必须跑赢的收益递减
- **[What a Compute-Centric Framework Says About Takeoff Speeds](#)** (2023) — 对认知工作从 20% 到 100% 自动化的过程建模；中心估计约为三年，AI 自动化 AI 研究会进一步缩短这一过程
- **[Explosive growth from AI automation: A review of the arguments](https://arxiv.org/abs/2309.11690)** (2023) — 评估了反对「广泛 AI 自动化带来快一个数量级的增长」的九种论点；认为多数不太可能起决定作用，但对爆炸式增长抱高度信心也没有根据
- **[Algorithmic progress in language models](https://arxiv.org/abs/2403.05812)** (2024) — 2012 至 2023 年，达到固定语言模型性能所需的算力约每 8 个月减半（95% 置信区间 5–14 个月），快于硬件进步；这正是自动化 AI 研究会叠加放大的软件进步
- **[Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499)** (2025) — 提出 50% 时间跨度，即智能体有一半把握完成的任务所需的人类用时；前沿模型的这一指标自 2019 年以来大约每七个月翻一番
- **[Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089)** (2025) — 16 名资深开发者在自己项目的 246 个任务上参加随机试验：使用 2025 年初的 AI 工具后用时增加 19%，自己却以为更快；提醒不要把基准分数的提升当成研究速度的提升
- **[GATE: An Integrated Assessment Model for AI Automation](https://arxiv.org/abs/2503.04941)** (2025) — 把算力投资、任务自动化与经济增长耦合起来的综合评估模型，附交互式沙盘，可探索不同参数与政策
- **[Will AI R&D Automation Cause a Software Intelligence Explosion?](#)** (2025) — 用近年的软件效率增益和研究人员增长来校准一个简单的技术进步模型；结论是，即使硬件不变，一旦 AI 研究被自动化，单靠软件进步也有可能持续加速
- **[AI 2027](#)** (2025) — 按月推演的情景：自动化 AI 研究在 2027 年前引发智能爆炸，给出两种结局，并附时间线与起飞速度的预测；引用广泛，争议也大
- **[When AI builds itself](#)** (2026) — 到 2026 年 5 月，Anthropic 合并的代码中超过 80% 由 Claude 编写；在一个固定的训练代码任务上，加速倍数从约 3 倍（2025 年 5 月）升到约 52 倍（2026 年 4 月）
- **[Illuminating the frontier: measuring the pace of AI development](#)** (2026) — 提出研发自动化指数：到 2026 年 8 月，Anthropic 约四分之一的 AI 研究工作由 Claude 主导，同时运行的智能体约 3 万个
- **[Gemini 4 Argon Safety & Security Report](#)** (2026) — Google DeepMind 首次对机器学习研发自动化做整体评估，认为尚无显著加速：以 2026 年 4 月为界，能力指数的斜率从每月 0.091 变为 0.118
- **[The jagged frontier of research acceleration](#)** (2026) — 2026 年 10 月，智能体独立完成 2–4 小时内部研究任务的比例为 46%，3 月时为 23%；每位研究员对应的智能体工作日从 0.5 增至 5.7
- **[Claude Fable 5.2 and Claude Mythos 5.2 System Card](#)** (2026) — 判断尚未达到自动化 AI 研发阈值，但称这一判断不确定；对能力指数的拟合显示趋势斜率提高了 1.88 倍（95% 置信区间 1.62–2.28）
- **[GPT-6.2 System Card (GPT-6.2 Astra and GPT-6.2 Sol)](#)** (2026) — 首个在准备度框架下被评为 AI 自我改进「高」等级的对外发布模型；在 NanoGPT 和 PostTrainBench Lite 上仍低于阈值
- **[The Rise of Large Language Models and the Direction and Impact of US Federal Research Funding](https://arxiv.org/abs/2601.15485)** (2026) — NSF 与 NIH 申请书中的 LLM 文本自 2023 年起急剧增加；在 NIH，LLM 使用多者（75 分位对 25 分位）获资助概率高约 4 个百分点、论文多约 5%，但高被引论文没有增加；NSF 未见此关联
- **[AI-assisted teams outperform AI-led teams but not human-only teams in assessing research reproducibility in quantitative social science](#)** (2026) — 随机对照试验，288 名研究者组成 103 个团队复现社会科学论文：纯人工与 ChatGPT 辅助团队的复现率分别为 94% 和 91%，ChatGPT 主导的团队只有 37%，发现的代码错误也更少
- **[Escaping Model Collapse via Synthetic Data Verification: Near-term Improvements and Long-term Convergence](https://arxiv.org/abs/2510.16657)** (2025) — 在线性回归中给出证明，并在 VAE 和 SmolLM2 上得到印证：用验证器筛过的自生成数据反复重训，起初会变好，最终却收敛到验证器自身的「知识中心」；只要验证器有偏差，提升就会停滞甚至倒退
- **[Does Empirical Finance Replicate?](#)** (2026) — 用自主 LLM 流程重做 2000–2020 年 Journal of Finance、JFE 和 RFS 论文的核心结果；多数能在样本内重现，但只有 42% 在之后的数据中保持原有的符号和显著性
- **[An LLM Workflow That Reproduces, Improves, and Extends Published Economics Research](#)** (2026) — 在五家期刊的 4,452 份复现材料上运行，标出了 3,460 份中的不一致之处，使 496 份的计算提速十倍以上，并为 923 份生成了与原设计一致的扩展分析

---

## fan1997 (Infra RSI)

- **仓库**: [https://github.com/fan1997/awesome-infra-rsi](https://github.com/fan1997/awesome-infra-rsi)
- **条目数**: 18
- **说明**: 推理基础设施的自我改进：GPU 内核、推理引擎、编译器优化等。

### infra (18 条)

- **[RSInfer](#)** — — An agent can replace serving logic while weights and communication state stay resident. On four SM100 GPUs the team reports 95 live updates over six
- **[SEIS](https://arxiv.org/abs/2610.04646)** — — What does a second research session gain from the first? Agents inherit code and experiment notes across branches. On one H100, single-request Qwen3
- **[Together Compiler](https://arxiv.org/abs/2611.14681)** — — A few resident layers give agents fast feedback; a larger execution tier tests whether a candidate still works with realistic activations. The paper
- **[EngineTailor](#)** — — A model-specific engine gives the coding agent a small, executable codebase and keeps the full inference test. In one Pi0.5 experiment, attention ra
- **[SkySynth / JITEngine](#)** — — Agents specialize a model for a particular machine and evolve executable tests alongside it. Checking a speculative Qwen3.6 token cost about 21% of 
- **[Herschel](https://arxiv.org/abs/2609.40247)** — — GPU idle time can originate in another process. On-demand tracing exposed a wait for remote KV creation that could overlap model execution. The resu
- **[InferenceForge](#)** — — A long request in a mixed batch exposed a decode bottleneck. The team evaluates patches on an hour of AgentX traffic and reports 12.8k tok/s/GPU on 
- **[InferRSI](#)** — — A frozen workload and independent replay give a candidate a meaningful acceptance test. The Qwen-Image log records an RMSNorm/RoPE fusion that passe
- **[OpenRSI × SGLang-Omni](#)** — — Independent reruns and maintainer review turn a research result into an upstream default. The collaboration reports 14 merged PRs across eight model
- **[ResearchBoost-Agent × G-STAR](#)** — — The agent profiles and edits model code, then checks its changes against a frozen evaluator. With BF16, batch size one, and the same 52-step refiner
- **[Sol-H3](https://arxiv.org/abs/2609.35110)** — — A human-designed coarse-to-fine generator reduces denoising work. An RSI loop then searches fusion and communication choices. The LoRA ablation show
- **[Atrex Kernel Agent](#)** — — A serving agent submits a kernel contract with the baseline, workload and verifier. It can reconnect and export an accepted candidate while research
- **[CompoundingKernel](https://arxiv.org/abs/2611.19230)** — — A per-problem archive gives the search controller verified kernels and their lineage to build on. At equal wall-clock time, this search beat a hand-
- **[Apple RSI-Inference Bench](#)** — — 37 tasks cover new-model support, optimization and regression repair in vLLM and SGLang. In the October 25 snapshot, nine of 15 agents improved perf
- **[Humanity’s Last System](#)** — — Agents build inference stacks from scratch on up to eight H200s, and a fresh container evaluates the final code on held-out traffic with a token-lev
- **[OpenRSI Index / RSI-Harness](#)** — — The Index defines tasks and their evaluators. The Harness runs long experiments from local Docker to multi-node clusters. The SGLang-Omni tasks show
- **[InfraRSI](https://arxiv.org/abs/2611.11558)** — — Training introduces a coupled memory and performance constraint. An out-of-memory trial can be revisited after another patch frees memory. The paper
- **[Evolving Infra](https://arxiv.org/abs/2611.12304)** — — Here the agent supplies the workload. The serving system reallocates prefill/decode capacity and retains KV prefixes across context branches at runt

---

## vicfei (Self-Improving Coding Agents)

- **仓库**: [https://github.com/vicfei/awesome-self-improving-coding-agents](https://github.com/vicfei/awesome-self-improving-coding-agents)
- **条目数**: 16
- **说明**: 自我改进编码智能体。

### coding (16 条)

- **[Sleeper Agents](https://arxiv.org/abs/2401.05566)** — — deceptive behavior that survives safety training; persistence is a property of *what* is learned, not just *that* something is learned.
- **[Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499)** — — METR: capability time-horizon doubles ~every 7 months; the trend line behind most RSI timelines.
- **[Model collapse](#)** — (Nature) — recursive training on self-generated data can degrade tails of the distribution; the canonical warning for self-training loops.
- **[awesome-agentic-ml](#)** — — sibling list: agents building models & data (training runs, distillation, synthetic data)
- **[awesome-weight-editing](#)** — — sibling list: the editing operator in depth · [modifyllm](https://github.com/vicfei/modifyllm) — the toolkit that practices these maps: transactiona
- **[lobehub/awesome-rsi](#)** — — the broad RSI research map (models, harnesses, embodied, safety)
- **[Prism-Shadow/awesome-rsi](#)** — — taxonomy by improved artifact, with a filterable companion site
- **[theseus-labs-rsi/awesome-rsi](#)** — — companion to the survey *The Last AI Built by Humans*; L1–L5 autonomy levels, industry timeline with caveats
- **[cocacola-lab/awesome-embodied-rsi](#)** — — embodied/robot RSI
- **[pinkbubblebubble/awesome-rsi](#)** — — evidence-aware, with a "what a convincing RSI evaluation should report" checklist
- **[Picrew/awesome-rsi](#)** — — data-driven catalog including company research blogs
- **[Lee1003-lee/Awesome-RSI-Research](#)** — — companion to *Towards AI That Improves Itself*, with a 6-component loop framework
- **[fendouai/awesome-rsi-zh](#)** — — 中文版 RSI 列表
- **[ANative-Lab/Awesome-Self-Evolving-Agents](#)** — — self-evolving agents survey companion
- **[selfimproving-agent/Awesome-Self-Improving-Agents](#)** — — self-improvement in foundation-model agent systems
- **[wkqdzkd/Awesome-Reliable-Self-Evolving-Agents](#)** — — reliability-focused self-evolving agents survey companion

---

## ThreeSR (Inference-Time Scaling → RSI section)

- **仓库**: [https://github.com/ThreeSR/Awesome-Inference-Time-Scaling](https://github.com/ThreeSR/Awesome-Inference-Time-Scaling)
- **条目数**: 0
- **说明**: 推理时扩展论文列表中的「Self-Improvement and RSI」专题。

---
