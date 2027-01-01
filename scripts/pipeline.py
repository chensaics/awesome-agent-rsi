#!/usr/bin/env python3
"""流水线编排器：discover→dedup→classify→summarize→review→publish→archive/retry。

用法:
  python scripts/pipeline.py run --stage discover [--offline]
  python scripts/pipeline.py run --stage all [--offline] [--apply]
  python scripts/pipeline.py review --approve <item_id> [--reviewer name] [--force-scope]
  python scripts/pipeline.py review --reject <item_id> --reason "..."
  python scripts/pipeline.py review --move <item_id> --chapter "章节名"
  python scripts/pipeline.py status
  python scripts/pipeline.py retry

状态与审计全部落 SQLite (data/state.db)。人工审核节点 = review 子命令 / GitHub Issue。
publish 默认只生成 staged markdown；加 --apply 才真正写入 README 并置 published。
范围门控(scope.py): out_of_scope 不建 Issue、publish 跳过，除非 --force-scope 人工越权。
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from common import (ROOT, get_logger, get_queries, get_github_queries, load_existing_ids,
                    save_json, setup_logging, format_readme_entry,
                    get_s2_queries, get_openalex_queries, get_consensus_queries, source_enabled)
from state import StateStore, make_item_id
import dedup as dedup_mod
import classify as classify_mod
import enrich as enrich_mod
import rank as rank_mod
import scope as scope_mod
import notify

LOG = get_logger("rsi.pipeline")
STAGES = ["discover", "dedup", "classify", "enrich", "summarize", "review", "publish"]


def _connectors_discover(offline: bool) -> list[dict]:
    cands: list[dict] = []
    if offline:
        return cands
    from connectors import arxiv, github as gh, gitlab, hf, dblp, doaj, s2, openalex as oa, consensus
    arxiv_count = 0
    for name, q in get_queries().items():
        try:
            res = arxiv.search(q, max_results=30)
            cands += res
            arxiv_count += len(res)
        except Exception as e:  # noqa: BLE001
            LOG.warning("arxiv %s failed: %s", name, e)
    # 回退：export API 对 CI 数据中心 IP 可能 406 → 抓 /list/new HTML
    if arxiv_count == 0:
        try:
            kw = (r"self-improv|self-evolv|recursive self-improvement|self-modif|"
                  r"self-reward|self-play|gödel|godel|reflexion|tool creation|"
                  r"ai scientist|automated research")
            cands += arxiv.search_listing(kw)
            LOG.info("arxiv export API empty; used /list/new fallback")
        except Exception as e:  # noqa: BLE001
            LOG.warning("arxiv listing fallback failed: %s", e)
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
    # S2 / OpenAlex / Consensus: 学术源接入 discover（各自限速，独立容错）
    if source_enabled("s2"):
        for q in get_s2_queries():
            try:
                cands += s2.search(q, limit=25)
            except Exception as e:  # noqa: BLE001
                LOG.warning("s2 discover %s failed: %s", q, e)
    if source_enabled("openalex"):
        for q in get_openalex_queries():
            try:
                cands += oa.search(q, per_page=25)
            except Exception as e:  # noqa: BLE001
                LOG.warning("openalex discover %s failed: %s", q, e)
    if source_enabled("consensus"):
        for q in get_consensus_queries():
            try:
                cands += consensus.search(q, page_size=10)
            except Exception as e:  # noqa: BLE001
                LOG.warning("consensus discover %s failed: %s", q, e)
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
        llm_res = classify_mod.llm_classify(it)
        if llm_res and llm_res.get("summary"):
            it["summary"] = llm_res["summary"]
        elif not it.get("summary"):
            it["summary"] = (it.get("meta", {}) or {}).get("abstract", "")[:300]
    # LLM-judge feed（配置门控；未启用则 no-op，完全回退规则打分）
    import judge as judge_mod
    judged = judge_mod.judge_batch(items)
    for it in items:
        store.upsert_item(it, actor="pipeline:summarize")
        store.transition(it["id"], "summarized")
    return {"stage": "summarize", "processed": len(items), "judged": judged}


def stage_review(store: StateStore, create_issues: bool = False, max_issues: int = 20) -> dict:
    items = store.items_in_state("summarized")
    ledger = []
    in_scope_n = oos_n = 0
    for it in items:
        # 发布范围门控：显式方向判定，out_of_scope 单列供人工裁决（不自动拒绝）
        sc = scope_mod.assess(it)
        meta = it.get("meta", {}) or {}
        meta["scope"] = sc
        it["meta"] = meta
        store.upsert_item(it, actor="pipeline:scope")
        store.transition(it["id"], "pending_review")
        in_scope_n += int(sc["in_scope"])
        oos_n += int(not sc["in_scope"])
        ledger.append({"id": it["id"], "title": it["title"], "chapter": it["chapter"],
                       "license_class": it["license_class"], "score": it.get("score", 0),
                       "in_scope": sc["in_scope"], "scope_reason": sc["reason"]})
    notify.write_ledger(ledger)
    created = 0
    if create_issues and items:
        import os
        import judge as judge_mod
        repo = os.environ.get("GITHUB_REPOSITORY", "")
        # 按综合分降序（judge verified 时融合 judge 分），仅对范围内 top N 建 Issue
        eligible = [i for i in items if (i.get("meta", {}) or {}).get("scope", {}).get("in_scope")]
        top = sorted(eligible, key=lambda x: -judge_mod.effective_score(x))[:max_issues]
        for it in top:
            ok = notify.gh_issue(repo, f"[candidate] {it['title'][:70]}",
                                 json.dumps(it, ensure_ascii=False, indent=2), ["candidate"])
            created += int(ok)
    return {"stage": "review", "pending": len(items), "ledger": len(ledger),
            "in_scope": in_scope_n, "out_of_scope": oos_n, "issues_created": created}


def stage_publish(store: StateStore, apply: bool = False) -> dict:
    approved = store.items_in_state("approved")
    # 范围门控：out_of_scope 即使 approved 也跳过，除非人工 --force-scope 越权
    items, skipped = scope_mod.publishable(approved)
    for it in skipped:
        LOG.warning("publish skip out-of-scope (use --force-scope to override): %s", it["id"])
    staged: list[dict] = []
    for it in items:
        line = format_readme_entry(it)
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
        import shutil
        from common import load_json, save_json
        from render_readme import (parse_staged_line, insert_entries_into_content,
                                   render_all)
        content_path = ROOT / "data" / "readme-content.json"
        content = load_json(content_path)
        valid_chapters = {c["title"] for c in content["chapters"]}
        by_chapter_entries: dict[str, list[dict]] = {}
        publish_ids: list[str] = []
        for s in staged:
            e = parse_staged_line(s["line"])
            if e is None or s["chapter"] not in valid_chapters:
                LOG.warning("publish skip (malformed line or unknown chapter): %s", s["id"])
                continue
            by_chapter_entries.setdefault(s["chapter"], []).append(e)
            publish_ids.append(s["id"])
        # 备份原 README 与数据源
        shutil.copy2(ROOT / "README.md", ROOT / "data" / "README.backup.md")
        shutil.copy2(content_path, ROOT / "data" / "readme-content.backup.json")
        published = insert_entries_into_content(content, by_chapter_entries)
        save_json(content, content_path)
        render_all()  # 重渲染 README.md (EN) + README.zh-CN.md
        for iid in publish_ids:
            store.transition(iid, "published", actor="pipeline:publish")

    return {"stage": "publish", "approved": len(approved), "staged": len(staged),
            "published": published, "skipped_out_of_scope": len(skipped), "apply": apply}


def stage_retry(store: StateStore) -> dict:
    due = store.due_for_retry()
    for it in due:
        store.transition(it["id"], "discovered", reason="retry")
    return {"stage": "retry", "retried": len(due)}


# -- 人工审核动作（可单测；全部留审计） --------------------------------------

def do_approve(store: StateStore, iid: str, reviewer: str, reason: str = "",
               force_scope: bool = False) -> None:
    it = store.get_item(iid)
    if it is None:
        raise KeyError(iid)
    if force_scope:
        meta = it.get("meta", {}) or {}
        sc = meta.get("scope") or {"in_scope": False, "reason": "human-override",
                                   "direction": it.get("chapter", "")}
        sc["override"] = True
        meta["scope"] = sc
        it["meta"] = meta
        store.upsert_item(it, actor=f"human:{reviewer}")
    store.add_review(iid, reviewer, "approve",
                     reason + (" [force-scope]" if force_scope else ""))
    store.transition(iid, "approved", actor=f"human:{reviewer}")


def do_reject(store: StateStore, iid: str, reviewer: str, reason: str = "") -> None:
    store.add_review(iid, reviewer, "reject", reason)
    store.transition(iid, "rejected", actor=f"human:{reviewer}", reason=reason)


def do_move(store: StateStore, iid: str, chapter: str, reviewer: str) -> None:
    """人工改判章节（借鉴 adongwanai review.py 的 move）；published 条目需先归档。"""
    valid = [c for c, _ in classify_mod.CHAPTER_RULES] + ["开源框架与基础设施"]
    if chapter not in valid:
        raise ValueError(f"unknown chapter: {chapter}")
    it = store.get_item(iid)
    if it is None:
        raise KeyError(iid)
    if it.get("state") == "published":
        raise ValueError("published item; archive it before moving")
    it["chapter"] = chapter
    store.upsert_item(it, actor=f"human:{reviewer}")
    store.add_review(iid, reviewer, "move", f"→ {chapter}")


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
    rv.add_argument("--move", help="人工改判章节的条目 ID")
    rv.add_argument("--chapter", help="配合 --move 的目标章节名")
    rv.add_argument("--force-scope", action="store_true",
                    help="批准范围外条目（显式人工越权，留审计）")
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
            do_approve(store, args.approve, args.reviewer, args.reason, args.force_scope)
        elif args.reject:
            do_reject(store, args.reject, args.reviewer, args.reason)
        elif args.move:
            if not args.chapter:
                ap.error("--move requires --chapter")
            do_move(store, args.move, args.chapter, args.reviewer)
        else:
            ap.error("review requires --approve / --reject / --move")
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