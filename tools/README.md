<!--
SPDX-FileCopyrightText: 2026 LowGuiGui <https://github.com/LowGuiGui>
SPDX-License-Identifier: GPL-2.0-or-later
-->

# tools

## Tools for the current program

How the program is used is described in the [user guide](../docs/maa.en.md).

| Tool | Purpose |
|---|---|
| `build_maa.py` | Build a new pinned release directory: the control window and its runner. Refuses to overwrite and records every file's hash in `bundle.json` for rollback. |
| `maa_catalog.py` | Generate standard interface tasks from the goal catalog without duplicating the shared flow. |
| `maa_replay.py` | Run native recognition on saved frames with all input disabled. |
| `maa_fixtures.py` | Mask a captured frame to the regions the checked leaves read, for committed recognition fixtures. |
| `maa_headless.py` | Exercise an owned headless stand-in, including capture, bounded input, stop and target loss; this is not game acceptance. |
| `measure_repeat.py` | Measure the game's own Repeat Quest with a short, fixed plan of keys, or replay a saved capture. The timings in the guide came from it (2026-11-21 and 2026-11-22); its key checks were moved to `maa_guard.py` on 2026-12-21, and that version has not run against the game. |
| `maa_probe.py` | Native controller measurements and refusal checks; inspect `--help` before live use. |
| `../maa_runner.py` | Run one session with MaaFramework in-process, without MXU or an Agent: see below. |

### maa_runner.py

The runner that the control window (`control_window.py`) starts, one process per session. It finds
GBFR's own Gamescope (the game's processes grouped by their nearest Gamescope; exactly one
group), connects MaaFramework's Linux controller to it (PipeWire capture, libei input), loads
the resource and the OCR model, registers the Agent's hooks on its own resource and runs the
task defined in `assets/interface.json`:

    .venv/bin/python maa_runner.py --runs 12 --ocr-model <model dir>
    .venv/bin/python maa_runner.py --until-stopped --ocr-model <model dir>

Type `finish` and Enter to stop after the current run, or `stop` and Enter (or Ctrl+C) to stop
now; the game itself never pauses. `--json` switches to the line protocol described in
`maa_protocol.py`, which is how a front end drives it; a closed stdin then stops the session.
`--release-keys` only sends a key-up for each key the pipeline uses, for after a crash.

While a session runs, the screen is kept from dimming, blanking and locking: the runner holds a
GNOME session idle inhibitor through `gnome-session-inhibit`, whose command reads a pipe only the
runner writes. When the session ends, or the runner exits or crashes, the pipe closes and the
inhibitor goes with it. Without a GNOME session the runner says so once and farms on;
`--no-inhibit` turns this off.

The OCR model directory is the one `build_maa.py --ocr-only` writes (it contains `ocr/`); a
bundle's `resource/model` works too. The runner refuses to start without the three model
files, because MaaFramework accepts a wrong directory and then reads no text. Each session's
logs go to `$XDG_STATE_HOME/gbfr-auto-linux/logs/`, and only the newest five sessions are kept
(`--log-keep`); the session snapshot goes to `$XDG_RUNTIME_DIR/gbfr-auto-linux/session.json`,
and a line for each finished, stopped or failed session to
`$XDG_STATE_HOME/gbfr-auto-linux/history.jsonl`, which the window lists. In a release
directory the runner lives in `app/` and finds `interface.json` and `resource/` beside it.
It refuses to start while another session runs, including one under MXU.

The historical probe below uses a separate implementation. Its dated measurements
must not be treated as current native-Maa acceptance.

## linux_probe.py

Measures capture, input and focus behavior under gamescope. It asks
four questions, and each is answered by a measurement that can come out either way:

| Step | Question | How |
|---|---|---|
| L1 | Where is the game? | Reads `/proc` for processes that carry the game's Steam app id and were started by gamescope, and takes the nested `DISPLAY` and `GAMESCOPE_WAYLAND_DISPLAY` from their environment. Processes inside the Steam Linux Runtime's container see their own paths for the Wayland socket and the X authority file, so the processes are grouped by the nearest gamescope above them, and the values taken are the ones that work from the host. Connects to that X display and finds the window gamescope marks as the game. Also finds this gamescope's video node in PipeWire with `pw-dump`: gamescope publishes its output as a node named `gamescope` tagged `Video/Source`, and the probe keeps the one owned by an ancestor of the game's processes (untagged namesakes count only when no node is tagged). A node no ancestor owns is never used, even when it is the only one, because it may belong to another gamescope; nor is an outer gamescope's node when the nearest gamescope above the game has none. It talks to the same PipeWire as the game: `XDG_RUNTIME_DIR`, `PIPEWIRE_REMOTE` and `PIPEWIRE_RUNTIME_DIR` come from the game's environment. Read-only; the stream is not opened. |
| L2 | Can frames be captured while the game is in the background? | X11 `GetImage` of the root window and of the game window, `gamescopectl screenshot`, and one frame from gamescope's PipeWire node through `gst-launch-1.0`, each with the game focused, unfocused, and covered. A black or flat frame counts as a failure (`framediff.is_blank_frame`). For PipeWire it also records whether the node survived each capture, and when no frame arrives within 5 seconds it records the state of the link into its own stream (for example `negotiating`; other consumers' links are left out, and the look takes at most 2 seconds) instead of waiting. In each pass it then streams from the node for 3 seconds and reports frames per second, the longest gap and the negotiated format, both counted from the moment the pipeline started to the moment it stopped, so a stream that freezes, or starts late, shows as slow. A loop that reacts to the fight would need, roughly, 10 or more frames a second and no freeze longer than half a second. A pipeline that stops early is reported as an error, whatever arrived before, and a run whose end is unknown (the process had to be killed) gets no verdict. |
| L3 | Does input sent through XTest reach the game, and only the game? | Sends Escape twice to the nested X server, after asking. Checks whether the X server delivered the key to the game's window, whether the picture changed, and whether the key also reached this terminal on the host. |
| L4 | Does the game pause when its window loses focus? | Captures a series of frames while the game is focused and another while it is not, and compares the motion with the logic of the Windows probe's A4 test (`framediff`). Also records the focus events the game window receives. |

The Windows focus spoof is historical and outside the Linux build. If a future
measurement finds a focus pause, investigate that Linux behavior before selecting
a remedy. This probe neither injects a library nor installs a game modification.

### Running it

The game must already be running under gamescope, launched from Steam as usual. From a
terminal placed beside the game window:

    .venv/bin/python tools/linux_probe.py

To run only some steps, pass for example `--steps L1,L2`. L1 always runs, because every other
step needs what it finds. Asking for L3 or L4 runs L2 as well, because both use the capture
method L2 picks. L3 and L4 prefer X11, then `gamescopectl`, and use PipeWire only when neither
of those captured anything in the background.

The PipeWire method needs `pw-dump` and `gst-launch-1.0` with `pipewiresrc` and `pngenc`. On
Ubuntu those come from `pipewire-bin`, `gstreamer1.0-tools`, `gstreamer1.0-pipewire` and
`gstreamer1.0-plugins-good`. Without them the method is skipped or reports an error, and the
other methods run as before.

The probe prompts you through window switches. Switch with Alt+Tab rather than by clicking
inside the game, because a click is an in-game action. L3 asks before sending anything; run it
on a screen where Escape is harmless, such as in town. L4 needs a scene with continuous
motion.

Results go to `probe-runs/<timestamp>/`, which git ignores: `report.md` to read,
`report.jsonl` for scripts, the captured PNGs, and the output of `gamescopectl help`. The
report is written as the probe goes, so a crash keeps everything up to that point.

### What it never does

- start, stop or close the game
- focus, map, move or raise any window
- send any key except Escape, and never a Super combination, since those are gamescope's own
  shortcuts
- run `gamescopectl` without naming the game's gamescope instance, which could reach another
  game's instance instead
- open any PipeWire video source other than the game's gamescope node. The stream targets the
  node's `object.serial`, which PipeWire never reuses (object ids are reused). It sets
  `node.dont-fallback`, so if the node has gone before the stream connects, WirePlumber answers
  with an error instead of connecting the default video source, which could be a camera, and
  `node.dont-reconnect`, so if it goes while the stream runs, WirePlumber does not move the
  stream to another source
- change Steam, gamescope or Reloaded-II settings

### What has been checked

- One run against the game, on 2026-10-05: gamescope 3.16.20 nested in a GNOME Wayland desktop,
  the game under Proton inside the Steam Linux Runtime. A first attempt stopped in L1, because
  processes inside the runtime's container see rewritten socket paths and the probe took them
  for a second gamescope; L1 now groups processes by their nearest gamescope. The second
  attempt ran all four steps:
  - L1 found the game's window, its nested display with XTEST, and the PipeWire node owned by
    the game's gamescope.
  - L2: capturing the game window over X11 came back black in every pass, and the root window
    failed with `BadMatch`. `gamescopectl screenshot` returned real frames focused, unfocused
    and covered, in 1.13 to 1.33 seconds each, at the size of gamescope's output rather than
    the game window's. PipeWire returned no frame in any pass: the link into the probe's
    stream stayed in `negotiating`, nothing arrived in the 3-second rate window either, and
    the node survived every attempt.
  - L3: the nested X server delivered Escape to the game's window, the picture changed by 89.6
    against at most 1.7 at rest, and no Escape reached the host terminal.
  - L4: motion while unfocused held at 132% of the focused baseline (mean frame difference
    1.20 against 0.91, ambient motion in town). The game window received no focus events, and
    gamescope's root window properties were the same in both phases.

  Each of these results comes from that one run.
- Unit tests cover finding the game in `/proc` and the `gamescopectl` round trip
  (`tests/test_gamescope.py`; that code now lives in `gamescope.py`, shared with the
  runner), and reading X images, the key allow-list, the verdicts and the report
  (`tests/test_linux_probe.py`).
  Breaking each of those guards on purpose turns its test red.
- Finding the PipeWire node is covered by unit tests. The fake `pw-dump` output follows
  the structure PipeWire 1.6.2 prints (Client and Node objects, the owning process ids in the
  client's properties), and walking up the process tree is also tested against the real
  `/proc`. In the run above it found the node of the game's gamescope.
- The PipeWire capture is covered by unit tests with a stand-in for `gst-launch-1.0`, plus
  real child processes for the time limit: a command that hangs is interrupted, and one that
  ignores the interrupt is killed. A test parses the command line with GStreamer's own
  parser, without starting it. That `node.dont-fallback` and `node.dont-reconnect` stop
  WirePlumber from connecting another video source comes from reading WirePlumber 0.5.13's
  source and its documented linking properties; neither has been triggered here. Getting a
  frame from gamescope over PipeWire failed in the run above, for a reason not known yet.
- Targeting by serial was tried once on this machine (PipeWire 1.6.2, WirePlumber 0.5.13)
  against GStreamer's test pattern published as a PipeWire video source: it delivered frames,
  as targeting by id did.
- The frame rate is read from the per-frame lines that `gst-launch-1.0 -v` prints, up to its
  closing "Execution ended after" line, which uses the same clock as the frames. A test
  runs GStreamer's own test pattern at 30 frames a second through the same sink and expects
  28 to 32. It skips where `gst-launch-1.0` is not installed.
- A dry run against a real gamescope 3.16.20 in headless mode, with a stand-in X11 window
  marked as the game. Discovery, capturing the window over X11, and `gamescopectl screenshot`
  (about 0.4 s a frame) all worked. Escape sent through XTest reached the stand-in, which
  logged both presses, and the probe saw them delivered. Capturing the root window fails with
  `BadMatch`, as expected for a rootless Xwayland.
- The stand-in draws with plain X11 while the game renders through Vulkan, which is why the
  dry run could not tell whether the game's frames come back black over X11. With the game
  they did.
- Not checked: long runs. Everything above about the game comes from one run.
