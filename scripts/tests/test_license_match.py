"""LICENSE 文件内容匹配测试（离线，纯文本）。"""
from license_match import match_license_text, normalize

MIT_TEXT = """MIT License

Copyright (c) 2025 Some Author

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.
"""

APACHE_TEXT = """Apache License
Version 2.0, January 2004
http://www.apache.org/licenses/

TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION
"""

GPL3_TEXT = """GNU GENERAL PUBLIC LICENSE
Version 3, 29 June 2007
Copyright (C) Free Software Foundation, Inc.
http://www.gnu.org/licenses/
"""


def test_match_mit():
    spdx, conf, via = match_license_text(MIT_TEXT)
    assert spdx == "MIT"
    assert conf >= 0.7
    assert via == "content-fingerprint"


def test_match_apache():
    spdx, conf, _ = match_license_text(APACHE_TEXT)
    assert spdx == "Apache-2.0"
    assert conf >= 0.7


def test_match_gpl3():
    spdx, _, _ = match_license_text(GPL3_TEXT)
    assert spdx == "GPL-3.0-only"


def test_no_match():
    assert match_license_text("Some random proprietary text.")[0] == ""
    assert match_license_text("")[0] == ""


def test_normalize_strips_copyright():
    n = normalize("Copyright (c) 2025 Foo\nPermission is hereby granted")
    assert "copyright" not in n
    assert "permission is hereby granted" in n