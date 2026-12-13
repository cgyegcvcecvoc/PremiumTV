#!/usr/bin/env python3
"""Cold-launch the built APK and verify category-first navigation and playback.

Every adb call gets an explicit timeout. The stable USA bundle is ~6 MB
(2,133 channels, 24k programmes) while the global bundle carries the
library at ~21 MB (9,788 channels, 105k programmes): the APK install, the cold
start and especially `uiautomator dump` all take much longer there, so the gate
sizes its waits for the larger library instead of assuming the stable one.
A dump that times out is retried rather than counted as a failed check.

A build inside the range published in `app-update-notice.json` (1.0.0-1.0.4
today) opens the update popup over the channel list on first launch. That is the
behaviour the notice exists for, so the gate records it, screenshots it once and
presses Back - the remote's own dismissal - instead of failing as though the
channel list never drew.

After the channel check, the Guide tab is opened. A cable-guide build (bundle
preview_features: cable-guide) must show the cable-style grid - channels down
the left, half-hour times across the top, shows to the right - and answer the
remote: the highlight moves with the D-pad, OK opens the channel in the docked
side player beside the still-visible guide, and Back closes it on the same
guide. A stable build must show the "what's on now" list.
Cable-guide runs save screenshots of the guide to build-out/ so the grid can be
checked by eye.

Every build - stable included - then opens a channel end to end: Channels tab,
first category, first card, and the player must stay alive through the
buffering/error machinery, grow from the side player to the big screen, tuck
back into the dock, and close to the browser again. The stable gate never
played a channel before 1.0.9, which is
how the 1.0.8/1.0.8.1 crash-on-watch shipped with every check green; if the
process dies anywhere in this stretch, the crash buffer lands in
build-out/smoke-log.txt with the stack trace.

The run ends on the browser's own Back: with a category open and a channel card
focused by the remote, one press must clear the category. It is the same
focused-press rule the player's Back follows, so a regression there cannot pass
while the player's ladder still works.

On failure the logcat tail and the last UI dump are written to
build-out/smoke-log.txt. Actions logs live behind a host some sandboxes cannot
reach, and for branch builds build-out/ is committed back to the branch, which
is what makes a failed emulator run diagnosable.

A uiautomator dump that reports a null root is retried for a short grace
window. If it persists, the gate saves a screenshot and focus report, writes
build-out/smoke-infrastructure.txt, and exits 75 instead of blaming the app.
Pass --force-null-root to reproduce that fallback on purpose: every dump is
treated as a null root and no dump command is sent, while the screenshot and
focus report still use the real device. It is off unless asked for.
"""
import argparse
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = "com.premiumtv.app.debug"

# The preview APK is roughly twice the stable one and its channel list is ~4.6x
# larger, so adb needs far more room than the default 30s everywhere.
ADB_TIMEOUT_SECONDS = 60
INSTALL_TIMEOUT_SECONDS = 600
LAUNCH_TIMEOUT_SECONDS = 180
DUMP_TIMEOUT_SECONDS = 120
# How long the UI may take to publish the channel count and a channel card.
# The stable bundle settles well inside a minute; the global one needs longer
# because the guide it parses on start is ~3.4x bigger.
UI_DEADLINE_SECONDS = 240

# A null root means the emulator's accessibility bridge is wedged, not that the
# channel screen failed to draw. Keep retrying briefly, then fail clearly.
UI_AUTOMATION_NULL_ROOT = "null root node returned by UiTestAutomationBridge"
FORCED_NULL_ROOT = f"forced {UI_AUTOMATION_NULL_ROOT}"
UI_AUTOMATION_GRACE_SECONDS = 90
INFRASTRUCTURE_EXIT_CODE = 75
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
_infrastructure_reported = False
_force_null_root = False


class UiAutomationUnavailable(RuntimeError):
    """The emulator could not expose a UI hierarchy; this is not an app verdict."""


def adb(*args, timeout=ADB_TIMEOUT_SECONDS):
    return subprocess.check_output(["adb", *args], text=True, timeout=timeout)


def diagnose(reason, last_dump=""):
    """Save what the emulator saw, because the Actions log may not travel."""
    print(reason)
    sections = {"reason": reason}
    probes = {
        "pidof": ("shell", "pidof", PACKAGE),
        "current focus": ("shell", "dumpsys", "window"),
        "top activity": ("shell", "dumpsys", "activity", "activities"),
        "meminfo": ("shell", "dumpsys", "meminfo", PACKAGE),
        "logcat": ("logcat", "-d", "-t", "600"),
        "crash log": ("logcat", "-b", "crash", "-d", "-t", "200"),
    }
    for label, args in probes.items():
        try:
            sections[label] = adb(*args, timeout=150)
        except subprocess.SubprocessError as error:
            sections[label] = f"{label} unavailable: {error}"
    # Keep the parts that answer "did the app start, did it die, did the system
    # hand it to the launcher": the full dumpsys output is far too big to save.
    focus = [line for line in sections["current focus"].splitlines() if "mCurrentFocus" in line or "mFocusedApp" in line]
    top = [line for line in sections["top activity"].splitlines() if PACKAGE in line][:12]
    mem = sections["meminfo"].splitlines()[:24]
    body = "\n\n".join([
        reason,
        "=== process ===\n" + sections["pidof"].strip(),
        "=== focus ===\n" + "\n".join(focus),
        "=== premiumtv activity lines ===\n" + "\n".join(top),
        "=== meminfo ===\n" + "\n".join(mem),
        "=== crash log ===\n" + sections["crash log"],
        "=== logcat ===\n" + sections["logcat"],
        "=== last UI dump ===\n" + last_dump,
    ])
    print(body[:20000])
    try:
        out = ROOT / "build-out"
        out.mkdir(parents=True, exist_ok=True)
        (out / "smoke-log.txt").write_text(body)
    except OSError as error:
        print(f"could not write build-out/smoke-log.txt: {error}")


# Newer ICU puts a narrow no-break space before AM/PM; \s matches either.
TIME_TICK = re.compile(r"^\d{1,2}:\d{2}\s(AM|PM)$")
GUIDE_DATE = re.compile(r"^[A-Z][a-z]{2}, [A-Z][a-z]{2}\s\d{1,2}$")
# The global guide (~105k listings) can still be parsing when the channel cards
# are already up, so the first guide check gets the same room as the UI check.
GUIDE_DEADLINE_SECONDS = 240


def dump_ui():
    """One uiautomator dump: (xml text, parsed nodes).

    A null root is infrastructure trouble, not a malformed app hierarchy, and
    is raised separately so the wait loops can report it honestly.
    """
    if _force_null_root:
        # Fault injection for the fallback path: do not ask the device for a
        # hierarchy at all, so this cannot be mistaken for a real dump.
        raise UiAutomationUnavailable(FORCED_NULL_ROOT)
    result = subprocess.run(
        ["adb", "shell", "uiautomator", "dump", "/sdcard/premiumtv-ui.xml"],
        text=True, capture_output=True, timeout=DUMP_TIMEOUT_SECONDS,
    )
    output = f"{result.stdout or ''}\n{result.stderr or ''}".strip()
    if UI_AUTOMATION_NULL_ROOT in output:
        raise UiAutomationUnavailable(UI_AUTOMATION_NULL_ROOT)
    if result.returncode != 0:
        raise subprocess.CalledProcessError(
            result.returncode, result.args, result.stdout, result.stderr)
    xml = adb("shell", "cat", "/sdcard/premiumtv-ui.xml", timeout=DUMP_TIMEOUT_SECONDS)
    if not xml.lstrip().startswith("<"):
        raise UiAutomationUnavailable("uiautomator wrote no hierarchy")
    return xml, list(ET.fromstring(xml).iter("node"))


def texts_of(nodes):
    return [node.get("text", "") for node in nodes if node.get("text", "")]


def centre_of(node):
    left, top, right, bottom = map(int, re.findall(r"\d+", node.get("bounds", "")))
    return (left + right) // 2, (top + bottom) // 2


def progress(line):
    """Appends a milestone to build-out/smoke-progress.txt as the run goes."""
    print(line)
    try:
        out = ROOT / "build-out"
        out.mkdir(parents=True, exist_ok=True)
        with (out / "smoke-progress.txt").open("a", encoding="utf-8") as handle:
            handle.write(f"{time.strftime('%H:%M:%S')} {line}\n")
    except OSError:
        pass


def png_summary(data):
    """The size recorded in a PNG's IHDR, for the fallback report."""
    if len(data) >= 24 and data[12:16] == b"IHDR":
        width, height = struct.unpack(">II", data[16:24])
        return f"{width}x{height}"
    return "unknown dimensions"


def screenshot(name):
    """Save the emulator screen to build-out/<name>; return its path or None."""
    out = ROOT / "build-out"
    out.mkdir(parents=True, exist_ok=True)
    try:
        data = subprocess.check_output(["adb", "exec-out", "screencap", "-p"], timeout=ADB_TIMEOUT_SECONDS)
    except (subprocess.SubprocessError, OSError) as error:
        print(f"screenshot {name} skipped: {error}")
        return None
    if not data.startswith(PNG_SIGNATURE):
        print(f"screenshot {name} skipped: adb returned {len(data)} bytes, not a PNG")
        return None
    try:
        path = out / name
        path.write_bytes(data)
    except OSError as error:
        print(f"screenshot {name} skipped: {error}")
        return None
    print(f"saved build-out/{name} ({len(data) // 1024} KB, {png_summary(data)})")
    return path


def fail_ui_automation(label, detail, last_dump=""):
    """Record a null-root/UI-automation failure as infrastructure, not an app bug.

    The screenshot and focus state are evidence for a human. They deliberately
    do not turn into a pass: without a UI hierarchy the gate cannot claim the
    channel, Guide or player assertions ran.
    """
    reason = f"{label}: UI automation unavailable ({detail})"
    progress(f"SMOKE INFRASTRUCTURE FAILURE: {reason}")
    shot = screenshot("smoke-uiautomator-failure.png")
    focus = "unavailable"
    pid = "unavailable"
    try:
        focus = adb("shell", "dumpsys", "window", timeout=60)
    except subprocess.SubprocessError as error:
        focus = f"unavailable: {error}"
    try:
        pid = adb("shell", "pidof", PACKAGE, timeout=30).strip() or "not running"
    except subprocess.SubprocessError as error:
        pid = f"unavailable: {error}"
    focus_lines = [line.strip() for line in focus.splitlines()
                   if "mCurrentFocus" in line or "mFocusedApp" in line]
    body = "\n".join([
        "SMOKE INFRASTRUCTURE FAILURE",
        f"reason: {reason}",
        f"app process: {pid}",
        "=== focus ===",
        "\n".join(focus_lines) or "(no focus line)",
        "=== screenshot ===",
        str(shot) if shot else "not captured (screencap unavailable)",
        "=== last UI dump ===",
        (last_dump or "(none)")[:20000],
    ])
    try:
        out = ROOT / "build-out"
        out.mkdir(parents=True, exist_ok=True)
        (out / "smoke-infrastructure.txt").write_text(body, encoding="utf-8")
        (out / "smoke-log.txt").write_text(body, encoding="utf-8")
        global _infrastructure_reported
        _infrastructure_reported = True
    except OSError as error:
        print(f"could not write the infrastructure report: {error}")
    print(body[:12000])
    raise UiAutomationUnavailable(reason)


def require_ui(label):
    """One dump where a null root is itself the failure, with evidence."""
    try:
        return dump_ui()
    except UiAutomationUnavailable as error:
        fail_ui_automation(label, f"UI automation unavailable: {error}")


def needs_diagnose(error):
    """Only a genuine gate failure may replace the infrastructure report."""
    return (not isinstance(error, UiAutomationUnavailable)
            and "process died" not in str(error)
            and "not seen" not in str(error))


def wait_for(check, label):
    """Polls the UI until check(texts) is truthy; returns (value, texts, xml)."""
    deadline = time.monotonic() + GUIDE_DEADLINE_SECONDS
    last_xml, last_texts, last_error = "", [], ""
    ui_failure_since = None
    while time.monotonic() < deadline:
        try:
            last_xml, nodes = dump_ui()
            last_texts = texts_of(nodes)
            ui_failure_since = None
            # The update check is asynchronous: the popup can arrive after the
            # channel list has already drawn and land on top of the Guide tab.
            if dismiss_update_notice(last_texts, nodes):
                continue
            value = check(last_texts, nodes)
            if value:
                return value, last_texts, last_xml
        except UiAutomationUnavailable as error:
            if ui_failure_since is None:
                ui_failure_since = time.monotonic()
            last_error = f"UI automation unavailable: {error}"
            if time.monotonic() - ui_failure_since >= UI_AUTOMATION_GRACE_SECONDS:
                fail_ui_automation(label, last_error, last_xml)
        except (subprocess.SubprocessError, ET.ParseError) as error:
            last_error = f"{type(error).__name__}: {error}"
        time.sleep(2)
    if ui_failure_since is not None:
        fail_ui_automation(label, last_error, last_xml)
    diagnose(f"{label} not seen within {GUIDE_DEADLINE_SECONDS} seconds. "
             f"Texts: {sorted(set(last_texts))[:40]} {last_error}", last_xml)
    raise RuntimeError(f"{label} not seen in time")


def key(code, times=1):
    for _ in range(times):
        adb("shell", "input", "keyevent", str(code))
        time.sleep(0.6)


# The popup's own headline, not the published copy: the wording in
# app-update-notice.json can change without breaking this gate.
# Every popup the notice document can raise. "BUILD RETIRED" matters most: a
# stale copy of app-update-notice.json in the repository can still call the
# build under test a retired preview, and the gate must dismiss that dialog and
# go on testing the app rather than sit on it until the 240 s deadline.
NOTICE_EYEBROWS = {"PREMIUMTV UPDATE", "SUPPORT HAS ENDED", "BUILD RETIRED", "UPDATE REQUIRED"}

# The local-channel question (1.1.11+) is asked once after setup. It is expected
# UI, not a broken home screen: the gate answers it the way a viewer who wants a
# clean run does - "Skip for now" - so the rest of the chain sees the channel
# list. A build without the question never matches these.
LOCAL_PROMPT_TITLES = {"WHERE DO YOU WATCH FROM?", "LOCAL CHANNELS"}
# Used when the document cannot be read, or names a label this list forgot: the
# dismissal button is always the safe press, so a missing entry must not wedge
# the gate.
DEFAULT_DISMISS_LABELS = {"Not now", "Later", "Remind me next time", "Dismiss"}
_notice_seen = False


def notice_dismiss_labels():
    """The dialog's dismissal button text, as published in the notice.

    Both the warning rule and its end-of-support escalation are read, so the
    gate keeps working on either side of the sunset date.
    """
    labels = set(DEFAULT_DISMISS_LABELS)
    try:
        document = json.loads((ROOT / "app-update-notice.json").read_text(encoding="utf-8"))
        for rule in document.get("rules") or []:
            for source in (rule, rule.get("after_support_ends") or {}):
                label = str(source.get("dismiss_label") or "").strip()
                if label:
                    labels.add(label)
    except (OSError, ValueError):
        pass
    return labels


_local_prompt_answered = False


def answer_local_prompt(texts, nodes):
    """Answers the one-time location question so the gate reaches the channels.

    The dialog is real app UI (1.1.11 asks after setup, once per install), so
    the smoke test must be able to get past it without pretending it is absent.
    It presses "Skip for now" - the path a viewer who declines location takes -
    and records it, then the channel list appears as usual.
    """
    global _local_prompt_answered
    if not any(text.strip().upper() in LOCAL_PROMPT_TITLES for text in texts):
        return False
    # A dialog still up after an answer means the tap was lost, so press again
    # rather than spinning until the deadline.
    if tap_text(nodes, lambda text: text in {"Skip for now", "Not now"}, "local channels"):
        _local_prompt_answered = True
        progress("local-channel question answered with 'Skip for now' (declining location)")
        return True
    return False


def dismiss_update_notice(texts, nodes):
    """Dismisses the startup update popup if this build is showing one.

    A targeted build is *supposed* to be told to update, so the gate treats the
    dialog as expected rather than as a missing channel list. It records the
    milestone, keeps one screenshot as evidence, and presses the dialog's own
    dismissal button - the same press a remote makes. Back alone is not enough:
    the emulator's key event can land before the dialog window takes focus, and
    the dialog then simply stays up.
    """
    global _notice_seen
    if not any(text.strip().upper() in NOTICE_EYEBROWS for text in texts):
        return False
    if not _notice_seen:
        _notice_seen = True
        progress("update popup shown: this build is inside the published notice range")
        screenshot("smoke-update-notice.png")
    labels = notice_dismiss_labels()
    target = next((node for node in nodes
                   if node.get("text", "").strip() in labels), None)
    if target is None:
        # Fall back to the last clickable node: the two buttons sit in a row,
        # dismissal second, so this still presses the safe choice.
        clickable = [node for node in nodes if node.get("clickable") == "true"
                     and node.get("text", "").strip()]
        target = clickable[-1] if clickable else None
    if target is not None:
        x, y = centre_of(target)
        progress(f"tapping '{target.get('text', '').strip()}' to dismiss the popup")
        adb("shell", "input", "tap", str(x), str(y))
    else:
        key("KEYCODE_BACK")  # the remote's own dismissal
    time.sleep(1.5)
    return True


def check_guide(meta, names):
    """Opens the Guide tab and checks the grid (preview) or the list (stable)."""
    cable = "cable-guide" in (meta.get("preview_features") or [])

    def guide_tab(texts, nodes):
        # Return coordinates, not the element: an ElementTree element with no
        # children is falsy, which made the first version of this wait loop
        # until its deadline with the tab plainly on screen.
        node = next((node for node in nodes if node.get("text") == "Guide"), None)
        return centre_of(node) if node is not None else None

    (x, y), _, _ = wait_for(guide_tab, "the Guide tab")
    progress(f"tapping the Guide tab at {x},{y} (cable grid expected: {cable})")
    adb("shell", "input", "tap", str(x), str(y))

    if not cable:
        wait_for(lambda texts, nodes: any("channels with listings" in t for t in texts),
                 "the stable guide list")
        progress("GUIDE PASS (stable): the Guide tab shows the what's-on-now list")
        return

    def grid(texts, nodes):
        ticks = [t for t in texts if TIME_TICK.match(t)]
        dated = any(GUIDE_DATE.match(t) for t in texts)
        listed = any(t.endswith("channels listed") for t in texts)
        rows = [t for t in texts if t in names]
        return (ticks, rows) if len(ticks) >= 3 and dated and listed and rows else None

    (ticks, rows), texts, _ = wait_for(grid, "the cable-style guide grid")
    progress(f"GUIDE PASS (cable grid): times across the top {ticks[:6]}, "
             f"channels down the left {rows[:4]}")
    screenshot("android-guide.png")

    # The remote: the grid takes focus when it opens; move right and down.
    before = set(texts)
    key("KEYCODE_DPAD_RIGHT", 2)
    key("KEYCODE_DPAD_DOWN", 2)
    moved, texts, _ = wait_for(lambda t, n: set(t) != before and grid(t, n), "the guide after D-pad moves")
    progress("GUIDE PASS (remote): the highlight and the detail strip follow the D-pad")
    screenshot("android-guide-remote.png")

    # OK plays the highlighted channel in the docked side player (1.1.2), so the
    # guide stays on screen beside it; Back in the dock closes the player and
    # hands the same guide back. The player check below then starts from a
    # clean browser.
    key("KEYCODE_DPAD_CENTER")
    wait_alive(side_card_marker, "the side player after OK in the guide")
    wait_for(grid, "the guide still on screen beside the side player")
    press_back_until_dock_closed("the guide")
    wait_for(grid, "the guide again after Back from the side player")
    close_side_player()
    progress("GUIDE PASS (player): OK opened the docked channel and Back closed it")


# How long the player may take to appear (or to confess via the error card)
# after a channel is tapped. Far shorter than the guide deadline: the player
# screen composes immediately, and on a crash the dead process is the answer.
PLAYER_DEADLINE_SECONDS = 90
# How long the big screen may take to tuck into the dock after Back. It is one
# recomposition; the extra room is for this emulator's slow uiautomator frames.
BACK_TUCK_SECONDS = 15
# How long the browser may take to answer a key: opening a category or clearing
# it is one recomposition, but one uiautomator dump can take most of this long,
# so the wait leaves room for two frames plus the dock composing over it.
BROWSER_KEY_SECONDS = 20


def process_alive():
    try:
        return bool(adb("shell", "pidof", PACKAGE, timeout=30).strip())
    except subprocess.SubprocessError:
        return False


def wait_alive(check, label, deadline_seconds=PLAYER_DEADLINE_SECONDS):
    """wait_for with a shorter fuse and a dead-process short-circuit.

    A crash leaves the UI empty rather than merely wrong, so the missing
    process ends the wait at once and diagnose() captures the crash buffer
    (with the stack trace) instead of polling a launcher desktop for minutes.
    """
    deadline = time.monotonic() + deadline_seconds
    last_xml, last_texts, last_error = "", [], ""
    ui_failure_since = None
    while time.monotonic() < deadline:
        if not process_alive():
            diagnose(f"{label}: the app process is gone (crash while opening/using the player). "
                     f"Last texts: {sorted(set(last_texts))[:40]}", last_xml)
            raise RuntimeError(f"{label}: app process died")
        try:
            last_xml, nodes = dump_ui()
            last_texts = texts_of(nodes)
            ui_failure_since = None
            if dismiss_update_notice(last_texts, nodes):
                continue
            value = check(last_texts, nodes)
            if value:
                return value, last_texts, last_xml
        except UiAutomationUnavailable as error:
            if ui_failure_since is None:
                ui_failure_since = time.monotonic()
            last_error = f"UI automation unavailable: {error}"
            if time.monotonic() - ui_failure_since >= UI_AUTOMATION_GRACE_SECONDS:
                fail_ui_automation(label, last_error, last_xml)
        except (subprocess.SubprocessError, ET.ParseError) as error:
            last_error = f"{type(error).__name__}: {error}"
        time.sleep(2)
    if ui_failure_since is not None:
        fail_ui_automation(label, last_error, last_xml)
    diagnose(f"{label} not seen within {deadline_seconds} seconds. "
             f"Process alive: {process_alive()}. Texts: {sorted(set(last_texts))[:40]} {last_error}",
             last_xml)
    raise RuntimeError(f"{label} not seen in time")


def tap_text(nodes, predicate, label):
    """Taps the centre of the first node whose text satisfies predicate."""
    node = next((node for node in nodes if predicate(node.get("text", ""))), None)
    if node is None:
        return False
    x, y = centre_of(node)
    progress(f"tapping '{node.get('text', '').strip()}' ({label}) at {x},{y}")
    adb("shell", "input", "tap", str(x), str(y))
    time.sleep(1.5)
    return True


def close_side_player():
    """If the side player card is up, close it so playback actually stops."""
    try:
        _, nodes = require_ui("closing the side player")
    except (subprocess.SubprocessError, ET.ParseError):
        return
    if side_card_marker(texts_of(nodes), nodes):
        tap_text(nodes, lambda text: text == "✕ Close", "side player close")
        time.sleep(1.5)


def poll_ui(check, seconds, label="the UI poll"):
    """Quietly polls the UI for check(texts, nodes); None when time runs out.

    For outcomes that are allowed not to happen (a feed that simply plays, a
    bundle with no live games): wait_alive's diagnose-on-timeout would bury
    the real evidence under a non-failure. A null root still fails as
    infrastructure, because skipping an optional check is not a pass.
    """
    deadline = time.monotonic() + seconds
    ui_failure_since = None
    while time.monotonic() < deadline:
        if not process_alive():
            return None
        try:
            _, nodes = dump_ui()
            ui_failure_since = None
            value = check(texts_of(nodes), nodes)
            if value:
                return value
        except UiAutomationUnavailable as error:
            if ui_failure_since is None:
                ui_failure_since = time.monotonic()
            if time.monotonic() - ui_failure_since >= UI_AUTOMATION_GRACE_SECONDS:
                fail_ui_automation(label, f"UI automation unavailable: {error}")
        except (subprocess.SubprocessError, ET.ParseError):
            pass
        time.sleep(3)
    if ui_failure_since is not None:
        fail_ui_automation(label, "UI automation unavailable during the poll")
    return None


def side_card_marker(texts, nodes):
    """The docked side player, in both spellings of its grow button.

    A stream that ran out of servers shrinks that button to the bare glyph; the
    picture is still docked, so the key path's climb still has to find it.
    """
    return next((text for text in texts if text in ("⤢ Big screen", "⤢")), None)


def big_screen_marker(texts, nodes):
    """The full-screen player: only the big screen composes "ⓘ Info" (the dock
    says "⤢ Big screen" instead), and it is there in every state - playing,
    buffering and the error card alike. It replaced the permanent Back hint,
    which sat over the stream for the whole session and is no longer composed;
    Back is now described in the on-demand channel card."""
    return next((text for text in texts if text == "ⓘ Info"), None)


# 1.1.31 card gate. The card hides itself ten seconds after the last recall
# (PlayerScreen's INFO_OVERLAY_VISIBLE_MS); the waits below add room for a slow
# dump. The OK press arrives with the card deliberately left alone for most of
# that window, so the check proves the recall restarted the clock instead of the
# card just happening to still be inside its first ten seconds.
CARD_HIDE_SECONDS = 10
# A frame that still shows the card this long after the OK proves the recall
# restarted the clock: the old one had about two seconds left when the OK came.
CARD_RESTART_MARGIN_SECONDS = 4
CARD_BUTTON = "ⓘ Info"
# The card's last line. Nothing else in the app draws it, so its presence is
# what "the channel card is up" means to the gate; a prefix match survives the
# line wrapping or gaining a word.
CARD_HINT = "Back tucks this"


def channel_card_marker(texts, nodes):
    """The on-demand channel card: only its last line carries the Back hint."""
    return next((text for text in texts if text.startswith(CARD_HINT)), None)


# The player's exhausted-feed line, in its own words (ServerFallback). The
# player draws it only after its server walk is over: the big error card puts
# it under the title, and the docked panel's notice is this line alone.
STREAM_DEAD_LINES = (
    "servers for this channel were tried",      # two or more feeds
    "only one feed, and it is not answering",   # the single-feed wording
)


def stream_dead(texts):
    """The player's report that every feed for this channel failed.

    It returns the line itself, so a caller can log the evidence. That line is
    the proof: a pause or resume defect leaves the stream paused with no such
    report, so it cannot pass as a dead feed. The card's title is not enough.
    """
    return next((text for text in texts
                 if any(line in text for line in STREAM_DEAD_LINES)), None)


def reach_transport_row():
    """Puts the remote's focus on the row's Play/Pause, proved by pausing.

    The gate used to reach every control by tapping its centre, which never
    travels the key path through PlayerScreen's preview handler - exactly where
    1.1.31's ⓘ Info defect lived, because a remote's OK reaches that handler
    before the focused button's action.

    uiautomator does not report Compose's input focus (it keeps naming the
    player surface), so the walk is proved by its effect instead: UP and DOWN
    are the two ways out of the picture, LEFT clamps at the row's first control
    - Play/Pause on a live channel - and OK there pauses the stream. The label
    is the evidence: a press that changes nothing has not reached the row.

    A live feed can die while the probe holds it paused. The player reports
    every feed tried, and the error card's "Back to channels" would take the
    resume OK and close the picture, so the gate reports 'dead' and judges no
    card: a dead feed is not the app failing to resume. Only the player's own
    exhausted-feed report counts - a resume that simply does nothing leaves
    the stream paused with no report, so that stays a failure.
    """
    def transport_state(wanted):
        """poll_ui check: the error card wins over the state asked for."""
        def check(texts, nodes):
            if stream_dead(texts):
                return "dead"
            return wanted if wanted in texts else None
        return check

    def dead_feed(texts, nodes):
        return "dead" if stream_dead(texts) else None

    for direction in ("KEYCODE_DPAD_UP", "KEYCODE_DPAD_DOWN"):
        key(direction)
        key("KEYCODE_DPAD_LEFT", 4)
        key("KEYCODE_DPAD_CENTER")
        outcome = poll_ui(transport_state("▶ Play"), 8, "the transport row")
        if not outcome:
            continue
        if outcome == "dead":
            return "dead"
        progress(f"remote focus reached Play/Pause via {direction}")
        # The pause can outlive the feed, and the error card's own button takes
        # the next OK. Look again before pressing it: on 2026-12-12 the card
        # appeared between the pause above and this OK, and the OK closed the
        # player instead of resuming it. Five seconds buys a second dump, so
        # one timed-out dump cannot send the OK out blind.
        if poll_ui(dead_feed, 5, "the paused stream"):
            return "dead"
        key("KEYCODE_DPAD_CENTER")  # resume; the walk continues from Pause
        outcome = poll_ui(transport_state("❚❚ Pause"), 8, "play resuming")
        if outcome == "dead":
            return "dead"
        if not outcome:
            diagnose("the stream did not resume after the focus probe")
            raise RuntimeError("the stream did not resume after the focus probe")
        return True
    return False


def first_visible_channel(texts, candidates):
    """The first candidate whose card title is visible on screen.

    The category rail is a LazyColumn: a category can exist in the library yet
    sit below the fold, especially as the published group list changes. Pick a
    channel card from what the viewer can actually see instead, so the player
    check does not fail on an off-screen rail row. A card title truncated with
    an ellipsis still counts as visible.
    """
    visible = set(texts)
    for channel in candidates:
        name = (channel.get("name") or "").strip()
        if not name:
            continue
        if any(text == name or (text.endswith("…") and name.startswith(text.rstrip("…")))
               for text in visible):
            return channel
    return None


def dock_closed(texts, nodes):
    """No docked panel on screen any more."""
    return None if side_card_marker(texts, nodes) else texts


def tap_tab(label):
    def find(texts, nodes):
        node = next((node for node in nodes if node.get("text") == label), None)
        return centre_of(node) if node is not None else None

    (x, y), _, _ = wait_for(find, f"the {label} tab")
    adb("shell", "input", "tap", str(x), str(y))
    time.sleep(1.5)


def press_back_until_dock_closed(context):
    """Close the docked panel with one Back, the key its own hint promises.

    The old second press, for the update popup stealing the key, could never
    happen: the popup is a dialog window that no longer appears over a playing
    channel (AppRoot), and nothing dismissed one between the press and the
    wait. One press lets the wait report a dock that ignores Back.
    """
    key("KEYCODE_BACK")
    wait_alive(dock_closed, f"the closed side player ({context})")


def browser_status(texts):
    """Any "<n> channels" header, not the bundled count.

    The app may have refreshed its library from the live feed while the player
    was up (the emulator has internet), and the newer count is just as much "the
    browser" as the baked one.
    """
    return any(re.search(r"\b\d+ channels\b", text) for text in texts)


def browser_back(texts, nodes):
    """The browser is back: a channel count, and no docked panel over it."""
    return browser_status(texts) and not side_card_marker(texts, nodes)


def picture_left(texts, nodes):
    """The big screen has given way to the dock or to the browser behind it."""
    return side_card_marker(texts, nodes) or browser_status(texts)


def tuck_picture_back(context):
    """Back must tuck the big screen on the first press - the gate never retries.

    1.1.31's player takes Back on its own key path (PlayerScreen), so a focused
    control cannot spend the press clearing its focus. The gate used to press
    again when the picture stayed up, which is exactly how a regression of that
    defect would pass: the second press was the one that worked. A press that
    leaves the picture up is a failure now, and says so.
    """
    key("KEYCODE_BACK")
    if poll_ui(picture_left, BACK_TUCK_SECONDS, f"the tuck after one Back ({context})"):
        return
    if not process_alive():
        diagnose(f"the app died on the Back that should have tucked the picture ({context})")
        raise RuntimeError("app process died on Back")
    _, nodes = require_ui(f"the picture still up after one Back ({context})")
    texts = texts_of(nodes)
    diagnose(f"one Back press left the picture up ({context}): the full-screen player "
             f"is still there {BACK_TUCK_SECONDS} seconds later, so the press did not "
             f"run the player's Back ladder. The gate does not press Back twice - the "
             f"second press is the one that worked when this shipped - so this is a "
             f"failure. Texts: {sorted(set(texts))[:40]}")
    raise RuntimeError("one Back press did not tuck the picture")


def exercise_channel_card(context):
    """Proves the ⓘ Info button and its ten seconds through real remote keys.

    1.1.31 fixed two defects on this card, and neither is visible to a tap: a
    remote's OK lands on the player's preview key handler before the focused
    button, so the key press recalled the card and the button's own toggle then
    hid it; and a recall that did not change infoVisible left the old deadline
    in place, so a card recalled late vanished at once. This presses the keys a
    viewer presses and watches the card through both.
    """
    # A stream that ran out of feeds pins the card to its error card on
    # purpose: there is no ten-second clock to judge, so a feed dying in the
    # middle of this check means the clock was never on trial.
    def skip(reason):
        progress(f"channel card check skipped ({context}): {reason}")

    def hidden(texts, nodes):
        return None if channel_card_marker(texts, nodes) else texts

    def hidden_or_dead(texts, nodes):
        return "dead" if stream_dead(texts) else hidden(texts, nodes)

    _, nodes = require_ui(f"the channel card on the big screen ({context})")
    texts = texts_of(nodes)
    if stream_dead(texts):
        skip("the stream is on its error card")
        return

    outcome = poll_ui(hidden_or_dead, CARD_HIDE_SECONDS + 8, "the card auto-hiding")
    if outcome == "dead":
        skip("the stream failed before the card hid")
        return
    if not outcome:
        diagnose(f"the channel card was still up {CARD_HIDE_SECONDS + 8} seconds after "
                 f"the channel opened ({context}). Texts: {sorted(set(texts))[:40]}")
        raise RuntimeError("the channel card never hid on its own")
    progress(f"channel card hid on its own ({context})")

    row = reach_transport_row()
    if row == "dead":
        skip("the stream died while the remote paused it")
        return
    if not row:
        diagnose(f"the remote's UP/DOWN walk never reached the transport row, so "
                 f"'{CARD_BUTTON}' could not be focused ({context}). "
                 f"Texts: {sorted(set(texts))[:40]}")
        raise RuntimeError(f"could not focus '{CARD_BUTTON}' with the remote")

    # The row reads Play/Pause, [VOD skips], ⓘ Info, Mute, [Audio]: one press
    # right of the control the probe just proved is the Info button.
    steps_right = 3 if any(text == "10s ↻" for text in texts) else 1
    key("KEYCODE_DPAD_RIGHT", steps_right)
    progress(f"'{CARD_BUTTON}' is focused ({steps_right} press(es) right of Pause); "
             f"pressing the remote's OK")

    # Every key press above recalled the card, so wait out most of its window
    # before the OK: on the 1.1.29 clock that press hides the card almost
    # immediately instead of giving it ten seconds more.
    time.sleep(CARD_HIDE_SECONDS - 2)
    _, nodes = require_ui(f"the player just before the OK ({context})")
    if stream_dead(texts_of(nodes)):
        # The feed died during the wait: the next OK would land on the error
        # card's buttons, not on ⓘ Info.
        skip("the stream failed before the OK press")
        return
    pressed_at = time.monotonic()
    key("KEYCODE_DPAD_CENTER")
    _, nodes = require_ui(f"the card after OK on '{CARD_BUTTON}' ({context})")
    after = texts_of(nodes)
    if not channel_card_marker(after, nodes):
        diagnose(f"OK on '{CARD_BUTTON}' did not show the channel card ({context}): the "
                 f"button toggled it off again")
        raise RuntimeError("the ⓘ Info button hid the channel card")
    if stream_dead(after):
        skip("the stream failed while the card was up")
        return
    if "▶ Play" in after or any(text.startswith("🔇") for text in after):
        # The OK paused or muted instead: the walk was one control off, and the
        # card below is up from the key press rather than from the button.
        diagnose(f"OK landed on another transport control, not '{CARD_BUTTON}' "
                 f"({context})")
        raise RuntimeError(f"OK did not reach '{CARD_BUTTON}'")
    recalled_at = time.monotonic()
    progress(f"'ⓘ Info' showed the card with the remote's OK ({context})")

    # The card must outlive the old clock: 1.1.29 hid it at once when a key
    # pressed near the end of its ten seconds recalled it. A frame that still
    # saw the card CARD_RESTART_MARGIN_SECONDS after the OK proves the restart,
    # and one uiautomator dump can take most of the ten seconds here, so that
    # frame is often proof by itself; ask again only when it came back too
    # quickly, and never convict the app on a frame that only finished after
    # the window had run out.
    if recalled_at - pressed_at < CARD_RESTART_MARGIN_SECONDS:
        time.sleep(CARD_RESTART_MARGIN_SECONDS)
        _, nodes = require_ui(f"the recalled card a few seconds later ({context})")
        later = texts_of(nodes)
        if stream_dead(later):
            skip("the stream failed inside the card's ten seconds")
            return
        gone_at = time.monotonic()
        if not channel_card_marker(later, nodes) and gone_at - pressed_at < CARD_HIDE_SECONDS:
            diagnose(f"the recalled channel card was gone {gone_at - pressed_at:.0f}s "
                     f"after the OK press ({context}): the recall did not restart its "
                     f"{CARD_HIDE_SECONDS} seconds")
            raise RuntimeError("the recalled channel card did not get its full ten seconds")
    screenshot("android-player-info.png")

    outcome = poll_ui(hidden_or_dead, CARD_HIDE_SECONDS + 8, "the recalled card hiding again")
    if outcome == "dead":
        skip("the stream failed before the card's ten seconds were up")
        return
    if not outcome:
        diagnose(f"the recalled channel card did not hide within {CARD_HIDE_SECONDS + 8} "
                 f"seconds of the OK press ({context})")
        raise RuntimeError("the recalled channel card never hid")
    progress(f"CARD PASS: ⓘ Info showed the card on the remote and it hid again "
             f"{CARD_HIDE_SECONDS} seconds later ({context})")


def exercise_player_transitions(meta, context):
    """Once the player is up: fallback walk, manual server hop, side player.

    The 1.0.8 player rebuilds its ExoPlayer on every server switch and keeps
    the same PlayerScreen alive across the big-screen/side-player flip, so
    this walks the whole chain and demands a living process after each hop.
    """
    # 1.1.2 opens a channel in the docked side player, so the walk starts there
    # and climbs to the big screen before coming back down.
    wait_alive(side_card_marker, f"the side player ({context})")
    progress(f"channel opened docked in the side player ({context})")

    # Let the stream machinery run: buffering, a dead feed walking the server
    # list (each hop rebuilds the player under the same view), the error
    # card. Whatever it does, the process must still be there at the end.
    def settled(texts, nodes):
        return stream_dead(texts) or next(
            (text for text in texts
             if "switching to server" in text
             or re.search(r"Server [2-9] of \d+", text)), None)

    outcome = poll_ui(settled, 90)
    if outcome:
        progress(f"player settled ({context}): '{outcome.strip()}'")
    else:
        # A feed that quietly plays (or buffers forever) never shows those
        # texts; that is fine as long as the app is alive.
        progress(f"player still working after the settle window ({context})")
    if not process_alive():
        diagnose(f"the app died while the player was up ({context})")
        raise RuntimeError("app process died with the player up")
    screenshot("android-side-player.png")

    # Manual server hop, when this channel has more than one server: the same
    # player-rebuild path the automatic fallback takes, on demand.
    try:
        _, nodes = require_ui(f"the manual server hop ({context})")
        if tap_text(nodes, lambda text: text == "Server ▶", "manual server hop"):
            time.sleep(6)
            if not process_alive():
                diagnose(f"the app died on a manual server hop ({context})")
                raise RuntimeError("app process died on a manual server hop")
            progress(f"manual server hop survived ({context})")
    except (subprocess.SubprocessError, ET.ParseError):
        pass

    # Grow the docked picture to the big screen: the same PlayerScreen and the
    # same ExoPlayer, so the stream must not restart.
    _, nodes = require_ui(f"the side player grow ({context})")
    tap_text(nodes, lambda text: text == "⤢ Big screen", "side player grow")
    wait_alive(big_screen_marker, f"the big screen ({context})")
    time.sleep(3)
    if not process_alive():
        diagnose(f"the app died growing the side player ({context})")
        raise RuntimeError("app process died growing the side player")
    screenshot("android-player.png")
    exercise_channel_card(context)
    progress(f"big screen composed ({context}); tucking it back")

    # Back tucks the big screen into the dock again, and Back in the dock closes
    # the panel and hands the browser back. The dock's own hint promises that;
    # with nothing listening for the key it used to leave the app instead.
    tuck_picture_back(context)

    _, nodes = require_ui(f"the picture after Back ({context})")
    if side_card_marker(texts_of(nodes), nodes):
        press_back_until_dock_closed(context)
        close_side_player()
        progress(f"side player closed on Back ({context})")
    else:
        progress(f"the picture closed straight to the browser on Back ({context})")

    wait_alive(browser_back, f"the browser after closing the player ({context})")
    if not process_alive():
        diagnose(f"the app died on the way back from the player ({context})")
        raise RuntimeError("app process died leaving the player")


def category_open_marker(texts, nodes):
    """A category is open in the pane: its 'back to all categories' chip."""
    return next((text for text in texts if text == "◀ All categories"), None)


def category_landing(texts, nodes):
    """The category landing page: the rail, with no category open beside it."""
    if category_open_marker(texts, nodes):
        return None
    return next((text for text in texts if text == "CATEGORIES"), None)


def exercise_browser_back(context):
    """One Back press clears the open category, from a focused channel card.

    The browser's Back is a BackHandler plus a key-path branch (HomeScreen), for
    the same reason as the player's: on Android TV a focused control can spend
    the press clearing its focus. Only a real key with a control focused reaches
    that branch, so this opens a category, walks the D-pad onto a card and
    presses Back once. It never presses twice - the second press is the one that
    worked while the defect shipped.

    uiautomator cannot report Compose focus, so the walk is proved by its
    effect: OK on the focused card opens it in the docked player, which is the
    only thing a card does. The dock is then closed with its own button, a tap
    that leaves the browser's focus alone, so the Back below is the only one
    after the card took it.
    """
    tap_tab("Channels")

    # The cold launch leaves "All channels" open, so this is usually a check.
    if not poll_ui(category_open_marker, BROWSER_KEY_SECONDS, f"the open category ({context})"):
        _, nodes = require_ui(f"the category landing page ({context})")
        if not tap_text(nodes, lambda text: text == "All channels", "All channels"):
            diagnose(f"the Channels tab showed neither an open category nor its 'All channels' "
                     f"row ({context}). Texts: {sorted(set(texts_of(nodes)))[:40]}")
            raise RuntimeError("could not select a category")
        wait_alive(category_open_marker, f"the opened category ({context})")

    # Tabs -> search -> the pane's two chips -> the grid. One extra stop covers a
    # walk that began a row higher; OK on the sort chip only cycles the sort, so
    # a first press that stopped short costs nothing.
    key("KEYCODE_DPAD_DOWN", 4)
    key("KEYCODE_DPAD_CENTER")
    if not poll_ui(side_card_marker, BROWSER_KEY_SECONDS, f"the card the walk focused ({context})"):
        key("KEYCODE_DPAD_DOWN")
        key("KEYCODE_DPAD_CENTER")
        if not poll_ui(side_card_marker, BROWSER_KEY_SECONDS,
                       f"the card the walk focused ({context})"):
            _, nodes = require_ui(f"the browser after the D-pad walk ({context})")
            diagnose(f"the remote's D-pad walk never opened a channel card ({context}), so the "
                     f"browser's Back could not be tried from a focused card. The dock's marker "
                     f"was never seen after OK. Texts: {sorted(set(texts_of(nodes)))[:40]}")
            raise RuntimeError("could not focus a channel card with the remote")
    progress(f"remote focus reached a channel card ({context})")

    # Leave the dock by its own button: a tap does not move Compose focus, so the
    # card keeps it and the Back below is the one a viewer's press makes.
    close_side_player()

    def open_category_in_browser(texts, nodes):
        return category_open_marker(texts, nodes) and browser_back(texts, nodes)

    wait_alive(open_category_in_browser,
               f"the open category on the browser after the dock ({context})")

    key("KEYCODE_BACK")
    if not poll_ui(category_landing, BROWSER_KEY_SECONDS,
                   f"the category clearing on one Back ({context})"):
        if not process_alive():
            diagnose(f"the app died on the Back that should have cleared the category ({context})")
            raise RuntimeError("app process died on Back")
        _, nodes = require_ui(f"the category still open after one Back ({context})")
        diagnose(f"one Back press left the category open ({context}): its '◀ All categories' "
                 f"chip is still on screen {BROWSER_KEY_SECONDS} seconds later, so the press "
                 f"did not run the browser's Back ladder. The gate does not press Back twice - "
                 f"the second press is the one that worked while this shipped. "
                 f"Texts: {sorted(set(texts_of(nodes)))[:40]}")
        raise RuntimeError("one Back press did not clear the category")
    progress(f"BROWSER BACK PASS: one Back press cleared the category from a focused card "
             f"({context})")


def check_player(meta, channels):
    """Opens a channel from the Channels tab and proves the player survives.

    This is the tap a viewer makes first and the one 1.0.8/1.0.8.1 crashed on
    while the stable gate only ever looked at the guide. Screenshots of the
    full player and the side player land in build-out/ for an eyeball check.
    The target channel carries backup feeds (same EPG id, several URLs) when
    the bundle has one, so the player's automatic server fallback - the path
    that rebuilds the player mid-screen - is exercised, not just first paint.
    """
    urls_by_id = {}
    for channel in channels:
        if channel.get("id") and channel.get("url"):
            urls_by_id.setdefault(channel["id"], set()).add(channel["url"])
    multi = [channel for channel in channels
             if len(urls_by_id.get(channel.get("id", ""), ())) > 1
             and 0 < len(channel.get("name", "")) <= 28]
    pool = multi + [channel for channel in channels if channel not in multi]

    tap_tab("Channels")

    target_channel = wait_alive(
        lambda texts, nodes: first_visible_channel(texts, pool),
        "a visible channel card",
    )[0]
    group = target_channel.get("group") or ""
    target = (target_channel.get("name") or "").strip()
    servers = len(urls_by_id.get(target_channel.get("id", ""), ()))
    progress(f"player check: category '{group}', channel '{target}' "
             f"({servers} feed(s) under its EPG id)")

    def card(texts, nodes):
        node = next((node for node in nodes
                     if node.get("text", "") == target
                     or (node.get("text", "") and target.startswith(node.get("text", "").rstrip("…")))),
                    None)
        return centre_of(node) if node is not None else None

    (x, y), _, _ = wait_alive(card, f"the '{target}' channel card")
    adb("shell", "input", "tap", str(x), str(y))

    exercise_player_transitions(meta, f"channel '{target}'")
    progress(f"PLAYER PASS: '{target}' opened, survived the stream machinery, "
             "the server hops and both side-player flips")


def check_live_event(meta, channels):
    """Opens a game from the Live Events tab - the other tap-to-watch path.

    A game's card hands the player its whole server list, so this is the
    multi-server path with the largest lists in the app. Bundles with no
    games in them skip quietly.
    """
    tap_tab("Live Events")

    def pill(texts, nodes):
        node = next((node for node in nodes
                     if node.get("text", "") in ("LIVE", "CHECKING", "NO SIGNAL")), None)
        return centre_of(node) if node is not None else None

    centre = poll_ui(pill, 45)
    if not centre:
        progress("no live games in this bundle; skipping the Live Events player check")
        return
    x, y = centre
    progress("tapping the first live event card")
    adb("shell", "input", "tap", str(x), str(y))

    exercise_player_transitions(meta, "live event")
    progress("LIVE EVENT PASS: a game opened and survived the same chain")


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Install and smoke-test the PremiumTV debug APK on a connected emulator.")
    parser.add_argument(
        "--force-null-root",
        action="store_true",
        help="treat every uiautomator dump as a null root to exercise the infrastructure fallback",
    )
    return parser.parse_args(argv)


def configure(args):
    """Arms run-wide switches before any device work starts."""
    global _force_null_root
    _force_null_root = args.force_null_root
    if _force_null_root:
        progress("FORCED NULL ROOT: every uiautomator dump will fail as an infrastructure fault")


def main(argv=None):
    configure(parse_args(argv))
    bundle = ROOT / "android/app/src/main/assets/bundle"
    meta = json.loads((bundle / "meta.json").read_text())
    channels = [json.loads(row) for row in (bundle / "channels.jsonl").read_text().splitlines() if row]
    names = {channel["name"] for channel in channels}
    progress(f"bundled library: {meta['channel_count']} channels, {len(names)} names, version {meta['version']}, "
             f"preview features {meta.get('preview_features') or []}")
    adb("install", "-r", str(ROOT / "android/app/build/outputs/apk/debug/app-debug.apk"),
        timeout=INSTALL_TIMEOUT_SECONDS)
    for attempt in range(2):
        adb("shell", "am", "force-stop", PACKAGE)
        if attempt == 0:
            adb("shell", "pm", "clear", PACKAGE)
        adb("shell", "am", "start", "-W", "-n", f"{PACKAGE}/com.premiumtv.app.MainActivity",
            timeout=LAUNCH_TIMEOUT_SECONDS)
        deadline = time.monotonic() + UI_DEADLINE_SECONDS
        last_dump = ""
        last_error = ""
        ui_failure_since = None
        label = f"the {'cold-launch' if attempt == 0 else 'relaunch'} channel UI"
        opened_category = False
        while time.monotonic() < deadline:
            try:
                last_dump, nodes = dump_ui()
                ui_failure_since = None
                texts = {node.get("text", "") for node in nodes}
                if "Welcome to PremiumTV" in texts:
                    tap_text(nodes, lambda text: text == "Skip", "optional setup")
                    time.sleep(1)
                    continue
                if dismiss_update_notice(texts, nodes):
                    continue
                if answer_local_prompt(texts, nodes):
                    continue
                count = any(re.search(rf"\b{meta['channel_count']} channels\b", value) for value in texts)
                if count and not opened_category:
                    opened_category = tap_text(nodes, lambda text: text == "All channels", "category picker")
                    if opened_category:
                        time.sleep(1)
                        continue
                named = [value for value in texts for name in names if name and name in value]
                if count and named:
                    progress(f"APK SMOKE PASS ({'cold launch' if attempt == 0 else 'relaunch'}): "
                             f"{meta['channel_count']} channels and visible channel cards")
                    try:
                        check_guide(meta, names)
                        check_player(meta, channels)
                        check_live_event(meta, channels)
                        exercise_browser_back("the Channels tab")
                    except Exception as error:  # noqa: BLE001 - always leave a diagnosable log
                        import traceback
                        # A gate failure writes a fresh smoke-log via diagnose();
                        # the committed file from older runs must not mask it, so
                        # only skip when this run already wrote one (mtime check
                        # via the progress file's own trail is overkill - the log
                        # existing AND the failure coming from wait_alive means
                        # diagnose() has just run). A UI-automation failure is
                        # infrastructure: diagnose() must not overwrite its
                        # screenshot-backed report with an app-crash verdict.
                        if needs_diagnose(error):
                            diagnose(f"Guide/player check crashed: {type(error).__name__}: {error}\n"
                                     f"{traceback.format_exc()}", last_dump)
                        raise
                    return
                last_error = f"channel count seen: {count}; visible channel names: {named[:3]}; texts: {sorted(texts)[:12]}"
            except UiAutomationUnavailable as error:
                if ui_failure_since is None:
                    ui_failure_since = time.monotonic()
                last_error = f"UI automation unavailable: {error}"
                if time.monotonic() - ui_failure_since >= UI_AUTOMATION_GRACE_SECONDS:
                    fail_ui_automation(label, last_error, last_dump)
            except (subprocess.SubprocessError, ET.ParseError) as error:
                # A dump that did not finish is not evidence of a broken app.
                last_error = f"{type(error).__name__}: {error}"
            time.sleep(2)
        if ui_failure_since is not None:
            fail_ui_automation(label, last_error, last_dump)
        diagnose(f"APK did not show bundled channels within {UI_DEADLINE_SECONDS} seconds "
                 f"(attempt {'cold launch' if attempt == 0 else 'relaunch'}). Last check: {last_error}",
                 last_dump)
        raise RuntimeError("APK did not show bundled channels in time")


if __name__ == "__main__":
    try:
        main()
    except UiAutomationUnavailable as error:
        # Direct dump call sites should go through require_ui(), but keep this
        # safety net so no null root can exit without its screenshot report.
        if not _infrastructure_reported:
            try:
                fail_ui_automation("the smoke run", str(error))
            except UiAutomationUnavailable:
                pass
        print(f"SMOKE INFRASTRUCTURE FAILURE (exit {INFRASTRUCTURE_EXIT_CODE}): {error}",
              file=sys.stderr)
        sys.exit(INFRASTRUCTURE_EXIT_CODE)
