<!--
SPDX-FileCopyrightText: 2026 LowGuiGui <https://github.com/LowGuiGui>
SPDX-License-Identifier: GPL-2.0-or-later
-->

# tests

Runs on **Linux**, with test doubles for external displays, processes and controller
callbacks. `conftest.py` puts the repo root on `sys.path` and provides the `log_file`
fixture. The probe's tests use small doubles for the X display and for
`subprocess.run`, written against python-xlib's and subprocess's documented signatures;
`test_gamescope.py` defines the `/proc` and `subprocess.run` doubles, and the probe's tests
import them from there. `nested_x.py` is the double for gamescope's nested X server,
written against python-xlib 0.33's source, including its key lookups answering from the
mapping cached when the connection opened. `test_gamescope.py` fails any test that would
start a real process: `gamescopectl` may be installed, and a game may be running.

    pytest

Issue numbers here and in the code, such as #12 or #46, predate this repository
and refer to the archive, [LowGuiGui/gbfr_auto](https://github.com/LowGuiGui/gbfr_auto).

## What is covered

The Maa path adds target/process identity, native controller configuration, bounded
input/release, callback-scoped handle rebinding, session ownership and episode
accounting tests. Negative controls reject helper windows, replaced sources,
ambiguous targets, stale/blank action frames, duplicate results and unavailable
session ownership. Catalog checks ensure the client has one task that passes nothing
quest-specific to the pipeline, that run-limit options reach the Agent's nodes, that
no recognition expects a verified quest's name or objective, and that the interface carries
none of MXU's fields (the welcome link to its panel, the Agent process, the panel port).
Builder checks cover dependency hash refusal and separate version directories, that the
pins hold only what the build fetches, that the builder offers no MXU bundle, and that no
module of the release directory imports `maa.agent`; for the control window's release
directory, that every local module its code imports is copied, that no MXU file is left in
it, that its runner finds the directory's own interface, resource and OCR model, the licence
notices, the manifest's hashes, and the menu entry's install and uninstall scripts in a
temporary home (switching versions moves only the link and leaves the entry the same, no
removal while the link points at another directory, removal when its directory is gone, the
launcher resolving the link to the real directory, refusing a link path the entry cannot
hold, retiring an icon cache that would otherwise hide the new icon, refusing a directory a
stopped build left unfinished, and moving the link only once every other step worked).

The runner (`test_maa_runner.py`) runs whole sessions in-process against the scripted game
(12 runs, finish during battle, stop now, a stop before the task starts, no game, a bad
count, a second session refused, the idle inhibitor's lifetime, crashes remembered until
their keys are released, a session refused when a crashed runner's keys cannot all be
released or another session holds the lock, an end that says a key may still be down (a key
the guard could not see come up, a runner that cannot stop), log rotation that leaves the
player's own folders, a count taken back, run times and the history line, the window's battle time kept apart
from the battle limit's monotonic clock, a rejected finish request that can be sent again),
and as a child process over the line protocol (`runner_scripted.py`: a session from ready to ended, stop, finish during run
2's battle, a closed stdin). `test_maa_protocol.py` and `test_maa_options.py` cover the
protocol's encoding and version checks and the `interface.json` subset with its options.
`test_control_view.py` covers what the window shows and allows without GTK: the texts for
each phase, a refused start, the time and average per run, which buttons work when, the
settings file, the history rows, the notifications, a damaged history line or settings of
the wrong shape, when the window sends key-ups after its runner exits, and that the module
loads without MaaFw, python-xlib or GTK.

`window_smoke.py` is not collected by pytest: it opens the real window, so it runs locally
in a private desktop session (its own D-Bus, home and Wayland display), never on a desktop
in use. It drives the window in-process with `runner_scripted.py` behind it (nothing focused
or selected when the window opens, the pin in the header bar and its hint from the keyboard
or for a press without an event or one GTK cannot send, 3 runs, the
current battle's time, finish after this run, a finish the framework refused and asked
again, stop now, a runner that dies with Start held until its keys are released, a runner
that ends saying a key may still be down (and none after a clean end), a Start
that fails before any runner exists, a runner that ignores stop, the settings, a single
instance, closing during a session) and saves a picture of the window after each step.

The pipeline graph tests (`test_maa_pipeline_graph.py`, harness `maa_graph.py`) run
the real resource and Agent against a scripted game that follows the Repeat Quest
behaviour measured on 2026-11-21 and 2026-11-22: N = 1, 3 and 12 (answering 是 on the
tenth-run dialog), until-stopped across three dialogs, the cursor already on 是, 是 the
game ignores, a cursor that never reaches 是, a dialog left to time out, finishing during
battle or on the rewards page, a toggle that never changes, a failed quest with Repeat
Quest on, off or unreadable, a failure first seen by the count's recheck, a count whose
recheck misses (retried, and stopped uncounted after three misses), a failure line drawn
only after the count (the count taken back, but never by a later run's failure page), a finish request landing between a node's gate
and its action, an unknown start,
stale results, a game that closes mid-battle, and the client's Stop, including a Stop
after 3 or 是 was sent but before the toggle was read back. Leaves are scripted; composed nodes and the session gate run
natively. The harness also records the focus messages a client such as MXU logs, so the
tests check that every count, the finish and every failure reason reach that log. A
static check pins the assumption behind recording a stop: the only successful end of
the pipeline is `GBFR_Finished`.

`test_maa_fixtures.py` runs native OCR and template recognition on measured game
frames in `fixtures/maa/`, masked to the regions recognition reads
(`tools/maa_fixtures.py`). Each frame lists exactly which leaves hit. It needs the
pinned OCR model (`GBFR_MAA_OCR_MODEL`, or a bundle under `dist/`) and skips without it;
CI fetches the model.

These checks do not prove a party's battle performance or the live timing of the
game. Bounded live acceptance is separate; see the
[validation record](../docs/validation.en.md).

| File | Covers |
|---|---|
| `test_framediff.py` | frame differences, the motion and input verdicts built on them, and the blank-frame check (judged per colour channel), all for the Linux probe |
| `test_applog.py` | module loggers sharing one parent |
| `test_gamescope.py` | `gamescope.py`: finding the game's processes in `/proc` and grouping them by their gamescope (including Steam's runtime container), the process lineage, recognising a gamescope process, the focus check, and the `gamescopectl` round trip. A guard fails any of these tests that would start a real process |
| `test_control.py` | `control.py`, on real sockets: commands and status, the socket in a private directory and set to 0600, another uid getting no answer, one loop at a time (the lock, a listener without it, a stale socket replaced, foreign files left alone), a silent client not holding up a stop, a failing status contained, passing `accept()` errors retried, `close()` against a replacement with a recycled inode, an unstarted worker, a file that cannot be removed and a failing startup log, and `wait` waking on stop, pause and resume without missing one |
| `test_linux_probe.py` | the Linux probe's instruments: reading X images, the PipeWire node and capture, the key allow-list, the verdicts and the incremental report |

## What is NOT covered, and why

- **Anything requiring the game.** Capture, input and detection accuracy against
  real frames need the game running under gamescope; the Linux probe measures
  those first.
