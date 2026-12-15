"""relay/relay.json and the relay docs must describe the playlist the relay serves."""

from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAYLIST = ROOT / "playlists" / "live" / "USA.m3u"
sys.path.insert(0, str(ROOT / "scripts"))
import sync_relay_descriptor as relay_sync  # noqa: E402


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


class RelaySyncTests(unittest.TestCase):
    def test_readme_counts_follow_the_playlist(self):
        readme = (ROOT / "relay" / "README.md").read_text(encoding="utf-8")
        updated = relay_sync.updated_readme(readme, 12, 3)
        self.assertIn("12 unique published feeds", updated)
        self.assertIn("| Plain `http://` | 3 (25%) |", updated)
        self.assertIn('{"ok":true,"channels":12,"sessions":0}', updated)
        self.assertNotIn("4,240 unique published feeds", updated)

    def test_sync_writes_fresh_files_and_check_detects_drift(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            playlist = folder / "USA.m3u"
            playlist.write_text(
                "#EXTM3U\n#EXTINF:-1,A\nhttps://a.example/x.m3u8\n"
                "#EXTINF:-1,B\nhttp://b.example/y.m3u8\n"
                "#EXTINF:-1,A again\nhttps://a.example/x.m3u8\n",
                encoding="utf-8",
            )
            descriptor = folder / "relay.json"
            descriptor.write_text('{"channels": 0}\n', encoding="utf-8")
            readme = folder / "README.md"
            readme.write_text(
                "(4,245 unique published feeds; test)\n"
                "| Plain `http://` | 774 (18%) |\n"
                '`GET /healthz` returns `{"ok":true,"channels":4245,"sessions":0}`.\n',
                encoding="utf-8",
            )

            def fake_generator(path: Path) -> str:
                urls = relay_sync.unique_stream_urls(path.read_text(encoding="utf-8"))
                return json.dumps({"channels": len(urls), "enabled": False}) + "\n"

            args = dict(playlist=playlist, descriptor=descriptor, readme=readme,
                        generate_descriptor=fake_generator)
            self.assertEqual(relay_sync.sync_files(check=True, **args), 1)
            self.assertEqual(relay_sync.sync_files(**args), 0)
            self.assertEqual(json.loads(descriptor.read_text(encoding="utf-8"))["channels"], 2)
            text = readme.read_text(encoding="utf-8")
            self.assertIn("2 unique published feeds", text)
            self.assertIn("| Plain `http://` | 1 (50%) |", text)
            self.assertIn('{"ok":true,"channels":2,"sessions":0}', text)
            self.assertEqual(relay_sync.sync_files(check=True, **args), 0)
            readme.write_text(text.replace("2 unique published feeds", "99 unique published feeds"),
                              encoding="utf-8")
            self.assertEqual(relay_sync.sync_files(check=True, **args), 1)

    def test_the_data_workflows_regenerate_and_commit_the_relay_files(self):
        for name in ("scrape.yml", "link-check.yml"):
            workflow = (ROOT / ".github" / "workflows" / name).read_text(encoding="utf-8")
            self.assertIn("actions/setup-node@v7", workflow, name)
            self.assertIn("python3 scripts/sync_relay_descriptor.py", workflow, name)
            self.assertIn("python3 scripts/sync_relay_descriptor.py --check", workflow, name)
            commit = workflow[workflow.index("git add "):]
            self.assertIn("relay/relay.json", commit.splitlines()[0], name)
            self.assertIn("relay/README.md", commit.splitlines()[0], name)


if __name__ == "__main__":
    unittest.main()
