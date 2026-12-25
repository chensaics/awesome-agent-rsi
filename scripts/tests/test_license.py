"""许可证分类与合规测试。"""
from common import classify_license, is_redistributable, license_priority


def test_permissive():
    assert classify_license("MIT") == "permissive"
    assert classify_license("Apache-2.0") == "permissive"
    assert classify_license("CC-BY-4.0") == "permissive"


def test_copyleft():
    assert classify_license("GPL-3.0") == "copyleft"
    assert classify_license("AGPL-3.0") == "copyleft"
    assert classify_license("CC-BY-SA-4.0") == "copyleft"


def test_non_commercial_and_nd():
    assert classify_license("CC-BY-NC-4.0") == "non_commercial"
    assert classify_license("CC-BY-ND-4.0") == "no_derivatives"


def test_unknown():
    assert classify_license(None) == "unknown"
    assert classify_license("") == "unknown"
    assert classify_license("Some Custom License") == "unknown"


def test_priority_order():
    assert license_priority("permissive") < license_priority("copyleft")
    assert license_priority("copyleft") < license_priority("proprietary")


def test_redistributable():
    assert is_redistributable("permissive")
    assert is_redistributable("copyleft")
    assert not is_redistributable("non_commercial")
    assert not is_redistributable("proprietary")