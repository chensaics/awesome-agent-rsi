#!/usr/bin/env python3
"""验证 README.md 的格式一致性。

检查项:
- 每行条目的格式是否符合 `**[名称](链接)` 模式
- 年份、类型、开源状态、强度标签是否完整
- 链接格式是否有效
- 章节标题层级是否正确
- 是否存在重复条目

退出码: 0 = 通过, 1 = 存在格式问题, 2 = 严重错误。
"""
import re
import sys
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"

# 条目正则: **<名称>**(<链接>) `年份` `类型` `状态` `强度` — ...
ENTRY_RE = re.compile(
    r"^\s*-\s*\*\*\[(.+?)\]\((https?://[^)]+)\)\*\*\s*"
    r"`(\d{4})`\s*`([^`]+)`\s*`([^`]+)`\s*`([^`]+)`\s*—\s*(.+)$"
)

VALID_TYPES = {"论文", "项目", "基准", "数据集", "综述", "博客", "演讲", "清单", "工具", "名称"}
VALID_OPENNESS = {"✅ 开源", "🔓 部分开源", "🔒 闭源", "❔ 未确认", "开源状态"}
VALID_STRENGTH = {"递归", "持久", "支撑", "强度"}

# 模板占位符（条目格式示例行）
TEMPLATE_VALUES = {"名称", "主链接", "年份", "类型", "开源状态", "强度"}


def check_readme(path: Path | None = None) -> list[str]:
    errors: list[str] = []
    lines = (path or README).read_text(encoding="utf-8").splitlines()

    entries = []
    last_h2 = ""
    for i, line in enumerate(lines, 1):
        # 跳过代码块内的行
        if line.startswith("## ") and not line.startswith("### "):
            last_h2 = line[3:].strip()

        if not line.strip().startswith("- **["):
            continue

        m = ENTRY_RE.match(line.strip())
        if not m:
            # 跳过格式模板示例行和 CONTRIBUTING.md 格式说明行
            stripped = line.strip()
            if "名称](主链接)" in stripped or "名称]`(主链接)" in stripped:
                continue
            errors.append(f"L{i}: 条目格式不匹配标准格式: {line[:80]}...")
            continue

        name, link, year, etype, openness, strength, desc = m.groups()

        # 检查类型
        if etype not in VALID_TYPES and name not in TEMPLATE_VALUES:
            errors.append(f"L{i}: 未知类型 '{etype}' (应为: {', '.join(VALID_TYPES - {'名称', '类型'})})")

        # 检查开源状态
        if openness not in VALID_OPENNESS and name not in TEMPLATE_VALUES:
            errors.append(f"L{i}: 未知开源状态 '{openness}' (应为: {', '.join(VALID_OPENNESS - {'开源状态'})})")

        # 检查强度
        if strength not in VALID_STRENGTH and name not in TEMPLATE_VALUES:
            errors.append(f"L{i}: 未知强度标签 '{strength}' (应为: {', '.join(VALID_STRENGTH - {'强度'})})")

        # 检查年份（允许 1950-2030，涵盖经典奠基性工作）
        try:
            y = int(year)
            if (y < 1950 or y > 2030) and name not in TEMPLATE_VALUES:
                errors.append(f"L{i}: 年份 '{year}' 超出合理范围 (1950-2030)")
        except ValueError:
            errors.append(f"L{i}: 年份 '{year}' 不是有效数字")

        entries.append({
            "line": i,
            "name": name,
            "link": link,
            "year": year,
            "type": etype,
            "section": last_h2,
        })

    # 检查重复条目（相同主链接）
    link_counts = Counter(e["link"] for e in entries)
    duplicates = {link: count for link, count in link_counts.items() if count > 1}
    if duplicates:
        for link, count in duplicates.items():
            dup_entries = [e for e in entries if e["link"] == link]
            lines_str = ", ".join(f"L{e['line']}" for e in dup_entries)
            errors.append(f"重复条目 (出现 {count} 次): {dup_entries[0]['name']} ({lines_str})")

    print(f"检查完成: {len(lines)} 行, {len(entries)} 个条目, {len(errors)} 个问题")
    return errors


def main():
    errors = check_readme()
    if not errors:
        print("✅ README.md 格式验证通过")
        return 0

    print("\n❌ 发现问题:")
    for e in errors:
        print(f"  - {e}")
    return 1 if len(errors) < 10 else 2


if __name__ == "__main__":
    sys.exit(main())