"""relay/relay.json and the relay docs must describe the playlist the relay serves."""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAYLIST = ROOT / "playlists" / "live" / "USA.m3u"


def unique_stream_urls(text: str) -> set[str]:
    urls: set[str] = set()
    for line in text.splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            urls.add(line)
    return urls


class RelayDescriptorTests(unittest.TestCase):
    def setUp(self):
        self.playlist = PLAYLIST.read_text(encoding="utf-8")
        self.descriptor = json.loads((ROOT / "relay" / "relay.json").read_text(encoding="utf-8"))

    def test_descriptor_channel_count_matches_the_playlist(self):
        self.assertEqual(
            len(unique_stream_urls(self.playlist)),
            self.descriptor["channels"],
            "relay/relay.json 'channels' is stale; update it to the unique URL count",
        )

    def test_relay_readme_states_the_same_feed_count(self):
        readme = (ROOT / "relay" / "README.md").read_text(encoding="utf-8")
        count = len(unique_stream_urls(self.playlist))
        self.assertIn(f"{count:,} unique published feeds", readme)

    def test_dockerfile_copies_the_playlist_it_allowlists(self):
        dockerfile = (ROOT / "relay" / "Dockerfile").read_text(encoding="utf-8")
        self.assertIn("COPY playlists/live/USA.m3u ./playlists/live/USA.m3u", dockerfile)
        self.assertRegex(dockerfile, r'--playlist", "playlists/live/USA\.m3u"')


if __name__ == "__main__":
    unittest.main()
