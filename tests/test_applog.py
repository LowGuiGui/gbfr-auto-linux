# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2026 LowGuiGui <https://github.com/LowGuiGui>
# SPDX-License-Identifier: GPL-2.0-or-later

"""applog.py：模块的 logger 都挂在同一个父 logger 下。"""

import logging

import applog


def test_module_loggers_share_one_parent(caplog):
    shared = logging.getLogger(applog.ROOT_NAME)
    log = applog.get_logger("control")
    assert log.parent is shared
    with caplog.at_level(logging.WARNING, logger=applog.ROOT_NAME):
        log.warning("收不了连接")
        applog.get_logger("gamescope").info("这一条在等级以下")
    assert caplog.messages == ["收不了连接"]
