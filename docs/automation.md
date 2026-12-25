# 自动化运行说明

本项目包含四组 GitHub Actions 工作流，用于自动化维护 awesome-agent-rsi 清单。

## 工作流一览

| 工作流 | 触发方式 | 说明 |
| --- | --- | --- |
| **Discover Papers** | 每周一 UTC 02:30 + 手动 | 从 arXiv API 搜索 Agent RSI 相关论文，创建 Candidate Issue |
| **Discover Projects** | 每周三 UTC 03:00 + 手动 | 从 GitHub 搜索 Agent RSI 相关开源仓库，创建 Candidate Issue |
| **Validate** | PR / Push to main / 手动 | 格式校验 + 链接检查 + 单元测试 |
| **Check Links** | 每周日 UTC 06:00 + 手动 | 全量链接有效性检查，失败时自动创建 Issue |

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

## 数据存储

```
data/
├── issues/               # 自动发现快照（不提交到 Git）
├── arxiv-cache.json      # arXiv 去重缓存（需提交）
└── github-cache.json     # GitHub 去重缓存（需提交）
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

### "No tests found"

这是正常的——当前只有基础模块测试。运行 `python -m pytest scripts/tests/ -v` 即可。

### 缓存污染

如需完全重置发现状态：
```bash
rm data/arxiv-cache.json data/github-cache.json
# 重新提交空缓存
echo '{}' > data/arxiv-cache.json
echo '{}' > data/github-cache.json
```