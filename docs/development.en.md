<!-- SPDX-FileCopyrightText: 2026 LowGuiGui <https://github.com/LowGuiGui> -->
<!-- SPDX-License-Identifier: GPL-2.0-or-later -->

# Development

The [Chinese version](development.md) is authoritative; this is its translation.

## Setup

Requires Python 3.12 or newer; CI and the local setup use 3.13.

```sh
uv venv --python 3.13
uv pip install -r requirements.txt -r requirements-dev.txt
.venv/bin/pytest
.venv/bin/ruff check .
.venv/bin/reuse lint
```

The recognition fixtures need the OCR model: point `GBFR_MAA_OCR_MODEL` at a `model`
directory, or fetch it with `python3 tools/build_maa.py --ocr-only --output <dir>`. The flow
and recognition tests also need MaaFramework from `requirements-maa.txt`, and skip without it.

Some tools used often:

- `python3 tools/build_maa.py --output dist/<name>` builds a release directory. It refuses to
  overwrite an existing one and writes every file's hash to `bundle.json`.
- `tools/maa_replay.py` runs recognition on screenshots offline, and `tools/maa_fixtures.py`
  turns a screenshot into a committable fixture.
- `tools/maa_headless.py` starts a Gamescope that shows nothing, with a stand-in program, and
  checks capture, keys and stopping. It needs no game.
- `tests/window_smoke.py`, the window's smoke test, runs locally only: it opens the window
  and presses its buttons by itself, so run it in a private desktop session.

[tools/README.md](../tools/README.md) describes the tools in full, and
[tests/README.md](../tests/README.md) says what the tests cover and what they do not.

## How changes land

- One branch per change, merged into `dev` through a pull request.
- CI must pass before a merge into `dev`: `ruff`, `pytest`, and `reuse`, which checks that
  every file states its copyright holder and licence.
- Issue numbers in the older commit messages read `gbfr_auto#NN`, and those in code comments
  are bare (such as `#45`). Both refer to the
  [archive's issues](https://github.com/LowGuiGui/gbfr_auto/issues), not this repository's.

## What each part does

- The task, its text and the verified quests are in `assets/catalog.json`;
  `tools/maa_catalog.py` renders `assets/interface.json` from it.
- Recognition and flow are in `assets/resource/pipeline/farming.json`: `GBFR_See_*` nodes
  say what is visible, and action nodes combine them with the Agent's `GBFRSession` gate. No
  recognition depends on a quest's name.
- `maa_agent.py` counts runs and decides when to stop, `maa_session.py` holds the counting
  rules, `maa_guard.py` checks the target and each key, and `maa_messages.py` turns stop
  reasons into the Chinese messages the window shows.
- `control_window.py` is the window, and `control_view.py` holds the rules for what it shows
  and when each button can be pressed (no GTK needed, so CI tests them). For each session
  the window starts a `maa_runner.py` child and talks to it in `maa_protocol.py`'s JSON
  lines; the runner's command line is described in [tools/README.md](../tools/README.md).
- The release directory's start, install and uninstall scripts are in `assets/bundle/`, and
  the icon is in `assets/icons/`.
- `gamescope.py` finds the Gamescope the game runs in (its processes, nested X display and
  game window) and connects to that display; `maa_target.py` confirms that capture and keys
  really go to this game.
- `control.py` holds the session lock, and the stop, pause and resume switches with the
  private local socket that sets them.
- `framediff.py` measures how much changed between two frames and whether a frame is blank;
  only the tools use it. `applog.py` is logging.
- `docs/provenance/` records how this repository's history was made from the archive, and how
  to bring back old code that is only in the history.
