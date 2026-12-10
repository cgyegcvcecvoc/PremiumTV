"""Offline contracts for the independent web edition (no Node/npm required)."""
from __future__ import annotations

import importlib.util
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"
sys.path.insert(0, str(WEB / "tools"))
import build as web_build  # noqa: E402
import verify_export as web_verify  # noqa: E402


class WebIsolationTests(unittest.TestCase):
    def test_web_has_its_own_version_and_native_version_is_untouched(self):
        package = json.loads((WEB / "package.json").read_text())
        self.assertEqual(package["name"], "premiumtv-web")
        self.assertRegex(package["version"], r"^\d+\.\d+\.\d+$")
        self.assertNotEqual(package["version"], (ROOT / "VERSION").read_text().strip())
        self.assertEqual(json.loads((WEB / "package-lock.json").read_text())["version"], package["version"])

    def test_web_workflow_never_publishes_a_native_release(self):
        workflow = (ROOT / ".github/workflows/web-build.yml").read_text()
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("upload-artifact", workflow)
        self.assertIn("WEBKIT_TESTS=1", workflow)
        for forbidden in ("gh release", "publish-release.yml", "android-build.yml", "macos-build.yml", "version_sync.py --write", "electron-builder", "gradlew"):
            self.assertNotIn(forbidden, workflow)
        self.assertNotIn("contents: write", workflow)

    def test_pages_publishes_web_as_a_separate_path(self):
        workflow = (ROOT / ".github/workflows/pages.yml").read_text()
        self.assertIn("cp -a dist ../docs/web", workflow)
        self.assertIn("python tools/verify_export.py", workflow)
        self.assertIn('<a class="btn btn-primary" href="web/">', (ROOT / "docs/index.html").read_text())

    def test_shared_policies_are_copied_not_forked(self):
        source = (WEB / "tools/build.py").read_text()
        for name in web_build.SHARED:
            self.assertIn(name, source)
            self.assertTrue((ROOT / "macos/app/src/renderer" / name).is_file())
            self.assertFalse((WEB / "src" / name).exists(), "Shared policy must not be forked")
            exported = WEB / "dist/shared" / name
            if exported.exists():
                self.assertEqual(exported.read_bytes(), (ROOT / "macos/app/src/renderer" / name).read_bytes())
        self.assertIn("build_bundle.build", source)

    def test_generated_outputs_are_ignored(self):
        ignore = (ROOT / ".gitignore").read_text()
        for path in ("web/node_modules/", "web/dist/", "web/test-results/", "web/playwright-report/", "docs/web/"):
            self.assertIn(path, ignore)

    def test_no_electron_or_forbidden_header_bridge_in_web_source(self):
        source = "\n".join(p.read_text() for p in (WEB / "src").glob("*.js"))
        self.assertNotIn("window.premiumtv", source)
        self.assertNotIn("ipcRenderer", source)
        self.assertNotIn("mode: 'no-cors'", source)
        self.assertNotIn('mode: "no-cors"', source)
        self.assertIn("playsinline", (WEB / "src/index.html").read_text())

    def test_service_worker_does_not_cache_media_or_cross_origin_requests(self):
        source = (WEB / "src/sw.js").read_text()
        self.assertIn("url.origin !== self.location.origin", source)
        self.assertRegex(source, r'request\.headers\.has\(["\']range["\']\)')
        self.assertIn("mp4|m4v", source)

    def test_a_test_that_injects_a_library_file_blocks_the_service_worker(self):
        # page.route() cannot see a request the service worker answers from its
        # own cache, so a test that fulfils `data/*.json` with a synthetic body
        # silently ran against the published file instead (the "pasted VOD
        # markup" smoke test, red in CI for exactly that). Cross-origin provider
        # routes are fine - the worker never caches those - but a test that
        # injects a same-origin library file must disable the worker.
        spec = (WEB / "test/browser/app.spec.cjs").read_text()
        blocks = ["\ntest(\"" + block for block in spec.split('\ntest("')[1:]]
        self.assertTrue(blocks, "the browser spec should contain tests")
        for block in blocks:
            if "route.fulfill(" not in block or "/data/" not in block:
                continue
            name = block.split('"')[1]
            self.assertIn(
                'serviceWorkers: "block"', block,
                f"{name} fulfils a library file, so its context must block the worker",
            )

    def test_icons_are_real_pngs_and_directory_escapes_source_names(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            web_build.make_icons(out)
            for size in (192, 512):
                data = (out / f"icon-{size}.png").read_bytes()
                self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
                self.assertGreater(len(data), 100)
            self.assertEqual(web_build.escape('<script>"x"&'), "&lt;script&gt;&quot;x&quot;&amp;")

    def test_export_refuses_root_as_output(self):
        with self.assertRaises(ValueError):
            web_build.build(ROOT)
        with self.assertRaises(ValueError):
            web_build.build(WEB / "src")

    def test_precache_covers_every_shared_module_vendor_player_and_first_load_data(self):
        core = set(web_verify.core_entries((WEB / "src/sw.js").read_text()))
        expected = (
            {f"shared/{name}" for name in web_build.SHARED}
            | {f"vendor/{name}" for name in web_build.VENDORS.values()}
            | {"data/meta.json", "data/channels.json", "data/groups.json", "data/epg.json",
               "data/vod.json", "data/events.json", "data/local-channels.json",
               "relay.json", "directory.html", "index.html"}
        )
        self.assertFalse(expected - core, f"missing from CORE: {sorted(expected - core)}")
        self.assertNotIn("media/premiumtv-test-card.mp4", core)

    def test_build_digest_covers_vendor_media_lockfiles_and_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            out = base / "out"
            src = base / "src"
            web = base / "web"
            for folder in (out / "data", out / "shared", out / "vendor", out / "media", src, web):
                folder.mkdir(parents=True, exist_ok=True)
            for name in ("channels.json", "groups.json", "epg.json", "vod.json", "events.json", "local-channels.json"):
                (out / "data" / name).write_text("[]")
            (out / "data/PremiumTV.m3u").write_text("#EXTM3U\n")
            (out / "relay.json").write_text("{}")
            for name in web_build.SHARED:
                (out / "shared" / name).write_text("// " + name)
            for name in web_build.VENDORS.values():
                (out / "vendor" / name).write_text("player-v1")
            (out / "media/card.jpg").write_bytes(b"poster-v1")
            (src / "app.js").write_text("// app")
            (web / "package.json").write_text('{"version":"0.2.0"}')
            (web / "package-lock.json").write_text('{"version":"0.2.0"}')

            original = web_build.build_digest(out, src=src, web=web)
            self.assertEqual(original, web_build.build_digest(out, src=src, web=web), "digest must be deterministic")
            for mutate in (
                lambda: (out / "vendor/hls.min.js").write_text("player-v2"),
                lambda: (out / "media/card.jpg").write_bytes(b"poster-v2"),
                lambda: (web / "package-lock.json").write_text('{"version":"0.2.0","lockfileVersion":3}'),
                lambda: (out / "shared/report.js").write_text("// changed"),
                lambda: (out / "data/PremiumTV.m3u").write_text("#EXTM3U\n#EXTINF:-1,X\nhttps://x.test\n"),
            ):
                snapshot = {p: p.read_bytes() for root in (out, src, web) for p in root.rglob("*") if p.is_file()}
                mutate()
                self.assertNotEqual(original, web_build.build_digest(out, src=src, web=web))
                for path, data in snapshot.items():
                    path.write_bytes(data)
            # Renaming a file with identical bytes must also change the digest.
            (out / "vendor/extra.js").write_text("player-v1")
            renamed = web_build.build_digest(out, src=src, web=web)
            self.assertNotEqual(original, renamed)
            (out / "vendor/extra.js").rename(out / "vendor/extra2.js")
            self.assertNotEqual(renamed, web_build.build_digest(out, src=src, web=web))

    def test_verify_export_recomputes_digest_and_checks_all_shared_files(self):
        source = (WEB / "tools/verify_export.py").read_text()
        self.assertIn("web_build.build_digest(dist)", source)
        self.assertIn("for name in web_build.SHARED:", source)
        self.assertNotIn('("category-icons.js", "live-events.js", "live-clock.js", "personal.js", "health.js")', source)
        if (WEB / "dist/data/meta.json").is_file():
            self.assertEqual(web_verify.verify()["platform"], "web")


if __name__ == "__main__":
    unittest.main()
