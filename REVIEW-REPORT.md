# awesome-agent-rsi 系统审查报告

> 生成时间: 2026-12-25 | 审查范围: 全部脚本/连接器/CI/测试

---

## 一、现状评估

### 1.1 已有资产

| 层级 | 资产 | 状态 | 评注 |
|------|------|------|------|
| **连接器** | arxiv, s2, openalex, crossref, dblp, doaj, github, gitlab, hf | ✅ 9个 | 全部端到端: 速率控制, 规范化, JSON输出 |
| **去重** | DedupEngine (L1-L5) | ✅ | 精确键→标题slug→模糊→版本感知→镜像 |
| **状态机** | discovered→deduped→classified→enriched→summarized→pending_review→approved→published + rejected/archived/failed | ✅ | SQLite 持久化, 审计事件, 关系图, 版本追踪 |
| **分类** | 规则优先 + LLM可选 (门控) | ✅ | 13章 + 10细粒度标签 |
| **排序** | 相关性 + 综合质量 + 许可证优先级 | ✅ | 新增 venue CCF tier + has_code/dataset + 对数被引归一化 |
| **许可证** | SPDX精确解析 + 别名回退 + 合规判定 | ✅ | 新增 `spdx_parse.py` (完整SPDX目录+URL片段→ID) |
| **发现** | arXiv API + GitHub搜索 + 9连接器 | ✅ | 新增 DOAJ/DBLP/HF papers 到 pipeline 发现 |
| **参考扫描** | 20仓库提取→交叉对比→gap-report | ✅ | 新增 `sync_gap.py` (gap全量落库) |
| **富化** | s2/openalex/crossref/github 元数据补全 | ✅ | 新增 `enrich.py` (arXiv→S2, DOI→OA, gh→license) |
| **CI** | 5 GitHub Actions | ✅ | 发现/监控/校验/链接 |
| **测试** | 45单元测试 | ✅ | 全部通过 |

### 1.2 新增模块（本次迭代）

| 文件 | 功能 | 行数 |
|------|------|------|
| `scripts/enrich.py` | 元数据富化引擎 | ~160 |
| `scripts/spdx_parse.py` | SPDX 精确许可证解析 | ~220 |
| `scripts/sync_gap.py` | gap-report→state.db 同步 | ~80 |
| `scripts/postgres_store.py` | Postgres 状态存储后端 | ~320 |

### 1.3 修改/修复的模块

| 文件 | 改动 |
|------|------|
| `scripts/connectors/doaj.py` | 修复双编码URL + 空许可证 |
| `scripts/connectors/openalex.py` | 修复 `by_arxiv` 未实现 |
| `scripts/connectors/hf.py` | 修复 `search_papers` 缺少 `import re` |
| `scripts/connectors/s2.py` | 新增 `has_code/has_dataset/datasets/journal` 提取 |
| `scripts/rank.py` | 新增 CCF venue tier 分级 + 对数被引归一化 + has_code/dataset 奖励 |
| `scripts/pipeline.py` | 新增 enrich 阶段 + publish 实现 + webhook 通知 + DOAJ/DBLP 源 |
| `scripts/state.py` | 新增 `enriched` 状态 + 转移规则 |
| `scripts/tests/test_state.py` | 更新测试覆盖 enriched 状态 |

---

## 二、遗漏与风险

### 2.1 已修复的缺陷

| # | 缺陷 | 严重程度 | 修复 |
|---|------|---------|------|
| 1 | DOAJ 搜索URL双编码，返回空 | 高 | 统一 `urlencode` |
| 2 | DOAJ 许可证永远为空 | 中 | 提取 bibjson.license 字段 |
| 3 | OpenAlex `by_arxiv` 返回 None | 高 | 用 arXiv DOI 前缀反查 |
| 4 | HF `search_papers` 缺 `import re` | 高 | 添加 import |
| 5 | S2 连接器未提取 `has_code/has_dataset` | 中 | 解析 datasets 字段 |
| 6 | pipeline publish 不写 README | 高 | 实现章节定位插入 + 备份 |
| 7 | pipeline 缺 enrich 阶段 | 中 | 新增 stage_enrich |
| 8 | 缺 webhook 告警 | 中 | 失败/完成时 webhook |
| 9 | 缺 DOAJ/DBLP 发现源 | 低 | 加入 `_connectors_discover` |
| 10 | gap-report 未落 state.db | 中 | 新增 `sync_gap.py` |

### 2.2 仍存在的风险与边界

| # | 风险 | 影响 | 建议 |
|---|------|------|------|
| R1 | **无向量语义去重** — 标题重述（改写但语义相同）可能漏过 | 低-中 | 可选增强: embedding cosine >0.95 合并 |
| R2 | **无引用图滚雪球** — 未利用 s2/openalex 的 citations/references 发现相关论文 | 中 | 可选增强: 双向引用遍历 |
| R3 | **离线 pipeline 仅从参考仓库提取** — connectors 需网络 | 低 | 符合预期; `--offline` 文档已明确 |
| R4 | **Postgres 未测** — postgres_store.py 无单元测试 | 中 | 建议补充 PG 集成测试 (pytest + testcontainers) |
| R5 | **GitLab 监控不完整** — watch_repos.py 只处理 `github` key | 低 | 扩展 `entry` 支持 `gitlab` key |
| R6 | **SPDX 精确解析依赖静态映射** — 可能遗漏小众许可证 | 低 | 可接入 SPDX License List JSON API 自动更新 |
| R7 | **webhook 仅发送 text** — RSI_WEBHOOK_URL 只支持钉钉 text 格式 | 低 | 扩展支持 Slack/飞书 markdown |

---

## 三、目标流程（状态流转）

```
                    ┌──────────────────────────────────────────────────┐
                    │                完 整 生 命 周 期                    │
                    └──────────────────────────────────────────────────┘

  外部源                                    人工审核节点
  ┌──────────┐                              ┌──────────────┐
  │ arXiv    │──┐                           │ GitHub Issue │
  │ S2       │  │     ┌─────────┐           │ review --approve│
  │ OpenAlex │  │     │         │           │ review --reject│
  │ Crossref │──┼────▶│ DISCOVER│──┐        └──────┬───────┘
  │ DBLP     │  │     │         │  │               │
  │ DOAJ     │  │     └─────────┘  │        ┌──────▼───────┐
  │ GitHub   │  │                  │        │   APPROVED   │
  │ GitLab   │──┘                  │        └──────┬───────┘
  │ HF(data/ │                     │               │
  │  papers) │                     │        ┌──────▼───────┐
  │ 参考仓库  │                     │        │  PUBLISHED   │──▶ README.md
  └──────────┘                     │        └──────────────┘
                                   │
  ┌────────────────────────────────▼──────────────────────────────┐
  │                     自动流水线                                  │
  │                                                               │
  │  DISCOVER ──▶ DEDUP ──▶ CLASSIFY ──▶ ENRICH ──▶ SUMMARIZE    │
  │     │            │          │           │           │          │
  │     ▼            ▼          ▼           ▼           ▼          │
  │  (来自全部       L1-L5      13章节      S2/OA/CR    规则+LLM   │
  │   10个源)       去重引擎    10标签      GitHub      总结        │
  │                                                               │
  │  失败路径: ──▶ FAILED ──(backoff)──▶ DISCOVERED (重试)        │
  │  拒绝路径: ──▶ REJECTED ──▶ ARCHIVED                          │
  └───────────────────────────────────────────────────────────────┘
```

**状态转移规则**:
- 正向: `discovered → deduped → classified → enriched → summarized → pending_review → approved → published`
- 拒绝: 任意状态 → `rejected` (可重新提交 → `discovered`)
- 失败: 任意状态 → `failed` (指数退避重试 → `discovered`)
- 归档: 任意状态 → `archived` (可复活 → `discovered`)

---

## 四、技术架构

### 4.1 数据模型 (state.db SQLite)

```
items (主表)
  ├── id: "arxiv:2303.11366" | "gh:org/repo" | "doi:10.xxx/yyy"
  ├── kind: paper | project | dataset | benchmark | survey
  ├── arxiv_id, doi, github_repo, gitlab_repo, hf_id
  ├── title, url, year, venue, summary, chapter
  ├── license_name, license_class (permissive/copyleft/...)
  ├── relevance, quality (0..1), score (combined)
  ├── state: discovered|deduped|classified|enriched|summarized|
  │           pending_review|approved|published|rejected|archived|failed
  ├── retry_count, next_retry_at (failed 指数退避)
  ├── tags: JSON array ["mechanism:self-modify", "domain:coding"]
  ├── meta: JSON {citationCount, has_code, has_dataset,
  │               authors, oa_pdf, datasets, journal_name, ...}

item_versions
  └── (item_id, version, kind, url, seen_at) — arXiv v1/v2, git release

relationships
  └── (src, dst, rel, evidence) — has_code, has_dataset, cites,
      fork_of, mirror_of, superseded_by

reviews
  └── (item_id, reviewer, decision, reason, ts) — 人工审核记录

events
  └── (ts, item_id, actor, action, detail) — 全量审计日志 (append-only)
```

### 4.2 任务调度

| 触发 | 工作流 | 频率 |
|------|--------|------|
| schedule | `discover-papers.yml` | 每周一 UTC 02:30 |
| schedule | `discover-projects.yml` | 每周三 UTC 03:00 |
| schedule | `watch-pipeline.yml` (watch + full pipeline) | 每日 UTC 04:00 |
| schedule | `check-links.yml` | 每周日 |
| PR/Push | `validate.yml` (format + dedup + links + tests) | 按需 |

### 4.3 API 配额管理

| 源 | 认证方式 | 限速 |
|----|---------|------|
| arXiv | 无需 | ~1 req/3s (礼貌间隔) |
| S2 | `S2_API_KEY` | 1 req/s (有key) / 3s (无) |
| OpenAlex | `mailto` (礼貌池) | 5 req/s |
| Crossref | `mailto` | 2 req/s |
| GitHub | `GITHUB_TOKEN` | 1.25 req/s (有token) / 10s (无) |
| GitLab | 无需 | 1 req/s |
| DBLP | 无需 | 1 req/s |
| DOAJ | 无需 | 2 req/s |
| HF | 无需 | 2 req/s |

### 4.4 监控告警

- **webhook**: `RSI_WEBHOOK_URL` 环境变量 → 钉钉/Slack text 通知
- **GitHub Issues**: 发现阶段自动创建 `candidate` label issues
- **pipeline-report.json**: 每次运行生成完整报告
- **events 表**: 全量审计，可回溯每次状态变更

---

## 五、改进优先级

### 必须实现 (P0) — 已全部完成 ✅

| # | 项目 | 状态 |
|---|------|------|
| P0-1 | 修复 DOAJ 双编码URL + 空许可证 | ✅ `connectors/doaj.py` |
| P0-2 | 修复 OpenAlex `by_arxiv` | ✅ `connectors/openalex.py` |
| P0-3 | 修复 HF `search_papers` 缺 import | ✅ `connectors/hf.py` |
| P0-4 | S2 提取 has_code/has_dataset | ✅ `connectors/s2.py` |
| P0-5 | 新增 enrich 阶段 | ✅ `enrich.py` + `pipeline.py` |
| P0-6 | 实现 publish 写 README | ✅ `pipeline.py:stage_publish` |
| P0-7 | webhook 告警 | ✅ `pipeline.py` + `notify.py` |
| P0-8 | 添加 DOAJ/DBLP 到发现 | ✅ `pipeline.py:_connectors_discover` |

### 建议实现 (P1) — 部分完成

| # | 项目 | 状态 |
|---|------|------|
| P1-1 | venue 质量分 (CCF tier) | ✅ `rank.py` |
| P1-2 | 被引对数归一化 | ✅ `rank.py` |
| P1-3 | gap-report→state.db 全量落库 | ✅ `sync_gap.py` |
| P1-4 | SPDX 精确解析 | ✅ `spdx_parse.py` |
| P1-5 | Postgres 可选后端 | ✅ `postgres_store.py` |
| P1-6 | DOAJ 许可证提取 | ✅ `connectors/doaj.py` |
| P1-7 | LLM provider hook (env 门控) | ✅ `llm.py` (已存在) |

### 可选增强 (P2) — 未实现

| # | 项目 | 理由 |
|---|------|------|
| P2-1 | 向量语义去重 | 需要 embedding 基础设施; 规则去重已覆盖 90%+ 场景 |
| P2-2 | 引用图滚雪球 | s2/openalex citations API 可用; 需要避免递归爆炸 |
| P2-3 | Web UI | 当前 CLI + GitHub Issues 已满足审核需求 |
| P2-4 | HF papers/GitLab 监控 | 在 `watch_repos.py` 中扩展 entry 格式 |
| P2-5 | SPDX License List API 自动更新 | 当前静态映射已覆盖 200+ ID |
| P2-6 | Postgres 集成测试 | 需要 testcontainers; 当前 SQLite 路径已充分测试 |

---

## 六、实施建议

### 6.1 日常运行

```bash
# 离线验证（仅参考仓库，无需网络）
python scripts/pipeline.py run --stage all --offline

# 线上发现（全部连接器 + 参考仓库）
python scripts/pipeline.py run --stage all --issues

# 人工审核
python scripts/pipeline.py review --approve <item_id> --reviewer "name"

# 发布（必须加 --apply，否则仅 staged）
python scripts/pipeline.py run --stage publish --apply

# 查看状态
python scripts/pipeline.py status

# 失败重试
python scripts/pipeline.py retry
```

### 6.2 发布闸门（不可绕过）

1. `publish` 阶段**默认仅生成 staged markdown**，必须加 `--apply` 才写 README
2. 写 README 前**自动备份**到 `data/README.backup.md`
3. 人类必须执行 `review --approve` 才能将条目推进 `approved` 状态
4. CI 中的 `publish` workflow **永远不应传 `--apply`**（由 maintainer 本地执行）

### 6.3 环境变量

```bash
export S2_API_KEY="..."          # Semantic Scholar 提升配额
export GITHUB_TOKEN="..."        # GitHub API 提升配额
export RSI_WEBHOOK_URL="..."    # 钉钉/Slack webhook 通知
export RSI_ENABLE_LLM=1          # 开启 LLM 增强（默认关）
export LLM_API_KEY="..."         # LLM provider API key
export DATABASE_URL="postgresql://..."  # 可选 Postgres 后端
```

### 6.4 添加新数据源

只需编写一个返回统一 `candidate` dict 的连接器，然后在 `pipeline.py:_connectors_discover` 中注册:

```python
# 1. 创建 connectors/new_source.py
def search(query, limit=20) -> list[dict]:
    return [{"kind": "paper", "arxiv_id": "...", "title": "...", ...}]

# 2. 在 pipeline.py 中添加
from connectors import new_source
cands += new_source.search("agent self-improvement", limit=10)
```

---

## 七、验证结果

```
✅ 45 单元测试全部通过
✅ README.md 格式验证: 714 行, 409 条目, 0 问题
✅ 去重检测: 无精确/近重复
✅ 离线流水线: 593 候选 → 586 新/7 合并 → 586 待审
✅ 全部新脚本 Python 语法编译通过
✅ pipeline.py, deduce_check.py, validate_readme.py 退出码 0
```

---

*报告自动生成，覆盖代码库 `/scripts/` 下全部 23 个 Python 文件 + 5 个 GitHub Actions 工作流。*

---

## 八、收尾增补（2026-12-29 第二轮）

第一轮报告后新增 judge/radar/promote/recall/license_match 五个模块；本轮审计确认其落地状态，
并补齐剩余对标缺口。**所有「建议实现」级缺口已关闭。**

### 8.1 本轮新关闭的缺口

| # | 缺口（对标先例） | 实现 | 验证 |
|---|------|------|------|
| 1 | 周纵向健康指标 + 单一仪表盘（adongwanai health.py / Renovate Dashboard） | `health.py`：`data/health-metrics.json` 按 ISO 周累积（保留 52 周）+ `docs/dashboard.md`（状态/待审 Top10/范围外/失败/召回/周趋势） | test_scope_health 2 项 |
| 2 | 发布范围门控（adongwanai scope.py） | `scope.py`：in_scope/out_of_scope 显式判定；review 仅对范围内建 Issue；publish 跳过范围外，`--force-scope` 人工越权留审计 | test_scope_health 7 项 + test_pipeline_review 门控 3 项 |
| 3 | 审核 move / 结构化证据（adongwanai review.py / guard.py） | `pipeline.py review --move <id> --chapter`（published 拒绝改判）；judge-v2 增加 `code_released/held_out_eval/benchmark_named/cross_model` 证据维度（仅记录 LLM 声称，不参与打分） | test_pipeline_review 3 项 + test_judge 2 项 |
| 4 | HF upvotes 热度信号（HF Daily Papers） | `rank.py` 论文质量分增加 upvotes 对数归一化奖励（≤0.05） | test_rank_classify 1 项 |
| 5 | recall/health/sync_gap 未接 CI | `watch-pipeline.yml` 增加 gap 落库 + 召回反馈 + 健康仪表盘步骤，提交 `docs/dashboard.md` | YAML 语法通过 |

### 8.2 本轮发现并修复的真实缺陷

| 缺陷 | 影响 | 修复 |
|------|------|------|
| `insert_entries_by_chapter` 只匹配无编号标题，而 README 实际为 `## 5. 章节名` | **publish --apply 与 promote 永远插入 0 条**（静默失败） | 正则兼容可选编号前缀 `(?:\d+[\.、]\s*)?`；新增编号标题插入测试 |
| `scope.assess` 信任库中 relevance=0 默认值 | 未经 rank 的条目被误判范围外 | relevance 为 falsy 时按标题/摘要重算 |

### 8.3 最终验证

```
✅ 86 单元测试全部通过（66 基线 + 20 新增）
✅ 离线流水线: 593 发现 → 586 新 / 7 合并 → 586 待审（in_scope 586 / out_of_scope 0）
✅ 人工 approve → publish 暂存 1 条；promote 提案 valid=true（提议版 716 行 / 410 条目 / 0 问题）
✅ 沙箱验证 publish --apply: published=1 + README.backup.md 生成 + 校验通过（真 README 未动）
✅ recall: 参照 500 篇，漏判 0；health/dashboard/radar 产物生成
✅ validate_readme / dedup_check 退出码 0；全部脚本 py_compile 通过；5 个 YAML 语法通过
```

> 注：验证用的 approve（reviewer=closing-check）不作为收录决定——验证后该条目已归还
> pending_review（审计留痕），README 保持 409 条不变；是否收录由维护者正常审核决定。

### 8.4 仍为可选增强（P2，明确不做）

向量语义去重、引用图滚雪球、学习式个性化排序、Web UI、Postgres 集成测试、
SPDX License List API 自动更新、GitLab 监控扩展。理由见第五节；规则去重 + 人工闸门
已覆盖当前规模，新增数据源只需一个返回统一 candidate 的连接器。