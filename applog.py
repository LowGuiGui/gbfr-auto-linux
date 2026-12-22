# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2026 LowGuiGui <https://github.com/LowGuiGui>
# SPDX-License-Identifier: GPL-2.0-or-later

"""各模块共用的日志入口：from applog import get_logger。

这里不装 handler：没有别处配置日志时，标准库把警告和错误写到 stderr，后台程序的 stderr 由控制
窗口收进 window-runner.log。
"""

import logging

# 模块都是顶层模块，没有共同的包前缀。挂在同一个父 logger 下，才能一处配置，又不带上第三方库。
ROOT_NAME = "gbfr"


def get_logger(name):
    """取得模块 logger。name 传 __name__ 即可。"""
    return logging.getLogger(f"{ROOT_NAME}.{name}")
