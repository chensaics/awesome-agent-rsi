#!/usr/bin/env python3
"""将 gap-report.json 全量同步到 state.db（可供 pipeline 作为参考发现补充）。

用法:
    python scripts/sync_gap.py [--mark-existing]
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from common import ROOT, get_logger, save_json
from state import StateStore

LOG = get_logger("rsi.sync_gap")
GAP_REPORT = ROOT / "data" / "gap-report.json"


def sync_gap_to_state(store: StateStore | None = None, mark_existing: bool = False) -> dict:
    """将 gap-report 中的所有缺失条目插入 state.db（不重置已有状态）。

    返回 {papers, projects, already_in_db}。
    """
    if not GAP_REPORT.exists():
        LOG.warning("gap-report.json not found, run extract_all.py first")
        return {"papers": 0, "projects": 0, "already_in_db": 0}

    report = json.loads(GAP_REPORT.read_text(encoding="utf-8"))
    store = store or StateStore()

    papers = 0
    projects = 0
    already = 0

    for p in report.get("missing_arxiv_papers", []):
        iid = f"arxiv:{p['arxiv_id']}"
        if store.get_item(iid):
            if mark_existing:
                store.transition(iid, "archived", actor="sync_gap",
                                 reason="marked-existing-during-sync")
            already += 1
            continue
        item = {
            "kind": "paper", "arxiv_id": p["arxiv_id"], "title": p.get("title", ""),
            "url": f"https://arxiv.org/abs/{p['arxiv_id']}",
            "year": p.get("year", ""), "summary": p.get("summary", ""),
            "source": f"gap:ref:{p.get('source','')}", "state": "discovered",
        }
        store.upsert_item(item, actor="sync_gap")
        papers += 1

    for p in report.get("missing_github_projects", []):
        gh = p.get("github_repo", "").lower()
        if not gh:
            continue
        iid = f"gh:{gh}"
        if store.get_item(iid):
            already += 1
            continue
        item = {
            "kind": "project", "github_repo": gh, "title": p.get("title", ""),
            "url": f"https://github.com/{gh}",
            "year": p.get("year", ""), "summary": p.get("summary", ""),
            "source": f"gap:ref:{p.get('source','')}", "state": "discovered",
        }
        store.upsert_item(item, actor="sync_gap")
        projects += 1

    LOG.info("Synced gap: %d papers, %d projects, %d already in db", papers, projects, already)
    return {"papers": papers, "projects": projects, "already_in_db": already}


def main():
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--mark-existing", action="store_true",
                    help="Mark already-present items as archived")
    args = ap.parse_args()

    store = StateStore()
    result = sync_gap_to_state(store, mark_existing=args.mark_existing)
    print(json.dumps(result, ensure_ascii=False))
    store.close()


if __name__ == "__main__":
    main()