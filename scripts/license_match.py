#!/usr/bin/env python3
"""LICENSE 文件内容匹配 + 置信度（借鉴 licensee 的思路）。

licensee（GitHub 的 license 字段即由它产出）通过比对 LICENSE 文件内容与已知
许可证模板来识别，而非仅看名称。本模块用「特征短语指纹 + 归一化相似度」做轻量版:
  - 从 GitHub raw 拉取 LICENSE/COPYING 等文件内容（仅公开元数据/许可文本）
  - 归一化（去空白/小写/去版权行）后与各许可证特征短语比对
  - 返回 (spdx_id, confidence, matched_via)；confidence∈[0,1]

仅读取许可证文本（许可证本身允许自由复制），不下载受版权保护的论文全文。
"""
from __future__ import annotations

import re
from difflib import SequenceMatcher

from common import get_logger
from connectors.http import RateLimiter, http_text

LOG = get_logger("rsi.license_match")
_LIMITER = RateLimiter(min_interval=0.8)

# 各许可证的特征短语（required 必须全中，any 命中越多置信越高）
FINGERPRINTS: dict[str, dict] = {
    "MIT": {
        "required": ["permission is hereby granted, free of charge"],
        "any": ["the software is provided", "without warranty of any kind",
                "to deal in the software without restriction"],
    },
    "Apache-2.0": {
        "required": ["apache license", "version 2.0"],
        "any": ["www.apache.org/licenses", "terms and conditions for use, reproduction"],
    },
    "BSD-3-Clause": {
        "required": ["redistribution and use in source and binary forms"],
        "any": ["neither the name", "nor the names of its contributors"],
    },
    "BSD-2-Clause": {
        "required": ["redistribution and use in source and binary forms"],
        "any": ["this software is provided by the copyright holders"],
    },
    "GPL-3.0-only": {
        "required": ["gnu general public license", "version 3"],
        "any": ["free software foundation", "www.gnu.org/licenses"],
    },
    "GPL-2.0-only": {
        "required": ["gnu general public license", "version 2"],
        "any": ["free software foundation", "www.gnu.org/licenses"],
    },
    "AGPL-3.0-only": {
        "required": ["gnu affero general public license"],
        "any": ["version 3", "www.gnu.org/licenses"],
    },
    "LGPL-3.0-only": {
        "required": ["gnu lesser general public license"],
        "any": ["version 3", "www.gnu.org/licenses"],
    },
    "MPL-2.0": {
        "required": ["mozilla public license version 2.0"],
        "any": ["mozilla.org/mpl", "source code form"],
    },
    "Unlicense": {
        "required": ["this is free and unencumbered software released into the public domain"],
        "any": ["unlicense", "public domain"],
    },
    "CC0-1.0": {
        "required": ["cc0 1.0 universal"],
        "any": ["public domain", "creativecommons.org/publicdomain/zero"],
    },
    "ISC": {
        "required": ["permission to use, copy, modify"],
        "any": ["isc license", "the software is provided"],
    },
}

_FILENAMES = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "COPYING",
              "COPYING.md", "LICENSE-MIT", "LICENSE-APACHE"]
_BRANCHES = ["main", "master", "HEAD"]


def normalize(text: str) -> str:
    t = (text or "").lower()
    t = re.sub(r"copyright\s*\(c\)[^\n]*", "", t)   # 去版权行（年份/作者不影响类型）
    t = re.sub(r"\s+", " ", t).strip()
    return t


def match_license_text(text: str) -> tuple[str, float, str]:
    """返回 (spdx_id, confidence, matched_via)。无匹配 → ('', 0.0, 'none')。"""
    norm = normalize(text)
    if not norm:
        return ("", 0.0, "none")
    best_spdx, best_conf = "", 0.0
    for spdx, fp in FINGERPRINTS.items():
        req = fp["required"]
        any_ = fp.get("any", [])
        req_hits = sum(1 for p in req if p in norm)
        if req_hits < len(req):
            continue  # required 未全中 → 不考虑
        any_hits = sum(1 for p in any_ if p in norm)
        conf = 0.7 + 0.3 * (any_hits / max(len(any_), 1))
        if conf > best_conf:
            best_spdx, best_conf = spdx, round(conf, 3)
    if best_spdx:
        return (best_spdx, best_conf, "content-fingerprint")
    return ("", 0.0, "none")


def fetch_license_text(repo: str) -> str | None:
    """从 GitHub raw 尝试常见文件名/分支拉取许可证文本。"""
    repo = (repo or "").strip().strip("/")
    if not repo or "/" not in repo:
        return None
    for branch in _BRANCHES:
        for fn in _FILENAMES:
            url = f"https://raw.githubusercontent.com/{repo}/{branch}/{fn}"
            txt = http_text(url, limiter=_LIMITER, timeout=20, retries=1)
            if txt and len(txt) > 40:
                return txt
    return None


def detect_repo_license(repo: str) -> dict:
    """端到端：拉取 + 匹配。返回 {spdx, confidence, matched_via}。"""
    txt = fetch_license_text(repo)
    if not txt:
        return {"spdx": "", "confidence": 0.0, "matched_via": "no-file"}
    spdx, conf, via = match_license_text(txt)
    return {"spdx": spdx, "confidence": conf, "matched_via": via}