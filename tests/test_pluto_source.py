"""Offline tests for scripts/pluto.py, the pluto-us importer.

The source used to read a third-party M3U whose stitcher URLs carried a 24-hour
JWT and a weekly refresh, so 0 of 458 links verified for eight runs. The
importer now reads Pluto's own lineup API and builds each URL at fetch time.
These tests pin the URL shape (device query present, no JWT), the channel
mapping (Pluto ids, categories, logos), the skip rules, the end-to-end probe,
and that the scraper actually consumes a ``type: "pluto"`` source.
"""

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import pluto  # noqa: E402
import scraper  # noqa: E402

CHANNEL_ID = "656535fc2c46f30008870fae"
STITCHER = (
    "https://cfd-v4-service-channel-stitcher-use1-1.prd.pluto.tv/stitch/hls/"
    f"channel/{CHANNEL_ID}/master.m3u8"
    "?advertisingId=&appName=&appVersion=unknown&deviceLat=38.8900"
    "&deviceLon=-77.3200&deviceModel=&deviceType=&jwt=eyJhbGciOiJIUzI1NiJ9.payload.sig"
    "&marketingRegion=US&sid=&userId="
)


def channel(**overrides) -> dict:
    entry = {
        "_id": CHANNEL_ID,
        "name": "BBC Earth",
        "category": "Animals + Nature",
        "visibility": "everyone",
        "plutoOfficeOnly": False,
        "isStitched": True,
        "logo": {"path": f"https://images.pluto.tv/channels/{CHANNEL_ID}/logo.png"},
        "stitched": {"urls": [{"type": "hls", "url": STITCHER}]},
    }
    entry.update(overrides)
    return entry


def lineup(*entries) -> str:
    return json.dumps(list(entries))


class UrlTest(unittest.TestCase):
    def test_the_device_query_is_added_and_the_jwt_is_dropped(self):
        url = pluto.pluto_stream_url(STITCHER)
        query = dict(
            pair.split("=", 1) for pair in url.split("?", 1)[1].split("&") if "=" in pair
        )
        for key, value in pluto.PLUTO_DEVICE.items():
            self.assertEqual(query[key], value, key)
        self.assertNotIn("jwt", query)
        # The API's own geo and market values are kept, not overwritten.
        self.assertEqual(query["deviceLat"], "38.8900")
        self.assertEqual(query["deviceLon"], "-77.3200")
        self.assertEqual(query["marketingRegion"], "US")
        self.assertTrue(url.startswith("https://cfd-v4-service-channel-stitcher-use1-1.prd.pluto.tv/"))

    def test_a_custom_device_still_drops_a_stale_value(self):
        url = pluto.pluto_stream_url(
            f"https://example.test/master.m3u8?deviceModel=old&jwt=abc",
            {"deviceModel": "web"},
        )
        self.assertIn("deviceModel=web", url)
        self.assertNotIn("deviceModel=old", url)
        self.assertNotIn("jwt=", url)


class LineupTest(unittest.TestCase):
    def test_channels_carry_pluto_ids_categories_and_logos(self):
        result = pluto.parse_lineup(lineup(channel()))
        self.assertEqual(result["total"], 1)
        self.assertEqual(result["skipped"], {})
        [item] = result["channels"]
        self.assertEqual(item["name"], "BBC Earth")
        self.assertEqual(item["attrs"]["tvg-id"], CHANNEL_ID)
        self.assertEqual(item["attrs"]["tvg-name"], "BBC Earth")
        self.assertEqual(item["attrs"]["group-title"], "Animals + Nature")
        self.assertTrue(item["attrs"]["tvg-logo"].endswith("/logo.png"))
        self.assertNotIn("jwt=", item["url"])
        self.assertIn("deviceModel=web", item["url"])

    def test_unusable_entries_are_counted_by_reason(self):
        result = pluto.parse_lineup(lineup(
            channel(),
            channel(_id="a", name="Office", plutoOfficeOnly=True),
            channel(_id="b", name="Hidden", visibility="internal"),
            channel(_id="c", name="No streams", stitched={"urls": []}),
            channel(_id="d", name=""),
        ))
        self.assertEqual(len(result["channels"]), 1)
        self.assertEqual(result["skipped"].get("office only"), 1)
        self.assertEqual(result["skipped"].get("visibility internal"), 1)
        self.assertEqual(result["skipped"].get("no public HLS URL"), 2)

    def test_duplicate_stream_urls_are_counted_once(self):
        result = pluto.parse_lineup(lineup(channel(), channel(_id="other")))
        self.assertEqual(len(result["channels"]), 1)
        self.assertEqual(result["skipped"].get("duplicate URL"), 1)

    def test_a_non_array_payload_is_refused_with_a_clear_message(self):
        with self.assertRaises(ValueError) as caught:
            pluto.parse_lineup('{"channels": []}')
        self.assertIn("JSON array", str(caught.exception))
        with self.assertRaises(ValueError):
            pluto.parse_lineup("<html>not json</html>")

    def test_a_missing_category_or_logo_is_not_an_error(self):
        [item] = pluto.parse_lineup(lineup(channel(category="", logo={})))["channels"]
        self.assertNotIn("group-title", item["attrs"])
        self.assertNotIn("tvg-logo", item["attrs"])


class ProbeTest(unittest.TestCase):
    MASTER = b"#EXTM3U\n#EXT-X-STREAM-INF:BANDWIDTH=1042180\n1042180/playlist.m3u8?sid=x\n"
    VARIANT = b"#EXTM3U\n#EXTINF:6.0,\nseg-1.ts\n"
    SEGMENT = b"\x47" * 4096

    def fake_fetch(self, responses):
        def fetch(url, timeout=20.0):
            for marker, answer in responses.items():
                if marker in url:
                    return answer
            return 404, b"not found"
        return fetch

    def test_a_channel_passes_only_when_master_variant_and_segment_answer(self):
        responses = {
            "api.pluto.tv": (200, lineup(channel()).encode()),
            "/master.m3u8": (200, self.MASTER),
            "/1042180/playlist.m3u8": (200, self.VARIANT),
            "seg-1.ts": (200, self.SEGMENT),
        }
        buffer = io.StringIO()
        with patch.object(pluto, "fetch_url", side_effect=self.fake_fetch(responses)), \
                redirect_stdout(buffer):
            self.assertEqual(pluto.probe(1), 0)
        self.assertIn("1 of 1 sampled channels play end to end", buffer.getvalue())

    def test_a_dead_segment_fails_the_probe_even_when_the_master_answers(self):
        responses = {
            "api.pluto.tv": (200, lineup(channel()).encode()),
            "/master.m3u8": (200, self.MASTER),
            "/1042180/playlist.m3u8": (200, self.VARIANT),
            "seg-1.ts": (404, b""),
        }
        buffer = io.StringIO()
        with patch.object(pluto, "fetch_url", side_effect=self.fake_fetch(responses)), \
                redirect_stdout(buffer):
            self.assertEqual(pluto.probe(1), 1)
        self.assertIn("FAIL", buffer.getvalue())

    def test_an_unreachable_api_fails_the_probe(self):
        with patch.object(pluto, "fetch_url", return_value=(503, b"down")), \
                redirect_stdout(io.StringIO()):
            self.assertEqual(pluto.probe(3), 1)

    def test_relative_variant_urls_are_resolved_against_the_master(self):
        master = "https://example.test/channel/abc/master.m3u8?sid=x"
        self.assertEqual(pluto.first_uri(self.MASTER, master),
                         "https://example.test/channel/abc/1042180/playlist.m3u8?sid=x")
        self.assertEqual(pluto.first_uri(b"#EXTM3U\n", master), "")


class ScraperWiringTest(unittest.TestCase):
    def test_the_source_type_is_known(self):
        self.assertIn("pluto", scraper.SOURCE_TYPES)

    def test_pluto_us_is_enabled_and_points_at_the_api(self):
        config = json.loads((REPO / "sources.json").read_text(encoding="utf-8"))
        source = {item["name"]: item for item in config["sources"]}["pluto-us"]
        self.assertTrue(source["enabled"])
        self.assertEqual(source["type"], "pluto")
        self.assertEqual(source["url"], "https://api.pluto.tv/v2/channels")
        # A JSON lineup is not a GitHub file: no mirrors, no stale M3U address.
        self.assertNotIn("github", source)
        self.assertNotIn("mirrors", source)
        self.assertNotIn("disabled_reason", source)
        # The old 0/458 runs measured the JWT-carrying M3U, so the demotion
        # streak starts at the re-enable (tests/test_source_verification.py).
        self.assertTrue(source.get("verification_since_utc"))

    def test_the_scraper_publishes_channels_from_a_pluto_lineup(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            cfg = root / "sources.json"
            cfg.write_text(json.dumps({"sources": [
                {"name": "pluto-us", "type": "pluto",
                 "url": "https://api.pluto.tv/v2/channels"},
            ]}), encoding="utf-8")
            out = root / "playlists"

            def alive(channel, *args):
                channel.status = "alive"
                return channel

            args = ["scraper.py", "--sources", str(cfg), "--out", str(out),
                    "--workers", "1", "--timeout", "2"]
            with patch.object(sys, "argv", args), \
                    patch.object(scraper, "fetch_source_text", return_value=lineup(channel())), \
                    patch.object(scraper, "check_channel", side_effect=alive), \
                    redirect_stdout(io.StringIO()):
                self.assertEqual(scraper.main(), 0)
            published = (out / "PremiumTV.m3u").read_text(encoding="utf-8")
            self.assertIn(f"channel/{CHANNEL_ID}/master.m3u8", published)
            self.assertIn(f'tvg-id="{CHANNEL_ID}"', published)
            self.assertNotIn("jwt=", published)
            self.assertIn("deviceModel=web", published)


if __name__ == "__main__":
    unittest.main()
