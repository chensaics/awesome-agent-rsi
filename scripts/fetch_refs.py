#!/usr/bin/env python3
"""在 CI / 本地按需浅克隆参考仓库（开源项目参考/）。

参考仓库不随本项目分发（.gitignore），但每日 pipeline 需要它们做条目提取。
本脚本从 config/sources.yaml 的 reference_repos 读取 https URL，缺失时浅克隆。

用法:
    python scripts/fetch_refs.py            # 克隆缺失的
    python scripts/fetch_refs.py --update   # 已存在的也 fetch 更新
"""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

from common import ROOT, get_logger, load_sources_config

LOG = get_logger("rsi.fetch_refs")
REFS = ROOT / "开源项目参考"


def _git(repo: Path, *args: str) -> tuple[int, str]:
    p = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    return p.returncode, (p.stdout or p.stderr).strip()


def fetch_refs(update: bool = False) -> dict:
    cfg = load_sources_config()
    refs = cfg.get("reference_repos", [])
    REFS.mkdir(parents=True, exist_ok=True)
    cloned = updated = skipped = failed = 0
    for entry in refs:
        url = entry.get("url", "")
        # path 可省略；显式给出时形如 开源项目参考/owner--repo
        rel = entry.get("path", "")
        name = Path(rel).name if rel else ""
        if not name and url:
            # 从 url 推导 owner--repo（保留原始大小写）
            parts = url.rstrip("/").removesuffix(".git").rstrip("/").split("/")
            if len(parts) >= 2:
                name = f"{parts[-2]}--{parts[-1]}"
        if not url or not name:
            continue
        dest = REFS / name
        if (dest / ".git").exists():
            if update:
                code, _ = _git(dest, "fetch", "--depth", "1", "origin")
                if code == 0:
                    _git(dest, "reset", "--hard", "FETCH_HEAD")
                    updated += 1
                else:
                    failed += 1
            else:
                skipped += 1
            continue
        # 浅克隆（仅最新快照，省带宽）
        p = subprocess.run(
            ["git", "clone", "--depth", "1", url, str(dest)],
            capture_output=True, text=True,
        )
        if p.returncode == 0:
            cloned += 1
            LOG.info("cloned %s", name)
        else:
            failed += 1
            LOG.warning("clone failed %s: %s", name, p.stderr.strip()[:200])
    return {"cloned": cloned, "updated": updated, "skipped": skipped, "failed": failed}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--update", action="store_true", help="已存在的仓库也 fetch 更新")
    args = ap.parse_args()
    import json
    print(json.dumps(fetch_refs(args.update), ensure_ascii=False))


if __name__ == "__main__":
    main()