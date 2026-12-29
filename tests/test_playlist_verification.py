"""Offline tests for the one category/order contract and the verification tool.

Everything here runs without a network: the published files are the fixture, and
the questions are the ones ``scripts/verify_playlists.py`` asks about them -
is a group-title one the taxonomy would have written, is the file in the
published order, does a header advertise more guides than a player should
download, and does a published link survive the last deep check.
"""
import datetime as dt
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import categorize  # noqa: E402
import link_check  # noqa: E402
import resort_playlists  # noqa: E402
import scraper  # noqa: E402
import verify_playlists  # noqa: E402


def channel(name: str, url: str, group: str = "", **attrs) -> scraper.Channel:
    data = {"group-title": group, **attrs}
    return scraper.Channel(name=name, url=url, source="unit", attrs=data)


class CanonicalGroupTest(unittest.TestCase):
    """A group-title is canonical when scripts/categorize.py would have written it."""

    def test_generated_labels_are_canonical(self):
        for group in ("Sports", "Cartoons", "PBS", "Game Shows", "News", "Music",
                      "Sports Backups", "Other", "International", "United States",
                      "United Kingdom", "Europe", "Asia", "India"):
            with self.subTest(group=group):
                self.assertTrue(categorize.is_canonical_group(group))
                self.assertFalse(categorize.needs_normalization(group))

    def test_upstream_leftovers_are_not(self):
        for group in ("", "General", "Undefined", "TV", "Italy", "Films 📽️",
                      "Tv • Series 📺", "VOD Italy", "Buy Me a Coffee"):
            with self.subTest(group=group):
                self.assertFalse(categorize.is_canonical_group(group))
                self.assertTrue(categorize.needs_normalization(group))

    def test_a_backup_of_an_upstream_group_is_not_canonical(self):
        # "General Backups" is only canonical if "General" is, and it is not.
        self.assertFalse(categorize.is_canonical_group("General Backups"))

    def test_a_scratch_pile_label_is_not_canonical_even_though_it_passes_through(self):
        # Three published categories used to hold exactly one channel each, all
        # of them inherited from an index's scratch label: "TEST", "IPTV" and
        # "USA Channels". normalize_group leaves an unrecognised label alone, so
        # they looked intentional and were never re-classified.
        for group in ("TEST", "IPTV", "USA Channels", "US Channels", "IPTV LINKS"):
            with self.subTest(group=group):
                self.assertFalse(categorize.is_canonical_group(group))
                self.assertTrue(categorize.needs_normalization(group))
                self.assertIn(group.casefold(), categorize.DUMPING_GROUNDS)
        # A category that merely ends in the word is still a real category.
        for group in ("NBC Sports Channels", "Fox Channels", "Sports"):
            with self.subTest(group=group):
                self.assertTrue(categorize.is_canonical_group(group))

    def test_a_scratch_pile_channel_is_classified_from_its_name(self):
        # What the next scrape does with them: the name decides, and the group
        # disappears instead of becoming a category of one.
        self.assertEqual(categorize.classify("METV TOONS", "USA Channels"), "Cartoons")
        self.assertEqual(categorize.classify("NFL Network HD alliptvlinks.com", "TEST"), "Sports")


class OrderContractTest(unittest.TestCase):
    """order_channels and the key used by the offline tools must agree."""

    def test_key_and_order_are_the_same_rule(self):
        channels = [
            channel("ZZ News", "u1", "News"),
            channel("NFL Network", "u2", "Sports"),
            channel("NFL News", "u3", "Sports Backups"),
            channel("Odd One", "u4", "Game Shows"),
            channel("Unknown", "u5", categorize.OTHER),
        ]
        key = categorize.order_key_for(channels)
        self.assertEqual(sorted(channels, key=key), categorize.order_channels(channels))

    def test_curated_groups_lead_and_other_trails(self):
        channels = [channel("News A", "u1", "News"), channel("Sports A", "u2", "Sports"),
                    channel("Big Tail", "u3", "Movies"), channel("Big Tail 2", "u4", "Movies"),
                    channel("Loose", "u5", categorize.OTHER)]
        ordered = [ch.name for ch in categorize.order_channels(channels)]
        # Sports is curated so it leads; the tail (Movies, then News) is ordered by
        # size; Other is always last.
        self.assertEqual(ordered, ["Sports A", "Big Tail", "Big Tail 2", "News A", "Loose"])


class CanonicalizeChannelsTest(unittest.TestCase):
    def test_country_is_persisted_before_the_group_is_rewritten(self):
        # The upstream group is the only country signal, and it is about to be
        # replaced by a category - so the country has to be written down first.
        italy = channel("Rai 1", "http://x.test/rai.m3u8", "Italia 🇮🇹")
        usa = channel("ESPN", "http://x.test/espn.m3u8", "General", **{"tvg-country": "us"})
        counts = scraper.canonicalize_channels([italy, usa])
        self.assertEqual(usa.attrs["tvg-country"], "US")   # normalised to a code
        self.assertIn(italy.attrs["tvg-country"], ("IT", "Italy"))
        self.assertTrue(categorize.is_canonical_group(italy.attrs["group-title"]))
        self.assertEqual(sum(counts.values()), 2)

    def test_a_group_the_taxonomy_writes_is_left_alone(self):
        kept = channel("Local News", "http://x.test/a.m3u8", "United States")
        scraper.canonicalize_channels([kept])
        self.assertEqual(kept.attrs["group-title"], "United States")

    def test_an_upstream_group_is_reclassified_by_name(self):
        moved = channel("NFL Network", "http://x.test/nfl.m3u8", "General")
        scraper.canonicalize_channels([moved])
        self.assertEqual(moved.attrs["group-title"], "Sports")

    def test_duplicate_group_spellings_fold_and_keep_their_backup_role(self):
        primary = channel("Zzz Test 123", "u1", "EN ESPAÑOL")
        backup = channel("Zzz Test 123 (Backup 1)", "u2", "CRIME Backups")
        scraper.canonicalize_channels([primary, backup])
        self.assertEqual(primary.attrs["group-title"], "En Español")
        self.assertEqual(backup.attrs["group-title"], "Crime Backups")
        self.assertTrue(categorize.is_canonical_group(backup.attrs["group-title"]))

    def test_channels_end_in_the_published_order(self):
        channels = [channel("BB News", "u1", "News"), channel("AA Sports", "u2", "Sports"),
                    channel("CC News", "u3", "News")]
        scraper.canonicalize_channels(channels)
        self.assertEqual([ch.name for ch in channels], ["AA Sports", "BB News", "CC News"])

    def test_max_feeds_keeps_the_best_quality_first(self):
        channels = [channel("CNN (720p)", "u1", "News"), channel("CNN (1080p)", "u2", "News"),
                    channel("CNN (SD)", "u3", "News"), channel("Horn (1080p)", "u4", "News")]
        scraper.canonicalize_channels(channels, max_feeds=2)
        urls = {ch.url for ch in channels}
        self.assertIn("u2", urls)          # best quality of CNN survives
        self.assertIn("u1", urls)
        self.assertNotIn("u3", urls)       # the third CNN feed is dropped
        self.assertEqual(len(channels), 3)


class HeaderGuideCapTest(unittest.TestCase):
    def test_general_playlists_keep_the_merged_guide_and_two_fallbacks(self):
        guides = ["https://one.test/g1.xml", "https://two.test/g2.xml",
                  "https://three.test/g3.xml"] + [f"https://n.test/{i}.xml" for i in range(40)]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "list.m3u"
            scraper.write_m3u(path, [channel("ESPN", "u1", "Sports")], guides, "test")
            header = path.read_text().splitlines()[0]
            advertised = header.split('x-tvg-url="', 1)[1].rstrip('"').split(",")
            self.assertEqual(len(advertised), 1 + scraper.MAX_HEADER_GUIDES)
            self.assertEqual(advertised[0], scraper.SELF_EPG_URL)

    def test_a_country_playlist_is_not_touched(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "list.m3u"
            scraper.write_m3u(path, [channel("RAI", "u1", "News")],
                              ["https://country.test/it.xml"], "test", advertise_self=False)
            header = path.read_text().splitlines()[0]
            self.assertIn("https://country.test/it.xml", header)

    def test_trim_guides_only_trims_headers_that_lead_with_our_own_guide(self):
        repo = "https://raw.githubusercontent.com/o/r/main/EPG/PremiumTV.xml"
        header = [f'#EXTM3U x-tvg-url="{repo},' + ",".join(f"https://u.test/{i}.xml" for i in range(30)) + '"',
                  "# a note"]
        trimmed, removed = resort_playlists.trim_guides(header, 2)
        self.assertEqual(removed, 28)
        self.assertEqual(trimmed[0].count(","), 2)
        foreign = ['#EXTM3U x-tvg-url="https://someone.else/guide.xml,'
                   + ",".join(f"https://u.test/{i}.xml" for i in range(30)) + '"']
        self.assertEqual(resort_playlists.trim_guides(foreign, 2), (foreign, 0))
        self.assertEqual(resort_playlists.trim_guides(foreign, -1), (foreign, 0))


class DeepCheckEvidenceTest(unittest.TestCase):
    """A link the deep check called dead must not be published, and stale evidence is ignored."""

    def test_offline_and_invalid_urls_are_held_back(self):
        fresh = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=5)).isoformat(timespec="seconds")
        with tempfile.TemporaryDirectory() as tmp:
            checks = Path(tmp)
            (checks / "link-check.json").write_text(json.dumps({
                "finished_utc": fresh,
                "per_playlist": {
                    "playlists/PremiumTV.m3u": {"dead": [
                        {"url": "http://x.test/dead.m3u8", "status": "offline", "reason": "no route"},
                        {"url": "http://x.test/bad.m3u8", "status": "invalid", "reason": "not a playlist"},
                        {"url": "http://x.test/slow.m3u8", "status": "timeout"},
                    ]},
                },
            }), encoding="utf-8")
            dead = scraper.load_deep_check_dead(checks, 72.0)
        self.assertEqual(sorted(dead), ["http://x.test/bad.m3u8", "http://x.test/dead.m3u8"])
        channels = [channel("Dead", "http://x.test/dead.m3u8"), channel("Slow", "http://x.test/slow.m3u8")]
        with tempfile.TemporaryDirectory() as tmp:
            # re-write the file for the helper, then apply it to the channels
            checks = Path(tmp)
            (checks / "link-check.json").write_text(json.dumps({
                "finished_utc": fresh,
                "per_playlist": {"p": {"dead": [
                    {"url": "http://x.test/dead.m3u8", "status": "offline"}]}},
            }), encoding="utf-8")
            held = scraper.apply_deep_check_evidence(channels, checks, 72.0)
        self.assertEqual(held, 1)
        self.assertEqual(channels[0].status, "dead")
        self.assertIn("deep check", channels[0].reason)
        self.assertEqual(channels[1].status, "unchecked")

    def test_stale_evidence_is_ignored(self):
        old = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=10)).isoformat(timespec="seconds")
        with tempfile.TemporaryDirectory() as tmp:
            checks = Path(tmp)
            (checks / "link-check.json").write_text(json.dumps({
                "finished_utc": old,
                "dead": [{"url": "http://x.test/dead.m3u8", "status": "offline"}],
            }), encoding="utf-8")
            self.assertEqual(scraper.load_deep_check_dead(checks, 72.0), {})

    def test_default_deep_evidence_window_expires_after_three_days(self):
        old = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=4)).isoformat()
        with tempfile.TemporaryDirectory() as tmp:
            checks = Path(tmp)
            (checks / "link-check.json").write_text(json.dumps({
                "finished_utc": old,
                "dead": [{"url": "http://x.test/dead.m3u8", "status": "offline"}],
            }), encoding="utf-8")
            self.assertEqual(scraper.load_deep_check_dead(checks), {})
            self.assertEqual(scraper.load_deep_check_dead(checks, scraper.DEFAULT_DEEP_CHECK_DAYS * 24), {})
            self.assertIn("http://x.test/dead.m3u8", scraper.load_deep_check_dead(checks, 7 * 24))

    def test_later_deep_channel_hunt_clears_stale_dead_and_quarantine_evidence(self):
        url = "https://stream.example/recovered.m3u8"
        dead_at = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=3)
        working_at = dead_at + dt.timedelta(hours=1)
        dead_stamp = dead_at.isoformat(timespec="seconds")
        working_stamp = working_at.isoformat(timespec="seconds")
        with tempfile.TemporaryDirectory() as tmp:
            checks = Path(tmp)
            (checks / "link-check.json").write_text(json.dumps({
                "finished_utc": dead_stamp,
                "per_playlist": {"priority.m3u": {"dead": [
                    {"url": url, "status": "offline", "reason": "HTTP 404"},
                ]}},
            }), encoding="utf-8")
            quarantine = {
                "entries": {url: {
                    "name": "Recovered channel",
                    "last_seen_utc": dead_stamp,
                    "status": "offline",
                    "hits": 2,
                }},
            }
            (checks / "quarantine.json").write_text(json.dumps(quarantine), encoding="utf-8")
            (checks / "channel-hunt.json").write_text(json.dumps({
                "finished_utc": working_stamp,
                "targets": [{"results": [{
                    "url": url,
                    "status": "working",
                    "segment_ok": True,
                }]}],
            }), encoding="utf-8")

            self.assertEqual(scraper.load_deep_check_dead(checks, 72.0), {})
            self.assertEqual(scraper.load_quarantine(checks / "quarantine.json", 7.0), {})


class PatchRegroupsTest(unittest.TestCase):
    """A patched playlist comes back in the same order the scraper would publish."""

    def test_tidy_blocks_sorts_and_rewrites_raw_groups(self):
        text = "\n".join([
            "#EXTM3U",
            '#EXTINF:-1 tvg-id="Rai1.it" group-title="General",Rai 1',
            "http://x.test/rai.m3u8",
            '#EXTINF:-1 tvg-id="ESPN.us" group-title="TV",ESPN (1080p)',
            "http://x.test/espn.m3u8",
            '#EXTINF:-1 tvg-id="CNN.us" group-title="News",CNN',
            "http://x.test/cnn.m3u8",
            "",
        ])
        header, blocks = link_check.split_blocks(text)
        ordered, changed = link_check.tidy_blocks(blocks, "PremiumTV.m3u")
        names = [block.name for block in ordered]
        self.assertEqual(names, ["ESPN (1080p)", "Rai 1", "CNN"])  # curated first, then by size
        body = link_check.blocks_to_text(header, ordered)
        self.assertIn('group-title="Sports"', body)  # ESPN moved out of "TV"
        # "General" said nothing, so Rai 1 is placed by the only other signal it
        # carries - its .it tvg-id - which is a world region, not one "Other" pile.
        self.assertIn('group-title="Europe"', body)
        self.assertGreaterEqual(changed, 1)


class VerifyPlaylistTest(unittest.TestCase):
    """The report the workflows publish, and what --strict fails on."""

    def good_playlist(self) -> str:
        repo = "https://raw.githubusercontent.com/o/r/main/EPG/PremiumTV.xml"
        return "\n".join([
            f'#EXTM3U x-tvg-url="{repo}"',
            "# 2 channels - categories rebuilt 2026-12-20 22:15 UTC (2026-12-20 05:15 PM EST) - test",
            '#EXTINF:-1 tvg-id="ESPN.us" group-title="Sports",ESPN (1080p)',
            "http://x.test/espn.m3u8",
            '#EXTINF:-1 tvg-id="CNN.us" group-title="News",CNN',
            "http://x.test/cnn.m3u8",
            "",
        ])

    def report_for(self, text: str, dead: dict | None = None) -> dict:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            playlist = root / "list.m3u"
            playlist.write_text(text, encoding="utf-8")
            previous = verify_playlists.ROOT
            verify_playlists.ROOT = root
            try:
                return verify_playlists.verify_playlist(playlist, root / "EPG", dead or {}, {},
                                                       parse_epg=False)
            finally:
                verify_playlists.ROOT = previous

    def test_a_canonical_file_has_no_issues(self):
        report = self.report_for(self.good_playlist())
        self.assertEqual(report["issues"], [])
        self.assertEqual(report["out_of_order"], 0)
        self.assertEqual(report["entries"], 2)
        self.assertEqual(report["guides_advertised"], 1)

    def test_raw_groups_dead_links_and_a_fat_header_are_all_reported(self):
        repo = "https://raw.githubusercontent.com/o/r/main/EPG/PremiumTV.xml"
        padded = f'#EXTM3U x-tvg-url="{repo},' + ",".join(f"https://u.test/{i}.xml" for i in range(20)) + '"'
        text = "\n".join([
            padded,
            '#EXTINF:-1 tvg-id="CNN.us" group-title="News",CNN',
            "http://x.test/cnn.m3u8",
            '#EXTINF:-1 tvg-id="Rai1.it" group-title="Undefined",Rai 1',
            "http://x.test/dead.m3u8",
            '#EXTINF:-1 tvg-id="CNN.us" group-title="News",CNN again',
            "http://x.test/cnn.m3u8",
            "",
        ])
        report = self.report_for(text, dead={"http://x.test/dead.m3u8": "deep check: offline"})
        joined = " | ".join(report["issues"])
        self.assertIn("group the taxonomy never writes", joined)
        self.assertIn("duplicate URL", joined)
        self.assertIn("confirmed dead by the last deep check", joined)
        self.assertIn("advertises 21 guides", joined)
        self.assertEqual(len(report["dead_links"]), 1)
        self.assertGreater(report["out_of_order"], 0)

    def test_stale_header_count_is_reported(self):
        text = self.good_playlist().replace("# 2 channels", "# 5 channels")
        report = self.report_for(text)
        joined = " | ".join(report["issues"])
        self.assertIn("header says 5 channels, but list.m3u holds 2 channels", joined)

    def test_missing_header_count_is_reported(self):
        text = self.good_playlist().replace(
            "# 2 channels - categories rebuilt 2026-12-20 22:15 UTC (2026-12-20 05:15 PM EST) - test",
            "# working links")
        report = self.report_for(text)
        joined = " | ".join(report["issues"])
        self.assertIn("header has no channel count; 2 channels parsed", joined)

    def test_missing_ids_are_reported(self):
        text = "\n".join(['#EXTM3U', '#EXTINF:-1 group-title="News",No Id', "http://x.test/a.m3u8", ""])
        report = self.report_for(text)
        self.assertEqual(report["missing_tvg_id"], 1)
        self.assertEqual(report["missing_tvg_id_sample"], ["No Id"])

    def test_strict_run_on_a_touched_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "countries").mkdir()
            good = root / "PremiumTV.m3u"
            good.write_text(self.good_playlist(), encoding="utf-8")
            self.assertEqual(verify_playlists.main([ "--out", str(root), "--no-epg-parse",
                                                     "--strict"]), 0)
            good.write_text(
                "\n".join(['#EXTM3U', '#EXTINF:-1 tvg-id="X.us" group-title="General",X',
                           "http://x.test/x.m3u8", ""]), encoding="utf-8")
            self.assertEqual(verify_playlists.main(["--out", str(root), "--no-epg-parse",
                                                     "--strict"]), 1)
            # ...and the reports it promises exist afterwards
            self.assertTrue((root / "checks" / "VERIFY.md").exists())
            payload = json.loads((root / "checks" / "verify.json").read_text(encoding="utf-8"))
            self.assertEqual(payload["totals"]["playlists_with_issues"], 1)
            self.assertIn("curated_categories", payload)


class RestoredDecisionDriftTest(unittest.TestCase):
    """A restored triage decision must name a URL in the published playlist."""

    REPO = "https://raw.githubusercontent.com/o/r/main/EPG/PremiumTV.xml"

    def make_playlist(self, root: Path, url: str = "http://x.test/espn.m3u8") -> Path:
        main = root / "PremiumTV.m3u"
        main.write_text("\n".join([
            f'#EXTM3U x-tvg-url="{self.REPO}"',
            "# 1 channels - test",
            '#EXTINF:-1 tvg-id="ESPN.us" group-title="Sports",ESPN (1080p)',
            url,
            "",
        ]), encoding="utf-8")
        return main

    def write_ledger(self, root: Path, decisions: list[dict]) -> Path:
        checks = root / "checks"
        checks.mkdir(parents=True, exist_ok=True)
        path = checks / "link-triage-decisions.json"
        path.write_text(json.dumps({"decisions": decisions}), encoding="utf-8")
        return path

    def test_a_restored_url_in_the_playlist_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            main = self.make_playlist(root)
            ledger = self.write_ledger(root, [{
                "key": "espn|USA", "name": "ESPN", "decision": "restored",
                "restored_url": "http://x.test/espn.m3u8",
            }])
            result = verify_playlists.verify_restored_decisions(ledger, main)
        self.assertFalse(result["skipped"])
        self.assertEqual(result["restored"], 1)
        self.assertEqual(result["missing"], [])
        self.assertEqual(result["issues"], [])

    def test_missing_or_empty_restored_urls_are_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            main = self.make_playlist(root)
            ledger = self.write_ledger(root, [
                {"key": "nrk1|NORWAY", "name": "NRK 1", "decision": "restored",
                 "restored_url": "http://x.test/nrk1.m3u8"},
                {"key": "ici|CANADA", "name": "ICI", "decision": "restored",
                 "restored_url": None},
                {"key": "other|USA", "name": "Other", "decision": "dropped",
                 "restored_url": "http://x.test/other.m3u8"},
            ])
            result = verify_playlists.verify_restored_decisions(ledger, main)
        self.assertEqual(result["restored"], 2)
        self.assertEqual([item["key"] for item in result["missing"]],
                         ["nrk1|NORWAY", "ici|CANADA"])
        self.assertEqual(result["missing"][1]["restored_url"], "")
        joined = " | ".join(result["issues"])
        self.assertIn("2 restored triage decision(s)", joined)
        self.assertIn("nrk1|NORWAY", joined)
        self.assertIn("http://x.test/nrk1.m3u8", joined)
        self.assertIn("ici|CANADA", joined)
        self.assertIn("no restored_url", joined)

    def test_a_missing_ledger_is_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            main = self.make_playlist(root)
            result = verify_playlists.verify_restored_decisions(
                root / "checks" / "link-triage-decisions.json", main)
        self.assertTrue(result["skipped"])
        self.assertEqual(result["issues"], [])

    def test_strict_run_fails_when_a_restored_url_is_unpublished(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "countries").mkdir()
            self.make_playlist(root)
            ledger = self.write_ledger(root, [{
                "key": "espn|USA", "name": "ESPN", "decision": "restored",
                "restored_url": "http://x.test/espn.m3u8",
            }])
            args = ["--out", str(root), "--no-epg-parse", "--strict"]
            self.assertEqual(verify_playlists.main(args), 0)
            ledger.write_text(json.dumps({"decisions": [{
                "key": "nrk1|NORWAY", "name": "NRK 1", "decision": "restored",
                "restored_url": "http://x.test/unpublished.m3u8",
            }]}), encoding="utf-8")
            self.assertEqual(verify_playlists.main(args), 1)
            payload = json.loads((root / "checks" / "verify.json").read_text(encoding="utf-8"))
            self.assertEqual(payload["totals"]["restored_decisions_missing"], 1)
            self.assertEqual(payload["restored_decisions"]["missing"][0]["key"],
                             "nrk1|NORWAY")
            self.assertIn("Restored triage decisions",
                          (root / "checks" / "VERIFY.md").read_text(encoding="utf-8"))

    def test_corrupt_or_mis_shaped_ledger_fails_instead_of_passing(self):
        from unittest import mock
        cases = [
            ("not json at all", "cannot read triage decision ledger"),
            ("{\"decisions\": 5}", "expected a list of decisions"),
            ("[1, 2]", "every decision must be an object"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            main = self.make_playlist(root)
            ledger = root / "checks" / "link-triage-decisions.json"
            root.joinpath("checks").mkdir()
            for text, expected in cases:
                with self.subTest(text=text):
                    ledger.write_text(text, encoding="utf-8")
                    result = verify_playlists.verify_restored_decisions(ledger, main)
                    self.assertTrue(result["error"])
                    self.assertIn(expected, result["issues"][0])
            with mock.patch.object(Path, "read_text", side_effect=OSError("permission denied")):
                result = verify_playlists.verify_restored_decisions(ledger, main)
            self.assertIn("cannot read triage decision ledger", result["issues"][0])
            self.assertIn("permission denied", result["issues"][0])

    def test_strict_run_fails_when_the_ledger_is_corrupt(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "countries").mkdir()
            self.make_playlist(root)
            ledger = self.write_ledger(root, [{
                "key": "espn|USA", "name": "ESPN", "decision": "restored",
                "restored_url": "http://x.test/espn.m3u8",
            }])
            ledger.write_text("{broken", encoding="utf-8")
            code = verify_playlists.main(["--out", str(root), "--no-epg-parse",
                                         "--strict"])
            self.assertEqual(code, 1)
            payload = json.loads((root / "checks" / "verify.json").read_text(encoding="utf-8"))
            self.assertIn("cannot read triage decision ledger",
                          payload["restored_decisions"]["error"])
            self.assertIn("ledger error",
                          (root / "checks" / "VERIFY.md").read_text(encoding="utf-8"))


class EpgBuildHeaderPatchTest(unittest.TestCase):
    """The guide build patches headers too, and must honour the same allowance."""

    def test_patch_keeps_the_merged_guide_plus_the_shared_allowance(self):
        import epg_build
        raw = "https://raw.githubusercontent.com/o/r/main/EPG/PremiumTV.xml"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "PremiumTV.m3u"
            guides = ",".join([raw] + [f"https://u.test/{i}.xml" for i in range(40)])
            path.write_text(f'#EXTM3U x-tvg-url="{guides}"\n# a playlist\n', encoding="utf-8")
            epg_build.patch_playlists([path], raw, set(),
                                       max_fallbacks=scraper.MAX_HEADER_GUIDES)
            import re
            advertised = re.search(r'x-tvg-url="([^"]*)"', path.read_text()).group(1).split(",")
            self.assertEqual(advertised[0], raw)
            self.assertEqual(len(advertised), 1 + scraper.MAX_HEADER_GUIDES)
            # the two parsers agree on the default, so neither can widen the header back up
            self.assertEqual(epg_build.patch_playlists.__defaults__[1], scraper.MAX_HEADER_GUIDES)


class CommittedPlaylistsTest(unittest.TestCase):
    """The repository's own published files have to satisfy the same contract."""

    ROOT = Path(__file__).resolve().parents[1]

    def _channels(self, name: str):
        path = self.ROOT / "playlists" / name
        if not path.exists():
            self.skipTest(f"{name} is not checked in")
        text = path.read_text(encoding="utf-8", errors="replace")
        _, blocks = link_check.split_blocks(text)
        return [link_check.channel_from_block(block, name) for block in blocks]

    def test_main_playlist_uses_only_generated_groups(self):
        channels = self._channels("PremiumTV.m3u")
        self.assertGreater(len(channels), 1000)
        raw = sorted({ch.attrs.get("group-title", "") for ch in channels
                      if categorize.needs_normalization(ch.attrs.get("group-title", ""))})
        self.assertEqual(raw, [], f"upstream groups survived publishing: {raw[:10]}")

    def test_main_playlist_is_in_the_published_order(self):
        channels = self._channels("PremiumTV.m3u")
        expected = categorize.order_channels(channels)
        self.assertEqual([(ch.name, ch.url) for ch in channels],
                         [(ch.name, ch.url) for ch in expected],
                         "PremiumTV.m3u is not in the order scripts/categorize.py defines")

    def test_published_headers_do_not_advertise_hundreds_of_guides(self):
        import re
        for name in ("PremiumTV.m3u", "AE_Channels.m3u", "Priority_Channels.m3u",
                     "PremiumTV_all.m3u"):
            first = (self.ROOT / "playlists" / name).read_text(encoding="utf-8").splitlines()[0]
            match = re.search(r'x-tvg-url="([^"]*)"', first)
            guides = [item for item in (match.group(1).split(",") if match else []) if item.strip()]
            self.assertLessEqual(len(guides), 1 + scraper.MAX_HEADER_GUIDES,
                                 f"{name} advertises {len(guides)} guides")


if __name__ == "__main__":
    unittest.main()
