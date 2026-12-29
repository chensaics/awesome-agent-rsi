#!/usr/bin/env python3
"""验证双语表格版 README 的格式一致性。

检查项:
- 表格条目行是否符合 `| [名称](链接) | 年份 | 类型 | 开源 | 强度 | 简介 |`
- 年份、类型、开源状态、强度标签是否完整且合法（按语言区分取值）
- 是否存在重复条目（相同主链接）
- 双语文件的条目主链接集合是否一致

legacy 子弹式条目正则 ENTRY_RE 仍导出，供 parse_readme / staged 条目 / 测试使用。

退出码: 0 = 通过, 1 = 存在格式问题, 2 = 严重错误。
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
README_ZH = ROOT / "README.zh-CN.md"

# legacy 子弹式条目: **[名称](链接)** `年份` `类型` `状态` `强度` — ...
ENTRY_RE = re.compile(
    r"^\s*-\s*\*\*\[(.+?)\]\((https?://[^)]+)\)\*\*\s*"
    r"`(\d{4})`\s*`([^`]+)`\s*`([^`]+)`\s*`([^`]+)`\s*—\s*(.+)$"
)

# 表格条目行: | [名称](链接) | 年份 | 类型 | 开源 | 强度 | 简介 |
TABLE_ROW_RE = re.compile(
    r"^\|\s*\[([^\]]+)\]\((https?://[^)\s]+)\)\s*\|\s*(\d{4})\s*\|"
    r"\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*(.*?)\s*\|\s*$"
)

VALID_TYPES = {"论文", "项目", "基准", "数据集", "综述", "博客", "演讲", "清单", "工具"}
VALID_OPENNESS = {"✅ 开源", "🔓 部分开源", "🔒 闭源", "❔ 未确认"}
VALID_STRENGTH = {"递归", "持久", "支撑"}

EN_FALLBACK = {
    "type": {"Paper", "Project", "Benchmark", "Dataset", "Survey", "Blog", "Talk", "List", "Tool"},
    "openness": {"✅ Open", "🔓 Partial", "🔒 Closed", "❔ Unverified"},
    "strength": {"Recursive", "Persistent", "Supporting"},
}


def _en_label_sets() -> dict[str, set[str]]:
    """英文标签取值优先从 data/en/meta.json 派生（单一事实源）。"""
    try:
        meta = json.loads((ROOT / "data" / "en" / "meta.json").read_text(encoding="utf-8"))
        labels = meta.get("labels", {})
        return {k: set(labels.get(k, {}).values()) or EN_FALLBACK[k]
                for k in ("type", "openness", "strength")}
    except Exception:
        return EN_FALLBACK


def detect_lang(path: Path) -> str:
    return "zh" if "zh-CN" in path.name else "en"


def check_text(text: str, lang: str = "en") -> list[str]:
    """校验渲染后的 README 文本，返回错误列表。"""
    errors: list[str] = []
    if lang == "zh":
        types, openness, strengths = VALID_TYPES, VALID_OPENNESS, VALID_STRENGTH
    else:
        en = _en_label_sets()
        types, openness, strengths = en["type"], en["openness"], en["strength"]

    entries = []
    for i, line in enumerate(text.splitlines(), 1):
        m = TABLE_ROW_RE.match(line)
        if not m:
            continue
        name, link, year, etype, open_label, strength, _desc = m.groups()
        if etype not in types:
            errors.append(f"L{i}: 未知类型 '{etype}' (lang={lang})")
        if open_label not in openness:
            errors.append(f"L{i}: 未知开源状态 '{open_label}' (lang={lang})")
        if strength not in strengths:
            errors.append(f"L{i}: 未知强度标签 '{strength}' (lang={lang})")
        try:
            y = int(year)
            if y < 1950 or y > 2030:
                errors.append(f"L{i}: 年份 '{year}' 超出合理范围 (1950-2030)")
        except ValueError:
            errors.append(f"L{i}: 年份 '{year}' 不是有效数字")
        entries.append({"line": i, "name": name, "link": link})

    if not entries:
        errors.append("未找到任何表格条目行（README 应由 render_readme.py 生成）")

    link_counts = Counter(e["link"] for e in entries)
    for link, count in link_counts.items():
        if count > 1:
            dup = [e for e in entries if e["link"] == link]
            lines_str = ", ".join(f"L{e['line']}" for e in dup)
            errors.append(f"重复条目 (出现 {count} 次): {dup[0]['name']} ({lines_str})")

    print(f"检查完成 ({lang}): {len(entries)} 个条目, {len(errors)} 个问题")
    return errors


def entry_urls(text: str) -> set[str]:
    return {m.group(2) for m in
            (TABLE_ROW_RE.match(line) for line in text.splitlines()) if m}


def check_readme(path: Path | None = None) -> list[str]:
    path = path or README
    return check_text(path.read_text(encoding="utf-8"), detect_lang(path))


def main() -> int:
    all_errors: list[str] = []
    texts: dict[str, str] = {}
    for path in (README, README_ZH):
        if not path.exists():
            all_errors.append(f"缺少文件: {path.name}")
            continue
        text = path.read_text(encoding="utf-8")
        texts[path.name] = text
        all_errors += [f"{path.name}: {e}" for e in check_text(text, detect_lang(path))]

    if len(texts) == 2:
        en_urls = entry_urls(texts["README.md"])
        zh_urls = entry_urls(texts["README.zh-CN.md"])
        for u in sorted(en_urls - zh_urls):
            all_errors.append(f"双语不一致: 仅英文收录 {u}")
        for u in sorted(zh_urls - en_urls):
            all_errors.append(f"双语不一致: 仅中文收录 {u}")

    if not all_errors:
        print("✅ README.md / README.zh-CN.md 格式验证通过")
        return 0
    print("\n❌ 发现问题:")
    for e in all_errors:
        print(f"  - {e}")
    return 1 if len(all_errors) < 10 else 2


if __name__ == "__main__":
    sys.exit(main())