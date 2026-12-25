#!/usr/bin/env python3
"""SPDX 精确许可证解析（基于 SPDX License List v3 数据）。

策略:
  1. 精确 SPDX ID 匹配（大小写规范）
  2. 已知别名映射（比 common.py SPDX_ALIASES 更全面）
  3. 许可证文本关键字 / URL 片段回退
  4. 类别判定：permissive / copyleft / non_commercial / no_derivatives / proprietary / unknown

未依赖外部库；可嵌入式使用。所有解析结果返回 (spdx_id, category, is_osi_approved)。
"""
from __future__ import annotations

import re

# SPDX License List 常见 ID（子集，覆盖 AI/ML 项目常见许可证）
# 格式: "spdx_id": ("category", is_osi_approved)
_SPDX_CATALOG: dict[str, tuple[str, bool]] = {
    # Permissive
    "MIT": ("permissive", True), "MIT-0": ("permissive", True),
    "Apache-2.0": ("permissive", True), "BSD-2-Clause": ("permissive", True),
    "BSD-3-Clause": ("permissive", True), "ISC": ("permissive", True),
    "Unlicense": ("permissive", True), "CC0-1.0": ("permissive", False),
    "0BSD": ("permissive", True), "Zlib": ("permissive", True),
    "WTFPL": ("permissive", False), "CC-BY-4.0": ("permissive", False),
    "CC-BY-3.0": ("permissive", False), "Python-2.0": ("permissive", True),
    "PostgreSQL": ("permissive", True), "BSL-1.0": ("permissive", True),
    "NCSA": ("permissive", True), "UPL-1.0": ("permissive", True),
    # Copyleft
    "GPL-2.0-only": ("copyleft", True), "GPL-2.0-or-later": ("copyleft", True),
    "GPL-3.0-only": ("copyleft", True), "GPL-3.0-or-later": ("copyleft", True),
    "AGPL-3.0-only": ("copyleft", True), "AGPL-3.0-or-later": ("copyleft", True),
    "LGPL-2.0-only": ("copyleft", True), "LGPL-2.0-or-later": ("copyleft", True),
    "LGPL-2.1-only": ("copyleft", True), "LGPL-2.1-or-later": ("copyleft", True),
    "LGPL-3.0-only": ("copyleft", True), "LGPL-3.0-or-later": ("copyleft", True),
    "MPL-2.0": ("copyleft", True), "EPL-1.0": ("copyleft", True),
    "EPL-2.0": ("copyleft", True), "EUPL-1.1": ("copyleft", True),
    "EUPL-1.2": ("copyleft", True), "CDDL-1.0": ("copyleft", True),
    "OSL-3.0": ("copyleft", True), "CC-BY-SA-4.0": ("copyleft", False),
    "CC-BY-SA-3.0": ("copyleft", False),
    # Non-commercial only
    "CC-BY-NC-4.0": ("non_commercial", False), "CC-BY-NC-3.0": ("non_commercial", False),
    "CC-BY-NC-SA-4.0": ("non_commercial", False), "CC-BY-NC-ND-4.0": ("non_commercial", False),
    # No derivatives
    "CC-BY-ND-4.0": ("no_derivatives", False), "CC-BY-ND-3.0": ("no_derivatives", False),
    # Source Available / Proprietary-like
    "BUSL-1.1": ("proprietary", False), "Elastic-2.0": ("proprietary", False),
    "SSPL-1.0": ("proprietary", False), "CC-BY-NC-SA-4.0": ("non_commercial", False),
}

# 扩展别名映射（远超 common.py），key: normalized alias -> spdx id
_ALIASES: dict[str, str] = {}
for _spdx in _SPDX_CATALOG:
    _spdx_low = _spdx.lower()
    _ALIASES[_spdx_low] = _spdx
    _ALIASES[_spdx_low.replace("-", " ")] = _spdx
    _ALIASES[_spdx_low.replace("-", "")] = _spdx

# 手动添加常见变体
_EXTRA_ALIASES = {
    "mit license": "MIT", "mit": "MIT",
    "apache license 2.0": "Apache-2.0", "apache 2.0": "Apache-2.0",
    "apache license 2": "Apache-2.0", "apache2": "Apache-2.0",
    "apache-2": "Apache-2.0", "apache software license": "Apache-2.0",
    "bsd 2 clause": "BSD-2-Clause", "bsd 2": "BSD-2-Clause",
    "bsd 3 clause": "BSD-3-Clause", "bsd 3": "BSD-3-Clause",
    "bsd new": "BSD-3-Clause", "bsd": "BSD-3-Clause",
    "the unlicense": "Unlicense", "unlicense": "Unlicense",
    "cc0": "CC0-1.0", "cc0 1.0": "CC0-1.0", "cc0-1": "CC0-1.0",
    "cc by 4.0": "CC-BY-4.0", "cc by 4": "CC-BY-4.0", "cc-by": "CC-BY-4.0",
    "cc by 3.0": "CC-BY-3.0", "cc by 3": "CC-BY-3.0",
    "cc by sa 4.0": "CC-BY-SA-4.0", "cc by sa": "CC-BY-SA-4.0", "cc-by-sa": "CC-BY-SA-4.0",
    "cc by nc 4.0": "CC-BY-NC-4.0", "cc by nc": "CC-BY-NC-4.0",
    "cc by nd 4.0": "CC-BY-ND-4.0", "cc by nd": "CC-BY-ND-4.0",
    "gpl 2": "GPL-2.0-only", "gpl 2.0": "GPL-2.0-only", "gpl2": "GPL-2.0-only",
    "gpl 3": "GPL-3.0-only", "gpl 3.0": "GPL-3.0-only", "gpl3": "GPL-3.0-only",
    "gpl": "GPL-3.0-only",
    "agpl 3": "AGPL-3.0-only", "agpl 3.0": "AGPL-3.0-only", "agpl3": "AGPL-3.0-only",
    "agpl": "AGPL-3.0-only",
    "lgpl 2.1": "LGPL-2.1-only", "lgpl2.1": "LGPL-2.1-only",
    "lgpl 3": "LGPL-3.0-only", "lgpl 3.0": "LGPL-3.0-only", "lgpl3": "LGPL-3.0-only",
    "lgpl": "LGPL-3.0-only",
    "mpl 2.0": "MPL-2.0", "mpl2": "MPL-2.0", "mpl": "MPL-2.0",
    "epl 1.0": "EPL-1.0", "epl 2.0": "EPL-2.0",
    "business source license 1.1": "BUSL-1.1", "business source license": "BUSL-1.1",
    "bsl": "BUSL-1.1", "bsl 1.1": "BUSL-1.1",
    "elastic license 2.0": "Elastic-2.0", "elastic 2.0": "Elastic-2.0",
    "server side public license": "SSPL-1.0",
    "wtfpl": "WTFPL", "do what the fuck you want to public license": "WTFPL",
    "isc license": "ISC", "isc": "ISC",
    "zlib license": "Zlib", "zlib": "Zlib",
    "0bsd": "0BSD",
    "python software foundation license": "Python-2.0", "psf license": "Python-2.0",
    "boost software license": "BSL-1.0", "boost license": "BSL-1.0",
    "eclipse public license 2.0": "EPL-2.0",
    "mozilla public license 2.0": "MPL-2.0",
}
_ALIASES.update(_EXTRA_ALIASES)

# URL 片段 -> SPDX ID (用于提取许可证 URL 中的标识)
_URL_ALIASES = {
    "creativecommons.org/publicdomain/zero": "CC0-1.0",
    "creativecommons.org/licenses/by/4.0": "CC-BY-4.0",
    "creativecommons.org/licenses/by/3.0": "CC-BY-3.0",
    "creativecommons.org/licenses/by-sa/4.0": "CC-BY-SA-4.0",
    "creativecommons.org/licenses/by-nc/4.0": "CC-BY-NC-4.0",
    "creativecommons.org/licenses/by-nd/4.0": "CC-BY-ND-4.0",
    "creativecommons.org/licenses/by-nc-sa/4.0": "CC-BY-NC-SA-4.0",
    "creativecommons.org/licenses/by-nc-nd/4.0": "CC-BY-NC-ND-4.0",
    "opensource.org/licenses/MIT": "MIT",
    "opensource.org/licenses/Apache-2.0": "Apache-2.0",
    "opensource.org/licenses/BSD-3-Clause": "BSD-3-Clause",
    "opensource.org/licenses/GPL-3.0": "GPL-3.0-only",
    "opensource.org/licenses/AGPL-3.0": "AGPL-3.0-only",
    "opensource.org/licenses/MPL-2.0": "MPL-2.0",
    "gnu.org/licenses/gpl-3.0": "GPL-3.0-only",
    "gnu.org/licenses/agpl-3.0": "AGPL-3.0-only",
    "gnu.org/licenses/lgpl-3.0": "LGPL-3.0-only",
}

# 文本关键字 -> SPDX ID（仅作为最后回退）
_TEXT_KEYWORDS: list[tuple[str, str]] = [
    ("apache license, version 2.0", "Apache-2.0"),
    ("apache license 2.0", "Apache-2.0"),
    ("gnu general public license version 3", "GPL-3.0-only"),
    ("gnu lesser general public license version 3", "LGPL-3.0-only"),
    ("gnu affero general public license version 3", "AGPL-3.0-only"),
    ("gnu general public license version 2", "GPL-2.0-only"),
    ("mozilla public license version 2.0", "MPL-2.0"),
    ("eclipse public license version 2.0", "EPL-2.0"),
    ("bsd 2-clause", "BSD-2-Clause"),
    ("bsd 3-clause", "BSD-3-Clause"),
    ("creative commons attribution 4.0", "CC-BY-4.0"),
    ("creative commons attribution-sharealike 4.0", "CC-BY-SA-4.0"),
    ("creative commons attribution-noncommercial 4.0", "CC-BY-NC-4.0"),
    ("business source license 1.1", "BUSL-1.1"),
    ("the unlicense", "Unlicense"),
]


def parse_spdx(name_or_url: str | None) -> tuple[str, str, bool]:
    """返回 (spdx_id, category, is_osi_approved)。

    精确优先级: 直接 SPDX 匹配 → 别名 → URL 片段 → 文本关键字 → 回退。
    """
    if not name_or_url:
        return ("", "unknown", False)

    key = str(name_or_url).strip()
    if not key:
        return ("", "unknown", False)

    # Level 1: Exact SPDX ID
    if key in _SPDX_CATALOG:
        cat, approved = _SPDX_CATALOG[key]
        return (key, cat, approved)

    # Level 2: Normalized alias
    normalized = key.lower().replace("  ", " ").rstrip(".")
    normalized = re.sub(r"[\s\-_]+", "-", normalized)
    if normalized in _ALIASES:
        spdx = _ALIASES[normalized]
        cat, approved = _SPDX_CATALOG.get(spdx, ("unknown", False))
        return (spdx, cat, approved)

    # Try without dots
    normalized_nodot = normalized.replace(".", "")
    if normalized_nodot in _ALIASES:
        spdx = _ALIASES[normalized_nodot]
        cat, approved = _SPDX_CATALOG.get(spdx, ("unknown", False))
        return (spdx, cat, approved)

    # Level 3: URL fragment
    key_low = key.lower()
    for url_frag, spdx_id in _URL_ALIASES.items():
        if url_frag in key_low:
            cat, approved = _SPDX_CATALOG.get(spdx_id, ("unknown", False))
            return (spdx_id, cat, approved)

    # Level 4: Text keyword (whole-string or major fragment)
    for keyword, spdx_id in _TEXT_KEYWORDS:
        if keyword in key_low:
            cat, approved = _SPDX_CATALOG.get(spdx_id, ("unknown", False))
            return (spdx_id, cat, approved)

    # Level 5: Simple keyword heuristics
    key_low2 = key_low.replace("-", " ").replace("  ", " ")
    if "mit" == key_low2:
        return ("MIT", "permissive", True)
    if "apache" in key_low2 and "2" in key_low2:
        return ("Apache-2.0", "permissive", True)
    if key_low2.startswith("cc"):
        if "nc" in key_low2:
            return ("CC-BY-NC-4.0", "non_commercial", False)
        if "nd" in key_low2:
            return ("CC-BY-ND-4.0", "no_derivatives", False)
        if "sa" in key_low2:
            return ("CC-BY-SA-4.0", "copyleft", False)
        return ("CC-BY-4.0", "permissive", False)

    return ("", "unknown", False)


def is_redistributable_osi(spdx_id: str, category: str) -> bool:
    """是否满足 OSI 批准且可自由再分发。CC0/Unlicense 视为等效。"""
    if not spdx_id:
        return category == "permissive"
    if spdx_id in _SPDX_CATALOG:
        return _SPDX_CATALOG[spdx_id][1]
    return category == "permissive"


def batch_parse(licenses: list[str | None]) -> list[dict]:
    """批量解析，返回 [{spdx, category, osi_approved}]。"""
    return [dict(zip(("spdx", "category", "osi_approved"), parse_spdx(l)))
            for l in licenses]