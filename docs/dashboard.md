# 🩺 RSI 流水线仪表盘

> 生成于 2027-01-02T12:54:08.906737+00:00（`python scripts/health.py`）。单一入口：状态 / 待审 / 范围外 / 失败 / 召回 / 周趋势。

## 状态总览

| 状态 | 数量 |
| --- | --- |
| discovered | 819 |
| deduped | 0 |
| classified | 1783 |
| enriched | 0 |
| summarized | 0 |
| pending_review | 2586 |
| approved | 0 |
| published | 0 |
| rejected | 224 |
| archived | 0 |
| failed | 0 |

总计 **5412** 条 · 许可证分布: copyleft=5, permissive=148, unknown=5259

信号覆盖: judge 0/0 verified · has_code 0 · has_dataset 0 · 范围外 258

## 待审 Top 10（按综合分）

- [Awesome Reliable Self-Evolving Agents](https://github.com/wkqdzkd/awesome-reliable-self-evolving-agents) `None` `unknown` ★0.00
- [Awesome Self-Evolving Agents](https://github.com/xmudeeplit/awesome-self-evolving-agents) `None` `unknown` ★0.00
- [FrontisAI Awesome Self-Improving Agents](https://github.com/frontisai/awesome-self-improving-agents) `None` `unknown` ★0.00
- [Awesome Recursive Self-Improvement](https://github.com/natnew/awesome-recursive-self-improvement) `None` `unknown` ★0.00
- [CoEvoSkills: Self-Evolving Agent Skills via Co-Evolutionary Verification](https://arxiv.org/abs/2604.01687) `None` `unknown` ★0.00
- [Rethinking Self-Evolving Agents: Do We Still Need Prescribed Optimization Pipelines?](https://arxiv.org/abs/2608.09629) `None` `unknown` ★0.00
- [SEA-Eval: A Benchmark for Evaluating Self-Evolving Agents Beyond Episodic Assessment](https://arxiv.org/abs/2604.08988) `None` `unknown` ★0.00
- [Self-Aware Recursively Self-Improving Agents for Personal Singularity: A Goal-, Scope-, Tool-, and Benchmark-Driven Multi-Agent Architecture](https://arxiv.org/abs/2607.12254) `None` `unknown` ★0.00
- [Self-Evolving Agents as Dynamic Graph Transformation: A Survey and New Perspective](https://arxiv.org/abs/2608.18104) `None` `unknown` ★0.00
- [Self-Play Meets Skill Evolution: Self-Evolving Search Agents that Pose, Solve, and Remember](https://arxiv.org/abs/2607.29468) `None` `unknown` ★0.00

批准: `python scripts/pipeline.py review --approve <id> --reviewer 名字`

## 范围外待人工裁决

- [yebof/quant-agent](https://github.com/yebof/quant-agent) — no-rsi-signal
- [Richchen-maker/openclaw-multi-agent-team](https://github.com/Richchen-maker/openclaw-multi-agent-team) — no-rsi-signal
- [15087312/cortex_agent](https://github.com/15087312/cortex_agent) — no-rsi-signal
- [Fanhua041027/Symbiotic-Cognitive-Immune-System-Agent](https://github.com/Fanhua041027/Symbiotic-Cognitive-Immune-System-Agent) — no-rsi-signal
- [Hyperagents](https://arxiv.org/abs/2603.19461) — no-rsi-signal
- [Yang1999code/controllable-agent](https://github.com/Yang1999code/controllable-agent) — no-rsi-signal
- [redmaplewww/DeepReason-Agents-Framework](https://github.com/redmaplewww/DeepReason-Agents-Framework) — no-rsi-signal
- [Spatial-RSI: Recursive Harness Evolution for Agentic Spatial Reasoning](https://arxiv.org/abs/2612.42406) — no-rsi-signal
- [RUA-RSI: Robot-Use Agents That Build Worlds to Recursively Improve Themselves](https://arxiv.org/abs/2612.43061) — no-rsi-signal
- [Omni Agents' Last Exam](https://huggingface.co/papers/2612.48994) — no-rsi-signal

确需收录: `review --approve <id> --force-scope`（显式人工越权，留审计）。

## 失败与重试

failed: **0** 条。`python scripts/pipeline.py retry` 按指数退避重试。

## 召回反馈

参照 3547 篇，漏判 47 篇（从未抓到 0）→ 建议关键词：暂无
（详见 `data/recall-report.json`；建议关键词供人工采纳）

## 周趋势（最近 8 周）

| 周 | 总数 | 待审 | 已发布 | 失败 |
| --- | --- | --- | --- | --- |
| 2026-W53 | 5412 | 2586 | 0 | 0 |

## 更多

- 每日发现摘要: [docs/radar.md](radar.md)
- 审核台账: `data/review-ledger.json` · 候选 Issue: 仓库 Issues(label=candidate)
- 晋升提案: `python scripts/promote.py`（PR 式，暂存校验，不直改 README）
