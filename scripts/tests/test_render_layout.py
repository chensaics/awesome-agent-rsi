"""README 折叠布局回归测试（章级 <details> + 返回目录 + TOC 计数）。

契约来源：render_readme.py 渲染布局；GitHub 要求 </summary> 后有空行
才能渲染 details 内的 markdown 表格；锚点/## 标题/intro 必须在 details 外
（CHAPTER_RE 与 #sec-N 深链契约）。
"""
import pytest

from render_readme import render_chapters, render_toc, render
from validate_readme import TABLE_ROW_RE, check_text
from parse_readme import parse


def _entry(title, url, year, etype, desc):
    return {"title": title, "url": url, "year": year, "type": etype,
            "openness": "✅ 开源", "strength": "支撑", "desc": desc}


CONTENT = {
    "count": 4,
    "chapters": [
        {"num": 1, "title": "综述与理论方法",
         "intro": "领域地图与极限分析，另见 [§2](#sec-2)。",
         "toc": "领域地图与极限分析",
         "sections": [
             {"title": "综述", "entries": [
                 _entry("Survey A", "https://arxiv.org/abs/2401.00001", "2024", "综述", "综述 A。"),
                 _entry("Survey B", "https://arxiv.org/abs/2401.00002", "2024", "综述", "综述 B。")]},
             {"title": "理论", "entries": [
                 _entry("Theory C", "https://arxiv.org/abs/2401.00003", "2023", "论文", "理论 C。")]},
         ]},
        # 无 intro、单个无标题小节（第 4/6/9/11/15 章形态）
        {"num": 2, "title": "工具创建与环境交互", "intro": "", "toc": "",
         "sections": [{"title": "", "entries": [
             _entry("Tool D", "https://github.com/example/tool-d", "2025", "项目", "工具 D。")]}]},
    ],
}

META = {
    "chapters": {
        "1": {"title": "Surveys & Theoretical Foundations",
              "intro": "Field maps and limit analyses; see [§2](#sec-2).",
              "sections": ["Surveys", "Theory"], "toc": "Field maps and limit analyses"},
        "2": {"title": "Tool Creation & Environment Interaction",
              "intro": "", "sections": [""], "toc": ""},
    },
    "labels": {
        "type": {"综述": "Survey", "论文": "Paper", "项目": "Project"},
        "openness": {"✅ 开源": "✅ Open"},
        "strength": {"支撑": "Supporting"},
    },
}

EN_ENTRIES = {e["url"]: f"EN desc of {e['title']}."
              for ch in CONTENT["chapters"] for s in ch["sections"] for e in s["entries"]}

BACK = {"zh": "[⬆ 返回目录](#toc)", "en": "[⬆ Back to Contents](#toc)"}


def _render(lang):
    return render_chapters(CONTENT, META, EN_ENTRIES, lang, [])


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_anchor_heading_outside_details(lang):
    text = _render(lang)
    for num in (1, 2):
        a = text.index(f'<a id="sec-{num}"></a>')
        h = text.index(f"## {num}.")
        d = text.index("<details>", a)
        assert a < h < d
    # 第 1 章的 </details> 必须在第 2 章锚点之前
    assert text.index("</details>") < text.index('<a id="sec-2"></a>')


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_details_default_closed_and_balanced(lang):
    text = _render(lang)
    assert "<details open" not in text
    assert text.count("<details>") == text.count("</details>") == 2


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_blank_line_after_summary(lang):
    lines = _render(lang).split("\n")
    for i, l in enumerate(lines):
        if l.startswith("<summary>"):
            assert lines[i + 1] == "", "GitHub 需要 </summary> 后空行才能渲染表格"


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_blank_lines_around_details(lang):
    lines = _render(lang).split("\n")
    for i, l in enumerate(lines):
        if l == "<details>":
            assert lines[i - 1] == ""
        if l == "</details>":
            assert lines[i - 1] == ""
            assert lines[i - 2] == BACK[lang]


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_summary_counts(lang):
    summaries = [l for l in _render(lang).split("\n") if l.startswith("<summary>")]
    assert len(summaries) == 2
    if lang == "zh":
        assert "3 条" in summaries[0] and "2 个小节" in summaries[0]
        assert "1 条" in summaries[1] and "小节" not in summaries[1]
    else:
        assert "3 entries" in summaries[0] and "2 sections" in summaries[0]
        assert "(1 entry)" in summaries[1] and "section" not in summaries[1]


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_table_rows_inside_details(lang):
    lines = _render(lang).split("\n")
    spans, start = [], None
    for i, l in enumerate(lines):
        if l == "<details>":
            start = i
        elif l == "</details>":
            spans.append((start, i))
            start = None
    rows = [i for i, l in enumerate(lines) if TABLE_ROW_RE.match(l)]
    assert len(rows) == 4
    for i in rows:
        assert any(a < i < b for a, b in spans), f"表格行 {i} 落在 details 外"


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_back_to_top(lang):
    lines = _render(lang).split("\n")
    hits = [i for i, l in enumerate(lines) if l == BACK[lang]]
    assert len(hits) == 2
    for i in hits:
        assert lines[i + 1] == "" and lines[i + 2] == "</details>"
        prev = next(lines[j] for j in range(i - 1, -1, -1) if lines[j].strip())
        assert TABLE_ROW_RE.match(prev), "返回目录链接应紧跟最后一行表格"


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_toc_counts(lang):
    lines = render_toc(CONTENT, META, lang).split("\n")
    assert len(lines) == 2
    assert lines[0].endswith("（3 条）" if lang == "zh" else "(3 entries)")
    assert lines[1].endswith("（1 条）" if lang == "zh" else "(1 entry)")
    for l in lines:
        assert l.startswith(("1. [", "2. [")) and "](#sec-" in l


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_check_text_passes(lang):
    assert check_text(_render(lang), lang) == []


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_full_render_contract(lang):
    out = render(lang, CONTENT, META, EN_ENTRIES, [], "2027--01")
    assert "{{" not in out
    # 2 章 + frontmatter Glossary 折叠
    assert out.count("<details>") >= 3
    hint = "默认折叠" if lang == "zh" else "collapsed by default"
    assert hint in out
    # intro 的交叉引用在 details 外
    intro_pos = out.index("[§2](#sec-2)")
    assert intro_pos < out.index("<details>", out.index('<a id="sec-1">'))


def test_empty_chapter_no_details():
    content = {"count": 4, "chapters": CONTENT["chapters"] + [
        {"num": 3, "title": "空章", "intro": "", "toc": "",
         "sections": [{"title": "", "entries": []}]}]}
    text = render_chapters(content, META, EN_ENTRIES, "zh", [])
    assert text.count("<details>") == 2
    assert '<a id="sec-3"></a>' in text


def test_parse_intro_hygiene():
    text = (
        "1. [测试章节](#sec-1) — 简介（1 条）\n\n"
        "## 1. 测试章节\n\n真正的引言。\n\n"
        "<details>\n<summary>📂 展开条目表（1 条）</summary>\n\n"
        "- **[Tool D](https://github.com/example/tool-d)** `2025` `项目` `✅ 开源` `支撑` — 工具 D。\n\n"
        "[⬆ 返回目录](#toc)\n\n</details>\n"
    )
    data = parse(text)
    ch = data["chapters"][0]
    assert ch["intro"] == "真正的引言。"
    assert ch["toc"] == "简介"  # TOC 计数后缀被剥离
    assert len(ch["sections"][0]["entries"]) == 1


def test_parse_toc_count_strip_en():
    text = ("1. [Test Chapter](#sec-1) — Intro (1 entry)\n\n"
            "## 1. Test Chapter\n\nReal intro.\n")
    assert parse(text)["chapters"][0]["toc"] == "Intro"
