"""Live-TV backup embed channels (order of 2026-12-23).

The rule lives in playlists/vod/EMBEDS.md: an embed is allowed for a live
channel that has no working direct stream, or as a fallback beside one. This
file covers the data contract, the checker that probes the page instead of an
m3u8, the site payload, the web build's merge, the player's stream-first
branch, Android's refusal to read the file, and the report intake treating an
embed like any other feed.
"""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import link_check  # noqa: E402
import report_intake  # noqa: E402
import build_site_data  # noqa: E402


def embed_file() -> dict:
    return json.loads((ROOT / "playlists" / "embed-channels.json").read_text(encoding="utf-8"))


class EmbedDataTests(unittest.TestCase):
    def test_the_file_has_the_ordered_shape(self):
        data = embed_file()
        self.assertEqual(1, data["schema"])
        channels = data["channels"]
        self.assertGreaterEqual(len(channels), 3)
        for entry in channels:
            with self.subTest(entry=entry.get("id")):
                self.assertTrue(entry["name"])
                self.assertTrue(entry["embed"].startswith("https://"))
                self.assertEqual("iframe", entry["embed_kind"])
                self.assertTrue(entry["provider"])
                self.assertTrue(entry["group"])
                self.assertTrue(entry.get("id"))
                self.assertTrue(entry.get("logo") is None
                                or isinstance(entry.get("logo"), str))
                self.assertTrue(entry.get("backup_for") is None
                                or isinstance(entry["backup_for"], str))
        ids = {e["id"] for e in channels}
        self.assertIn("NFLREDZONE", ids)
        # NFL RedZone has no published feed at all, so it stands alone.
        redzone = next(e for e in channels if e["id"] == "NFLREDZONE")
        self.assertIsNone(redzone["backup_for"])
        # The source catalogue's mislabel never renders: the backup targets
        # the direct channel by its published name.
        nfl = next(e for e in channels if e["id"] == "NFLNETWORK")
        self.assertEqual("NFL Network", nfl["backup_for"])

    def test_embed_candidates_stay_out_of_the_playlists(self):
        published = (ROOT / "playlists" / "PremiumTV.m3u").read_text(encoding="utf-8",
                                                                    errors="replace")
        for entry in embed_file()["channels"]:
            self.assertNotIn(entry["embed"], published,
                             "embed pages must never enter a published playlist")
        sources = (ROOT / "sources.json").read_text(encoding="utf-8")
        self.assertNotIn("livelive24", sources,
                         "the scraper handles streams only; embed pages are "
                         "not a source")


class EmbedCheckTests(unittest.TestCase):
    def test_frame_denial_reads_the_headers(self):
        self.assertEqual("", link_check._frame_denial({}))
        self.assertIn("sameorigin",
                      link_check._frame_denial({"X-Frame-Options": "SAMEORIGIN"}))
        self.assertIn("deny", link_check._frame_denial({"X-Frame-Options": "DENY"}))
        self.assertIn("frame-ancestors",
                      link_check._frame_denial(
                          {"Content-Security-Policy": "frame-ancestors 'self'"}))
        self.assertEqual("",
                         link_check._frame_denial(
                             {"Content-Security-Policy": "frame-ancestors https:"}))
        self.assertEqual("",
                         link_check._frame_denial(
                             {"Content-Security-Policy": "default-src 'self'; frame-ancestors *"}))

    def _result(self, ok, status, body=b"", headers=None, error="", ctype="text/html"):
        return {"ok": ok, "status": status, "content_type": ctype, "body": body,
                "bytes": len(body), "elapsed": 0.1, "error": error, "url": "x",
                "headers": headers or {}}

    def test_working_embed_page(self):
        page = b'<html><iframe id="player" src="https://wideiptv.top/player/x"></iframe></html>'
        with mock.patch.object(link_check, "fetch",
                               return_value=self._result(True, 200, page)):
            result = link_check.verify_embed("NFL RedZone USA",
                                             "https://livelive24.com/live24tv.html?id=NFLREDZONE",
                                             "Sports", 5, 0)
        self.assertEqual("embed-working", result["status"])
        self.assertTrue(result["frameable"])

    def test_framing_refusal_is_blocked_not_working(self):
        page = b'<html><iframe id="player"></iframe></html>'
        with mock.patch.object(link_check, "fetch",
                               return_value=self._result(
                                   True, 200, page,
                                   headers={"X-Frame-Options": "SAMEORIGIN"})):
            result = link_check.verify_embed("X", "https://example.test/e", "Sports", 5, 0)
        self.assertEqual("embed-blocked", result["status"])
        self.assertFalse(result["frameable"])
        self.assertIn("framing refused", result["reason"])

    def test_page_without_a_player_is_offline(self):
        with mock.patch.object(link_check, "fetch",
                               return_value=self._result(True, 200, b"<html>maintenance</html>")):
            result = link_check.verify_embed("X", "https://example.test/e", "Sports", 5, 0)
        self.assertEqual("embed-offline", result["status"])

    def test_http_status_maps_into_the_embed_family(self):
        with mock.patch.object(link_check, "fetch",
                               return_value=self._result(False, 404, error="HTTP 404")):
            result = link_check.verify_embed("X", "https://example.test/e", "Sports", 5, 0)
        self.assertEqual("embed-offline", result["status"])
        with mock.patch.object(link_check, "fetch",
                               return_value=self._result(False, 403, error="HTTP 403")):
            result = link_check.verify_embed("X", "https://example.test/e", "Sports", 5, 0)
        self.assertEqual("embed-blocked", result["status"])
        with mock.patch.object(link_check, "fetch",
                               return_value=self._result(False, 0, error="timeout")):
            result = link_check.verify_embed("X", "https://example.test/e", "Sports", 5, 1)
        self.assertEqual("embed-unreachable", result["status"])

    def test_embed_statuses_never_reach_the_patchers(self):
        # Embed pages are not in any playlist, and the status family stays
        # outside DEAD_STATUSES so no future patch path could treat one as a
        # removable stream.
        for status in ("embed-working", "embed-offline", "embed-unreachable",
                       "embed-blocked", "embed-invalid"):
            self.assertNotIn(status, link_check.DEAD_STATUSES)

    def test_load_embed_targets_reads_the_repo_file(self):
        targets = link_check.load_embed_targets()
        self.assertEqual(4, len(targets))
        self.assertEqual("NFL RedZone USA", targets[0]["name"])
        self.assertIsNone(targets[0]["backup_for"])
        self.assertEqual("Sky Sports Action",
                         next(t for t in targets if t["id"] == "skysportsaction")["name"])


class SitePayloadTests(unittest.TestCase):
    def test_payload_places_the_embed_next_to_its_channel(self):
        rows = build_site_data.build_embed_channels()
        by_id = {row["id"]: row for row in rows}
        self.assertEqual("NFL Network", by_id["NFLNETWORK"]["backs_up"])
        self.assertEqual("CBS Sports Network", by_id["CBSSPORTSNETWORK"]["backs_up"])
        self.assertIsNone(by_id["NFLREDZONE"]["backs_up"])


class WebBuildTests(unittest.TestCase):
    def test_build_merges_embeds_and_bundle_never_does(self):
        web_build = (ROOT / "web" / "tools" / "build.py").read_text(encoding="utf-8")
        self.assertIn("load_embed_channels", web_build)
        self.assertIn('entry["embed"]', web_build)
        bundle = (ROOT / "android" / "tools" / "build_bundle.py").read_text(encoding="utf-8")
        self.assertNotIn("embed-channels", bundle,
                         "Android cannot iframe; the bundle must never read the file")

    def test_the_player_tries_the_stream_before_the_embed(self):
        app = (ROOT / "web" / "src" / "app.js").read_text(encoding="utf-8")
        # Embed only when there is no direct stream to try...
        self.assertIn("source.url === source.embed", app)
        # ...and the fallback mounts after every server failed, without
        # hiding a channel whose embed still plays.
        self.assertIn("Every direct server failed", app)
        self.assertIn("not be hidden from the grid", app)
        # The transport, "Open original" and the report url follow the
        # surface actually on screen.
        self.assertIn("embedActive", app)
        self.assertIn("embedded = embedActive", app)

    def test_the_csp_frame_src_is_verified_not_widened(self):
        html = (ROOT / "web" / "src" / "index.html").read_text(encoding="utf-8")
        self.assertIn("frame-src 'self' https:", html)
        self.assertNotIn("frame-src *", html)


class IntakeTests(unittest.TestCase):
    def test_embed_feeds_join_by_name_and_by_the_channel_they_back_up(self):
        targets = link_check.load_embed_targets()
        standalone = report_intake.embed_feeds("NFL RedZone", targets)
        self.assertEqual(1, len(standalone))
        self.assertEqual("embed", standalone[0].source)
        backup = report_intake.embed_feeds("NFL Network", targets)
        self.assertEqual(1, len(backup))
        self.assertTrue(backup[0].url.endswith("id=NFLNETWORK"))
        self.assertEqual([], report_intake.embed_feeds("Nickelodeon", targets))

    def test_an_embed_working_page_resolves_a_report(self):
        report = {"channel": "NFL RedZone", "url": "https://livelive24.com/live24tv.html?id=NFLREDZONE",
                  "error": "will not play"}
        feed = report_intake.embed_feeds("NFL RedZone", link_check.load_embed_targets())[0]

        def probe(channel):
            return {"status": "embed-working", "reason": ""}

        outcome = report_intake.evaluate(report, [feed], probe)
        self.assertTrue(outcome["resolved"])

    def test_a_dead_embed_leaves_the_report_open(self):
        report = {"channel": "NFL RedZone", "url": "https://livelive24.com/live24tv.html?id=NFLREDZONE",
                  "error": "will not play"}
        feed = report_intake.embed_feeds("NFL RedZone", link_check.load_embed_targets())[0]

        def probe(channel):
            return {"status": "embed-offline", "reason": "HTTP 404"}

        outcome = report_intake.evaluate(report, [feed], probe)
        self.assertFalse(outcome["resolved"])


if __name__ == "__main__":
    unittest.main()
