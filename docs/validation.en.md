<!-- SPDX-FileCopyrightText: 2026 LowGuiGui <https://github.com/LowGuiGui> -->
<!-- SPDX-License-Identifier: GPL-2.0-or-later -->

# Validation record

The [Chinese record](validation.md) is authoritative; this is its translation. How to use the
software is in the [user guide](maa.en.md).

This page lists what the software has done in the real game, what was measured there, and
what has not been verified. Automated tests cannot reach the real game; what they cover is
in `tests/README.md` in the repository.

## Where 0.3.0 stands at release

- Farming last ran in the real game on 2026-12-04, on game 2.1.1. The farming flow, the
  recognition rules, the keys and the stopping logic in 0.3.0 are the same as then; since
  that day only an old command-line program that nothing used was removed.
- No real game was available before the release (2026-12-21). What was run instead: every
  automated test; the control window's whole flow against the scripted game (70 checks); and
  a stand-in program under Gamescope. With the stand-in, 3.16.31 could capture, press keys
  and stop, also with the arguments of the guide's launch option; under 3.16.20 keys worked
  but capture stalled, and the software reported 截图没有成功 (the screenshot failed).
- The real-game checks since 2026-11-21 all used Gamescope 3.16.31; those run in a
  window on the desktop were at 2560×1440.

## Verified

Everything but the first item was done on game 2.0.6. MXU below is the interface that early
development builds used; 0.3.0 no longer needs it.

- A recheck on game 2.1.1 (2026-12-04, the game started the usual way, the window opened
  from a release directory, the software unchanged): the first time a quest was accepted
  after the update, the game asked once whether to turn on 支援角色自动加入. The software
  does not know this question: after the one Return that accepts the quest it stopped with
  its error for a screen that did not become the expected one, and pressed nothing else.
  With 否 chosen by hand the game showed Quakadile's matchmaking settings; from there, with
  a limit of 12, the software finished with no intervention in 55 minutes.
  The software pressed only the seven expected keys: three to depart from matchmaking
  settings, 3 on run 1's results to turn Repeat Quest on, Up and Return on run 10's dialog,
  and 3 on run 12's results to turn it off. The window read the quest name, the session
  ended in town, and no key was left held. One more run from the quest's details page
  followed, and the question did not come back. The window's buttons were pressed by a
  test script.
- The game's own behaviour (2026-11-22, Quakadile, in a Gamescope that showed nothing on the
  desktop and played no sound, driven by a measurement script):
  - Tenth-run dialog: after Up and Return chose 是, the same page's toggle read
    "撤销再次挑战" (repeat on), and when its countdown ended run 11 started without town;
    runs 11 and 12 brought no dialog.
  - Quest failure (solo, AI teammates removed): after QUEST FAILED came a single results page
    with 0 rupees and "无奖励道具" (no reward items); with no input it returned to town after
    30 seconds.
  - Holding W during battle did not make this quest's battles shorter (6 runs against 5,
    308 s against 299 s on average).
  - The loading screen's AUTO SKIP stayed on across a game restart.
- The runner against the real game (2026-11-22, from the command line, without MXU, the game
  in its normal window): 3 runs from Quakadile's details page, with the quest name read; then
  another session with finish after this run asked during run 2's battle, which ended in
  town after 2 runs. No key was left held after either session, and the screen was kept
  awake only while a session ran.
- The control window (2026-11-23, in a private headless GNOME Shell, with the scripted game
  in place of the runner's game): 3 runs to the end, finish after this run during run 2's
  battle (2 runs done), stop now, the key-up after a runner that died and after one that
  would not stop, the confirmation when closing, the display settings, a single window, and
  the desktop notification on finishing. The built release directory, with no game running,
  answered Start by asking for the game to be started, and the installed menu entry opened
  the window.
- The control window's real-game acceptance (2026-11-23, the game started the usual way,
  the window opened from a release directory): started on Quakadile's details page with a
  limit of 12 and finished with no intervention; the software pressed only the eight expected
  keys, answered 是 on run 10's dialog, and the window read the quest name. 本轮后停 (finish
  after this run) during run 2's battle ended in town after 2 runs; 立即停止 (stop now) during
  run 1's battle stopped the keys at once, and the game finished that battle and returned to
  town by itself; closing the window during a session asked first, then stopped and closed,
  and the runner exited. The window's per-run times were within 0.1 s of MaaFramework's log;
  the screen was kept awake only while a session ran; no key was left held after any
  session. The window's buttons were pressed by a test script, not with a pointer.
- 0.3.0's development version against the real game (2026-11-22, through MXU, in a
  Gamescope that showed nothing on the desktop and played no sound): started on Quakadile's
  details page with a limit of 12 and finished with no intervention. The software pressed
  only the eight expected keys: four to depart, 3 on run 1's results to turn Repeat Quest on,
  Up and Return on run 10's dialog, and 3 on run 12's results to turn it off. After 是, run
  11 started 72 seconds later without town, the same gap as every other run. It ended in
  town; the control panel read the quest name "解决沙漠狂徒", and MXU's log showed each count
  and the finish.
- 0.2.0-rc.1's real-game acceptance (2026-11-22, through MXU, game window in the
  background): 12 Quakadile runs in a row with no intervention (that version let the
  tenth-run dialog time out and accepted the quest again from town); finish requested
  during battle 2; stop now during battle 1. MXU's log showed each count and the finish; a
  second controller was refused.
- 0.3.0's offline tests: scripted-game scenarios built from the measured behaviour,
  including 是 on the tenth run, three 是 answers in a row when farming until stopped, a
  cursor that never reaches 是, a dialog left unanswered until town, a failure with Repeat
  Quest on and off, and a failure page first recognised by the count's recheck; recognition
  of 19 measured screenshots (masked to the regions read), including the failure page and
  the dialog with the cursor on 是 and on 否; and a frame-by-frame replay of that day's
  failed run and 12-run block through the new recognition.
- 0.1.0-rc.2 (back to town and a new quest accepted for every run, through MXU, game 2.0.6):
  Quakadile passed 1/1 and five runs in a row, and Blizzadile passed 1/1. Blizzadile has not
  been run with the later Repeat Quest flow.

## Not yet verified

- **Only Quakadile was measured.** Other quests' battle screens, objective text and battle
  lengths have not been seen.
- **No real failure has been met.** Failure handling is tested only against the scripted game,
  which follows the failure screens seen with the measurement script.
- On game 2.1.1 only continuous farming was rechecked. Finish after this run, stop now,
  closing the window and a quest failure were not repeated there, and no session ran with
  支援角色自动加入 turned on.
- In the real game, sessions have started only from a quest's details page and from
  matchmaking settings. Starting from the ready room or the ready panel has been checked only
  on measured screenshots.
- In the real-game acceptance the window's buttons were pressed by a test script, and nobody
  has watched the desktop notifications appear on a real desktop.
- 0.3.0 has not repeated the refusal of a second controller in the real game, and the pre-key
  check has not yet been seen stopping a held key there.
- The dialog at run 20, what 否 does, and what pressing 3 (retry) does on a failure page are
  untested.
- The guide's launch option, a 1920×1080 picture, Gamescope 3.17 and Steam from Flatpak have
  not been tested with the real game.
