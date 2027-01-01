"""链接检查状态分类测试。"""
from check_links import classify


def test_ok_statuses():
    for s in (200, 201, 204, 206):
        assert classify(s) == "ok"


def test_dead_statuses_fail():
    for s in (404, 410, 500, 502):
        assert classify(s) == "fail"


def test_dns_failure():
    assert classify("dns") == "fail"


def test_antibot_and_network_warn():
    for s in (403, 429, 503, None):
        assert classify(s) == "warn"
