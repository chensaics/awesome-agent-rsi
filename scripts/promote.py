#!/usr/bin/env python3
"""PR 式晋升：把已审核(approved)条目生成「提案 PR」，而非直改 README。

借鉴 adongwanai/follow-rsi 的 promote.py + Renovate/Dependabot 的提议模型:
  - 取 state.db 中 approved 条目，按章节生成严格格式条目
  - 构造「提议版 README」= 现 README + 插入条目
  - 在临时目录对**提议版的确切字节**跑 validate_readme 完整校验
  - 产出 build/promotions/<date>/{README.proposed.md, staged-entries.md,
    pr-body.md, proposal.json}
  - **绝不直接修改 README**；校验通过才标记 valid=True
  - 可选 --create-pr 通过 gh 开 PR（对外动作，默认关闭，需显式启用）

用法:
    python scripts/promote.py                  # 生成提案（不改动 README）
    python scripts/promote.py --create-pr      # 额外开 PR（需 gh 认证 + GITHUB_REPOSITORY）
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from common import ROOT, format_readme_entry, get_logger, save_json
from state import StateStore
import validate_readme

LOG = get_logger("rsi.promote")
BUILD = ROOT / "build" / "promotions"


def build_proposal(store: StateStore, date: str | None = None) -> dict:
    items = store.items_in_state("approved")
    date = date or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    by_chapter: dict[str, list[str]] = {}
    staged = []
    for it in items:
        line = format_readme_entry(it)
        ch = it.get("chapter", "综述与理论方法")
        by_chapter.setdefault(ch, []).append(line)
        staged.append({"id": it["id"], "chapter": ch, "line": line,
                       "title": it.get("title", ""), "url": it.get("url", "")})

    # 提议版 = 现数据源 + 插入条目，双语渲染（不触碰真 README / 数据源）
    import copy
    from datetime import datetime as _dt
    from render_readme import (load_sources, render, parse_staged_line,
                               insert_entries_into_content)
    content, meta, en_entries = load_sources()
    proposed_content = copy.deepcopy(content)
    by_chapter_entries: dict[str, list[dict]] = {}
    for ch, lines in by_chapter.items():
        for line in lines:
            e = parse_staged_line(line)
            if e is not None:
                by_chapter_entries.setdefault(ch, []).append(e)
    inserted = insert_entries_into_content(proposed_content, by_chapter_entries)
    date_badge = _dt.now(timezone.utc).strftime("%Y--%m")
    proposed = render("en", proposed_content, meta, en_entries, [], date_badge)
    proposed_zh = render("zh", proposed_content, meta, en_entries, [], date_badge)

    # 对提议版的确切字节做完整格式校验（内存中，不触碰真 README）
    errors: list[str] = validate_readme.check_text(proposed, "en")
    errors += [f"zh: {e}" for e in validate_readme.check_text(proposed_zh, "zh")]

    valid = not errors and inserted > 0
    dest = BUILD / date
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "README.proposed.md").write_text(proposed, encoding="utf-8")
    (dest / "README.zh-CN.proposed.md").write_text(proposed_zh, encoding="utf-8")

    staged_lines = ["<!-- Staged entries (proposed, not yet merged) -->", ""]
    for ch, entries in sorted(by_chapter.items()):
        staged_lines += [f"## {ch}", *entries, ""]
    (dest / "staged-entries.md").write_text("\n".join(staged_lines), encoding="utf-8")

    # PR body
    body = [f"Add {inserted} owner-approved entries ({date})", "",
            "All entries passed human review (`review --approve`) and the proposed "
            "README bytes passed `validate_readme` integrity checks.", "",
            "## Entries", ""]
    for s in staged:
        body.append(f"- [{s['title']}]({s['url']}) — `{s['chapter']}`")
    body += ["", "## Validation",
             f"- validate_readme on proposed bytes: {'PASS' if not errors else 'FAIL'}",
             f"- inserted: {inserted}", ""]
    if errors:
        body += ["### Errors", *[f"- {e}" for e in errors], ""]
    (dest / "pr-body.md").write_text("\n".join(body), encoding="utf-8")

    proposal = {
        "date": date, "count": inserted, "valid": valid,
        "errors": errors, "branch": f"promote/{date}",
        "title": f"Add {inserted} approved RSI entries ({date})",
        "readme_proposed": str(dest / "README.proposed.md"),
        "pr_body": str(dest / "pr-body.md"),
        "item_ids": [s["id"] for s in staged],
        "chapters": {ch: len(e) for ch, e in by_chapter.items()},
    }
    save_json(proposal, dest / "proposal.json")
    LOG.info("proposal %s: %d entries, valid=%s", date, inserted, valid)
    return proposal


def create_pr(proposal: dict) -> bool:
    """对外动作：用 gh 开 PR。需显式 --create-pr + gh 认证。"""
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    if not repo:
        LOG.warning("GITHUB_REPOSITORY not set; skip PR")
        return False
    if not proposal.get("valid"):
        LOG.warning("proposal invalid; refuse to open PR")
        return False
    dest = BUILD / proposal["date"]
    branch = proposal["branch"]
    try:
        subprocess.run(["git", "checkout", "-b", branch], check=True,
                       capture_output=True, text=True)
        shutil.copyfile(dest / "README.proposed.md", ROOT / "README.md")
        shutil.copyfile(dest / "README.zh-CN.proposed.md", ROOT / "README.zh-CN.md")
        subprocess.run(["git", "add", "README.md", "README.zh-CN.md"], check=True,
                       capture_output=True)
        subprocess.run(["git", "commit", "-m", proposal["title"]], check=True,
                       capture_output=True, text=True)
        subprocess.run(["git", "push", "-u", "origin", branch], check=True,
                       capture_output=True, text=True)
        subprocess.run(["gh", "pr", "create", "--repo", repo,
                        "--title", proposal["title"],
                        "--body-file", str(dest / "pr-body.md"),
                        "--label", "candidate"], check=True, capture_output=True, text=True)
        return True
    except subprocess.CalledProcessError as e:
        LOG.warning("create PR failed: %s", (e.stderr or "")[:300])
        return False


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--date", help="提案日期标签 (默认今天)")
    ap.add_argument("--create-pr", action="store_true", help="额外开 PR（对外动作）")
    args = ap.parse_args()
    store = StateStore()
    proposal = build_proposal(store, args.date)
    store.close()
    print(json.dumps({k: proposal[k] for k in
                      ("date", "count", "valid", "errors", "chapters", "branch")},
                     ensure_ascii=False, indent=2))
    if args.create_pr:
        ok = create_pr(proposal)
        print(f"PR created: {ok}")


if __name__ == "__main__":
    main()