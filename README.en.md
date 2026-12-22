<!--
SPDX-FileCopyrightText: 2026 LowGuiGui <https://github.com/LowGuiGui>
SPDX-License-Identifier: GPL-2.0-or-later
-->

[简体中文](README.md) | English

# GBFR Auto for Linux

Lets Granblue Fantasy: Relink farm the same quest run after run on Linux while you sit back and watch.

<img src="docs/images/control-window.png" alt="The control window: quest name, successful runs, current stage and times, with buttons for start, finish after this run and stop now" width="380">

*The control window, with example data. Its text is in Chinese only.*

You open the quest you want at the quest counter, enter a number of runs and press 开始 (Start). The software accepts the quest and departs, then farms it with the game's own Repeat Quest:

- Each results screen counts as one run. Every ten runs the game asks whether to continue; the software answers 是 (yes), and farming goes on without a trip to town.
- When the count is reached, or you press 本轮后停 (finish after this run), it turns Repeat Quest off and ends once the game is back in town.
- If a quest fails, a screen cannot be recognised or something takes too long, it stops, and the window says why and what to do.
- Battles are left to the game's Full Assist mode and your AI party. The software presses nothing during a battle.

It is made for watching, not for the fastest possible farming.

> [!NOTE]
> **Status (2026-12-21): 0.3.0 is usable, and the project is paused.** The owner is not playing this game for now, so no new features are planned and game updates will not be rechecked.
> If an update changes the game's screens or text, the software may not recognise them and will stop. Issues and pull requests are welcome, but may not get a quick answer.

> [!WARNING]
> **AI-written code.** This repository was written by AI coding assistants (Claude Code and OpenAI Codex) at the owner's direction and has **not been reviewed line by line by a human**.
> The software sends key presses to the game, so review it yourself before running it. See [About the AI-written code](#about-the-ai-written-code).

This file is a translation of the [Chinese README](README.md), which is authoritative.

## What you need

| | Requirement |
|---|---|
| Game | The Steam version, **in Simplified Chinese**, at 16:9. Last tested with game 2.1.1 (2026-12-04) |
| Quest | Unlocked, matchmaking set to 私人 (private), Full Assist on, and an AI party that clears it reliably |
| System | Linux x86-64 with a GNOME desktop. Tested on Ubuntu 26.04 only |
| Gamescope | **3.16.22 or later**, with the game running inside it. Check with `gamescope --version`. The 3.16.20 that Ubuntu 26.04 ships **does not work**: its capture stalls |
| Window | The system's own Python with GTK 4 and libadwaita 1.5 or later |
| Building | [`uv`](https://docs.astral.sh/uv/) and about 300 MB of space |

## Installing

1. Install the system packages for the window and for capture. On Ubuntu:

   ```sh
   sudo apt install python3-gi gir1.2-gtk-4.0 gir1.2-adw-1 pipewire-bin
   ```

   Package names for other distributions are in the [user guide](docs/maa.en.md#before-the-first-use).

2. Get the source, build a release directory and add it to the application menu:

   ```sh
   git clone --branch v0.3.0 https://github.com/LowGuiGui/gbfr-auto-linux.git
   cd gbfr-auto-linux
   python3 tools/build_maa.py --output dist/gbfr-auto-0.3.0
   dist/gbfr-auto-0.3.0/install.sh
   ```

   The build downloads pinned versions of MaaFramework and the text-recognition model, checks every hash, and changes no system or Steam settings.

3. Make the game run inside Gamescope. In Steam, open the game's Properties → General → Launch Options and enter:

   ```text
   gamescope -W 1920 -H 1080 -r 60 -- %command%
   ```

   Change the size and frame rate to suit your screen, and keep 16:9. This line has been tested with a stand-in program only, not with the real game; see the [user guide](docs/maa.en.md#before-the-first-use).

## Using it

1. Start the game through Steam, open the quest at the quest counter and stay on its details page or in the ready room.
2. **Click once inside the game window.** Do this after every launch; without it, keys may not reach the game.
3. Open "GBFR 自动刷取" from the application menu, enter a number of runs or turn on 一直刷 (until I stop it), and press 开始 (Start). The first time you farm a quest, set it to 1 run to check that your party can clear it.

Then leave the game alone. To stop:

- **本轮后停** (finish after this run): plays this run out and ends in town.
- **立即停止** (stop now): stops pressing keys at once. The game does not pause; if Repeat Quest is on, it keeps farming by itself, at most up to the next tenth-run dialog.

Stopping the software does not close the game; quit through the game's own menu. The [user guide](docs/maa.en.md) covers every screen, what to do on errors, where files are kept and how to update.

## How far it has been verified

In the real game:

- 12 runs in a row with no intervention, across the tenth-run dialog, ending in town: done on game 2.0.6 and on 2.1.1.
- Finish after this run, stop now, and closing the window during a session: done on 2.0.6 only.

What remains uncertain:

- **Only one quest has been measured with this version's flow**: MANIAC Quakadile (解决沙漠狂徒). Recognition does not depend on the quest's name, so other quests should work, but none has been tried.
- No quest has failed in the real game so far; failure handling was tested only against a simulated game.
- The software has not farmed in the real game since 2026-12-04. The code changes since then removed an old program that was no longer used and left the parts that run unchanged.

A few successful samples do not prove that every party or long unattended use is reliable. The [validation record](docs/validation.en.md) tells how each check went.

**Out of scope:** starting the game, walking to the counter and picking a quest, taking over mid-battle, equipment, spending materials, story progress, battle input; other languages and aspect ratios.

## More documentation

| Document | What it covers |
|---|---|
| [User guide](docs/maa.en.md) | Installation details, everything in the window, ways to stop, errors, updating and rolling back |
| [Validation record](docs/validation.en.md) | How each real-game check and measurement went, and what has not been verified |
| [Development](docs/development.en.md) | Setup, code layout, tests and how changes land |
| [Progression scope](docs/progression.md) | Which progression goals suit this kind of farming |

## Where it comes from

This is the Linux successor of the archived Windows version, [LowGuiGui/gbfr_auto](https://github.com/LowGuiGui/gbfr_auto), which is a fork of [zhiyual/gbfr_auto](https://github.com/zhiyual/gbfr_auto). [MaaFramework](https://github.com/MaaXYZ/MaaFramework) provides recognition, capture and input; this project maintains the recognition rules for the game's screens, the farming flow and the control window.

This repository's history begins with the Windows version's. Its first 84 commits were filtered mechanically out of the archive; [docs/provenance](docs/provenance/README.md) records how, and maps old commits to new ones.

## About the AI-written code

- **Tools**: Claude Code and OpenAI Codex, working at the owner's direction.
- **Scope**: everything except upstream's original code: the fork's changes carried over from the archive (2026-08-23 to 2026-10-02), and everything done in this repository since. AI-assisted commits identify the contributing assistant in a `Co-Authored-By` trailer; upstream's 6 commits and the 3 initial setup commits of 2026-08-23 have no such trailer.
- **Review**: **no human line-by-line review.** The owner sets the project direction.
- **Verification**: the [test notes](tests/README.md) say what the automated tests cover, and the [validation record](docs/validation.en.md) lists the real-game checks. The two are recorded separately.
- **Risk**: the software sends input to the game. The GPL provides no warranty (GPL-2.0 sections 11 and 12).
- **Copyright**: whether AI-generated output is protected by copyright is legally unsettled. To the extent it is, the licence in [COPYRIGHT](COPYRIGHT) applies. AI output may also resemble its training data.
- **Please do not** submit this code to projects that ban AI-generated contributions (for example Gentoo, NetBSD, QEMU).
- This README is also maintained with AI assistance.

## Licence

The code is licensed under GPL-2.0-or-later: version 2 of the GPL or, at your option, any later version. The licence texts are in [LICENSES/](LICENSES/).

The images in `assets/resource/image/` and `tests/fixtures/maa/` are the game's artwork and are not under the GPL. [COPYRIGHT](COPYRIGHT) says who holds what, and why.

This is an unofficial project, not affiliated with or endorsed by Cygames. Granblue Fantasy: Relink and its artwork belong to Cygames, Inc.
