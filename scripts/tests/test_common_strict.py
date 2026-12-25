"""严格标识规范化测试（修复“任意数字误判为 arXiv ID”）。"""
import pytest
from common import (normalize_arxiv_id, extract_arxiv_id, norm_github, norm_doi,
                    slugify)


def test_normalize_url():
    assert normalize_arxiv_id("https://arxiv.org/abs/2303.11366v2") == "2303.11366"


def test_normalize_bare():
    assert normalize_arxiv_id("2303.11366") == "2303.11366"


def test_normalize_rejects_non_arxiv():
    with pytest.raises(ValueError):
        normalize_arxiv_id("not-an-id")
    with pytest.raises(ValueError):
        normalize_arxiv_id("https://example.com/2024.12345")  # 非 arxiv 域名


def test_extract_requires_context():
    # 无 arxiv.org 上下文的普通数字不应被提取
    assert extract_arxiv_id("version 2024.12345 released") == ""
    assert extract_arxiv_id("see https://arxiv.org/abs/2303.11366") == "2303.11366"


def test_extract_old_style():
    assert extract_arxiv_id("https://arxiv.org/abs/cs/0309048") == "cs/0309048"


def test_github_norm():
    assert norm_github("https://github.com/Foo/Bar/") == "foo/bar"
    assert norm_github("https://github.com/foo/bar.git") == "foo/bar"


def test_doi_norm():
    assert norm_doi("doi:10.1234/ABC.DEF") == "10.1234/abc.def"


def test_slugify():
    assert slugify("Hello, World! 2025") == "hello world 2025"