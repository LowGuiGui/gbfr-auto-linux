<!--
SPDX-FileCopyrightText: 2026 LowGuiGui <https://github.com/LowGuiGui>
SPDX-License-Identifier: GPL-2.0-or-later
-->

简体中文 | [English](README.en.md)

# GBFR Auto（Linux 版）

在 Linux 上让《碧蓝幻想 Relink》自己一轮接一轮地刷同一个任务，你在旁边看着就行。

<img src="docs/images/control-window.png" alt="控制窗口：任务名、成功次数、当前阶段、用时，下面是开始、本轮后停和立即停止三个按钮" width="380">

*控制窗口，图中是示例数据。*

你在任务柜台打开要刷的任务，填好次数，点“开始”。软件接下任务并出发，之后用游戏自带的“再次挑战”连刷：

- 每次结算计一次数。游戏每 10 次问一次是否继续，软件选“是”，不回城接着刷。
- 刷够次数，或者你点了“本轮后停”，软件就关掉再次挑战，等游戏回到城镇后结束。
- 任务失败、画面认不出来或者等太久时，软件停下，并在窗口里写出原因和该怎么做。
- 战斗交给游戏的完全辅助模式和你的 AI 队伍，软件在战斗中不按键。

它是给挂机观看用的，不追求最快的刷素材效率。

> [!WARNING]
> **AI 编写声明。** 本仓库由 AI 编程助手（Claude Code 和 OpenAI Codex）在仓库所有者的指示下编写，**没有经过人工逐行审查**。
> 软件会向游戏发送按键，运行前请自行审阅。详情见[关于 AI 编写](#关于-ai-编写)。

本中文说明为准，[英文版](README.en.md)是它的翻译。

## 需要什么

| | 要求 |
|---|---|
| 游戏 | Steam 版，简体中文，画面 16:9。最后一次实测是游戏 2.1.1（2026-12-04） |
| 任务 | 已解锁，匹配方式用“私人”，开着完全辅助模式，当前 AI 队伍能稳定通关 |
| 系统 | Linux x86-64，GNOME 桌面。只在 Ubuntu 26.04 上测过 |
| Gamescope | **3.16.22 或更新**，游戏要在它里面运行。用 `gamescope --version` 查看；Ubuntu 26.04 自带的 3.16.20 **不能用**，截图会卡住 |
| 窗口 | 系统自带的 Python，加上 GTK 4、libadwaita 1.5 或更新 |
| 构建 | [`uv`](https://docs.astral.sh/uv/)，约 300 MB 空间 |

## 安装

1. 装窗口和截图要用的系统包。Ubuntu：

   ```sh
   sudo apt install python3-gi gir1.2-gtk-4.0 gir1.2-adw-1 pipewire-bin
   ```

   其他发行版的包名见[使用说明](docs/maa.md#第一次使用前)。

2. 取得源码，构建一个版本目录，再把它加进应用菜单：

   ```sh
   git clone --branch v0.3.0 https://github.com/LowGuiGui/gbfr-auto-linux.git
   cd gbfr-auto-linux
   python3 tools/build_maa.py --output dist/gbfr-auto-0.3.0
   dist/gbfr-auto-0.3.0/install.sh
   ```

   构建会下载固定版本的 MaaFramework 和文字识别模型，逐个核对哈希，不改动系统和 Steam 设置。

3. 让游戏在 Gamescope 里运行。在 Steam 里打开游戏的“属性 → 通用 → 启动选项”，填：

   ```text
   gamescope -W 1920 -H 1080 -r 60 -- %command%
   ```

   宽高和帧率按自己的屏幕改，保持 16:9。这一条只用替身程序测过，没有在真实游戏里测过，见[使用说明](docs/maa.md#第一次使用前)。

## 使用

1. 通过 Steam 启动游戏，在任务柜台打开要刷的任务，停在任务详情页或准备画面。
2. **在游戏窗口里点一下。** 每次启动游戏后都要点一次，不点的话按键可能不生效。
3. 从应用菜单打开“GBFR 自动刷取”，填次数或打开“一直刷”，点“开始”。第一次刷某个任务请先填 1 次，确认队伍能过。

之后不要操作游戏。想停的时候：

- **本轮后停**：打完这一轮，回到城镇后结束。
- **立即停止**：马上停止按键。游戏不会暂停；再次挑战开着时，它会自己继续刷，最多到下一次第 10 轮的弹窗。

停止软件不会关闭游戏，退出请用游戏自己的菜单。每个画面的细节、出错时怎么办、文件放在哪里和更新方法，见[使用说明](docs/maa.md)。

## 验证到什么程度

在真实游戏里：

- 连续 12 轮无人操作，跨过第 10 轮的弹窗，最后停在城镇。在游戏 2.0.6 和 2.1.1 上都做过。
- 本轮后停、立即停止、刷取中关窗口，只在 2.0.6 上做过。

还没有把握的：

- **当前的流程只实测过一个任务**：MANIAC 的巨爪岩鳄（“解决沙漠狂徒”）。识别不依赖任务名，其他任务应该也能刷，但没有试过。
- 真实游戏里还没有遇到过任务失败，失败的处理只对着模拟的游戏流程测过。
- 2026-12-04 以后没有再用真实游戏跑过刷取。此后的代码改动只删掉了不再使用的旧程序，运行用到的部分没有变。

少量成功样本不能证明任意队伍或长期挂机都可靠。每次验收的经过见[验证记录](docs/validation.md)。

**不做的事：** 启动游戏、走到柜台选任务、从战斗中途接管、配装、消耗素材、推进剧情、战斗中的操作；其他语言和画面比例。

## 更多文档

| 文档 | 内容 |
|---|---|
| [使用说明](docs/maa.md) | 安装细节、窗口里的每一项、停止方式、出错时怎么办、更新与回滚 |
| [验证记录](docs/validation.md) | 每次真实游戏验收和测量的经过，以及没有验证的部分 |
| [开发说明](docs/development.md) | 开发环境、代码结构、测试和提交流程 |
| [成长范围](docs/progression.md)（英文） | 哪些成长目标适合用它刷 |

## 来历

这是 Windows 版 [LowGuiGui/gbfr_auto](https://github.com/LowGuiGui/gbfr_auto) 的 Linux 后继项目；Windows 版已归档，它是 [zhiyual/gbfr_auto](https://github.com/zhiyual/gbfr_auto) 的 fork。识别、截图和输入由 [MaaFramework](https://github.com/MaaXYZ/MaaFramework) 提供，本项目维护游戏画面的识别规则、刷取流程和控制窗口。

本仓库的历史从 Windows 版开始，前 84 个提交是从归档仓库机械筛选出来的，做法和新旧提交的对照见 [docs/provenance](docs/provenance/README.md)。

## 关于 AI 编写

- **工具**：Claude Code 和 OpenAI Codex，在仓库所有者的指示下工作。
- **范围**：除上游作者的原始代码以外的全部内容，包括从归档仓库带过来的 fork 改动（2026-08-23 至 2026-10-02）和此后在本仓库所做的一切。AI 辅助提交通过 `Co-Authored-By` 标注实际参与的助手；上游的 6 个提交和 2026-08-23 的 3 个初始配置提交没有这类标注。
- **审查**：**没有人工逐行审查。** 所有者负责项目方向。
- **验证**：自动化测试的范围见[测试说明](tests/README.md)，真实游戏里的检查见[验证记录](docs/validation.md)，两者分开记录。
- **风险**：软件会向游戏发送输入。GPL 不提供任何担保（GPL-2.0 第 11、12 条）。
- **版权**：AI 生成的内容能否受版权保护，目前在法律上尚无定论；在受保护的范围内，适用 [COPYRIGHT](COPYRIGHT) 中的许可。AI 的输出也可能与其训练数据相似。
- **请勿**把这些代码提交给禁止 AI 生成内容的项目（例如 Gentoo、NetBSD、QEMU）。
- 本说明也由 AI 辅助维护。

## 许可证

代码按 GPL-2.0-or-later 授权：GPL 第 2 版，或者（由你选择）任何更新的版本。许可证全文在 [LICENSES/](LICENSES/)。

`assets/resource/image/` 和 `tests/fixtures/maa/` 里的图片是游戏的美术素材，不在 GPL 之下。谁拥有什么、为什么这样划分，见 [COPYRIGHT](COPYRIGHT)。

这是非官方项目，与 Cygames 无关，也未经其认可。碧蓝幻想：Relink 及其美术素材归 Cygames, Inc. 所有。
