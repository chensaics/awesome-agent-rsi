# awesome-agent-rsi — 自动化数据目录

此目录存储自动化发现与维护流程产生的中间数据，不包含 README 正文内容。

## 目录结构

```
data/
├── issues/               # 自动化发现产生的候选 Issue 快照（JSON）
│   ├── arxiv-candidates-YYYY-MM-DD.json
│   └── github-candidates-YYYY-MM-DD.json
├── arxiv-cache.json      # arXiv 发现历史缓存（arxiv_id → 出现次数）
└── github-cache.json     # GitHub 发现历史缓存（repo_full_name → 出现次数）
```

## 去重机制

1. **README 已收录**：扫描 README.md 提取所有 `arxiv.org/abs/*` 和 `github.com/*` 引用，自动排除。
2. **历史缓存**：`arxiv-cache.json` / `github-cache.json` 记录每个条目的累计出现次数；出现 ≥3 次后自动静默。
3. **Issue 去重**：创建 GitHub Issue 前检查是否已有相同 ID/仓库名的 open candidate issue。

## 注意事项

- `arxiv-cache.json` 和 `github-cache.json` **需要提交到 Git**，以便跨 workflow run 保持去重状态。
- `issues/` 目录下的 JSON 快照仅用于审计和调试，可选提交。
- 如需重置缓存，删除对应 JSON 文件即可。
- 链接检查缓存 `.link-check-cache.json` 存放在仓库根目录，不在 `data/` 内。