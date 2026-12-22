<!-- SPDX-FileCopyrightText: 2026 LowGuiGui <https://github.com/LowGuiGui> -->
<!-- SPDX-License-Identifier: GPL-2.0-or-later -->

# GBFR Auto for Linux: user guide

The [Chinese guide](maa.md) is authoritative; this is its translation. How far the software has
been verified in the real game is in the [validation record](validation.en.md).

## What it does

It is meant for watching: the game plays run after run in the foreground, and the fastest
material farming is not the goal.

You open the quest you want to farm at the quest counter. The software accepts it and
departs. On the first results screen it turns on the game's own Repeat Quest (再次挑战),
and from then on the game starts each run by itself. Each results screen counts once.

Every ten runs the game asks "是否继续挑战该任务？" (continue this quest?). The software
answers 是, so the game starts the next run without going back to town, and farming can
go on indefinitely. When the run limit is reached, or you choose "finish after this run",
the software turns Repeat Quest off on the results screen and ends once the game is back
in town.

Battles are left to the game's Full Assist mode and your AI teammates; the software sends
no input during a battle. If a quest fails, that run is not counted: the software makes
sure Repeat Quest is off and stops, and the game returns to town by itself.

## Before the first use

**In the game:**

- The quest is unlocked and its matchmaking is set to 私人 (private). Any quest can be
  used; the one measured so far is MANIAC Quakadile (解决沙漠狂徒). Other quests have not been
  tried.
- Full Assist (战斗托管模式) is on.
- Your current AI party clears the quest reliably. The first time you farm a quest, set the
  count to 1 and check one run.
- The game language is Simplified Chinese and the aspect ratio is 16:9.
- Optional: press Esc once on a loading-tips screen to turn on AUTO SKIP. Loading then
  continues by itself, and it was measured to stay on across a game restart. Without it,
  the software presses 继续 (continue) for you.

**On the computer:**

1. Get Gamescope 3.16.22 or later. The software captures the screen and sends keys through
   it, so the game must run inside it. Check the version first:

   ```sh
   gamescope --version
   ```

   3.16.22 fixed PipeWire capture, which used to stall. An older version starts the game, but
   after 开始 (Start) the software reports 截图没有成功 (the screenshot failed). Ubuntu 26.04
   ships 3.16.20, which does not work; build a newer one from the
   [upstream source](https://github.com/ValveSoftware/gamescope). 3.16.31 is the version
   tested; 3.17 has not been.

2. Have Steam start the game through Gamescope. In Steam, open the game's Properties →
   General → Launch Options and enter:

   ```text
   gamescope -W 1920 -H 1080 -r 60 -- %command%
   ```

   `-W` and `-H` are the width and height: change them to suit your screen and keep 16:9.
   `-r` is the frame-rate limit, and `-f` before them starts in full screen. If your newer
   Gamescope is installed elsewhere, write its full path in place of `gamescope`.

   This line has been tested only with a stand-in program: with the same arguments the
   software could capture, press keys and stop. The real-game checks used other launch
   arguments, at 2560×1440. Steam from Flatpak has not been tested.

3. Install GTK 4, libadwaita and their Python bindings for the window, and `pw-dump`, which
   the software uses to confirm that the capture comes from this game. The window runs on
   the system's own Python; no Python packages need installing. On Ubuntu (tested on Ubuntu
   26.04):

   ```sh
   sudo apt install python3-gi gir1.2-gtk-4.0 gir1.2-adw-1 pipewire-bin
   ```

   Package names on other distributions (not tested): the same on Debian;
   `python3-gobject gtk4 libadwaita pipewire-utils` on Fedora;
   `python-gobject gtk4 libadwaita pipewire` on Arch. libadwaita 1.5 or later is needed.

4. Build a release directory. This needs [`uv`](https://docs.astral.sh/uv/), which downloads
   Python 3.13 by itself when it is missing:

   ```sh
   python3 tools/build_maa.py --output dist/gbfr-auto-0.3.0
   ```

   The build downloads pinned versions of the text-recognition model and of the Python
   packages the background program uses (MaaFramework among them), checks each hash, and
   changes no system or Steam settings. It never overwrites an existing directory, so older
   versions stay available for rollback. A build that stopped part-way (a failed download,
   say) leaves a directory without `bundle.json`, which `install.sh` will not install; delete
   that directory and build again. Once built, the release directory is never written
   to; settings, history and logs live in the folders listed under
   [Where files are kept](#where-files-are-kept).

5. Add it to the application menu:

   ```sh
   dist/gbfr-auto-0.3.0/install.sh
   ```

   This writes `~/.local/share/applications/io.github.lowguigui.GbfrAutoLinux.desktop` and
   the icon, and points the link `~/.local/share/gbfr-auto-linux/current` at this release
   directory; the menu entry always starts through that link. Run it again if you move the
   directory. You can also run `./gbfr-control` in the release directory without a menu
   entry, but the desktop notifications on finishing and on errors need the menu entry:
   GNOME shows notifications only for applications it knows.

## Start farming

1. Start the game through Steam, walk to the quest counter and open the quest to farm. Any
   of these screens is a valid start: the quest details page (承接任务 at the lower right),
   matchmaking settings, the ready room with the quest accepted, or the ready panel.
   **After the game starts, click once in the game window.** Once per launch is enough; the
   window then receives keys in the background.
   The first time a quest is accepted after the update to 2.1.1, the game asks once whether
   to turn on 支援角色自动加入 (support characters join automatically). The software does
   not know this question and stops: answer it yourself, then start.
2. Open "GBFR 自动刷取" from the application menu. Only one window opens; choosing the menu
   entry again brings the open one to the front.
3. Enter a run count (1–999, default 10), or turn on "一直刷，直到我停止" (until I stop it).
4. Press 开始 (Start). The software finds GBFR's Gamescope by itself, with no device to pick:
   it accepts only the one running GBFR that Steam started, and does not start when it finds
   none or several.

Then leave the game alone. The window shows the quest name read from the results screen,
"k / N 次成功" (k of N successful runs) and the current stage. If the software stops because
of an error, the window says why and what to do.

## What the window shows

- **Status**: the quest name (read on the first results screen), the run count, the stage,
  the time this session has taken (during a battle, also how long this battle has lasted),
  the average time per run, the number of failed quests, and the reason it stopped. On an
  error a small line below gives the technical reason.
- **Controls**: the run count, "until I stop it", 开始 (Start), 本轮后停 (finish after this
  run) and 立即停止 (stop now). The count cannot be changed while a session runs.
- **Recent sessions**: one line for each of the last five sessions, with when it ended, the
  quest name, the outcome, the count, the average time per run and the total time.
- **打开日志文件夹** (open the log folder): opens the folder with MaaFramework's logs.
- "显示的信息…" (information shown) in the menu at the top right shows or hides each of these
  items, and saves the choice at once. "最近几条日志" (recent log lines) is hidden by default,
  everything else shown; the controls are always shown.
- The pin in the title bar opens GNOME's own window menu, the same as a right click on the
  title bar. Choose 置顶 (Always on Top) there to keep the window above the others, and choose
  it again to undo that. The pin does not show whether the window is on top, because GNOME
  does not let programs read that state.
- When a session finishes or stops with an error, a desktop notification appears. There is
  none when you stop it yourself, nor when Start is refused at once (the game is not running,
  for example), because the window already says why.
- While a session runs, the software keeps the screen from dimming, blanking and locking,
  and lets go when the session ends or the background program exits. This works on GNOME
  only and changes no power or lock settings; when it cannot, the window says so once and
  farming goes on.

The window runs on the system's Python. Each session starts a separate background program
(the runner), which loads MaaFramework, captures the screen and sends the keys. If the
window closes or crashes, the runner stops by itself; if the runner exits unexpectedly, the
window says so and sends a key-up for every key the farming uses. It does the same when the
runner ends saying a key may still be down (it could not confirm that a key came up, or it
did not stop in time).

## What one run looks like

| Stage | What the software does |
|---|---|
| First run | Accepts the quest on its details page, confirms private matchmaking, departs once ready |
| Battle | Watches only. Stops if one battle exceeds 30 minutes (the game's own time limit usually ends the run sooner) |
| Results | Counts once when the results screen appears. On the rewards page it turns Repeat Quest on to continue, or off to stop. It waits for the reward reveal before pressing 3, reads the toggle back, and presses once more if it did not change |
| Later runs | The game starts each run by itself. With Repeat Quest on it skips the chest phase |
| Runs 10, 20, … | The game resets Repeat Quest to off and asks whether to continue, with the cursor on 否 (no). To continue, the software presses Up, confirms on a fresh screenshot that the cursor is on 是, then presses Return. The game turns Repeat Quest back on and does not go to town. To stop, the software leaves the dialog to time out into town |
| Quest failed | The game shows QUEST FAILED, then a single results page with no completion reward. The software does not count it (if the page's failure line shows later than its results title and the run was already counted, that count is taken back); if Repeat Quest is on, it presses 3 to turn it off (the game would otherwise retry), then stops. The game returns to town after 30 seconds |

Measured on 2026-11-22 (Quakadile, test party): about 6 minutes per run with Repeat Quest
on, about 5 of them in battle; about 70 seconds from results to the next battle, also after
answering 是 on the tenth run.

## Stopping

- **Run limit reached**: stops by itself and ends once the game is back in town.
- **Finish after this run**: press 本轮后停. The software turns Repeat Quest off on this
  run's results screen and ends once the game is back in town.
- **Stop now**: press 立即停止. It only stops the software's input; the game does not
  pause. If Repeat Quest is on, the game keeps farming up to the next tenth-run dialog and
  then returns to town. To stop it at once, press 3 on a rewards page to turn Repeat Quest
  off. The window shows "已按你的要求停止" (stopped as you asked), the counted runs, and
  whether Repeat Quest is still on.
- **Closing the window during a session**: the window asks first. "停止并关闭" (stop and
  close) is the same as stop now, and the window closes once the runner has stopped; "取消"
  (cancel) changes nothing.
- **The runner does not stop in time**: if the runner has not exited 35 seconds after a
  stop was asked for, the window offers "结束后台" (end the background program). That ends
  only this software's runner, never the game, and then sends a key-up for every key the
  farming uses.
- **Quitting the game**: use the game's own menu. Never kill the game, Wine/Proton or
  Gamescope: that can damage the save.

## When it stops with an error

The window gives the reason and what to do, with the technical reason in a small line below.
Common cases:

| The window says | What to do |
|---|---|
| No running game was found | Start the game through Steam, wait for a stable screen, and start again |
| Several Gamescopes running GBFR were found | Keep only one game running |
| A farming session is already running | Stop the other one first, then start. The MXU that the message mentions is the interface early development builds used |
| The screenshot failed (截图没有成功) | Check `gamescope --version` first: nothing before 3.16.22 works. If the version is fine, check that the game is still running normally and start again |
| The capture is unusable or has the wrong size | Set the game to 16:9 |
| The screen did not reach the expected state in time | Look at the game, open the quest (details page or ready room) and start again. Usual causes: a wrong start screen, another quest already accepted, a dialog, a game language other than Simplified Chinese, no click in the window after launch |
| The game or its Gamescope restarted or closed | Restart the game through Steam, wait for a stable screen, click in the window, open the quest and start again. Counted runs stand |
| The quest failed | That run does not count; the game returns to town by itself. Use a stronger party or a lower difficulty, and check one run first |
| 是 could not be chosen on the tenth-run dialog; the game went back to town before the session finished | Counted runs stand. Open the quest at the counter again and restart |
| The battle exceeded its 1800 s limit | Check that Full Assist is on and the party can clear the quest |
| Pressed 3 twice and Repeat Quest is still off | Check whether the game is stuck; open the quest at the counter again and restart |
| Another window or overlay is over the game; a Ctrl, Shift or Alt key is held | Close the overlay, release the key, and start again |
| The resource or the OCR model failed to load | Rebuild the release directory |
| The last run did not end cleanly, and this time the keys it may have held could not all be confirmed released | The window has sent the key-ups once more. Check that no key is still held in the game, then start again |
| The background program exited unexpectedly | The window has already sent a key-up for every key the farming uses; look at the game. `window-runner.log` next to the log folder and that session's logs help find the cause |

Without a click in the game window after launch, keys may not reach the game at all, which
usually shows as "the screen did not reach the expected state in time". Click the window and
start again.

## Where files are kept

| What | Where |
|---|---|
| Settings: the run count, which items are shown, the window size | `~/.config/gbfr-auto-linux/settings.json` |
| Session history, one line per session | `~/.local/state/gbfr-auto-linux/history.jsonl` |
| MaaFramework's logs, one folder per session, the last 5 kept (about 190 MB per hour of farming); folders you put there yourself are never removed | `~/.local/state/gbfr-auto-linux/logs/` |
| The runner's error output from the latest session | `~/.local/state/gbfr-auto-linux/window-runner.log` |
| The current session's state | `$XDG_RUNTIME_DIR/gbfr-auto-linux/session.json` |

Old and new versions share these files, and deleting them does not affect a release
directory. `uninstall.sh` leaves them alone.

**Memory.** While a session runs, MaaFramework's native memory grows by about 130 MB per hour
(measured 2026-11-22), and all of it is freed when the session ends and the runner exits.
Several hours of farming take a few hundred MB more; this is known and accepted for now.

**Python.** A release directory's `.venv` uses the Python 3.13 that uv manages (under
`~/.local/share/uv/python/`). Removing it with `uv python uninstall` stops every release
directory's runner from starting; rebuild to fix that.

## Updating and rolling back

1. Build the new version into a new directory and leave the old one alone.
2. Stop any running session and close the window.
3. Run `./install.sh` in the new directory. The link now points at the new directory; the
   menu entry itself stays the same. It refuses an incomplete directory (no `bundle.json`,
   no runner Python or no icon) and leaves the link alone; the link also stays put if
   installing fails part-way.

To roll back, run `./install.sh` in the old directory.

`./uninstall.sh` removes the menu entry, the icon and the link, but only when the link points
at its own directory (or at a directory that no longer exists). Never update any part while a
session is running.

## Supported setup

MaaFramework 5.16.1 (the Python package, which brings its native libraries), Linux x86-64, a GNOME desktop: the window and its notifications may work on other desktops
but have not been tested there, and keeping the screen awake works on GNOME only. The window
needs the system's Python with GTK 4 and libadwaita 1.5 or later; it was tested with GTK
4.22.4 and libadwaita 1.9.1 on Ubuntu 26.04. Game 2.1.1, Simplified Chinese, 16:9, scaled to
1280×720 for recognition. Screenshots come from Gamescope's PipeWire output and input goes
through its libei interface; Gamescope 3.16.22 or later is needed. One game
and one session at a time; a second controller is refused. Private quests only.

**Out of scope:** starting the game, continuing from the title screen, walking to the
counter and picking a quest, equipment, spending materials, story progress, battle input;
other languages and aspect ratios. Whether Full Assist and AI teammates clear a
quest depends on your party. For the difference between useful progression goals and the
quests verified so far, see [progression scope](progression.md).
