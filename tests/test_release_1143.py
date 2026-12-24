"""Release 1.1.43: live events ship, empty tab fails, category order pinned.

Three regressions are pinned here:

1. A bundled ``live-schedule.json`` with zero fixtures must fail, and a Live
   Events tab that renders zero rows while fixtures exist must fail. 1.1.40 and
   1.1.42 were both cut from a tree whose schedule document was empty, so the
   tab shipped blank.
2. A fixture the publish gate refused is listed as ``offline`` (no streams, not
   clickable) instead of being dropped from the tab.
3. The sidebar is All Channels, Recently Watched, then A-Z, and a
   "<Category> Backups" playlist is folded into its parent.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEDULE = REPO_ROOT / "playlists" / "live-schedule.json"
PLAYLIST = REPO_ROOT / "playlists" / "live" / "USA.m3u"
LIVE_JS = REPO_ROOT / "macos" / "app" / "src" / "renderer" / "live-events.js"
CATEGORY_JS = REPO_ROOT / "macos" / "app" / "src" / "renderer" / "category-order.js"
MACOS_APP = REPO_ROOT / "macos" / "app" / "src" / "renderer" / "app.js"
WEB_APP = REPO_ROOT / "web" / "src" / "app.js"
KOTLIN_ORDER = REPO_ROOT / "android" / "app" / "src" / "main" / "kotlin" / "com" / "premiumtv" / "app" / "ui" / "CategoryOrder.kt"
KOTLIN_LIVE = REPO_ROOT / "android" / "app" / "src" / "main" / "kotlin" / "com" / "premiumtv" / "app" / "ui" / "LiveEvents.kt"

sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(REPO_ROOT / "android" / "tools"))
import build_bundle  # noqa: E402
import build_live_schedule  # noqa: E402


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def schedule_games() -> list[dict]:
    return json.loads(read(SCHEDULE)).get("games") or []


def node(source: str) -> dict:
    """Run one snippet against a shared helper, returning its JSON answer."""
    node_bin = shutil.which("node")
    if not node_bin:
        raise unittest.SkipTest("node is not installed")
    script = (
        "global.window = global;\n"
        f"require({json.dumps(str(LIVE_JS))});\n"
        f"require({json.dumps(str(CATEGORY_JS))});\n"
        f"{source}\n"
    )
    # A whole playlist in one -e argument overflows the kernel's argv limit,
    # so the snippet goes in a file.
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "probe.cjs"
        path.write_text(script, encoding="utf-8")
        result = subprocess.run(
            [node_bin, str(path)], capture_output=True, text=True, timeout=60,
        )
    if result.returncode != 0:
        raise AssertionError(result.stderr or result.stdout)
    return json.loads(result.stdout.strip().splitlines()[-1])


def playlist_channels() -> list[dict]:
    """The published live-event entries, in the app's channel shape."""
    channels = []
    pending = None
    for line in read(PLAYLIST).splitlines():
        if line.startswith("#EXTINF"):
            attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', line))
            pending = {
                "id": attrs.get("tvg-id", ""),
                "name": line.rsplit(",", 1)[-1],
                "group": attrs.get("group-title", "Other"),
            }
        elif line.startswith("http") and pending:
            pending["url"] = line.strip()
            channels.append(pending)
            pending = None
    return channels


class BundledLiveEventsTests(unittest.TestCase):
    def test_main_publishes_the_shipped_fixtures(self):
        games = schedule_games()
        self.assertGreater(len(games), 0, "main's live-schedule.json has zero fixtures")
        offline = [game for game in games if game.get("offline")]
        self.assertTrue(offline, "the gate's refused fixtures must stay listed as offline")
        for game in offline:
            self.assertFalse(game.get("offline") and game.get("kickoff_utc"))

    def test_the_generated_bundle_carries_at_least_one_fixture(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "bundle"
            build_bundle.build(
                str(PLAYLIST), str(REPO_ROOT / "EPG" / "USA.xml"),
                str(REPO_ROOT / "categories" / "index.json"), str(out),
                build_bundle.DEFAULT_VERSION,
            )
            bundled = json.loads(read(out / "live-schedule.json"))
            bundled_games = bundled.get("games") or []
            self.assertGreater(
                len(bundled_games), 0,
                "the bundled live-schedule.json has 0 fixtures: the tab ships empty",
            )
            self.assertEqual(len(bundled_games), len(schedule_games()))
            # The apps read the same extras from meta.json.
            meta = json.loads(read(out / "meta.json"))
            self.assertGreater(len((meta.get("live_schedule") or {}).get("games") or []), 0)

    def test_the_tab_renders_rows_while_fixtures_exist(self):
        channels = playlist_channels()
        events = node(
            f"const channels = {json.dumps(channels)};\n"
            f"const doc = {json.dumps(json.loads(read(SCHEDULE)))};\n"
            "const events = PremiumLive.buildSchedule(channels, doc);\n"
            "const sections = PremiumLive.eventSections(events, Date.now());\n"
            "console.log(JSON.stringify({events: events.length, "
            "sections: sections.map(s => ({title: s.title, rows: s.events.length})), "
            "offline: events.filter(e => e.offline).length}));\n"
        )
        self.assertGreater(events["events"], 0, "the Live Events tab renders 0 rows")
        self.assertGreater(sum(section["rows"] for section in events["sections"]), 0)
        if schedule_games():
            self.assertGreater(events["events"], 0)
        self.assertGreater(events["offline"], 0)
        titles = [section["title"] for section in events["sections"]]
        self.assertEqual(titles[:1], ["Live Now"])

    def test_a_refused_fixture_is_listed_and_not_clickable(self):
        answer = node(
            "const doc = " + json.dumps(json.loads(read(SCHEDULE))) + ";\n"
            "const events = PremiumLive.buildSchedule([], doc);\n"
            "console.log(JSON.stringify(events.map(e => ({title: e.title, "
            "offline: e.offline, servers: e.servers.length}))));\n"
        )
        self.assertTrue(answer, "refused fixtures disappeared from the tab")
        for event in answer:
            self.assertTrue(event["offline"])
            self.assertEqual(event["servers"], 0)

    def test_ended_games_are_hidden_and_upcoming_keep_their_kickoff(self):
        answer = node(
            "const now = 1_800_000_000_000;\n"
            "const events = ["
            "{sport:'Soccer',title:'Old vs Game',key:'a',servers:[{url:'u'}],kickoffMs: now - 5*3600*1000},"
            "{sport:'Soccer',title:'Next vs Game',key:'b',servers:[{url:'v'}],kickoffMs: now + 3600*1000},"
            "{sport:'Soccer',title:'Now vs Game',key:'c',servers:[{url:'w'}],kickoffMs: null}];\n"
            "const sections = PremiumLive.eventSections(events, now);\n"
            "console.log(JSON.stringify(sections.map(s => [s.title, s.events.map(e => e.key)])));\n"
        )
        self.assertEqual(
            answer,
            [["Live Now", ["c"]], ["Upcoming", ["b"]]],
            "Live Now, then Upcoming by kickoff; ended games hidden",
        )

    def test_every_platform_marks_an_offline_fixture(self):
        for path in (LIVE_JS, KOTLIN_LIVE):
            text = read(path)
            self.assertIn("offline", text.lower(), f"{path} drops offline fixtures")
            self.assertIn("EVENT_WINDOW", text, f"{path} has no ended-game window")
        self.assertIn("Stream offline", read(MACOS_APP))
        self.assertIn("STREAM OFFLINE", read(WEB_APP))
        self.assertIn("Stream offline", read(REPO_ROOT / "android/app/src/main/kotlin/com/premiumtv/app/ui/HomeScreen.kt"))


class CategoryOrderTests(unittest.TestCase):
    def test_sidebar_is_all_then_recent_then_az(self):
        answer = node(
            "const groups = [{name:'Sports',count:1},{name:'kids',count:2},"
            "{name:'Sports Backups',count:3},{name:'Documentary',count:4},"
            "{name:'A&E Networks Backups',count:5},{name:'A&E Networks',count:6},"
            "{name:'comedy',count:7}];\n"
            "console.log(JSON.stringify({"
            "sidebar: PremiumCategories.sidebarGroups(groups).map(g => g.name),"
            "backupGroup: PremiumCategories.isBackupGroup('Sports Backups'),"
            "parent: PremiumCategories.parentCategory('Sports Backups'),"
            "label: PremiumCategories.serverLabel(0,2),"
            "filtered: PremiumCategories.primaryChannels(["
            "{name:'ACC Digital Network',group:'Sports'},"
            "{name:'ACC Digital Network (Backup 1)',group:'Sports Backups'},"
            "{name:'ACC Network (Backup 2)',group:'Sports'}]).map(c => c.name)"
            "}));\n"
        )
        self.assertEqual(
            answer["sidebar"],
            ["A&E Networks", "comedy", "Documentary", "kids", "Sports"],
            "categories must be A-Z case-insensitively, with Backups folded away",
        )
        self.assertTrue(answer["backupGroup"])
        self.assertEqual(answer["parent"], "Sports")
        self.assertEqual(answer["label"], "Server 1/2")
        self.assertEqual(
            answer["filtered"], ["ACC Digital Network"],
            "backup feeds must not be browsable rows",
        )

    def test_all_three_clients_use_the_same_order(self):
        for path in (MACOS_APP, WEB_APP):
            text = read(path)
            self.assertIn("sidebarGroups", text, f"{path} does not fold backups")
            self.assertIn("primaryChannels", text, f"{path} still lists backup rows")
        kotlin = read(KOTLIN_ORDER)
        self.assertIn("fun sidebarGroups", kotlin)
        self.assertIn("fun primaryChannels", kotlin)
        self.assertIn("fun isBackupGroup", kotlin)
        self.assertIn("sidebarGroups(groups)", read(REPO_ROOT / "android/app/src/main/kotlin/com/premiumtv/app/ui/Sorting.kt"))
        self.assertIn("Recently watched", read(MACOS_APP))
        self.assertIn("Recently Watched", read(WEB_APP))

    def test_the_web_build_ships_the_category_helper(self):
        from web.tools.build import SHARED  # noqa: E402

        self.assertIn("category-order.js", SHARED)


if __name__ == "__main__":
    unittest.main()
