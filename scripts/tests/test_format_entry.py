"""README 条目格式化 + 章节插入测试（与 validate_readme 严格对齐）。"""
import re

from common import (format_readme_entry, entry_year, openness_label,
                    insert_entries_by_chapter)
from validate_readme import ENTRY_RE


def _item(**kw):
    base = {"kind": "paper", "title": "A Self-Improving Agent", "arxiv_id": "2401.01234",
            "url": "https://arxiv.org/abs/2401.01234", "year": "2024",
            "summary": "提出自我改进智能体。", "meta": {}}
    base.update(kw)
    return base


def test_format_matches_validate_regex():
    line = format_readme_entry(_item())
    assert ENTRY_RE.match(line.strip()), line


def test_format_project_type_chinese():
    line = format_readme_entry(_item(kind="project", github_repo="org/repo",
                                     url="https://github.com/org/repo"))
    m = ENTRY_RE.match(line.strip())
    assert m.group(4) == "项目"
    assert m.group(5) == "✅ 开源"


def test_year_from_arxiv_id():
    assert entry_year({"year": "", "arxiv_id": "2401.01234"}) == "2024"
    assert entry_year({"year": "2023", "arxiv_id": ""}) == "2023"


def test_openness_unknown():
    assert openness_label(_item(license_class="unknown")) == "❔ 未确认"


def test_title_sanitized():
    line = format_readme_entry(_item(title="Bad [title] with `tick`"))
    assert ENTRY_RE.match(line.strip())


def test_insert_into_correct_chapter():
    text = "# T\n\n## 综述与理论方法\n\n- old\n\n## 安全、对齐与内省\n\n- x\n"
    new, n = insert_entries_by_chapter(text, {"综述与理论方法": ["- NEW"]})
    assert n == 1
    assert "- NEW" in new
    # 插入在「综述」段内，而非「安全」段
    assert new.index("- NEW") < new.index("## 安全")
    # 不误匹配 # 与 ##
    assert new.count("- NEW") == 1


def test_insert_missing_chapter_noop():
    text = "## 别的\n\n- x\n"
    new, n = insert_entries_by_chapter(text, {"不存在章节": ["- NEW"]})
    assert n == 0
    assert new == text


def test_insert_numbered_heading():
    """README 实际标题带编号（## 5. 章节名），必须能插入。"""
    text = "# T\n\n## 5. 自我修改智能体与代码自我改进\n\n### 子节\n\n- old\n\n## 6. 别的\n"
    new, n = insert_entries_by_chapter(text, {"自我修改智能体与代码自我改进": ["- NEW"]})
    assert n == 1
    assert new.index("- NEW") < new.index("## 6.")
    assert new.count("- NEW") == 1