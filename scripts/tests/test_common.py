"""测试 common.py 模块。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from scripts.common import normalize_arxiv_id, load_existing_ids, ROOT


def test_normalize_arxiv_id_url():
    assert normalize_arxiv_id("https://arxiv.org/abs/2303.11366") == "2303.11366"
    assert normalize_arxiv_id("https://arxiv.org/abs/2303.11366v2") == "2303.11366"
    assert normalize_arxiv_id("https://arxiv.org/pdf/2303.11366.pdf") == "2303.11366"


def test_normalize_arxiv_id_raw():
    assert normalize_arxiv_id("2303.11366") == "2303.11366"
    assert normalize_arxiv_id("2303.11366v3") == "2303.11366"


def test_normalize_arxiv_id_cs():
    assert normalize_arxiv_id("cs/0703123") == "cs/0703123"
    assert normalize_arxiv_id("https://arxiv.org/abs/cs/0703123v1") == "cs/0703123"


def test_load_existing_ids_returns_sets():
    arxiv_ids, github_repos = load_existing_ids()
    assert isinstance(arxiv_ids, set)
    assert isinstance(github_repos, set)


def test_arxiv_ids_found():
    arxiv_ids, _ = load_existing_ids()
    assert len(arxiv_ids) > 0, "README should contain arXiv paper references"


def test_github_repos_found():
    _, github_repos = load_existing_ids()
    assert len(github_repos) > 0, "README should contain GitHub repository references"