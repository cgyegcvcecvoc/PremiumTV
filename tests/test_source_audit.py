"""The source audit measures marginal contribution and health, not tautologies."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import scraper  # noqa: E402
import source_audit  # noqa: E402


def channel(name, url, group="General", extra=()):
    return scraper.Channel(name=name, url=url, source="test",
                           attrs={"group-title": group}, extra=list(extra))


class NormalizeNameTest(unittest.TestCase):
    def test_quality_and_region_markers_do_not_make_a_new_channel(self):
        self.assertEqual(source_audit.normalize_name("WGAL 8 (NBC) - Lancaster PA (720p)"),
                         source_audit.normalize_name("WGAL 8 (NBC) - Lancaster PA (1080p)"))

    def test_parentheticals_and_punctuation_are_ignored(self):
        self.assertEqual(source_audit.normalize_name("MeTV Toons [Backup]"),
                         source_audit.normalize_name("metv toons"))

    def test_different_channels_stay_different(self):
        self.assertNotEqual(source_audit.normalize_name("MeTV"),
                            source_audit.normalize_name("MeTV Toons"))


class OwnersTest(unittest.TestCase):
    def test_a_shared_address_has_two_owners(self):
        by_source = {"a": ({"https://x.test/1.m3u8"}, {"one"}),
                     "b": ({"https://x.test/1.m3u8"}, {"one"})}
        url_owners, name_owners = source_audit.owners(by_source)
        self.assertEqual(url_owners["https://x.test/1.m3u8"], {"a", "b"})
        self.assertEqual(name_owners["one"], {"a", "b"})


class MeasureTest(unittest.TestCase):
    def test_exclusive_counts_only_addresses_no_sibling_carries(self):
        by_source = {
            "a": ({"https://x.test/1.m3u8", "https://x.test/2.m3u8"}, {"one", "two"}),
            "b": ({"https://x.test/2.m3u8"}, {"two"}),
        }
        url_owners, name_owners = source_audit.owners(by_source)
        corpus = {"https://x.test/1.m3u8", "https://x.test/2.m3u8"}
        names = {"one", "two"}
        row = source_audit.measure(by_source["a"][0], by_source["a"][1],
                                   corpus, names, url_owners, name_owners, "a")
        self.assertEqual(row["published"], 2)
        self.assertEqual(row["exclusive"], 1)
        self.assertEqual(row["exclusive_names"], 1)

    def test_an_address_outside_the_corpus_is_not_published(self):
        by_source = {"a": ({"https://x.test/dead.m3u8"}, {"dead"})}
        url_owners, name_owners = source_audit.owners(by_source)
        row = source_audit.measure(by_source["a"][0], by_source["a"][1],
                                   set(), set(), url_owners, name_owners, "a")
        self.assertEqual(row["published"], 0)
        self.assertEqual(row["exclusive"], 0)
        self.assertEqual(row["unpublished"], 1)

    def test_rotating_tokens_are_not_new_channel_names(self):
        channels = [channel("Pluto TV News", "https://pluto.test/1/master.m3u8?jwt=one"),
                    channel("Pluto TV News", "https://pluto.test/1/master.m3u8?jwt=two")]
        self.assertEqual(source_audit.keys_of(channels), (
            {"https://pluto.test/1/master.m3u8?jwt=one",
             "https://pluto.test/1/master.m3u8?jwt=two"},
            {"pluto tv news"}))


class VerdictTest(unittest.TestCase):
    def row(self, **overrides):
        base = {"entries": 100, "unique": 100, "published": 100,
                "exclusive": 0, "exclusive_names": 0, "unpublished": 0, "names": 100}
        base.update(overrides)
        return base

    def test_distinct_when_it_owns_published_feeds(self):
        self.assertEqual(source_audit.verdict(self.row(exclusive=7, published=10))[0], "distinct")

    def test_redundant_when_siblings_also_carry_everything(self):
        self.assertEqual(source_audit.verdict(self.row())[0], "redundant")

    def test_overlapping_when_nothing_reaches_the_playlist(self):
        self.assertEqual(source_audit.verdict(self.row(published=0, exclusive=0))[0], "overlapping")

    def test_pending_when_a_new_source_plays_but_is_not_published_yet(self):
        probe = {"sample": 6, "statuses": {"working": 6}}
        self.assertEqual(
            source_audit.verdict(self.row(published=0, exclusive=0), probe)[0], "pending")

    def test_unchecked_without_a_cached_copy(self):
        self.assertEqual(source_audit.verdict({"entries": None})[0], "unchecked")


class HealthTest(unittest.TestCase):
    def test_not_probed_without_a_sample(self):
        self.assertEqual(source_audit.health(None)[0], "not probed")

    def test_a_geo_blocked_sample_is_reported_but_not_condemned(self):
        state, detail = source_audit.health({"sample": 8, "statuses": {"dead": 8}})
        self.assertEqual(state, "failing")
        self.assertIn("geo-blocking", detail)

    def test_partial_and_ok_bands(self):
        self.assertEqual(source_audit.health({"sample": 8, "statuses": {"working": 7}})[0], "ok")
        self.assertEqual(source_audit.health({"sample": 8, "statuses": {"working": 5}})[0], "partial")


class LoadSourceTest(unittest.TestCase):
    def test_group_filters_are_applied_like_the_scrape(self):
        src = {"name": "filtered", "exclude_groups": ["Radio"]}
        channels = [channel("TV", "https://a.test/tv.m3u8", "TV"),
                    channel("Radio", "https://a.test/radio.m3u8", "Radio")]
        kept, removed, groups = scraper.filter_source_groups(channels, src)
        self.assertEqual(len(kept), 1)
        self.assertEqual(removed, 1)
        self.assertTrue(any("Radio" in group for group in groups))


if __name__ == "__main__":
    unittest.main()
