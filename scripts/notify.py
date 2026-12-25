#!/usr/bin/env python3
"""通知：GitHub Issue（审核入口）+ 可选 webhook（钉钉/Slack/飞书）。

所有对外发布动作都需显式启用；默认只写本地 ledger，不静默外发。
"""
from __future__ import annotations

import json
import os
import subprocess
import tempfile
from pathlib import Path

from common import ROOT, get_logger

LOG = get_logger("rsi.notify")


def _ensure_labels(repo: str, labels: list[str]) -> None:
    """确保所需 label 存在（新仓库首次运行时自动创建）。"""
    if not repo or not labels:
        return
    try:
        existing = json.loads(subprocess.run(
            ["gh", "label", "list", "--repo", repo, "--json", "name", "--limit", "200"],
            capture_output=True, text=True, check=True).stdout)
        have = {l["name"] for l in existing}
    except Exception:  # noqa: BLE001
        have = set()
    colors = {"candidate": "8B909B", "maintenance": "D93F0B", "pipeline": "0E8A16"}
    for lb in labels:
        if lb not in have:
            subprocess.run(
                ["gh", "label", "create", lb, "--repo", repo,
                 "--color", colors.get(lb, "EDEDED"), "--force"],
                capture_output=True, text=True)


def gh_issue(repo: str, title: str, body: str, labels: list[str] | None = None) -> bool:
    if not repo:
        LOG.warning("No repo; skip issue")
        return False
    _ensure_labels(repo, labels or [])
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
        f.write(body)
        path = f.name
    cmd = ["gh", "issue", "create", "--repo", repo, "--title", title, "--body-file", path]
    for lb in (labels or []):
        cmd += ["--label", lb]
    try:
        subprocess.run(cmd, capture_output=True, text=True, check=True)
        return True
    except subprocess.CalledProcessError as e:
        LOG.warning("gh issue create failed: %s", e.stderr)
        return False
    finally:
        os.unlink(path)


def webhook(text: str) -> bool:
    url = os.environ.get("RSI_WEBHOOK_URL")
    if not url:
        return False
    import urllib.request
    payload = json.dumps({"msgtype": "text", "text": {"content": text}}).encode()
    req = urllib.request.Request(url, data=payload,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status == 200
    except Exception as e:  # noqa: BLE001
        LOG.warning("webhook failed: %s", e)
        return False


def write_ledger(entries: list[dict], path: Path | None = None) -> Path:
    path = path or (ROOT / "data" / "review-ledger.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8")
    return path