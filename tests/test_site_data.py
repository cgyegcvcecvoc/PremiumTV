"""Tests for the download-site data generator (scripts/build_site_data.py)."""
import re
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_site_data  # noqa: E402
import legacy_sunset  # noqa: E402


class BuildSiteDataTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.payload, cls.changelog = build_site_data.build_payload()

    def test_every_country_playlist_is_listed_with_its_count(self):
        files = {p.stem for p in (ROOT / "playlists" / "countries").glob("*.m3u")}
        listed = {c["slug"] for c in self.payload["countries"]}
        self.assertEqual(files, listed)
        for c in self.payload["countries"]:
            self.assertGreater(c["count"], 0, c["slug"])
            self.assertTrue(c["playlist_url"].endswith(f"/{c['slug']}.m3u"))
            # The guide is named after its country, whichever directory the
            # playlist it belongs to happens to be published in (the USA feed
            # moved to playlists/live/ so it survives the legacy freeze).
            self.assertEqual(c["epg_url"],
                             f"{build_site_data.RAW_BASE}/EPG/{c['slug']}.xml")

    def test_the_usa_row_advertises_the_live_feed_and_its_real_count(self):
        by_slug = {c["slug"]: c for c in self.payload["countries"]}
        live = legacy_sunset.live_usa_path(ROOT)
        self.assertEqual(
            by_slug["USA"]["playlist_url"],
            f"{build_site_data.RAW_BASE}/{live.relative_to(ROOT).as_posix()}",
            "the download site must not hand out the pinned legacy feed")
        self.assertEqual(by_slug["USA"]["count"], build_site_data.count_entries(live))

    def test_special_regions_have_no_iso_code_but_countries_do(self):
        by_slug = {c["slug"]: c for c in self.payload["countries"]}
        self.assertIsNone(by_slug["International"]["iso2"])
        self.assertTrue(by_slug["International"]["region"])
        self.assertEqual(by_slug["USA"]["iso2"], "US")
        self.assertEqual(by_slug["UK"]["iso2"], "GB")
        self.assertFalse(by_slug["USA"]["region"])

    def test_release_channels_carry_download_assets(self):
        channels = self.payload["apps"]["channels"]
        self.assertEqual(len(channels), 1)
        self.assertEqual(channels[0]["id"], "stable")
        self.assertNotIn("preview", {ch["id"] for ch in channels})
        kinds = set()
        for ch in channels:
            self.assertTrue(ch["assets"], ch["id"])
            for asset in ch["assets"]:
                self.assertTrue(asset["url"].startswith("https://github.com/"), asset["name"])
                self.assertGreater(asset["size"], 0, asset["name"])
                kinds.add(asset["kind"])
        self.assertIn("android", kinds)
        self.assertIn("macos-dmg", kinds)

    def test_site_promotes_only_a_complete_published_stable_release(self):
        version = "1.0.3"
        assets = [
            {"name": f"PremiumTV-{version}-debug.apk", "size": 100},
            {"name": f"PremiumTV-{version}-mac-arm64.dmg", "size": 100},
            {"name": f"PremiumTV-{version}-mac-arm64.pkg", "size": 100},
            {"name": f"PremiumTV-{version}-mac-x64.dmg", "size": 100},
            {"name": f"PremiumTV-{version}-mac-x64.pkg", "size": 100},
        ]
        api_release = {
            "tag_name": "v1.0.3",
            "prerelease": False,
            "draft": False,
            "assets": assets,
        }
        incomplete = {**api_release, "assets": assets[:1]}
        self.assertIsNone(build_site_data.latest_complete_stable_release([incomplete]))
        self.assertIsNone(build_site_data.latest_complete_stable_release([
            {**api_release, "prerelease": True},
        ]))
        # A fixed fixture must not change meaning when 1.0.3 is published.
        previous = {
            "tag_name": "v1.0.2", "prerelease": False, "draft": False,
            "assets": [{**a, "name": a["name"].replace("1.0.3", "1.0.2")} for a in assets],
        }
        fallback_channels, _ = build_site_data.build_apps({}, [previous, incomplete])
        self.assertEqual(fallback_channels[0]["version"], "1.0.2")
        channels, older = build_site_data.build_apps({}, [api_release])
        self.assertEqual(channels[0]["version"], version)
        self.assertEqual(channels[0]["tag"], "v1.0.3")
        self.assertEqual({asset["name"] for asset in channels[0]["assets"]},
                         {asset["name"] for asset in assets})
        self.assertEqual(older, [])

    def test_incomplete_newest_release_fails_loudly_naming_it(self):
        from unittest import mock
        version = "9.9.9"
        names = [
            f"PremiumTV-{version}-debug.apk",
            f"PremiumTV-{version}-mac-arm64.dmg",
            f"PremiumTV-{version}-mac-arm64.pkg",
            f"PremiumTV-{version}-mac-x64.dmg",
            f"PremiumTV-{version}-mac-x64.pkg",
            f"PremiumTV-{version}-ios.ipa",
        ]
        def release(v, assets):
            return {
                "tag": f"v{v}", "draft": False, "prerelease": False,
                "assets": [
                    {"name": name, "size": 10,
                     "browser_download_url": f"https://github.com/x/v{v}/{name}"}
                    for name in assets
                ],
            }
        older = release("9.9.8", [n.replace(version, "9.9.8") for n in names])
        # The newest stable release has its APK but none of the Mac installers.
        incomplete = release(version, [names[0]])
        with self.assertRaises(build_site_data.IncompleteReleaseError) as caught:
            build_site_data.ensure_newest_release_complete([older, incomplete])
        message = str(caught.exception)
        self.assertIn(f"v{version}", message)
        missing = build_site_data.missing_release_assets(incomplete, [older, incomplete])
        self.assertTrue(missing)
        for name in missing:
            self.assertIn(name, message, "the error must name every missing asset")
        # build_payload (what the site workflows run) must refuse, not fall
        # back to 9.9.8 without saying which release is incomplete.
        with mock.patch.object(build_site_data, "load_releases", return_value=[older, incomplete]):
            with self.assertRaises(build_site_data.IncompleteReleaseError) as payload_error:
                build_site_data.build_payload()
        payload_message = str(payload_error.exception)
        self.assertIn(f"v{version}", payload_message)
        for name in missing:
            self.assertIn(name, payload_message)
        # A complete newest release passes the gate.
        complete = release(version, names)
        build_site_data.ensure_newest_release_complete([older, complete])

    def test_a_new_release_without_its_ios_ipa_is_not_promoted(self):
        version = "1.1.46"
        assets = [
            {"name": f"PremiumTV-{version}-debug.apk", "size": 100},
            {"name": f"PremiumTV-{version}-mac-arm64.dmg", "size": 100},
            {"name": f"PremiumTV-{version}-mac-arm64.pkg", "size": 100},
            {"name": f"PremiumTV-{version}-mac-x64.dmg", "size": 100},
            {"name": f"PremiumTV-{version}-mac-x64.pkg", "size": 100},
        ]
        release = {
            "tag_name": f"v{version}", "draft": False, "prerelease": False,
            "assets": assets,
        }
        self.assertIsNone(build_site_data.latest_complete_stable_release([release]))
        self.assertEqual(
            build_site_data.missing_release_assets(release, [release]),
            [f"PremiumTV-{version}-ios.ipa"],
        )
        with_ipa = {**release, "assets": assets + [
            {"name": f"PremiumTV-{version}-ios.ipa", "size": 100},
        ]}
        channels, _ = build_site_data.build_apps({}, [with_ipa])
        self.assertEqual(channels[0]["version"], version)
        kinds = {asset["name"]: asset["kind"] for asset in channels[0]["assets"]}
        self.assertEqual(kinds[f"PremiumTV-{version}-ios.ipa"], "ios-ipa")
        self.assertEqual(build_site_data.classify_asset("PremiumTV-1.1.46-ios.ipa"),
                         ("ios-ipa", "universal"))

    def test_release_digest_beats_a_stale_build_out_checksum(self):
        digest = "b" * 64
        api_release = {
            "tag_name": "v1.0.4", "prerelease": False, "draft": False,
            "assets": [
                {"name": f"PremiumTV-1.0.4-{name}", "size": 100,
                 "digest": f"sha256:{digest}"}
                for name in ("debug.apk", "mac-arm64.dmg", "mac-arm64.pkg",
                             "mac-x64.dmg", "mac-x64.pkg")
            ],
        }
        stale = {a["name"]: "a" * 64 for a in api_release["assets"]}
        channels, _ = build_site_data.build_apps(stale, [api_release])
        self.assertEqual(channels[0]["version"], "1.0.4")
        for asset in channels[0]["assets"]:
            self.assertEqual(asset["sha256"], digest, asset["name"])

    def test_download_checksums_match_the_release_digests(self):
        releases = {r["tag"]: r for r in build_site_data.load_releases()}
        for channel in self.payload["apps"]["channels"]:
            published = {a["name"]: a for a in releases.get(channel["tag"], {}).get("assets", [])}
            for asset in channel["assets"]:
                digest = str(published.get(asset["name"], {}).get("digest") or "")
                if digest.startswith("sha256:"):
                    self.assertEqual(asset["sha256"], digest.split(":", 1)[1], asset["name"])

    def test_every_download_link_names_an_asset_the_release_really_carries(self):
        """The page's buttons must point at bytes that exist on the release.

        1.1.2 shipped a site whose stable card still advertised v1.0.9 while
        v1.1.0 and v1.1.1 were published and downloadable, so "check the links
        we publish" is not a formality. Every URL is checked here against the
        refreshed release cache: the tag has to be the promoted tag, and the
        file name has to be one of that release's assets.
        """
        releases = {r["tag"]: r for r in build_site_data.load_releases()}
        self.assertTrue(releases, "docs/data/releases.src.json must be refreshed")
        for channel in self.payload["apps"]["channels"]:
            published = releases.get(channel["tag"])
            self.assertIsNotNone(published, channel["tag"])
            names = {a["name"] for a in published.get("assets") or []}
            for asset in channel["assets"]:
                url = asset["url"]
                # GitHub returns the canonical repository name in
                # browser_download_url; the generator's own fallback uses the
                # historical slug. Both resolve, so accept either and pin the
                # part that matters: the tag and the file.
                self.assertRegex(
                    url,
                    rf"^https://github\.com/{build_site_data.REPO_OWNER}/"
                    rf"(?:{build_site_data.REPO_NAME}|PremiumTV)/releases/download/"
                    rf"{re.escape(channel['tag'])}/",
                )
                self.assertTrue(url.endswith("/" + asset["name"]), url)
                self.assertIn(asset["name"], names, f"{asset['name']} is not on {channel['tag']}")

    def test_the_promoted_stable_is_the_newest_complete_published_release(self):
        """A stale cache must never hide a downloadable build.

        The card follows the newest release whose APK and four Mac installers
        are all attached. Any release *newer* than the advertised one has to be
        incomplete (still uploading) or unpublished, otherwise the page is
        telling people to install something older than what GitHub serves.
        """
        releases = build_site_data.load_releases()
        promoted = self.payload["apps"]["channels"][0]["tag"]
        newest = build_site_data.latest_complete_stable_release(releases)
        self.assertIsNotNone(newest)
        self.assertEqual(build_site_data.release_tag(newest), promoted)
        promoted_key = build_site_data.release_version.compare_versions(
            promoted[1:], self.payload["apps"]["channels"][0]["version"]) is not None
        self.assertTrue(promoted_key)
        for release in releases:
            tag = build_site_data.release_tag(release)
            if release.get("draft") or release.get("prerelease") or not tag.startswith("v"):
                continue
            newer = build_site_data.release_version.compare_versions(tag[1:], promoted[1:]) or 0
            if newer <= 0:
                continue
            names = {a.get("name") for a in release.get("assets") or []}
            complete = (
                f"PremiumTV-{tag[1:]}-debug.apk" in names
                and build_site_data.mac_assets_for(tag[1:], releases)[1] is not None
                and (not build_site_data.requires_ios_ipa(tag[1:])
                     or f"PremiumTV-{tag[1:]}-ios.ipa" in names)
            )
            self.assertFalse(complete, f"{tag} is complete and downloadable but not promoted")

    def test_compatibility_alias_never_replaces_the_canonical_download(self):
        names = [
            "PremiumTV-{v}-debug.apk",
            "PremiumTV-{v}-mac-arm64.dmg",
            "PremiumTV-{v}-mac-arm64.pkg",
            "PremiumTV-{v}-mac-x64.dmg",
            "PremiumTV-{v}-mac-x64.pkg",
        ]
        def published(version, day):
            return {
                "tag": f"v{version}",
                "draft": False,
                "prerelease": False,
                "published_at": f"2026-10-{day}T00:00:00Z",
                "html_url": f"https://github.com/x/releases/tag/v{version}",
                "assets": [
                    {"name": name.format(v=version), "size": 10,
                     "browser_download_url": f"https://github.com/x/v{version}/{name.format(v=version)}"}
                    for name in names
                ],
            }
        releases = [published("1.0.6.1", "19"), published("1.0.7", "20")]
        chosen = build_site_data.latest_complete_stable_release(releases)
        self.assertEqual(build_site_data.release_tag(chosen), "v1.0.6.1",
                         "1.0.7 exists only for three-part updaters")
        channels, older = build_site_data.build_apps({}, releases)
        self.assertEqual(channels[0]["version"], "1.0.6.1")
        self.assertNotIn("v1.0.7", {row["tag"] for row in older},
                         "the alias is not an older release")

    def test_older_releases_are_ordered_by_version_not_text(self):
        # v1.1.7 must never sit above v1.1.25 just because "7" > "2" in text
        # order. The page's older-releases list is semantic, like the stable
        # card above it.
        import build_site_data  # noqa: E402

        releases = [
            {"tag": "v1.1.2", "draft": False, "prerelease": False, "assets": []},
            {"tag": "v1.1.10", "draft": False, "prerelease": False, "assets": []},
            {"tag": "v1.1.9", "draft": False, "prerelease": False, "assets": []},
            {"tag": "v1.1.25", "draft": False, "prerelease": True, "assets": []},
        ]
        _, older = build_site_data.build_apps({}, releases)
        # 1.1.25 is a pre-release and must not be listed as an older stable one.
        self.assertEqual([row["tag"] for row in older], ["v1.1.10", "v1.1.9", "v1.1.2"])

        import json  # noqa: E402
        import json  # noqa: E402
        import release_version  # noqa: E402
        payload = json.loads((ROOT / "docs/data/site.json").read_text(encoding="utf-8"))
        versions = [
            tuple(int(part) for part in row["tag"].lstrip("v").split("."))
            for row in payload["apps"]["older"]
        ]
        self.assertEqual(versions, sorted(versions, reverse=True))
        # "Older" is strictly below the promoted card: a still-incomplete newer
        # release must not be presented as an older one while its APK uploads.
        stable = next(c for c in payload["apps"]["channels"] if c["id"] == "stable")
        for row in payload["apps"]["older"]:
            self.assertLess(
                release_version.compare_versions(row["tag"].lstrip("v"), stable["version"]),
                0,
                f"{row['tag']} is not older than stable {stable['version']}",
            )

    def test_a_four_part_stable_borrows_the_alias_mac_installers(self):
        # The canonical 1.0.6.1 publishes the APK; the Mac installers can only
        # carry a three-part version, so they live on the 1.0.7 alias release.
        def release(version, names):
            return {
                "tag": f"v{version}", "draft": False, "prerelease": False,
                "published_at": "2026-10-19T00:00:00Z",
                "html_url": f"https://github.com/x/releases/tag/v{version}",
                "assets": [
                    {"name": name, "size": 10,
                     "browser_download_url": f"https://github.com/x/v{version}/{name}"}
                    for name in names
                ],
            }
        canonical = release("1.0.6.1", [
            "PremiumTV-1.0.6.1-debug.apk", "SHA256SUMS-android.txt",
        ])
        alias = release("1.0.7", [
            "PremiumTV-1.0.7-debug.apk", "SHA256SUMS-android.txt",
            "PremiumTV-1.0.7-mac-arm64.dmg", "PremiumTV-1.0.7-mac-arm64.pkg",
            "PremiumTV-1.0.7-mac-x64.dmg", "PremiumTV-1.0.7-mac-x64.pkg",
            "SHA256SUMS-macos.txt",
        ])
        chosen = build_site_data.latest_complete_stable_release([canonical, alias])
        self.assertEqual(build_site_data.release_tag(chosen), "v1.0.6.1")
        channels, older = build_site_data.build_apps({}, [canonical, alias])
        stable = channels[0]
        self.assertEqual(stable["version"], "1.0.6.1")
        self.assertEqual(stable["macos_version"], "1.0.7")
        names = {asset["name"] for asset in stable["assets"]}
        self.assertIn("PremiumTV-1.0.6.1-debug.apk", names)
        self.assertIn("PremiumTV-1.0.7-mac-arm64.dmg", names)
        self.assertIn("PremiumTV-1.0.7-mac-x64.pkg", names)
        self.assertIn("SHA256SUMS-macos.txt", names)
        self.assertNotIn("PremiumTV-1.0.7-debug.apk", names,
                         "the alias APK must never replace the canonical download")
        self.assertEqual([row["tag"] for row in older], [])
        # Without the alias installers the release is incomplete, so the site
        # keeps advertising the previous complete stable instead.
        older_complete = release("1.0.6", [
            "PremiumTV-1.0.6-debug.apk",
            "PremiumTV-1.0.6-mac-arm64.dmg", "PremiumTV-1.0.6-mac-arm64.pkg",
            "PremiumTV-1.0.6-mac-x64.dmg", "PremiumTV-1.0.6-mac-x64.pkg",
        ])
        self.assertEqual(
            build_site_data.release_tag(
                build_site_data.latest_complete_stable_release([canonical, older_complete])),
            "v1.0.6")

    def test_release_asset_digest_survives_a_missing_build_out(self):
        version = "1.2.3"
        digest = "a" * 64
        names = [
            f"PremiumTV-{version}-debug.apk",
            f"PremiumTV-{version}-mac-arm64.dmg",
            f"PremiumTV-{version}-mac-arm64.pkg",
            f"PremiumTV-{version}-mac-x64.dmg",
            f"PremiumTV-{version}-mac-x64.pkg",
            f"PremiumTV-{version}-ios.ipa",
        ]
        release = {
            "tag_name": f"v{version}", "prerelease": False, "draft": False,
            "assets": [{"name": name, "size": 100, "digest": f"sha256:{digest}"}
                       for name in names],
        }
        channels, _ = build_site_data.build_apps({}, [release])
        self.assertEqual(channels[0]["version"], version)
        apk = next(a for a in channels[0]["assets"] if a["name"].endswith(".apk"))
        self.assertEqual(apk["sha256"], digest)
        self.assertEqual(build_site_data.asset_digest({"digest": "sha256:zzz"}), None)

        workflow = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
        self.assertIn("digest, browser_download_url", workflow)
        self.assertIn("gh workflow run pages.yml", workflow)
        self.assertIn("github.event_name != 'release'", workflow)

    def test_site_payload_and_feed_are_reproducible(self):
        payload_again, changelog_again = build_site_data.build_payload()
        self.assertEqual(self.payload["generated_utc"], payload_again["generated_utc"])
        self.assertEqual(build_site_data.write_feed(self.changelog),
                         build_site_data.write_feed(changelog_again))

    def test_lineup_preview_matches_the_published_playlist(self):
        lineup = self.payload["lineup"]
        entries = build_site_data.read_playlist_entries(
            ROOT / "playlists" / "PremiumTV.m3u")
        backups = [e for e in entries if build_site_data.BACKUP_NAME_RE.match(e["name"])]
        self.assertEqual(lineup["entries"], len(entries))
        self.assertEqual(lineup["unique_channels"], len(entries) - len(backups))
        self.assertEqual(lineup["backup_feeds"], len(backups))
        self.assertEqual(sum(g["channels"] for g in lineup["groups"]),
                         lineup["unique_channels"])
        self.assertEqual(sum(lineup["qualities"].values()), lineup["unique_channels"])
        # Every category is unique, has at least one sample, and links to a
        # real category file when one is published.
        names = [g["name"] for g in lineup["groups"]]
        self.assertEqual(len(names), len(set(names)))
        for group in lineup["groups"]:
            self.assertTrue(group["samples"], group["name"])
            self.assertFalse(group["samples"][0].startswith("["), group["name"])
            self.assertTrue(group["playlist_url"].startswith("https://raw.githubusercontent.com/"))
            if group["file"]:
                self.assertTrue((ROOT / group["file"]).is_file(), group["file"])
        # Featured channels are real playlist names, in the categories they
        # actually belong to, and never placeholder event titles.
        # A channel name can be published in more than one group once several
        # providers carry it, so resolve it the way the page does: the group the
        # featured brand belongs to wins, otherwise the first entry stands.
        brand_categories = {name.lower(): category for name, category in build_site_data.FEATURED_BRANDS}
        published = {}
        for e in entries:
            if build_site_data.BACKUP_NAME_RE.match(e["name"]):
                continue
            key = build_site_data.clean_channel_name(e["name"]).lower()
            wanted = brand_categories.get(key)
            if key not in published or (wanted and e["group"] == wanted
                                        and published[key]["group"] != wanted):
                published[key] = e
        self.assertGreaterEqual(len(lineup["featured"]), 10)
        for channel in lineup["featured"]:
            self.assertIn(channel["name"].lower(), published)
            self.assertEqual(channel["category"], published[channel["name"].lower()]["group"])
            self.assertFalse(channel["name"].startswith("["))

    def test_lineup_section_is_wired_into_the_page(self):
        page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        script = (ROOT / "docs" / "assets" / "app.js").read_text(encoding="utf-8")
        for marker in ('id="channels"', 'id="lineup-stats"', 'id="lineup-grid"',
                       'id="lineup-search"', 'href="#channels"'):
            self.assertIn(marker, page)
        self.assertIn("initLineup", script)
        self.assertIn("lineup.featured", script)

    def test_categories_are_a_list_with_the_count_small_on_the_right(self):
        # 1.0.8 layout contract on every surface that lists categories:
        # one row per category, channel count small at the right edge.
        site_js = (ROOT / "docs" / "assets" / "app.js").read_text(encoding="utf-8")
        site_css = (ROOT / "docs" / "assets" / "style.css").read_text(encoding="utf-8")
        self.assertIn("lineup-list", site_js)
        self.assertIn("lineup-count", site_js)
        self.assertIn(".lineup-count", site_css)
        hub_js = (ROOT / "hub" / "static" / "assets" / "app.js").read_text(encoding="utf-8")
        hub_css = (ROOT / "hub" / "static" / "assets" / "style.css").read_text(encoding="utf-8")
        self.assertIn("cat-list", hub_js)
        self.assertIn("cat-row", hub_js)
        self.assertIn(".cat-row .n", hub_css)
        home = (ROOT / "android" / "app" / "src" / "main" / "kotlin" / "com" /
                "premiumtv" / "app" / "ui" / "HomeScreen.kt").read_text(encoding="utf-8")
        self.assertIn("channel count sits small on the right", home)
        # 1.1.0: the tab is a side-by-side browser — a category rail on the
        # left and the selected category's channels in the pane beside it, each
        # pane carrying its own sort control.
        for marker in ("CategoryRail", "CategoryListRow", "ChannelGrid",
                       '"⇅ ${sort.label}"', '"Sort · ${channelSort.label}"'):
            self.assertIn(marker, home)
        sorting = (ROOT / "android" / "app" / "src" / "main" / "kotlin" / "com" /
                   "premiumtv" / "app" / "ui" / "Sorting.kt").read_text(encoding="utf-8")
        self.assertIn("enum class CategorySort", sorting)
        self.assertIn("enum class ChannelSort", sorting)
        mac_css = (ROOT / "macos" / "app" / "src" / "renderer" / "app.css").read_text(encoding="utf-8")
        self.assertIn(".cat .cat-count", mac_css)

    def test_download_page_and_deploy_workflow_cover_site_contract(self):
        page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        script = (ROOT / "docs" / "assets" / "app.js").read_text(encoding="utf-8")
        workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        for section in ('id="apps"', 'id="playlists"', 'id="changelog"'):
            self.assertIn(section, page)
        for asset in ('data/site-data.js', 'assets/style.css', 'assets/app.js', 'assets/qrcode.js'):
            self.assertIn(asset, page)
        self.assertIn("JSON.stringify(fresh) !== bakedSignature", script)
        for path in ('CHANGELOG.md', 'playlists/countries/**', 'playlists/report.json',
                     'playlists/STATUS.md', 'release:', 'workflow_run:',
                     'Scrape playlists', 'Quick playlist update', 'Deep link and guide check'):
            self.assertIn(path, workflow)
        self.assertIn("repos/${GITHUB_REPOSITORY}/releases?per_page=100", workflow)
        # actions/deploy-pages resolves the uploaded artifact through the
        # Actions API, so the job needs actions: read. Without it every deploy
        # failed with "No artifacts named github-pages were found for this
        # workflow run" after the site itself had already been uploaded.
        permissions = workflow.split("permissions:", 1)[1].split("concurrency:", 1)[0]
        for scope in ("contents: read", "pages: write", "id-token: write", "actions: read"):
            self.assertIn(scope, permissions)
        # The v5 deploy action has failed right after upload when its new
        # artifact service returned an empty list. Keep one official attempt,
        # then a REST fallback that creates the deployment from the artifact
        # ID, bypassing that lookup. The fallback is the retry path.
        upload = workflow.index("uses: actions/upload-pages-artifact")
        first = workflow.index("uses: actions/deploy-pages@v5", upload)
        fallback = workflow.index(
            "Retry the GitHub Pages deployment through the REST API", first)
        self.assertLess(upload, first)
        self.assertLess(first, fallback)
        self.assertEqual(workflow.count("uses: actions/deploy-pages@v5"), 1)
        self.assertNotIn("steps.deployment_retry", workflow)
        self.assertIn("pages/deployments", workflow)
        self.assertIn("ACTIONS_ID_TOKEN_REQUEST_URL", workflow)
        self.assertIn("::add-mask::$oidc_token", workflow)
        self.assertIn("--retry 3", workflow)
        self.assertIn("Waiting for the github-pages artifact", workflow)
        self.assertIn("seq 1 120", workflow)
        self.assertIn("deployment_failed|deployment_perms_error", workflow)
        # A successful Pages deployment still has to be visible at the live
        # URL; compare every generated data file with this run's build.
        smoke = workflow.index("Verify the live site serves this build", fallback)
        self.assertLess(fallback, smoke)
        self.assertIn("cmp -s", workflow)
        self.assertIn("site-data.js", workflow)
        self.assertIn("seq 1 18", workflow)
        self.assertIn("Live site data matches this build", workflow)
        # The fresh page must also link to live installers whose bytes match
        # the release's published sums.
        installers = workflow.index("Verify the stable installer downloads", smoke)
        self.assertLess(smoke, installers)
        self.assertIn("SHA256SUMS-android.txt", workflow)
        self.assertIn("SHA256SUMS-macos.txt", workflow)
        self.assertIn("--range 0-0", workflow)
        self.assertIn("content-range:", workflow)

    def test_the_published_site_address_is_the_one_github_serves(self):
        """A project Pages URL does not survive a repository rename.

        The repository was renamed PremiumTV1 -> PremiumTV on 2026-10-21, so
        /PremiumTV1/ stopped being a site while raw and API URLs kept resolving
        through GitHub's rename redirect. Every human-facing link - the site's
        own feed id, docs/README.md, the hub guide and the workflow summary -
        has to use the canonical address.
        """
        pages_url = self.payload["repo"]["pages_url"]
        self.assertEqual(pages_url, "https://cgyegcvcecvoc.github.io/PremiumTV/")
        for path in ("docs/README.md", "hub/DEPLOY.md", ".github/workflows/pages.yml"):
            text = (ROOT / path).read_text(encoding="utf-8")
            self.assertNotIn("github.io/PremiumTV1", text, path)
        feed = build_site_data.write_feed(self.changelog)
        self.assertIn(f"{pages_url}data/feed.xml", feed)

    def test_full_hub_is_built_and_published_on_pages(self):
        workflow = (ROOT / ".github/workflows/pages.yml").read_text()
        page = (ROOT / "docs/index.html").read_text()
        self.assertIn('href="hub/"', page)
        for required in ('"hub/**"', '"categories/**"', '"playlists/categories/**"',
                         'python hub/build_data.py', 'python hub/export_static.py',
                         'cp -a hub/dist/static-site docs/hub'):
            self.assertIn(required, workflow)
        self.assertLess(workflow.index('python hub/build_data.py'),
                        workflow.index('python hub/export_static.py'))
        self.assertLess(workflow.index('cp -a hub/dist/static-site docs/hub'),
                        workflow.index('uses: actions/upload-pages-artifact'))

    def test_changelog_parses_dated_headings_newest_first(self):
        self.assertGreaterEqual(len(self.changelog), 1)
        dates = [e["date"] for e in self.changelog]
        self.assertEqual(dates, sorted(dates, reverse=True))
        for entry in self.changelog:
            self.assertRegex(entry["date"], r"^\d{4}-\d{2}-\d{2}$")
            self.assertTrue(entry["title"])

    def test_feed_is_valid_atom_with_an_entry_per_changelog_item(self):
        xml = build_site_data.write_feed(self.changelog)
        root = ET.fromstring(xml)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        entries = root.findall("a:entry", ns)
        self.assertEqual(len(entries), len(self.changelog))
        ids = [e.findtext("a:id", "", ns) for e in entries]
        self.assertEqual(len(ids), len(set(ids)), "feed ids must be unique")

    def test_site_data_js_wraps_the_payload(self):
        text = build_site_data.render_site_data_js(self.payload)
        self.assertTrue(text.startswith("/*"))
        self.assertIn("window.SITE_DATA = ", text)
        self.assertTrue(text.rstrip().endswith("};"))


if __name__ == "__main__":
    unittest.main()
