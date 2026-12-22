# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2026 LowGuiGui <https://github.com/LowGuiGui>
# SPDX-License-Identifier: GPL-2.0-or-later

"""测试的公共设施：把仓库根目录放进 sys.path，以及读日志的 log_file。"""

import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))


@pytest.fixture
def log_file(caplog):
    """返回一个读取到目前为止的日志内容的可调用对象。"""
    import applog

    caplog.set_level("DEBUG", logger=applog.ROOT_NAME)
    return lambda: caplog.text
