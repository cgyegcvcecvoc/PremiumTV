"""Offline checks on the curated local-channel sources.

These pin the two audit fixes of 2026-11-25, extended by the 2026-12-04 audit:

* WGAL has three doors. Its syndication feed answered HTTP 504 for five hours
  while the Local Now (Amagi) door of the same Hearst asset answered 200, so
  the curated source carried both. The 2026-12-04 audit added the station's own
  unsigned Uplynk live channel (taken from wgal.com/nowcast) as the leading
  door. The scraper must treat all three as one channel with backups - not
  three channels in the NBC group - and the unsigned station feed must lead.
* The A+E Crime 360 doors (LG, Vizio, Xumo, Pluto) are one channel. They all
  carry the same guide id in the curated source so the country split cannot
  scatter them across categories, and the Canadian network feed stays separate.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import categorize  # noqa: E402
import scraper  # noqa: E402


def read_source(relative: str) -> list:
    text = (ROOT / relative).read_text(encoding="utf-8")
    channels, _ = scraper.parse_m3u(text, Path(relative).stem)
    return channels


class LocalChannelsSourceTest(unittest.TestCase):

    def test_wgal_has_three_distinct_servers(self):
        channels = [c for c in read_source("playlists/sources/local-channels.m3u")
                    if "wgal" in c.name.lower()]
        self.assertEqual(len(channels), 3, [c.name for c in channels])
        self.assertEqual(len({c.url for c in channels}), 3)
        # The station's own unsigned Uplynk channel, the signed syndication
        # door, and the Local Now/Amagi door.
        hosts = " ".join(c.url for c in channels)
        self.assertIn("content.uplynk.com/channel/", hosts)
        self.assertIn("cloudfront.net", hosts)
        self.assertIn("localnow.api.cms.amdvids.com", hosts)

    def test_wgal_doors_become_one_channel_with_two_backups(self):
        channels = [c for c in read_source("playlists/sources/local-channels.m3u")
                    if "wgal" in c.name.lower()]
        primary, backups = categorize.split_primary_backups(channels)
        self.assertEqual(len(primary), 1)
        self.assertEqual(len(backups), 2)
        self.assertEqual(primary[0].attrs["group-title"], "NBC")
        # The unsigned station feed leads; the signed syndication door and the
        # Local Now loop sit behind it, best first.
        self.assertIn("content.uplynk.com/channel/", primary[0].url)
        self.assertTrue(backups[0].url.startswith(
            "https://d2b9k7mmyhvjw4.cloudfront.net/v1/master/7b67fbda7ab859400a821e9aa0deda20ab7ca3d2/"))
        self.assertIn("localnow.api.cms.amdvids.com", backups[1].url)
        self.assertTrue(all(c.attrs["group-title"] == "NBC Backups" for c in backups))
        # Every backup inherits the primary's guide id, so the schedule survives
        # the hop in a player.
        self.assertEqual({c.attrs["tvg-id"] for c in backups}, {"NBC.us@WGAL"})

    def test_local_now_provider_tag_is_recognised_in_brackets(self):
        self.assertEqual(
            categorize.clean_display_name("WGAL 8 (NBC) - Lancaster PA (720p) [Local Now]"),
            "WGAL 8 (NBC) - Lancaster PA")


class AENetworksSourceTest(unittest.TestCase):

    def test_crime_360_doors_share_one_guide_id(self):
        channels = [c for c in read_source("playlists/sources/ae-networks.m3u")
                    if "crime 360" in c.name.lower()]
        us = [c for c in channels if (c.attrs.get("tvg-country") or "") == "US"]
        self.assertGreaterEqual(len(us), 5)
        self.assertEqual({c.attrs.get("tvg-id") for c in us}, {"Crime360.us@SD"})
        # Canada is a different channel and keeps its own id.
        canada = [c for c in channels if (c.attrs.get("tvg-country") or "") == "CA"]
        self.assertEqual(len(canada), 1)
        self.assertNotEqual(canada[0].attrs.get("tvg-id"), "Crime360.us@SD")

    def test_crime_360_folds_to_one_channel_plus_backups(self):
        channels = [c for c in read_source("playlists/sources/ae-networks.m3u")
                    if "crime 360" in c.name.lower()]
        primary, backups = categorize.split_primary_backups(channels)
        self.assertEqual(len(primary), 2, [c.name for c in primary])
        self.assertEqual(len(backups), len(channels) - 2)
        self.assertTrue(all(c.attrs["group-title"] == "A&E Networks Backups" for c in backups))
        # The 1080p door leads.
        us_primary = [c for c in primary if (c.attrs.get("tvg-country") or "") == "US"][0]
        self.assertEqual(us_primary.name, "Crime 360 (1080p)")


if __name__ == "__main__":
    unittest.main()
