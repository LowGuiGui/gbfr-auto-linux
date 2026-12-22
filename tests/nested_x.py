# -*- coding: utf-8 -*-
# SPDX-FileCopyrightText: 2026 LowGuiGui <https://github.com/LowGuiGui>
# SPDX-License-Identifier: GPL-2.0-or-later

"""gamescope 嵌套 X 的替身：按键前的检查（maa_guard.py）会读到的键盘映射、修饰键、按着的键和焦点。

方法签名和应答里的字段名照 python-xlib 0.33 的源码，test_maa_guard.py 对着库本身核对。键盘映射
分两份：连接时缓存的一份和服务器上的一份，python-xlib 也是这样，映射中途改了缓存不会跟着变。
"""

from types import SimpleNamespace

from Xlib import X, XK

from test_gamescope import FakeWindow

# 美式键盘上常见的映射：键码（evdev + 8）-> 各档的符号，第一档不按修饰键，第二档按 Shift
KEYMAP = {25: ["w", "W"], 12: ["3", "numbersign"], 38: ["a", "A"], 21: ["equal", "plus"],
          9: ["Escape"], 133: ["Super_L"], 50: ["Shift_L"], 37: ["Control_L"], 77: ["Num_Lock"],
          66: ["Caps_Lock"], 92: ["ISO_Level3_Shift"], 87: ["KP_End", "KP_1"],
          86: ["KP_Add", "KP_Add"]}
# shift, lock, control, mod1 .. mod5，每组两个位置，0 是空位
MODIFIERS = [[50, 62], [66, 0], [37, 105], [64, 108], [77, 0], [0, 0], [133, 134], [92, 0]]


class Root(FakeWindow):
    """根窗口。state 是 query_pointer 应答里的 mask：修饰键此刻按着哪些，13、14 位是键盘布局。"""

    state = 0

    def query_pointer(self):
        return SimpleNamespace(root=self, child=X.NONE, mask=self.state)


class NestedX:
    """python-xlib Display 的替身，只有按键检查用到的方法。"""

    def __init__(self, root, focus, keymap=KEYMAP):
        self.root = root
        self.focus = focus
        self.keymap = dict(keymap)
        self.cached_keymap = dict(keymap)
        # 连接建立时的应答（python-xlib 的 Display.display.info）：服务器的键码范围
        self.display = SimpleNamespace(info=SimpleNamespace(min_keycode=8, max_keycode=255))
        self.keys_down = set()

    def screen(self):
        return SimpleNamespace(root=self.root)

    def get_modifier_mapping(self):
        return MODIFIERS

    def keysym_to_keycode(self, keysym):
        """照 python-xlib：查缓存；有好几个键都带这个符号时，取档位最低、其次键码最小的那个。"""
        found = [(index, code) for code, names in self.cached_keymap.items()
                 for index, name in enumerate(names) if XK.string_to_keysym(name) == keysym]
        return min(found)[1] if found else 0

    def keycode_to_keysym(self, keycode, index):
        """照 python-xlib：查缓存。"""
        names = self.cached_keymap.get(keycode, [])
        return XK.string_to_keysym(names[index]) if index < len(names) else X.NoSymbol

    def get_keyboard_mapping(self, first_keycode, count):
        """照 python-xlib：问服务器，从 first_keycode 起 count 个键，每个键一组各档的符号。
        超出服务器的键码范围，服务器回 BadValue。"""
        info = self.display.info
        if first_keycode < info.min_keycode or first_keycode + count - 1 > info.max_keycode:
            raise ValueError("BadValue: keycode range outside the server's")
        return [tuple(XK.string_to_keysym(name) for name in self.keymap.get(code, []))
                for code in range(first_keycode, first_keycode + count)]

    def query_keymap(self):
        """照 python-xlib：32 个整数，第 N 个是键码 8N 到 8N+7，低位在前。"""
        bits = [0] * 32
        for code in self.keys_down:
            bits[code // 8] |= 1 << (code % 8)
        return bits

    def get_input_focus(self):
        return SimpleNamespace(focus=self.focus, revert_to=X.RevertToParent)


def nested(**display):
    """根窗口里一个有焦点的游戏窗口，它里面一个子窗口，旁边一个覆盖层。"""
    root = Root(0x35B)
    game = FakeWindow(0x400000, root)
    child = FakeWindow(0x400010, game)
    overlay = FakeWindow(0x500000, root)
    d = NestedX(root, game, **display)
    return d, SimpleNamespace(root=root, game=game, overlay=overlay, child=child)
