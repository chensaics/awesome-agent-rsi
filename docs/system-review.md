# awesome-agent-rsi 挖掘/扫描系统审查报告

> 审查范围：`scripts/` 全部 9+ 模块、`.github/workflows/` 5 个工作流、`config/`、`data/`、测试。
> 结论先行：**原有脚本能“跑”，但只覆盖“一次性发现 + 简单去重”，缺少更新监控、许可证合规、多源论文 API、状态机与可回溯审计。** 本次已落地 P0 核心（状态机/统一去重/多源连接器/仓库监控/流水线/链接与校验修复），P1/P2 给出可落地方案与伪代码。

---

## 一、现状评估

### 1.1 已有能力（保留并复用）

| 模块 | 能力 | 评价 |
|---|---|---|
| `discover_arxiv.py` | arXiv Atom 搜索 + 缓存去重 + 建 Issue | 可用，但单源、无版本/作者去重 |
| `discover_github.py` | gh 搜索 + stars 过滤 + 建 Issue | 可用，但只搜不监控、无许可证过滤 |
| `extract_all.py` | 20 参考仓库 YAML/JSON/Bib/README 提取 + gap 报告 | 有价值，但**静态快照**，不随上游更新 |
| `merge_entries.py` / `generate_catalog.py` | 生成条目/目录 | 可用，分类映射脆弱 |
| `validate_readme.py` / `dedup_check.py` | 格式 + 去重校验 | 可用，但近重复曾误阻塞 CI |
| `check_links.py` | 链接检查 + 缓存 | 有缺陷（见 1.2） |

### 1.2 具体缺陷 / 边界情况（已修复或已识别）

**已修复（P0）：**
1. `check_links.py` 把 301/302 直接当 OK，**重定向到 404 仍判通过** → 现手动跟随到最终状态。
2. `check_links.py` 缓存永不过期，**曾经 OK 的死链永不复查** → 现加 `checked_at` + `--ttl-days`。
3. `dedup_check.py` 近重复（TamperBench/PaperBench 假阳性）**使 validate CI 恒失败** → 现近重复默认仅告警 + 白名单，`--strict` 才阻塞。
4. `validate.yml` `pytest ... || echo` **掩盖真实测试失败** → 现直接失败。
5. `extract_all.py`/旧 `common.py` 的 arXiv 正则**可选前缀**，把任意 `2024.12345` 误判为 arXiv ID → 现 `extract_arxiv_id` 要求 `arxiv.org` 上下文。
6. discover 工作流 `git push` 无 rebase，**并发推送竞态** → 现 `pull --rebase` 后再 push。
7. 规范化逻辑在 3 处复制 → 现集中到 `common.py` 单一事实来源。
8. 无状态/审计 → 现 `state.py` SQLite 状态机 + append-only events。

**仍存在的边界/性能/可维护性问题（P1/P2 处理）：**
- `dedup_check.py` 近重复 O(n²)×SequenceMatcher，条目上千后慢 → 用 blocking + rapidfuzz（已在新 `dedup.py` 实现）。
- `extract_all.py` gap 报告硬截断 500/200，**静默丢数据** → 需分页/全量落库（新流水线已全量落 SQLite）。
- `merge_entries.py` `map_to_chapter` 前缀互匹配易误分类 → 新 `classify.py` 用有序关键词规则。
- arXiv 查询布尔优先级曾歧义 → 现全部加括号。
- `filter_by_date` 对缺失/坏日期“保留”，可能漏入旧文 → 需标记 `date_unknown` 而非默认保留。
- 缓存计数去重“出现 3 次即静默”，**未审核候选被永久丢弃** → 新状态机用 `rejected/archived` 显式记录，可复活。
- 无 GitLab/HF/DOI/被引/作者维度 → 新连接器补齐。
- 打印式日志、无结构化 → 新模块用 `logging` + events。

---

## 二、遗漏与风险（对照 7 项需求）

| 需求 | 现状 | 风险 | 处置 |
|---|---|---|---|
| 1 更新监控 | 仅一次性 clone/搜索 | 上游新增/Release/Issue 全漏 | **必须**：`watch_repos.py` + `connectors/github.watch_updates` |
| 2 许可证合规 | 仅展示 license 字段 | 误收 NC/ND/proprietary 内容、再分发侵权 | **必须**：`common.classify_license` + `rank.license_priority` + 策略 |
| 3 多源论文 API | 仅 arXiv | 漏 Crossref/OpenAlex/S2/DOAJ 的 DOI/被引/venue | **必须**：`connectors/{openalex,crossref,s2}`；**建议** DOAJ/DBLP |
| 4 去重/排序/分类/质量 | 精确+标题模糊 | 版本/作者/引用/镜像漏判；无相关性排序 | **必须**：`dedup.py`+`rank.py`+`classify.py` |
| 5 状态机/审核/审计 | 无 | 不可回溯、无人工闸门、失败不重试 | **必须**：`state.py`+`pipeline.py`+`notify.py` |
| 6 缺陷评估 | 见 1.2 | CI 恒失败/死链漏报/误判 ID | **必须**：已修复 |
| 7 架构/数据模型/调度/监控/测试 | 散落脚本 | 难扩展 | **必须**骨架已建；**建议**监控告警；**可选**UI/向量去重 |

**合规红线（必须遵守）：** 只抓公开元数据与链接；不下载/再分发付费或受版权保护全文；NC/ND/proprietary 仅“引用+链接”，不复制内容本体；保留来源与许可证字段以备审计。

---

## 三、目标流程（状态机）

```
                ┌─────────────── 人工审核节点 ───────────────┐
                │                                            │
discover → deduped → classified → summarized → pending_review → approved → published
   │          │(merge→rejected)                    │(reject)        │
   │          └──────────────→ rejected ←──────────┘                │
   │ failed ←(任何阶段异常)                                          ↓
   │   └─(backoff 到期)→ discover                              archived
   └─(重复/不相关)→ rejected / archived
```

- **发现**：连接器 + 参考仓库 diff → `discovered`。
- **去重**：`dedup.py` 精确→模糊→版本→镜像；merge 记 `relationships`+`item_versions`，置 `rejected(duplicate-of)`。
- **分类/标签**：`classify.py` 规则（可选 LLM hook，默认关）。
- **总结**：摘要/LLM（可选）→ `summarized`。
- **审核**：`pending_review` + ledger + GitHub Issue；人工 `pipeline.py review --approve/--reject`。
- **发布**：`approved` → `publish --apply` 才写 README 并置 `published`；默认仅 staged。
- **归档/重试**：`rejected/archived` 可复活；`failed` 指数退避后回 `discovered`。
- **审计**：所有转移写 `events`（append-only），`reviews` 记录人工决策。

---

## 四、技术架构

### 4.1 模块拆分（已落地）

```
scripts/
  common.py            # 单一事实来源: 规范化/许可证/配置/日志
  state.py             # SQLite 状态机 + versions/relationships/reviews/events
  dedup.py             # 分层去重 (blocking+fuzzy+version+mirror)
  rank.py              # relevance+quality+license 排序
  classify.py          # 章节+标签 (规则; LLM hook 默认关)
  notify.py            # GitHub Issue + 可选 webhook + ledger
  watch_repos.py       # git fetch/pull + Release/Commit/Issue + diff
  pipeline.py          # 编排器 (run/review/status/retry)
  connectors/
    http.py            # 限速/退避/Retry-After/仅元数据
    arxiv.py openalex.py crossref.py s2.py
    github.py gitlab.py hf.py
  extract_all.py merge_entries.py generate_catalog.py   # 复用
  validate_readme.py dedup_check.py check_links.py      # 修复
  tests/               # 45 测试
config/sources.yaml    # 源/监控/阈值/许可证策略
data/state.db          # 状态+审计 (提交以跨 run 保持)
```

### 4.2 数据模型（SQLite，已建表）

- `items(id,kind,title,url,arxiv_id,doi,github_repo,gitlab_repo,hf_id,year,venue,license_name,license_class,relevance,quality,state,retry_count,next_retry_at,tags,chapter,summary,source,meta,created_at,updated_at)`
- `item_versions(item_id,version,kind,url,seen_at,meta)` — 版本感知
- `relationships(src,dst,rel,evidence)` — has_code/has_dataset/cites/fork_of/mirror_of/superseded_by
- `reviews(item_id,reviewer,decision,reason,ts)` — 人工闸门
- `events(ts,item_id,actor,action,detail)` — 回溯

主键 `id` = `arxiv:<id>` / `doi:<...>` / `gh:<owner/repo>` / `gl:` / `hf:` / `url:`，保证跨源合并。

### 4.3 调度 / API / 监控 / 测试

- **调度**：GitHub Actions cron（discover 周、watch-pipeline 日、check-links 周）+ `workflow_dispatch`；本地可加 APScheduler（可选）。
- **API/DB**：SQLite 单文件开箱即用；规模大后迁移 Postgres（可选），接口不变（StateStore 抽象）。
- **监控告警**：workflow summary + `data/pipeline-report.json` + `counts_by_state()`；失败/停滞经 `notify.webhook`（可选）或 Issue 告警。
- **测试**：单元（规范化/许可证/去重/状态机/排序/分类）+ 连接器 mock（无网络）+ 流水线离线 e2e；CI `pytest` 不掩盖失败。

### 4.4 关键伪代码

```python
# 去重（分层）
def check(cand):
    for key in (arxiv, doi, github, gitlab, hf, url):      # L1 精确
        if cand[key] in index[key]: return merge(index[key][cand[key]], 1.0)
    if slug(cand.title) in slug_index: return merge(..., .98)   # L2
    for it in year_bucket(cand.year):                    # L2 模糊(限桶)
        sim = fuzz(slug(cand.title), slug(it.title))
        if sim >= thr: return merge(it, sim + author_bonus)
    if mirror_name_match(cand): return merge(..., .8, rel=mirror_of)  # L5
    return new()

# 状态转移（带审计+退避）
def transition(id, to):
    assert to in TRANSITIONS[cur[id].state]
    if to == failed: cur.retry_count++; cur.next_retry_at = now + min(3600*2**retry, 86400)
    cur.state = to; events.append(actor, f"{from}->{to}")
```

---

## 五、改进优先级

### 必须实现（P0，本次已落地）
1. 状态机 + 审计 + 重试（`state.py`/`pipeline.py`）。
2. 统一去重：版本/作者/镜像/DOI（`dedup.py`）。
3. 多源论文连接器：OpenAlex/Crossref/S2 + arXiv 限速（`connectors/`）。
4. 更新监控：git pull + Release/Commit/Issue + diff（`watch_repos.py`）。
5. 许可证分类/排序/合规策略（`common.py`/`rank.py`/`config`）。
6. 修复 check_links（重定向+TTL）、validate（不掩盖失败）、dedup（不恒阻塞）、push 竞态、ID 误判。
7. 测试 45 项 + 离线 e2e。

### 建议实现（P1）
1. `rank.py` 接入 S2/OpenAlex 被引与 venue 做质量分（连接器已返回字段，排序已用）。
2. `classify.py` LLM hook 接具体 provider（默认关，结果必审）。
3. `notify.py` webhook 接钉钉/Slack（env 门控）。
4. gap 报告全量落库 + 分页（替代 500/200 截断）。
5. `relationships` 自动补 has_code/has_dataset（从 README/连接器 code 字段）。
6. 监控告警：停滞 N 天/失败率阈值 → Issue/webhook。
7. DOAJ/DBLP 连接器（补会议/开放获取期刊）。

### 可选增强（P2）
1. 向量/语义去重（embeddings + ANN）替代纯标题模糊。
2. 引用图遍历（S2/OpenAlex citations）做滚雪球发现。
3. Web UI / dashboard 展示状态机与审核队列。
4. Postgres 迁移 + 多 worker 并发。
5. HuggingFace papers 连接器、GitLab 监控（现仅搜索）。
6. 许可证 SPDX 精确解析（现模糊匹配）。

---

## 六、实施建议

1. **先跑离线 e2e**：`python scripts/pipeline.py run --stage all --offline` 验证状态机；再开网络连接器。
2. **审核闸门不可绕过**：publish 必须 `--apply` 且先 `review --approve`；LLM 结果默认不发布。
3. **合规优先**：`license_policy.prefer` 开放许可；NC/ND/proprietary 仅引用；保留 `license_name/source` 审计字段。
4. **限速与配额**：arXiv≥3s、S2 无 key≥3s、GitHub 无 token≥6s；配置 `S2_API_KEY`/`GITHUB_TOKEN` 提配额。
5. **状态持久化**：提交 `data/state.db` 与 `data/*.json`，跨 run 保持去重/审核/重试状态。
6. **CI**：validate 用缓存链接 + 不掩盖 pytest；watch-pipeline 每日 pull+diff+run；push 前 rebase。
7. **扩展**：新增源只需加 `connectors/<x>.py` 返回统一 candidate dict；新增章节只需改 `classify.CHAPTER_RULES`。

> 验证记录：45 测试通过；离线流水线 discover 593→dedup(586 new/7 merge)→classify→summarize→review 586→人工 approve→publish 1；validate/dedup 退出码 0。