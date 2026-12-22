<!-- SPDX-FileCopyrightText: 2026 LowGuiGui <https://github.com/LowGuiGui> -->
<!-- SPDX-License-Identifier: GPL-2.0-or-later -->

# 开发说明

本说明为准，[英文版](development.en.md)是它的翻译。

## 环境

需要 Python 3.12 或更新版本；CI 和本地环境用的是 3.13。

```sh
uv venv --python 3.13
uv pip install -r requirements.txt -r requirements-dev.txt
.venv/bin/pytest
.venv/bin/ruff check .
.venv/bin/reuse lint
```

识别用例要有 OCR 模型才会跑：用 `GBFR_MAA_OCR_MODEL` 指向 `model` 目录，或先运行
`python3 tools/build_maa.py --ocr-only --output <目录>` 下载。流程和识别用例还要装 `requirements-maa.txt`
里的 MaaFramework，没装时会跳过。

几个常用工具：

- `python3 tools/build_maa.py --output dist/<名字>` 构建一个版本目录。它拒绝覆盖已有目录，并把每个文件的哈希写进
  `bundle.json`。
- `tools/maa_replay.py` 在截图上离线跑识别，`tools/maa_fixtures.py` 把一张截图处理成可提交的用例。
- `tools/maa_headless.py` 起一个不显示的 Gamescope 和替身程序，检查截图、按键和停止，不需要游戏。
- `tests/window_smoke.py` 是窗口的冒烟测试，只在本地跑：它会打开窗口、自己点按钮，要在一个私有的桌面会话里运行。

工具的完整说明见 [tools/README.md](../tools/README.md)，测试覆盖了什么、覆盖不到什么见
[tests/README.md](../tests/README.md)。

## 提交流程

- 每个改动单独开分支，通过 pull request 合入 `dev`。
- 合入之前，CI 的检查必须通过：`ruff`、`pytest`，以及检查每个文件是否写明版权人和许可证的 `reuse`。
- 较早的提交说明里，issue 编号写作 `gbfr_auto#NN`；代码注释里的编号不带前缀（如 `#45`）。两者指的都是
  [归档仓库的 issue](https://github.com/LowGuiGui/gbfr_auto/issues)，不是本仓库的。

## 代码怎样分工

- 任务、文案和验证过的任务在 `assets/catalog.json`；`tools/maa_catalog.py` 由它生成
  `assets/interface.json`。
- 识别和流程在 `assets/resource/pipeline/farming.json`：`GBFR_See_*` 是“看到了什么”，
  动作节点把它们和 Agent 的 `GBFRSession` 判断组合起来。没有任何识别依赖任务名。
- `maa_agent.py` 负责计数和停止判断，`maa_session.py` 是计数规则，`maa_guard.py` 做目标和按键检查，
  `maa_messages.py` 把停止原因翻译成窗口里显示的中文提示。
- `control_window.py` 是窗口，`control_view.py` 是它显示什么、按钮什么时候能点的规则（不依赖 GTK，
  在 CI 里测）。每次会话，窗口启动一个 `maa_runner.py` 子进程，经 `maa_protocol.py` 的 JSON 行协议
  对话；命令行用法见 [tools/README.md](../tools/README.md)。
- 版本目录里的启动、安装和卸载脚本在 `assets/bundle/`，图标在 `assets/icons/`。
- `gamescope.py` 找到游戏所在的 Gamescope（进程、嵌套 X 显示、游戏窗口）并连上它的嵌套 X；`maa_target.py`
  确认截图和按键的目标确实是这个游戏。
- `control.py` 是会话锁，以及停下、暂停、接着跑的开关和那条本地私有套接字。
- `framediff.py` 算两帧之间变化了多少、是不是空白帧，只有工具用它。`applog.py` 是日志。
- `docs/provenance/` 记录本仓库的历史是怎样从归档仓库生成的，以及怎样取回只留在历史里的旧代码。
