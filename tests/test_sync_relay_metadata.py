"""Relay feed-count metadata is generated, operator-safe and read-only on --check."""

from __future__ import annotations

import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import sync_relay_metadata as sync_relay  # noqa: E402

SAMPLE = """#EXTM3U
#EXTINF:-1 http-referrer="https://one.example/" group-title="News",One
http://one.example/live.m3u8
#EXTINF:-1 group-title="News",Two
#EXTVLCOPT:http-user-agent=TestAgent/1.0
https://two.example/live.m3u8
#EXTINF:-1 group-title="News",Three
#KODIPROP:http-origin=https://three.example/embed
https://three.example/live.m3u8
#EXTINF:-1 http-referrer="https://ignored.example",Duplicate first
https://two.example/live.m3u8
#EXTINF:-1 group-title="News",Four
https://four.example/live.m3u8
"""

DESCRIPTOR = {
    "enabled": True,
    "provider": "Operator relay",
    "base": "https://relay.example.com",
    "scope": "published-playlist-only",
    "channels": 99,
    "headers": "published-referrer-origin-user-agent",
}

README = f"""# Relay

Before.
{sync_relay.STATS_START}
old hand-written counts: 99 unique published feeds
{sync_relay.STATS_END}
After.
"""


class RelayMetadataSyncTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="premiumtv-relay-meta-")
        self.dir = Path(self.tmp.name)
        self.playlist = self.dir / "USA.m3u"
        self.descriptor = self.dir / "relay.json"
        self.readme = self.dir / "README.md"
        self.playlist.write_text(SAMPLE, encoding="utf-8")
        self.descriptor.write_text(json.dumps(DESCRIPTOR, indent=2) + "\n", encoding="utf-8")
        self.readme.write_text(README, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_stats_mirror_the_js_allowlist_and_header_rules(self):
        self.assertEqual(
            {"channels": 4, "plain_http": 1, "http_percent": 25, "with_headers": 3},
            sync_relay.playlist_stats(SAMPLE),
        )

    def test_check_is_read_only_and_reports_stale_files_then_write_is_idempotent(self):
        before = {p: p.read_bytes() for p in (self.playlist, self.descriptor, self.readme)}
        with contextlib.redirect_stdout(io.StringIO()):
            rc = sync_relay.main([
                "--playlist", str(self.playlist),
                "--descriptor", str(self.descriptor),
                "--readme", str(self.readme),
                "--check",
            ])
        self.assertEqual(1, rc)
        self.assertEqual(before, {p: p.read_bytes() for p in before})

        self.assertEqual(0, sync_relay.main([
            "--playlist", str(self.playlist),
            "--descriptor", str(self.descriptor),
            "--readme", str(self.readme),
        ]))
        doc = json.loads(self.descriptor.read_text(encoding="utf-8"))
        # Operator settings survive; only the measured feed count changes.
        self.assertTrue(doc["enabled"])
        self.assertEqual("https://relay.example.com", doc["base"])
        self.assertEqual("Operator relay", doc["provider"])
        self.assertEqual(4, doc["channels"])
        rendered = self.readme.read_text(encoding="utf-8")
        self.assertIn("4 unique published feeds", rendered)
        self.assertIn("| Plain `http://` | 1 (25%) |", rendered)
        self.assertIn("| Publishes a Referer / UA / Origin | 3 ", rendered)
        self.assertNotIn("99 unique published feeds", rendered)
        self.assertTrue(rendered.startswith("# Relay\n\nBefore.\n"))
        self.assertTrue(rendered.endswith("\nAfter.\n"))

        after = {p: p.read_bytes() for p in (self.playlist, self.descriptor, self.readme)}
        self.assertEqual([], sync_relay.sync(self.playlist, self.descriptor, self.readme))
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(0, sync_relay.main([
                "--playlist", str(self.playlist),
                "--descriptor", str(self.descriptor),
                "--readme", str(self.readme),
                "--check",
            ]))
        self.assertEqual(after, {p: p.read_bytes() for p in after})

    def test_empty_playlist_and_unmarked_readme_are_rejected_without_writing(self):
        self.playlist.write_text("#EXTM3U\n", encoding="utf-8")
        before = self.descriptor.read_bytes()
        with self.assertRaises(ValueError):
            sync_relay.sync(self.playlist, self.descriptor, self.readme)
        self.assertEqual(before, self.descriptor.read_bytes())

        self.playlist.write_text(SAMPLE, encoding="utf-8")
        self.readme.write_text("# Relay\n\nNo markers here.\n", encoding="utf-8")
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(2, sync_relay.main([
                "--playlist", str(self.playlist),
                "--descriptor", str(self.descriptor),
                "--readme", str(self.readme),
            ]))
        self.assertEqual(before, self.descriptor.read_bytes())

    def test_repository_metadata_is_current_and_matches_relay_js(self):
        self.assertEqual([], sync_relay.sync(check=True))
        script = """
const relay = require('./relay/relay.js');
const allowlist = relay.loadAllowlist('playlists/live/USA.m3u');
let withHeaders = 0;
let plainHttp = 0;
for (const [url, entry] of allowlist) {
  if (url.toLowerCase().startsWith('http://')) plainHttp += 1;
  if ((entry && (entry.referrer || entry.ua || entry.origin))) withHeaders += 1;
}
process.stdout.write(JSON.stringify({ channels: allowlist.size, plain_http: plainHttp, with_headers: withHeaders }));
"""
        result = subprocess.run(
            ["node", "-e", script], cwd=ROOT, capture_output=True, text=True, timeout=60, check=True,
        )
        js = json.loads(result.stdout)
        py = sync_relay.playlist_stats(sync_relay.DEFAULT_PLAYLIST.read_text(encoding="utf-8"))
        self.assertEqual(js["channels"], py["channels"])
        self.assertEqual(js["plain_http"], py["plain_http"])
        self.assertEqual(js["with_headers"], py["with_headers"])

    def test_js_descriptor_writer_preserves_existing_operator_settings(self):
        script = """
const fs = require('node:fs');
const path = require('node:path');
const relay = require('./relay/relay.js');
const out = process.argv[1];
fs.writeFileSync(out, JSON.stringify({ enabled: true, base: 'https://relay.example.com', channels: 1 }));
const doc = relay.writeDescriptor(process.argv[2], out);
process.stdout.write(JSON.stringify(doc));
"""
        result = subprocess.run(
            ["node", "-e", script, str(self.descriptor), str(self.playlist)],
            cwd=ROOT, capture_output=True, text=True, timeout=30, check=True,
        )
        doc = json.loads(result.stdout)
        self.assertTrue(doc["enabled"])
        self.assertEqual("https://relay.example.com", doc["base"])
        self.assertEqual(4, doc["channels"])


if __name__ == "__main__":
    unittest.main()
