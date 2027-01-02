"""extract_readme_entries 格式兼容测试（2027-01 新增参考仓库带来的格式）。"""
from extract_all import extract_readme_entries


def _extract(tmp_path, text):
    p = tmp_path / "README.md"
    p.write_text(text, encoding="utf-8")
    return extract_readme_entries(p, "test")


def test_double_bracket_label_with_venue_prefix(tmp_path):
    # DEEP-JLU / XMUDeepLIT: - (Venue Year) **Title** — desc [[Paper]](url)
    entries = _extract(
        tmp_path,
        "- (ICLR 2024) **CRITIC** — desc [[Paper]](https://arxiv.org/abs/2305.11738)\n")
    assert len(entries) == 1
    assert entries[0]["title"] == "CRITIC"
    assert entries[0]["arxiv_id"] == "2305.11738"


def test_plain_title_bullet_with_generic_link(tmp_path):
    # ANative-Lab: - (*Arxiv'25*) Title: desc [[📝 Paper](url)] [[💻 Code](url)]
    entries = _extract(
        tmp_path,
        "- (*Arxiv'25*) MASLab: A Codebase [[📝 Paper](https://arxiv.org/abs/2505.16988)]"
        " [[💻 Code](https://github.com/MASWorks/MASLab)]\n")
    assert entries and entries[0]["arxiv_id"] == "2505.16988"
    assert entries[0]["title"].startswith("MASLab")


def test_angle_bracket_url(tmp_path):
    # Physical2RSI: - Title. [[paper](<https://arxiv.org/abs/xxxx.xxxxxv1>)]
    entries = _extract(
        tmp_path,
        "- ACCRUE: Continual RL. [[paper](<https://arxiv.org/abs/2610.18596v1>)]\n")
    assert entries and entries[0]["arxiv_id"] == "2610.18596"


def test_numbered_list(tmp_path):
    # iSEngLab: 1. [Title](url)
    entries = _extract(
        tmp_path,
        "1. [SWE-Exp: Experience-Driven](https://arxiv.org/abs/2507.23361) `[2025-arXiv]`\n")
    assert entries and entries[0]["arxiv_id"] == "2507.23361"


def test_table_generic_label_title_cell(tmp_path):
    # D2I-ai: | AutoTTS | [link](url) | 2026 | L3 |
    entries = _extract(
        tmp_path,
        "| AutoTTS | [link](https://arxiv.org/abs/2605.08083) | 2026 | L3 |\n")
    assert entries and entries[0]["title"] == "AutoTTS"
    assert entries[0]["arxiv_id"] == "2605.08083"


def test_table_bold_title_cell(tmp_path):
    # usail-hkust: | 2025 | **Title**: subtitle | TMLR | [paper](url) |
    entries = _extract(
        tmp_path,
        "| 2025 | **A Survey of Self-Evolving Agents**: What and When | TMLR |"
        " [paper](https://arxiv.org/abs/2507.21046) |\n")
    assert entries and entries[0]["arxiv_id"] == "2507.21046"
    assert entries[0]["title"].startswith("A Survey of Self-Evolving Agents")


def test_bold_title_link_on_same_line_not_neighbor(tmp_path):
    # leezythu: 本行链接优先，不抓下一行条目的论文链接
    text = ("- **Reflexion** — Shinn et al. [[paper]](https://arxiv.org/abs/2303.11366)\n"
            "- **ExpeL** — Zhao et al. [[paper]](https://arxiv.org/abs/2308.10144)\n")
    entries = _extract(tmp_path, text)
    by = {e["title"]: e["arxiv_id"] for e in entries}
    assert by["Reflexion"] == "2303.11366"
    assert by["ExpeL"] == "2308.10144"


def test_news_date_bullet_skipped(tmp_path):
    # XMUDeepLIT 新闻区: - **[2026-10]** [TTCS](url) accepted!
    entries = _extract(
        tmp_path,
        "- **[2026-10]** [TTCS](https://arxiv.org/abs/2601.22628) accepted!\n")
    assert not entries
