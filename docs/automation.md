# 自动化运行说明

本项目包含五组 GitHub Actions 工作流，用于自动化维护 awesome-agent-rsi 清单。
核心流水线为 `discover → dedup → classify → enrich → summarize → review → publish`，
状态与审计持久化在 `data/state.db`（SQLite）。**机器只提议，人工批准后才写入 README。**

## 工作流一览

| 工作流 | 触发方式 | 说明 |
| --- | --- | --- |
| **Watch Repos & Pipeline** | 每日 UTC 04:17（错峰）+ 手动 | 浅克隆参考仓库 → fetch 更新 → 监控 watched_repos 的 Release/Commit/Issue → gap 落库 → 跑完整流水线 → `docs/radar.md` 每日摘要 → 召回反馈 + `docs/dashboard.md` 健康仪表盘 |
| **Discover Papers** | 每周一 UTC 02:30 + 手动 | 从 arXiv API 搜索 Agent RSI 相关论文，创建 Candidate Issue |
| **Discover Projects** | 每周三 UTC 03:00 + 手动 | 从 GitHub 搜索 Agent RSI 相关开源仓库，创建 Candidate Issue |
| **Validate** | PR / Push to main / 手动 | 格式校验 + 去重 + 链接检查 + 单元测试 |
| **Check Links** | 每周日 UTC 06:00 + 手动 | 全量链接有效性检查，失败时自动创建 Issue |

## 完整流水线（pipeline.py）

```bash
python scripts/pipeline.py run --stage all --offline   # 离线验证（仅参考仓库）
python scripts/pipeline.py run --stage all --issues    # 线上发现 + 建 candidate Issue（限量 20）
python scripts/pipeline.py review --approve <id> --reviewer 名字   # 人工批准
python scripts/pipeline.py review --approve <id> --force-scope     # 批准范围外条目（显式越权，留审计）
python scripts/pipeline.py review --reject <id> --reason "..."     # 人工拒绝
python scripts/pipeline.py review --move <id> --chapter "章节名"   # 人工改判章节
python scripts/pipeline.py run --stage publish --apply # 写入数据源并重渲染双语 README（自动备份）
python scripts/pipeline.py status                      # 各状态计数
python scripts/pipeline.py retry                       # 失败重试（指数退避）
python scripts/promote.py                              # PR 式晋升提案（暂存校验，不直改 README）
python scripts/recall.py                               # 召回反馈 + 关键词建议
python scripts/health.py                               # 周健康指标 + docs/dashboard.md
```

阶段说明：
- **discover**：参考仓库提取 + 在线连接器（arxiv/github/gitlab/hf/dblp/doaj/s2/openalex/consensus）。
  s2/openalex 同时用于 discover 与 enrich；consensus 需 `CONSENSUS_ACCESS_TOKEN` secret，无 token 自动跳过。
  arXiv export API 对 CI 数据中心 IP 可能返回 406，此时自动回退抓取 `/list/<cat>/new` HTML。
- **dedup**：5 层去重（精确键 → 标题 slug → 模糊 → 版本感知 → 代码镜像）。
- **classify**：规则映射 13 章节 + 10 细粒度标签。
- **enrich**：从 S2/OpenAlex/Crossref/GitHub 补全被引数、venue、许可证、OA、`has_code`/`has_dataset`。
- **summarize**：规则摘要 + 可选 LLM 总结 + **LLM-judge**（见下）。
- **review**：置 pending_review；**scope 范围门控**显式判定 in_scope/out_of_scope，
  仅对范围内按综合分 top 20 建 candidate Issue；范围外单列 ledger 供人工裁决。
- **publish**：默认仅生成 staged markdown；`--apply` 才把条目插入数据源
  `data/readme-content.json`（按章节、年份倒序），再重渲染 `README.md`（英文）与
  `README.zh-CN.md`（中文）（人工闸门，不可绕过）。新条目缺英文翻译时英文渲染回退中文并告警。
  out_of_scope 条目即使 approved 也跳过，除非 `review --approve --force-scope` 显式越权。

## LLM-judge feed（配置门控）

借鉴 adongwanai/follow-rsi 的 judge + 证据守卫设计：
- **仅当 `RSI_ENABLE_LLM=1` 且 `LLM_API_KEY` 时启用**；未配置则完全回退规则打分，行为不变。
- 仅用摘要（abstract-only），严格 JSON 输出 + 字段校验。
- **证据守卫**：LLM 必须给出摘要原文引用；引用对不上 → 降级 `borderline`、`verified=False`、强制人工审核，绝不采信其分数。
- 提示缓存（`data/judge-cache.json`）避免重复调用；标注「自动判断，未核实」。
- judge verified 时才融合进排序分（`judge.effective_score`）。
- **RSI 结构化证据维度**（judge-v2，借鉴 guard.py）：`code_released / held_out_eval /
  benchmark_named / cross_model` 四个布尔维度随结果记录，标注「LLM 声称，未核实」，
  仅供人工复核参考，**不参与打分、不影响 verified**。

## 发布范围门控（scope.py）

借鉴 adongwanai scope.py 的方向判定：review 前显式判定 in_scope/out_of_scope
（judge 排除 > 策展参考来源 > judge 纳入 > 关键词信号 ≥2.0 > mechanism 标签）。
范围外不建 Issue、publish 跳过，但**不自动拒绝**——人工 `--force-scope` 可越权批准（留审计）。

## PR 式晋升提案（promote.py）

借鉴 adongwanai promote.py + Renovate/Dependabot 提议模型：approved 条目插入
数据源副本后**双语渲染**出「提议版 README」，在内存中对提议版的确切字节跑
完整 validate_readme 校验（英文 + 中文），产出
`build/promotions/<date>/{README.proposed.md, README.zh-CN.proposed.md, staged-entries.md, pr-body.md, proposal.json}`。
**绝不直改 README / 数据源**；`--create-pr` 才通过 gh 开 PR（对外动作，默认关闭）。

## 双语表格渲染（render_readme.py）

README 为**生成产物**，单一事实源是 `data/readme-content.json`（中文权威内容）
+ `data/en/meta.json`（英文章节/标签）+ `data/en/entries-*.json`（英文简介，按 URL 键控）
+ `data/frontmatter.{zh,en}.md`（头尾模板）。

```bash
python scripts/render_readme.py          # 重渲染 README.md (EN) + README.zh-CN.md
python scripts/render_readme.py --check  # CI：校验渲染产物与数据源一致
```

英文简介缺失时回退中文原文并计数告警；`validate_readme.py` 同时校验双语文件
的表格格式、标签合法性、主链接去重与双语条目集合一致性。

## 召回反馈（recall.py）

借鉴 adongwanai recall_check.py：以 gap-report 为参照集，把漏判分类为
never_fetched / excluded / borderline_rejected，从漏判标题自动建议新关键词
（供人工采纳，不自动改词表），纵向指标累积到 `data/recall-metrics.json`。

## 健康仪表盘（health.py）

借鉴 adongwanai health.py + Renovate Dependency Dashboard 单一入口：
`data/health-metrics.json` 按 ISO 周累积核心指标（保留 52 周）；
`docs/dashboard.md` 汇总状态总览 / 待审 Top10 / 范围外待裁决 / 失败重试 / 召回反馈 / 周趋势。

## 每日雷达摘要（radar.py）

借鉴 vicfei radar 的滚动归档：`docs/radar.md` 汇总最近新增论文/项目 + 仓库动态，
保留最近 21 天归档段，比只建 Issue 更易读。`python scripts/radar.py --selftest` 可离线冒烟。

## 参考仓库（fetch_refs.py）

20 个第三方参考仓库不随本项目分发（`.gitignore`），CI 运行时由 `fetch_refs.py`
按 `config/sources.yaml` 的 HTTPS URL 浅克隆；本地已存在则跳过。

## 本地运行

### 环境准备

```bash
# 安装依赖
pip install -r requirements.txt

# 认证 GitHub CLI（发现脚本通过 gh CLI 搜索和创建 Issue）
gh auth login
```

### 手动运行发现脚本

```bash
# arXiv 论文发现（预览模式）
python scripts/discover_arxiv.py --days 7 --dry-run --verbose

# GitHub 项目发现（预览模式）
python scripts/discover_github.py --dry-run --verbose

# 实际运行（需设置 GITHUB_REPOSITORY 环境变量）
export GITHUB_REPOSITORY="your-username/awesome-agent-rsi"
python scripts/discover_arxiv.py --days 7 --output data/issues/latest.json --create-issues
python scripts/discover_github.py --output data/issues/latest.json --create-issues
```

### 验证与测试

```bash
# 运行格式检查
python scripts/validate_readme.py

# 运行链接检查
python scripts/check_links.py README.md

# 运行单元测试
python -m pytest scripts/tests/ -v
```

## 去重机制

三层去重确保不会重复提交：

1. **README 已收录**：扫描 README.md 提取所有 `arxiv.org/abs/*` 和 `github.com/*` 引用，自动排除。
2. **历史缓存**：`data/arxiv-cache.json` / `data/github-cache.json` 记录每个条目的累计出现次数；出现 ≥3 次后自动静默。缓存文件需提交到 Git。
3. **Issue 检查**：创建 GitHub Issue 前，先拉取所有已有 candidate issue 的 arxiv ID / 仓库名，避免重复创建。

## 查询策略

### arXiv 查询（8 组关键词）

| 查询组 | 覆盖范围 |
| --- | --- |
| agent_self_improvement | "self-improving agent", "self-evolving agent" 等标题/摘要关键词 |
| recursive_self_improvement | "recursive self-improvement" 相关 |
| agent_experience_memory | "agent experience", "agent memory", Reflexion 等 |
| self_rewarding_lm | "self-rewarding", "self-play" 语言模型 |
| agent_code_self_improvement | "self-improving code", "Gödel agent", "Darwin Gödel" |
| multi_agent_self_improvement | 多智能体系统中的自我改进 |
| automated_ai_research | "automated research" agent, "AI scientist" |
| agent_tool_creation | "tool creation", "tool synthesis" by agents |

### GitHub 查询（9 组关键词）

覆盖 "awesome" 清单、"self-evolving agent"、"self-improving agent framework"、
"agent memory self-improvement"、"self-rewarding language model"、"multi-agent self-evolution"、
"automated AI research"、"agent tool creation" 等组合。

## 论文发现源

每日 `Watch Repos & Pipeline`（UTC 04:17）的 discover 阶段在线搜索以下源：

| 源 | 查询词配置键（sources.yaml 覆盖） | 鉴权 | 说明 |
| --- | --- | --- | --- |
| arXiv | `arxiv_queries` | 无 | 8 组 ti:/abs: 布尔查询；CI IP 被 406 时回退 /list/new |
| GitHub | `github_queries` | GH_TOKEN | 9 组仓库搜索 |
| GitLab / HF | 内置 | 无 | datasets/spaces/papers 各一次 |
| DBLP / DOAJ | 复用 arxiv_queries 关键词 | 无 | 会议论文 / 开放期刊 |
| Semantic Scholar | `s2_queries` | `S2_API_KEY`（可选） | 自然语言；无 key 用共享配额易 429，建议申请免费 key |
| OpenAlex | `openalex_queries` | 无（polite pool mailto） | 自然语言；arXiv DOI 自动反推 arxiv_id 同键去重 |
| Consensus | `consensus_queries` | `CONSENSUS_ACCESS_TOKEN` | MCP 语义搜索；**无 token 自动跳过** |

per-source 开关：`discover_sources: {s2: true, openalex: true, consensus: true}`（缺省全开）。
候选统一走 rank → dedup → scope 门控 → top 20 candidate Issue，不会造成 Issue 洪水。

### Consensus 授权步骤

1. 在**不受限网络**（公司网络拦截 consensus.app）运行：
   ```bash
   python scripts/consensus_auth.py
   ```
   浏览器完成 Consensus 登录授权（免费账号即可，有月度额度），脚本打印 access_token。
2. GitHub 仓库 → Settings → Secrets and variables → Actions 新增：
   - `CONSENSUS_ACCESS_TOKEN`（必需）
   - 可选：`CONSENSUS_REFRESH_TOKEN` / `CONSENSUS_CLIENT_ID` / `CONSENSUS_CLIENT_SECRET` /
     `CONSENSUS_TOKEN_ENDPOINT`（token 过期时 CI 自动刷新一次）
3. 手动触发 `Watch Repos & Pipeline`（stage=discover）验证召回。

注意：refresh token 若发生轮换，CI 无法回写 secret；长期过期需重跑授权脚本。

## 数据存储

```
data/
├── state.db              # 状态机 + 审计 + 版本 + 关系（需提交，跨 run 保持状态）
├── issues/               # 自动发现快照（不提交到 Git）
├── arxiv-cache.json      # arXiv 去重缓存（需提交）
├── github-cache.json     # GitHub 去重缓存（需提交）
├── gap-report.json       # 参考仓库交叉对比缺口报告
├── judge-cache.json      # LLM-judge 提示缓存
├── review-ledger.json    # 审核台账（含 scope 判定）
├── recall-report.json    # 召回反馈报告
├── recall-metrics.json   # 召回纵向指标（按日）
├── health-report.json    # 健康快照
├── health-metrics.json   # 健康纵向指标（按周，保留 52 周）
├── pipeline-report.json  # 最近一次流水线报告
├── staged-entries.md     # publish 暂存条目
├── readme-content.json   # 中文权威内容（双语渲染单一事实源，需提交）
├── en/                   # 英文 overlay：meta.json + entries-*.json（需提交）
├── frontmatter.zh.md     # 中文头尾模板（需提交）
├── frontmatter.en.md     # 英文头尾模板（需提交）
├── README.backup.md      # publish --apply 前的 README 备份
└── readme-content.backup.json  # publish --apply 前的数据源备份
docs/
├── radar.md              # 每日发现雷达（保留 21 天）
└── dashboard.md          # 健康仪表盘（单一入口）
build/promotions/         # PR 式晋升提案产物（不提交）
```

## 故障排查

### "gh: command not found"

确保 GitHub CLI 已安装并认证：
```bash
# macOS
brew install gh
gh auth login
```

### "arXiv query failed" / "429 Too Many Requests"

arXiv API 有频率限制。脚本内置退避重试；持续失败时减小 `--limit` 或分批运行。

### "consensus 无候选"

先确认 `CONSENSUS_ACCESS_TOKEN` secret 已配置（未配置时日志显示
"CONSENSUS_ACCESS_TOKEN not set; skip"，属预期）；已配置则查 CI 日志中
initialize / tools-call 的状态码与错误（401 → token 过期，重跑 consensus_auth.py）。

### "No tests found"

运行 `python -m pytest scripts/tests/ -v`（当前 105 个单元测试，全部离线可跑）。
若提示找不到测试，确认从仓库根目录运行且 `scripts/tests/conftest.py` 存在。

### 缓存污染

如需完全重置发现状态：
```bash
rm data/arxiv-cache.json data/github-cache.json
# 重新提交空缓存
echo '{}' > data/arxiv-cache.json
echo '{}' > data/github-cache.json
```

## 相关工作流参考（先例）

本设计借鉴了以下先例。其中本地参考仓库（`开源项目参考/`，CI 运行时浅克隆）自带可直接对照的工作流：

| 先例 | 借鉴点 | 对应模块 |
| --- | --- | --- |
| **adongwanai/follow-rsi** `arxiv_watch.py` + `feed/judge.py` | 「候选即 Issue，绝不自动改数据」闸门；证据守卫 LLM-judge；限量 15 | `discover_arxiv.py` / `judge.py` / review 闸门 |
| **adongwanai/follow-rsi** `feed/promote.py` | PR 式提案 + 临时目录暂存校验，绝不直改种子数据 | `promote.py` |
| **adongwanai/follow-rsi** `feed/recall_check.py` | 漏判原因分类 + 从漏判标题建议关键词 + 召回率 | `recall.py` |
| **adongwanai/follow-rsi** `feed/guard.py` / `scope.py` / `health.py` / `review.py` | 结构化证据维度；发布范围门控；周纵向指标；审核 move | `judge.py`(evidence) / `scope.py` / `health.py` / `pipeline.py review --move` |
| **vicfei/...coding-agents** `radar.py` + `radar.yml` | 错峰 cron；`/list/new` HTML 抓取（export API 对 CI 返回 406）；滚动归档摘要 | `radar.py` / `connectors/arxiv.py:search_listing` |
| **ThreeSR/...Inference-Time-Scaling** `fetch_arxiv.py` + `fetch_semantic_info.py` | arXiv → Semantic Scholar 元数据富化 | `enrich.py` |
| **Picrew/awesome-rsi** `sync_github_metadata.py` + `render_readme.py` | catalog → README 渲染 + GitHub 元数据同步 | `generate_catalog.py` / `watch_repos.py` |
| **Kunlun-Zhu/...AI4AI** `normalize.py` / `verify.py` / `build_readme.py` | 规范化 + 校验 + 构建 | `common.py` / `validate_readme.py` |
| **lobehub/awesome-rsi** `lint.yml` / `link-check.yml` / `check-order.yml` | awesome 清单 lint / 链接 / 排序检查 | `validate.yml` |

业界知名先例（遵循其模式）：
- **arxiv-sanity-lite**（Karpathy）：arXiv 每日抓取 + 排序 + Web UI → 发现 + rank 原型
  （学习式个性化排序与 Web UI 属可选增强，未实现）
- **Papers with Code**：paper↔code↔dataset 关联 → `has_code`/`has_dataset` relationships
  （注：PWC 站点已于 2025 年关闭，其策展职能由 HF Daily Papers 等承接；本项目不依赖 PWC API）
- **Hugging Face Daily Papers**：每日论文策展 + upvotes 热度信号 → hf 连接器 + rank 社区热度奖励
- **Renovate / Dependabot**：定时扫描 → 提 PR/Issue → 人工批准 → 合并；Dependency Dashboard
  单一入口 → 「提议 + 人工闸门」模型 + `promote.py` + `docs/dashboard.md`
- **awesome-lint / licensee(SPDX)**：清单校验 + 许可证识别 → validate + spdx_parse +
  `license_match.py`（LICENSE 文件内容指纹匹配 + 置信度，licensee 式轻量实现）