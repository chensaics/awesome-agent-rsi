#!/usr/bin/env python3
"""流水线编排器：discover→dedup→classify→summarize→review→publish→archive/retry。

用法:
  python scripts/pipeline.py run --stage discover [--offline]
  python scripts/pipeline.py run --stage all [--offline] [--apply]
  python scripts/pipeline.py review --approve <item_id> [--reviewer name]
  python scripts/pipeline.py review --reject <item_id> --reason "..."
  python scripts/pipeline.py status
  python scripts/pipeline.py retry

状态与审计全部落 SQLite (data/state.db)。人工审核节点 = review 子命令 / GitHub Issue。
publish 默认只生成 staged markdown；加 --apply 才真正写入 README 并置 published。
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from common import (ROOT, get_logger, get_queries, get_github_queries, load_existing_ids,
                    save_json, setup_logging)
from state import StateStore, make_item_id
import dedup as dedup_mod
import classify as classify_mod
import enrich as enrich_mod
import rank as rank_mod
import notify

LOG = get_logger("rsi.pipeline")
STAGES = ["discover", "dedup", "classify", "enrich", "summarize", "review", "publish"]


def _connectors_discover(offline: bool) -> list[dict]:
    cands: list[dict] = []
    if offline:
        return cands
    from connectors import arxiv, github as gh, gitlab, hf, dblp, doaj
    for name, q in get_queries().items():
        try:
            cands += arxiv.search(q, max_results=30)
        except Exception as e:  # noqa: BLE001
            LOG.warning("arxiv %s failed: %s", name, e)
    for q in get_github_queries():
        try:
            cands += gh.search_repos(q, limit=20)
        except Exception as e:  # noqa: BLE001
            LOG.warning("github %s failed: %s", q, e)
    try:
        cands += gitlab.search_projects("self-improving agent", limit=10)
    except Exception as e:  # noqa: BLE001
        LOG.warning("gitlab failed: %s", e)
    try:
        cands += hf.search_datasets("agent self-improvement", limit=10)
    except Exception as e:  # noqa: BLE001
        LOG.warning("hf datasets failed: %s", e)
    try:
        cands += hf.search_papers("self-improving", limit=10)
    except Exception as e:  # noqa: BLE001
        LOG.warning("hf papers failed: %s", e)
    # DBLP + DOAJ: 每个 RSI 关键词组分别搜索
    for name, q in get_queries().items():
        # 提取纯文本关键词
        kw = name.replace("_", " ") if "_" in name else name
        try:
            cands += dblp.search(kw, limit=10)
        except Exception as e:  # noqa: BLE001
            LOG.debug("dblp %s failed: %s", name, e)
        try:
            cands += doaj.search(f"agent self-improvement {kw}", page_size=5)
        except Exception as e:  # noqa: BLE001
            LOG.debug("doaj %s failed: %s", name, e)
    return cands


def _reference_discover() -> list[dict]:
    """从参考仓库提取缺失条目作为候选（离线可用）。"""
    import extract_all
    sources = extract_all.extract_all()
    ea, eg = extract_all.get_existing_ids()
    report = extract_all.cross_reference(sources, ea, eg)
    cands = []
    for p in report["missing_arxiv_papers"]:
        cands.append({
            "kind": "paper", "arxiv_id": p["arxiv_id"], "title": p["title"],
            "url": f"https://arxiv.org/abs/{p['arxiv_id']}", "year": p.get("year", ""),
            "summary": p.get("summary", ""), "source": f"ref:{p['source']}",
            "meta": {},
        })
    for p in report["missing_github_projects"]:
        cands.append({
            "kind": "project", "github_repo": p["github_repo"], "title": p["title"],
            "url": f"https://github.com/{p['github_repo']}", "year": p.get("year", ""),
            "summary": p.get("summary", ""), "source": f"ref:{p['source']}", "meta": {},
        })
    return cands


def stage_discover(store: StateStore, offline: bool = False) -> dict:
    cands = _reference_discover() + _connectors_discover(offline)
    cands = rank_mod.rank(cands)
    n = 0
    for c in cands:
        iid = store.upsert_item(c, actor="connector:discover")
        n += 1
    return {"stage": "discover", "candidates": len(cands), "upserted": n}


def stage_dedup(store: StateStore) -> dict:
    items = store.items_in_state("discovered")
    existing = [i for i in store.all_items() if i["state"] not in ("discovered",)]
    results = dedup_mod.dedup_batch(items, existing)
    merged = new = 0
    for r in results:
        iid = r.candidate.get("id") or make_item_id(
            r.candidate.get("kind", "paper"), arxiv=r.candidate.get("arxiv_id", ""),
            github=r.candidate.get("github_repo", ""), doi=r.candidate.get("doi", ""),
            url=r.candidate.get("url", ""))
        if r.action == "merge" and r.target_id:
            for (s, d, rel) in r.relationships:
                store.add_relationship(s or iid, d, rel)
            store.add_version(iid, r.candidate.get("meta", {}).get("published", "v?"),
                              "arxiv_version", r.candidate.get("url", ""))
            store.transition(iid, "rejected", reason=f"duplicate-of:{r.target_id}")
            merged += 1
        else:
            store.transition(iid, "deduped")
            new += 1
    return {"stage": "dedup", "processed": len(items), "new": new, "merged": merged}


def stage_classify(store: StateStore) -> dict:
    items = store.items_in_state("deduped")
    for it in items:
        classify_mod.classify(it)
        store.upsert_item(it, actor="pipeline:classify")
        store.transition(it["id"], "classified")
    return {"stage": "classify", "processed": len(items)}


def stage_enrich(store: StateStore, offline: bool = False) -> dict:
    items = store.items_in_state("classified")
    enrich_mod.enrich_batch(items, store, offline)
    for it in items:
        store.transition(it["id"], "enriched")
    return {"stage": "enrich", "processed": len(items)}


def stage_summarize(store: StateStore) -> dict:
    items = store.items_in_state("enriched")
    for it in items:
        llm = classify_mod.llm_classify(it)
        if llm and llm.get("summary"):
            it["summary"] = llm["summary"]
        elif not it.get("summary"):
            it["summary"] = (it.get("meta", {}) or {}).get("abstract", "")[:300]
        store.upsert_item(it, actor="pipeline:summarize")
        store.transition(it["id"], "summarized")
    return {"stage": "summarize", "processed": len(items)}


def stage_review(store: StateStore, create_issues: bool = False, max_issues: int = 20) -> dict:
    items = store.items_in_state("summarized")
    ledger = []
    for it in items:
        store.transition(it["id"], "pending_review")
        ledger.append({"id": it["id"], "title": it["title"], "chapter": it["chapter"],
                       "license_class": it["license_class"], "score": it.get("score", 0)})
    notify.write_ledger(ledger)
    created = 0
    if create_issues and items:
        import os
        repo = os.environ.get("GITHUB_REPOSITORY", "")
        # 按综合分降序，仅对 top N 建 Issue，避免首次运行刷屏
        top = sorted(items, key=lambda x: -x.get("score", 0))[:max_issues]
        for it in top:
            ok = notify.gh_issue(repo, f"[candidate] {it['title'][:70]}",
                                 json.dumps(it, ensure_ascii=False, indent=2), ["candidate"])
            created += int(ok)
    return {"stage": "review", "pending": len(items), "ledger": len(ledger),
            "issues_created": created}


def stage_publish(store: StateStore, apply: bool = False) -> dict:
    items = store.items_in_state("approved")
    staged: list[dict] = []
    for it in items:
        line = (f"- **[{it['title']}]({it['url']})** `{it.get('year','?')}` "
                f"`{it.get('kind','论文')}` `{it.get('license_class','unknown')}` "
                f"`持久` — {it.get('summary','')[:120]}")
        chapter = it.get("chapter", "综述与理论方法")
        staged.append({"chapter": chapter, "line": line, "id": it["id"]})

    # 写入 staged markdown
    staged_md = ROOT / "data" / "staged-entries.md"
    by_chapter: dict[str, list[str]] = {}
    for s in staged:
        by_chapter.setdefault(s["chapter"], []).append(s["line"])
    lines = ["<!-- Auto-generated staged entries -->", ""]
    for ch, entries in sorted(by_chapter.items()):
        lines.append(f"## {ch}")
        lines.extend(entries)
        lines.append("")
    staged_md.write_text("\n".join(lines), encoding="utf-8")

    published = 0
    if apply:
        # 按章节插入到 README
        readme = ROOT / "README.md"
        text = readme.read_text(encoding="utf-8")
        for chapter, entries in by_chapter.items():
            # 查找章节锚点：## 章节名 或 ### 章节名
            anchor = f"# {chapter}"
            idx = text.find(anchor)
            if idx < 0:
                anchor = f"## {chapter}"
                idx = text.find(anchor)
            if idx < 0:
                # 回退：查找任何包含章节名的二级标题
                import re as _re
                m = _re.search(rf"^#{{2,3}}\s+{_re.escape(chapter)}", text, _re.M)
                idx = m.start() if m else -1
            if idx < 0:
                continue
            # 找到章节末尾（下一个同级的 ## / ### 或 <a name=）
            section_start = idx
            next_section = _re.search(
                r"\n(?=##\s|\<a\s+name=|\*\*Table of Contents\*\*)",
                text[section_start + len(anchor):]
            )
            insert_point = (section_start + len(anchor) + next_section.start()
                           if next_section else len(text))
            # 在该章节下插入条目
            entry_text = "\n" + "\n".join(entries) + "\n"
            text = text[:insert_point] + entry_text + text[insert_point:]
            published += len(entries)

        # 备份原 README
        import shutil
        shutil.copy2(readme, ROOT / "data" / "README.backup.md")
        readme.write_text(text, encoding="utf-8")
        for s in staged:
            store.transition(s["id"], "published", actor="pipeline:publish")

    return {"stage": "publish", "approved": len(items), "staged": len(staged),
            "published": published, "apply": apply}


def stage_retry(store: StateStore) -> dict:
    due = store.due_for_retry()
    for it in due:
        store.transition(it["id"], "discovered", reason="retry")
    return {"stage": "retry", "retried": len(due)}


def run_stage(store: StateStore, stage: str, **kw) -> dict:
    return {
        "discover": lambda: stage_discover(store, kw.get("offline", False)),
        "dedup": lambda: stage_dedup(store),
        "classify": lambda: stage_classify(store),
        "enrich": lambda: stage_enrich(store, kw.get("offline", False)),
        "summarize": lambda: stage_summarize(store),
        "review": lambda: stage_review(store, kw.get("issues", False), kw.get("max_issues", 20)),
        "publish": lambda: stage_publish(store, kw.get("apply", False)),
        "retry": lambda: stage_retry(store),
    }[stage]()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--stage", default="all", choices=[*STAGES, "all", "retry"])
    r.add_argument("--offline", action="store_true")
    r.add_argument("--apply", action="store_true")
    r.add_argument("--issues", action="store_true")
    r.add_argument("--max-issues", type=int, default=20, help="每次 review 最多创建的 Issue 数")
    r.add_argument("--verbose", action="store_true")
    rv = sub.add_parser("review")
    rv.add_argument("--approve")
    rv.add_argument("--reject")
    rv.add_argument("--reason", default="")
    rv.add_argument("--reviewer", default="maintainer")
    sub.add_parser("status")
    args = ap.parse_args()
    setup_logging(getattr(args, "verbose", False))
    store = StateStore()

    if args.cmd == "status":
        print(json.dumps(store.counts_by_state(), ensure_ascii=False, indent=2))
        return
    if args.cmd == "review":
        if args.approve:
            store.add_review(args.approve, args.reviewer, "approve", args.reason)
            store.transition(args.approve, "approved", actor=f"human:{args.reviewer}")
        elif args.reject:
            store.add_review(args.reject, args.reviewer, "reject", args.reason)
            store.transition(args.reject, "rejected", actor=f"human:{args.reviewer}",
                             reason=args.reason)
        print(json.dumps(store.counts_by_state(), ensure_ascii=False))
        return

    stages = STAGES if args.stage == "all" else [args.stage]
    results = []
    all_ok = True
    for s in stages:
        try:
            res = run_stage(store, s, offline=args.offline, apply=args.apply,
                            issues=args.issues, max_issues=args.max_issues)
            results.append(res)
            print(json.dumps(res, ensure_ascii=False))
        except Exception as e:
            LOG.error("Stage %s failed: %s", s, e)
            all_ok = False
            results.append({"stage": s, "error": str(e)})
            notify.webhook(f"[RSI Pipeline FAIL] stage={s} error={e}")
    save_json({"generated_at": datetime.now(timezone.utc).isoformat(), "results": results,
               "all_ok": all_ok},
              ROOT / "data" / "pipeline-report.json")
    if all_ok and results:
        summary = "; ".join(f"{r.get('stage','')}:{r.get('processed',r.get('candidates','?'))}"
                           for r in results)
        notify.webhook(f"[RSI Pipeline OK] {summary}")
    store.close()


if __name__ == "__main__":
    main()