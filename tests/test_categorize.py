"""Offline tests for the category taxonomy (scripts/categorize.py)."""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import categorize  # noqa: E402
import scraper  # noqa: E402


def channel(name, group="", tvg_id="", url=None, country=""):
    attrs = {}
    if tvg_id:
        attrs["tvg-id"] = tvg_id
    if group:
        attrs["group-title"] = group
    if country:
        attrs["tvg-country"] = country
    return scraper.Channel(name=name, url=url or f"http://example.com/{abs(hash(name))}.m3u8",
                           source="test", attrs=attrs)


class ClassificationTest(unittest.TestCase):
    """The nine curated categories, recognised by what a channel actually is."""

    def test_nfl_network_is_sports_not_tv(self):
        # The regression this module exists for: the index shipped it in "TV".
        self.assertEqual(categorize.classify("NFL Network", "TV", "NFL.Network.HD.us2"),
                         "Sports")
        self.assertEqual(categorize.classify("[American Football] NFL Network | English (STRMCNTR)",
                                             "Live Events"), "Sports")

    def test_league_and_network_channels_are_sports(self):
        for name in ("ESPN", "ESPN2", "FS1", "Fox Sports 1", "CBS Sports Network",
                     "beIN Sports 1", "NBA TV", "MLB Network",
                     "Premier League TV", "UFC Fight Pass", "NASCAR on Fox"):
            with self.subTest(name=name):
                self.assertEqual(categorize.classify(name), "Sports")

    def test_nbc_sports_is_its_own_category(self):
        for name in ("NBC Sports", "NBC Sports Philadelphia", "Golf Channel", "NBCSN",
                     "Golf Channel Latin America"):
            with self.subTest(name=name):
                self.assertEqual(categorize.classify(name), "NBC Sports Channels")

    def test_network_families(self):
        self.assertEqual(categorize.classify("Fox News", "News"), "Fox Channels")
        self.assertEqual(categorize.classify("Fox 29 (WTXF) - Philadelphia PA (1080p)"),
                         "Fox Channels")
        self.assertEqual(categorize.classify("CBS News 24/7"), "CBS")
        self.assertEqual(categorize.classify("CBS 21 (WHP)"), "CBS")
        self.assertEqual(categorize.classify("NBC (Eastern Feed)"), "NBC")
        self.assertEqual(categorize.classify("CNBC"), "NBC")
        self.assertEqual(categorize.classify("Bravo Vault"), "NBC")

    def test_cartoons_are_not_kids(self):
        for name in ("Cartoon Network", "Boomerang", "Adult Swim", "MeTV Toons",
                     "Nicktoons", "Toonami", "Cartoonito"):
            with self.subTest(name=name):
                self.assertEqual(categorize.classify(name), "Cartoons")

    def test_pbs_and_game_shows_have_their_own_categories(self):
        self.assertEqual(categorize.classify("PBS Kids Eastern/Central (720p)"), "PBS")
        self.assertEqual(categorize.classify("WVIA PBS (1080p)"), "PBS")
        self.assertEqual(categorize.classify("Buzzr (1080p)", "Entertainment"), "Game Shows")
        self.assertEqual(categorize.classify("Game Show Network"), "Game Shows")

    def test_lifestyle_channels(self):
        for name in ("HGTV", "Food Network", "Travel Channel", "The Cooking Channel",
                     "Hallmark Channel"):
            with self.subTest(name=name):
                self.assertEqual(categorize.classify(name), "Lifestyle")

    def test_a_and_e_channels_share_one_category(self):
        # "Crime 360" used to be filed under Documentary because of the word
        # "crime"; A&E's own shows and channels all belong in one spot.
        for name in ("A&E Crime 360 (Pluto TV)", "Crime 360 (720p)",
                     "Cold Case Files by A&E (Roku)", "Crime & Investigation Network (US)",
                     "60 Days In by A&E (720p)", "Alone by History / A&E (720p)"):
            with self.subTest(name=name):
                self.assertEqual(categorize.classify(name, "Documentary"), "A&E Networks")
        # The broad documentary vocabulary still owns history/nature channels.
        self.assertEqual(categorize.classify("History Hit (720p)"), "Documentary")

    def test_bbc_america_is_entertainment_not_news(self):
        self.assertEqual(categorize.classify("BBC America", "News", "BBC.America.HD.us2"),
                         "Entertainment")
        self.assertEqual(categorize.classify("BBC News", "News"), "News")

    def test_kids_brand_stays_kids(self):
        self.assertEqual(categorize.classify("Nickelodeon (United States) (720p)", "TV"), "Kids")

    def test_classification_is_idempotent(self):
        """A second pass must not re-interpret an assigned category."""
        channels = [channel("NFL Network", "TV"), channel("PBS Kids", "Undefined")]
        categorize.assign_categories(channels)
        first = [item.attrs["group-title"] for item in channels]
        primary, backups = categorize.split_primary_backups(channels)
        self.assertEqual(first, [item.attrs["group-title"] for item in primary])

    def test_country_group_becomes_international(self):
        self.assertEqual(categorize.normalize_group("Italy"), "International")
        self.assertEqual(categorize.normalize_group("日本 Japan"), "International")

    def test_generic_groups_carry_nothing(self):
        for group in ("General", "Undefined", "TV", "", "Diversos"):
            with self.subTest(group=group):
                self.assertEqual(categorize.normalize_group(group), "")

    def test_decorated_groups_are_cleaned_up(self):
        self.assertEqual(categorize.normalize_group("Sports 🌍"), "Sports")
        self.assertEqual(categorize.normalize_group("Doc & History 🏛️"), "Documentary")
        self.assertEqual(categorize.normalize_group("Films 📽️"), "Movies")
        self.assertEqual(categorize.normalize_group("Music • Stingray"), "Music")
        self.assertEqual(categorize.normalize_group("Culture Education"), "Culture")
        self.assertEqual(categorize.normalize_group("Live Events"), "Sports")

    def test_unknown_channel_falls_back_to_its_region(self):
        self.assertEqual(categorize.classify("Kos TV (720p)", "General", "KosTV.gr@SD"), "Europe")
        self.assertEqual(categorize.classify("Almaty TV (576p)", "", "AlmatyTV.kz@SD"), "Asia")


class DuplicateCategoryFoldTest(unittest.TestCase):
    """Case-only and punctuation-only duplicate group titles fold together."""

    PAIRS = (
        ("GAME SHOWS", "Game Shows"),
        ("REALITY", "Reality"),
        ("EN ESPAÑOL", "En Español"),
        ("CRIME", "Crime"),
        ("Animals + Nature", "Animals & Nature"),
    )

    def test_case_and_punctuation_variants_fold_to_one_label(self):
        for variant, canonical in self.PAIRS:
            with self.subTest(variant=variant):
                self.assertEqual(categorize.fold_group_label(variant), canonical)
                self.assertEqual(categorize.normalize_group(variant), canonical)
                self.assertEqual(categorize.normalize_group(canonical), canonical)
                self.assertEqual(categorize.classify("Zzz Test 123", variant), canonical)
                self.assertFalse(categorize.is_canonical_group(variant))
                self.assertTrue(categorize.is_canonical_group(canonical))

    def test_backup_companions_fold_with_their_primary(self):
        for variant, canonical in self.PAIRS:
            primary_backup = categorize.backup_group(variant)
            canonical_backup = categorize.backup_group(canonical)
            with self.subTest(variant=primary_backup):
                self.assertEqual(categorize.fold_group_label(primary_backup), canonical_backup)
                self.assertEqual(categorize.normalize_group(primary_backup), canonical_backup)
                self.assertEqual(categorize.classify("Zzz Test 123", primary_backup), canonical)
                self.assertFalse(categorize.is_canonical_group(primary_backup))
                self.assertTrue(categorize.is_canonical_group(canonical_backup))

    def test_other_small_groups_keep_their_labels(self):
        for group in ("Crime Drama", "True Crime", "Competition Reality",
                      "Daytime + Game Shows", "Animals", "Nature", "Game Show"):
            with self.subTest(group=group):
                self.assertEqual(categorize.fold_group_label(group), "")
                self.assertEqual(categorize.normalize_group(group), group)


class BackupTest(unittest.TestCase):
    """Duplicate links become backups instead of cluttering the category."""

    def test_duplicates_move_to_the_backup_group(self):
        channels = [
            channel("NFL Network (1080p)", "TV", "NFL.Network.HD.us2", "http://a/1.m3u8"),
            channel("NFL Network (720p)", "TV", "NFL.Network.HD.us2", "http://b/2.m3u8"),
            channel("NFL Network (Alt)", "TV", "NFL.Network.HD.us2", "http://c/3.m3u8"),
        ]
        primary, backups = categorize.split_primary_backups(channels)
        self.assertEqual(len(primary), 1)
        self.assertEqual(len(backups), 2)
        self.assertEqual(primary[0].attrs["group-title"], "Sports")
        self.assertTrue(all(item.attrs["group-title"] == "Sports Backups" for item in backups))
        # The highest-quality link stays in front.
        self.assertEqual(primary[0].url, "http://a/1.m3u8")
        self.assertEqual([item.name for item in backups],
                         ["NFL Network (Backup 1)", "NFL Network (Backup 2)"])
        # Backups share the primary's guide id so a player keeps the schedule.
        self.assertTrue(all(item.attrs.get("tvg-id") == "NFL.Network.HD.us2"
                            for item in backups))

    def test_backup_names_stay_unique_across_name_casing(self):
        # The international MOVIEDOME feed and the US Moviedome feed clean up to
        # the same name in different case. Their spare links must not both be
        # published as "MOVIEDOME/Moviedome (Backup 1)".
        channels = [
            channel("MOVIEDOME", "Movies", "premiumtv.international.moviedome", "http://a/1", ""),
            channel("MOVIEDOME", "Movies", "premiumtv.international.moviedome", "http://a/2", ""),
            channel("Moviedome (720p)", "Movies", "Moviedome.us@Germany", "http://b/1", "US"),
            channel("Moviedome (540p)", "Movies", "Moviedome.us@Germany", "http://b/2", "US"),
        ]
        _, backups = categorize.split_primary_backups(channels)
        names = [item.name for item in backups]
        self.assertEqual(len(names), len(set(names)))
        lowered = [name.lower() for name in names]
        self.assertEqual(len(lowered), len(set(lowered)), names)

    def test_rebuilding_a_rebuilt_playlist_keeps_the_same_names(self):
        # The scraper publishes a playlist that a later pass may rebuild. Name
        # assignment must not depend on the order the spare names happen to be
        # in, or every rebuild would renumber the backups.
        channels = [
            channel("Billiard TV", "Sports", "premiumtv.international.billiard_tv", "http://a/1", ""),
            channel("Billiard TV", "Sports", "premiumtv.international.billiard_tv", "http://a/2", ""),
            channel("Billiard TV (1080p) [Geo-blocked]", "Sports", "BilliardTV.us@SD", "http://b/1", "US"),
            channel("Billiard TV (720p)", "Sports", "BilliardTV.us@SD", "http://b/2", "US"),
            channel("Бильярд (1080p)", "Sports", "premiumtv.international.billiard_tv", "http://c/1", "RU"),
            channel("Бильярд (720p)", "Sports", "premiumtv.international.billiard_tv", "http://c/2", "RU"),
        ]
        primary, backups = categorize.split_primary_backups(copy.deepcopy(channels))
        first = {ch.url: ch.name for ch in primary + backups}
        primary2, backups2 = categorize.split_primary_backups(copy.deepcopy(primary + backups))
        second = {ch.url: ch.name for ch in primary2 + backups2}
        self.assertEqual(first, second)

    def test_different_countries_stay_separate_channels(self):
        channels = [
            channel("Nickelodeon (720p)", "Kids", "Nickelodeon.us", "http://a/1.m3u8", "US"),
            channel("Nickelodeon (720p)", "Kids", "Nickelodeon.br", "http://b/2.m3u8", "BR"),
        ]
        primary, backups = categorize.split_primary_backups(channels)
        self.assertEqual(len(primary), 2)
        self.assertEqual(backups, [])

    def test_existing_backup_lineage_beats_conflicting_inferred_country(self):
        # Regression from the 2026-11-09 scrape: Monster Jam's primary carried
        # explicit PL metadata, while an already-published backup omitted
        # tvg-country and therefore resolved its shared ``.us`` guide id to US.
        # A rebuild promoted "Backup 5" into Sports as another primary, making
        # audit_backups --strict fail after every otherwise successful scrape.
        channels = [
            channel("Monster Jam (720p)", "Sports", "MonsterJam.us@SD",
                    "https://example.test/primary.m3u8", "PL"),
            channel("Monster Jam (Backup 5)", "Sports Backups", "MonsterJam.us@SD",
                    "https://example.test/backup.m3u8", ""),
        ]
        primary, backups = categorize.split_primary_backups(channels)
        self.assertEqual([item.url for item in primary],
                         ["https://example.test/primary.m3u8"])
        self.assertEqual([item.url for item in backups],
                         ["https://example.test/backup.m3u8"])
        self.assertEqual(backups[0].name, "Monster Jam (Backup 1)")
        self.assertEqual(backups[0].attrs["group-title"], "Sports Backups")

    def test_tagged_backup_does_not_cross_an_ambiguous_shared_id(self):
        # A bad upstream id reused by two real regional channels is not enough
        # to decide which one owns a tagged spare. Country separation wins.
        channels = [
            channel("Demo Sports", "Sports", "Demo.shared", "http://a/1", "US"),
            channel("Demo Sports", "Sports", "Demo.shared", "http://b/1", "BR"),
            channel("Demo Sports (Backup 1)", "Sports Backups", "Demo.shared", "http://c/1", "CA"),
        ]
        primary, backups = categorize.split_primary_backups(channels)
        self.assertEqual(len(primary), 3)
        self.assertEqual(backups, [])

    def test_blank_country_merges_with_the_named_feed(self):
        # An upstream entry with no tvg-country is the same station, not a
        # second channel: it must become a backup, not stand alone with no
        # feed to fail over to.
        channels = [
            channel("Fuel TV (1080p)", "Sports", "FuelTV.at", "http://a/1.m3u8", "AT"),
            channel("Fuel TV (720p)", "Sports", "FuelTV.at", "http://b/2.m3u8", ""),
        ]
        primary, backups = categorize.split_primary_backups(channels)
        self.assertEqual(len(primary), 1)
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].name, "Fuel TV (Backup 1)")
        self.assertEqual(backups[0].attrs.get("tvg-id"), "FuelTV.at")

    def test_blank_country_stays_own_group_when_countries_conflict(self):
        # With two different real countries present, an unknown-country entry
        # is ambiguous and must not be folded into either one.
        channels = [
            channel("ESPN2 (720p)", "Sports", "ESPN2.us", "http://a/1.m3u8", "US"),
            channel("ESPN2 (720p)", "Sports", "ESPN2.br", "http://b/2.m3u8", "BR"),
            channel("ESPN2 (540p)", "Sports", "ESPN2.unknown", "http://c/3.m3u8", ""),
        ]
        primary, backups = categorize.split_primary_backups(channels)
        self.assertEqual(len(primary), 3)
        self.assertEqual(backups, [])

    def test_max_backups_caps_the_spares(self):
        channels = [channel(f"NFL Network (feed {index})", "TV", url=f"http://x/{index}.m3u8")
                    for index in range(5)]
        primary, backups = categorize.split_primary_backups(channels, max_backups=2)
        self.assertEqual(len(primary), 1)
        self.assertEqual(len(backups), 2)

    def test_backup_names_stay_unique_when_two_feeds_share_a_display_name(self):
        # International and US feeds of the same station have different ids but
        # clean up to the same display name. Numbering used to restart at 1 for
        # each identity group, publishing two different streams as "X (Backup 1)".
        channels = [
            channel("World Poker Tour (1080p)", "Sports", "WorldPokerTour.us", "http://a/1", "US"),
            channel("World Poker Tour (720p)", "Sports", "WorldPokerTour.us", "http://a/2", "US"),
            channel("World Poker Tour (1080p)", "Sports", "world_poker_tour.de", "http://b/1", "DE"),
            channel("World Poker Tour (720p)", "Sports", "world_poker_tour.de", "http://b/2", "DE"),
        ]
        primary, backups = categorize.split_primary_backups(channels)
        self.assertEqual(len(primary), 2)
        self.assertEqual([item.name for item in backups],
                         ["World Poker Tour (Backup 1)", "World Poker Tour (Backup 2)"])

    def test_published_backups_rejoin_a_non_latin_primary(self):
        # Regression from the 2026-12-04 scrape: every rebuild republished the
        # same fault. A Cyrillic or Chinese title has no ASCII identity key, so
        # "<name> (Backup 1)" was read as a channel of its own, promoted to a
        # primary and renumbered - two streams published as "КФУ ТВ (Backup 1)"
        # and a channel whose spares ran from 3 to 10.
        channels = [
            channel("КФУ ТВ (1080p) [Not 24/7]", "Europe", "UniverTV.ru@SD", "http://a/1", "RU"),
            channel("КФУ ТВ (Backup 1)", "Europe Backups", "UniverTV.ru@SD", "http://a/2", ""),
            channel("КФУ ТВ (Backup 1)", "Europe Backups Backups", "UniverTV.ru@SD",
                    "http://a/3", ""),
            channel("白山新闻综合 [Geo-blocked]", "Other",
                    "premiumtv.international.geo_blocked", "http://c/1", ""),
            channel("白山新闻综合 (Backup 3)", "Other Backups",
                    "premiumtv.international.geo_blocked", "http://c/2", ""),
            channel("白山新闻综合 (Backup 4)", "Other Backups",
                    "premiumtv.international.geo_blocked", "http://c/3", ""),
        ]
        primary, backups = categorize.split_primary_backups(channels)
        self.assertEqual([item.url for item in primary], ["http://a/1", "http://c/1"])
        names = [item.name for item in backups]
        self.assertEqual(names, ["КФУ ТВ (Backup 1)", "КФУ ТВ (Backup 2)",
                                 "白山新闻综合 (Backup 1)", "白山新闻综合 (Backup 2)"])
        self.assertEqual(len(names), len(set(names)))
        self.assertTrue(all(not item.attrs["group-title"].endswith(" Backups Backups")
                            for item in primary + backups))

    def test_a_promoted_spare_loses_its_number(self):
        # The untagged primary left the playlist. The surviving spare leads the
        # channel and must not keep the number the first spare now uses.
        channels = [
            channel("КФУ ТВ (Backup 1)", "Europe Backups", "UniverTV.ru@SD", "http://a/2", "RU"),
            channel("КФУ ТВ (Backup 2)", "Europe Backups", "UniverTV.ru@SD", "http://a/3", "RU"),
        ]
        primary, backups = categorize.split_primary_backups(channels)
        self.assertEqual([item.name for item in primary], ["КФУ ТВ"])
        self.assertEqual([item.name for item in backups], ["КФУ ТВ (Backup 1)"])

    def test_an_inherited_backups_label_is_not_a_category(self):
        self.assertEqual(categorize.classify("Unknown Feed", "Europe Backups"), "Europe")


class ProviderDedupTest(unittest.TestCase):
    """TV-network copies of one channel become one channel plus backups."""

    def test_crime_360_folds_every_provider_into_one_channel(self):
        # The regression this rule exists for: the A&E shelf published six
        # "A&E Crime 360 (LG)" / "(Vizio)" / "(Xumo)" / "(Pluto TV)" entries
        # side by side, plus "Crime 360", "Crime 360 (720p)" and "Crime 360 by
        # A&E" under three more names. They are one channel.
        channels = [
            channel("A&E Crime 360", "A&E Networks", "", "http://a/0.m3u8", "US"),
            channel("A&E Crime 360 (LG)", "A&E Networks", "Crime360.us@LG", "http://a/1.m3u8", "US"),
            channel("A&E Crime 360 (Pluto TV)", "A&E Networks", "Crime360.us@SD", "http://a/2.m3u8", "US"),
            channel("A&E Crime 360 (Vizio)", "A&E Networks", "Crime360.us@Vizio", "http://a/3.m3u8", "US"),
            channel("A&E Crime 360 (Xumo)", "A&E Networks", "Crime360.us@Xumo", "http://a/4.m3u8", "US"),
            channel("Crime 360 by A&E", "A&E Networks", "", "http://a/5.m3u8", ""),
            channel("Crime 360 (720p)", "A&E Networks", "Crime360.us@SD", "http://a/6.m3u8", "US"),
            channel("Crime 360 (Canada)", "A&E Networks", "CA4700015P1", "http://ca/1.m3u8", "CA"),
        ]
        primary, backups = categorize.split_primary_backups(channels)
        # The seven US feeds are one channel; the Canadian network copy is a
        # second channel, not a backup.
        self.assertEqual(sorted(item.url for item in primary),
                         ["http://a/6.m3u8", "http://ca/1.m3u8"])
        self.assertEqual(primary[0].attrs["group-title"], "A&E Networks")
        self.assertEqual(len(backups), 6)
        self.assertTrue(all(item.attrs["group-title"] == "A&E Networks Backups"
                            for item in backups))
        # The one feed that claims a resolution is the best of them.
        self.assertEqual(primary[0].url, "http://a/6.m3u8")
        names = [item.name for item in backups]
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(names, [f"Crime 360 (Backup {index})" for index in range(1, 7)])

    def test_a_brand_suffix_is_not_a_quality_penalty(self):
        # "Crime 360 by A&E" used to score below "Crime 360 (Xumo)" because the
        # duplicate-marker penalty matched the "A&E" in the suffix.
        self.assertEqual(categorize.quality_score("Crime 360 by A&E"), 0)
        self.assertGreater(categorize.quality_score("Crime 360 (720p)"), 0)

    def test_regional_variants_stay_separate_channels(self):
        channels = [
            channel("Crime 360 (720p)", "A&E Networks", "Crime360.us@SD", "http://a/1", "US"),
            channel("Crime 360 (UK)", "A&E Networks", "Crime360.uk@SD", "http://b/1", "UK"),
            channel("Crime 360 (Canada)", "A&E Networks", "Crime360.ca@SD", "http://c/1", "CA"),
        ]
        primary, _ = categorize.split_primary_backups(channels)
        self.assertEqual(len(primary), 3)


class OrderTest(unittest.TestCase):
    """The published order is the curated order, backups right behind."""

    def test_curated_categories_come_first_in_order(self):
        counts = {category: 1 for category in categorize.CURATED_CATEGORIES}
        counts.update({"Music": 900, "News": 900, categorize.OTHER: 10})
        order = categorize.order_categories(counts)
        self.assertEqual(order[:len(categorize.CURATED_CATEGORIES)],
                         list(categorize.CURATED_CATEGORIES))
        self.assertEqual(order[-1], categorize.OTHER)

    def test_backup_group_follows_its_category(self):
        counts = {"Sports": 5, "Sports Backups": 2, "Music": 9, "Music Backups": 1}
        order = categorize.order_categories(counts)
        self.assertEqual(order, ["Sports", "Sports Backups", "Music", "Music Backups"])

    def test_long_tail_is_sorted_by_size(self):
        counts = {"Movies": 10, "Music": 900, "News": 90, "Sports": 1}
        order = categorize.order_categories(counts)
        self.assertEqual(order[-3:], ["Music", "News", "Movies"])

    def test_build_main_order_keeps_every_link(self):
        channels = [
            channel("NFL Network (1080p)", "TV", "NFL.Network.HD.us2", "http://a/1.m3u8"),
            channel("NFL Network (720p)", "TV", "NFL.Network.HD.us2", "http://b/2.m3u8"),
            channel("ESPN", "Sports", "ESPN.us", "http://e/5.m3u8"),
            channel("Fox News", "News", "FoxNews.us", "http://c/3.m3u8"),
            channel("Fox Business", "News", "FoxBusiness.us", "http://f/6.m3u8"),
            channel("Music Choice", "Music", "MusicChoice.us", "http://d/4.m3u8"),
            channel("MTV Music", "Music", "MTVMusic.us", "http://g/7.m3u8"),
        ]
        ordered = categorize.build_main_order(channels)
        self.assertEqual(len(ordered), 7)
        self.assertEqual([item.attrs["group-title"] for item in ordered],
                         ["Sports", "Sports", "Sports Backups", "Fox Channels",
                          "Fox Channels", "Music", "Music"])
        self.assertEqual(len({item.url for item in ordered}), 7)


class VotingTest(unittest.TestCase):
    """When this index says "General" and everyone else says "Music", Music wins."""

    def setUp(self):
        categorize.set_group_votes(None)

    def tearDown(self):
        categorize.set_group_votes(None)

    def test_vote_is_used_when_the_own_group_says_nothing(self):
        corpus = [channel("Kos TV (720p)", "General"), channel("Kos TV (720p)", "Music"),
                  channel("Kos TV (720p)", "Music")]
        categorize.set_group_votes(categorize.build_group_votes(corpus))
        self.assertEqual(categorize.classify("Kos TV (720p)", "General"), "Music")

    def test_own_group_wins_over_a_vote(self):
        corpus = [channel("Kos TV (720p)", "News"), channel("Kos TV (720p)", "Music")]
        categorize.set_group_votes(categorize.build_group_votes(corpus))
        self.assertEqual(categorize.classify("Kos TV (720p)", "News"), "News")

    def test_generic_groups_never_vote(self):
        corpus = [channel("Kos TV (720p)", "General"), channel("Kos TV (720p)", "Undefined")]
        votes = categorize.build_group_votes(corpus)
        self.assertEqual(votes, {})


class DuplicateUrlTest(unittest.TestCase):
    """One stream, one entry: the verifier treats a repeated URL as a fault."""

    def test_a_url_supported_name_survives(self):
        first = channel("Nickelodeon (Brazil) (480p)",
                        url="https://stmv2.srvif.com/nicktoons/nicktoons/playlist.m3u8")
        second = channel("NickToons Brasil (480p)",
                         url="https://stmv2.srvif.com/nicktoons/nicktoons/playlist.m3u8")
        kept, dropped = categorize.dedupe_urls([first, second])
        self.assertEqual(dropped, 1)
        self.assertEqual([item.name for item in kept], ["NickToons Brasil (480p)"])

    def test_first_entry_wins_when_the_url_supports_neither_name(self):
        first = channel("ESPN", url="http://example.com/a.m3u8")
        second = channel("ESPN (Backup 1)", url="http://example.com/a.m3u8")
        kept, dropped = categorize.dedupe_urls([first, second])
        self.assertEqual(dropped, 1)
        self.assertEqual([item.name for item in kept], ["ESPN"])

    def test_a_dropped_entry_still_passes_on_metadata(self):
        first = channel("NickToons Brasil", url="https://host/nicktoons/live.m3u8",
                        tvg_id="NickToons.br")
        second = channel("Nickelodeon Brazil", url="https://host/nicktoons/live.m3u8",
                         country="BR")
        kept, _ = categorize.dedupe_urls([first, second])
        self.assertEqual(kept[0].attrs.get("tvg-country"), "BR")

    def test_entries_without_a_url_are_dropped(self):
        empty = scraper.Channel(name="No URL", url="", source="test", attrs={})
        kept, dropped = categorize.dedupe_urls([empty])
        self.assertEqual(kept, [])
        self.assertEqual(dropped, 1)

    def test_distinct_urls_are_left_alone(self):
        kept, dropped = categorize.dedupe_urls([
            channel("ESPN", url="http://example.com/espn.m3u8"),
            channel("ESPN (Backup 1)", url="http://example.com/espn-2.m3u8")])
        self.assertEqual(dropped, 0)
        self.assertEqual(len(kept), 2)


class NamingTest(unittest.TestCase):

    def test_clean_display_name_drops_quality_tags(self):
        self.assertEqual(categorize.clean_display_name("NFL Network (1080p)"), "NFL Network")
        self.assertEqual(categorize.clean_display_name("A&E Latin America (Alt)"),
                         "A&E Latin America")
        # The distribution platform is a tag, not part of the station's name.
        self.assertEqual(categorize.clean_display_name("Fox News (Xumo) (720p)"), "Fox News")

    def test_provider_tags_collapse_to_one_channel(self):
        """One station seen through several free providers is one channel."""
        for name in ("A&E Crime 360", "A&E Crime 360 (LG)", "A&E Crime 360 (Pluto TV)",
                     "A&E Crime 360 (Vizio)", "A&E Crime 360 (Xumo)",
                     "A&E Crime 360 (Pluto TV Alt)", "A&E Crime 360 (Roku)",
                     "A&E Crime 360 (Samsung TV Plus)", "A&E Crime 360 (Tubi)",
                     "A&E Crime 360 (Plex)", "A&E Crime 360 (720p)"):
            with self.subTest(name=name):
                self.assertEqual(categorize.clean_display_name(name), "Crime 360")
        self.assertEqual(categorize.clean_display_name("Crime 360 by A&E"), "Crime 360")
        self.assertEqual(categorize.clean_display_name("Cold Case Files by A&E (Tubi)"),
                         "Cold Case Files")
        self.assertEqual(categorize.clean_display_name("Modern Marvels Presented by HISTORY"),
                         "Modern Marvels")
        self.assertEqual(categorize.clean_display_name("Home.Made.Nation by A&E (Samsung)"),
                         "Home.Made.Nation")

    def test_words_that_identify_another_channel_are_not_tags(self):
        """A country or region must keep two feeds apart; a resolution must not."""
        for name, cleaned in (
            ("Crime 360 (UK)", "Crime 360 (UK)"),
            ("Crime + Investigation Asia (720p)", "Crime + Investigation Asia"),
            ("History (Poland) (576i)", "History (Poland)"),
            ("A&E Networks Brazil", "A&E Networks Brazil"),
            ("A&E Latin America", "A&E Latin America"),
            ("A&E", "A&E"),
            ("A&E Latin America (1080p)", "A&E Latin America"),
            ("Crime & Investigation Network (US)", "Crime & Investigation Network (US)"),
            ("A&E Latin America Brazil (720p)", "A&E Latin America Brazil"),
        ):
            with self.subTest(name=name):
                self.assertEqual(categorize.clean_display_name(name), cleaned)
        # A brand word that starts the title is not a suffix.
        self.assertEqual(categorize.clean_display_name("Love Crime & History"),
                         "Love Crime & History")
        self.assertEqual(categorize.clean_display_name("History 2 Latin America (1080p)"),
                         "History 2 Latin America")

    def test_quality_score_prefers_higher_resolution(self):
        self.assertGreater(categorize.quality_score("NFL Network (1080p)"),
                           categorize.quality_score("NFL Network (480p)"))
        self.assertGreater(categorize.quality_score("NFL Network (720p)"),
                           categorize.quality_score("NFL Network (Backup)"))

    def test_channel_key_ignores_quality_but_not_country(self):
        self.assertEqual(categorize.channel_key("NFL Network (1080p)", "US"),
                         categorize.channel_key("NFL Network (720p)", "US"))
        self.assertNotEqual(categorize.channel_key("NFL Network", "US"),
                            categorize.channel_key("NFL Network", "BR"))

    def test_backup_group_naming(self):
        self.assertEqual(categorize.backup_group("Sports"), "Sports Backups")
        self.assertTrue(categorize.is_backup_group("Sports Backups"))
        self.assertEqual(categorize.base_category("Sports Backups"), "Sports")


class SingletonCategoryTest(unittest.TestCase):
    """1.1.37: a category with one channel is not a category.

    The upstream label only ever fit one stream, so the stream is filed on the
    shelf it would be filed under anyway, and the one-row dead end goes away.
    """

    def test_a_one_channel_category_moves_to_its_genre(self):
        lone = channel("Pet Collective", "Animals")
        # The destination shelf already exists in a real library; folding into
        # an empty one would just invent another single-channel category.
        moved = categorize.fold_singleton_groups(
            [lone, channel("Nature Docs", "Documentary")]
        )
        self.assertEqual([("Animals", "Documentary")], moved)
        self.assertEqual(lone.attrs["group-title"], "Documentary")
        self.assertEqual(lone.category, "Documentary")

    def test_a_genre_with_two_channels_is_left_alone(self):
        pair = [channel("Pet Collective", "Animals"),
                channel("EarthDay 365", "Animals")]
        self.assertEqual([], categorize.fold_singleton_groups(pair))
        self.assertEqual({c.attrs["group-title"] for c in pair}, {"Animals"})

    def test_a_lone_spare_follows_the_target_backups_shelf(self):
        spare = channel("Beyond Paranormal (Backup 1)", "Paranormal Backups")
        primaries = [channel("Beyond Paranormal (720p)", "Paranormal"),
                     channel("Tv Paranormal", "Paranormal")]
        shelves = [channel("Game Night", "Entertainment"),
                   channel("Movie Night", "Entertainment"),
                   channel("Game Night (Backup 1)", "Entertainment Backups")]
        moved = categorize.fold_singleton_groups([spare] + primaries + shelves)
        self.assertEqual([("Paranormal Backups", "Entertainment Backups")], moved)
        self.assertEqual(spare.attrs["group-title"], "Entertainment Backups")

    def test_a_lone_spare_never_folds_onto_the_primary_shelf(self):
        # Regression from the 2026-12-18 scrape: the Season's Greetings shelf
        # had one primary and one spare left. Folding the spare onto the
        # primary shelf made audit_backups --strict reject the published
        # playlist order, because a spare must stay in a Backups group.
        spare = channel("Season's Greetings (Backup 1)", "Season's Greetings Backups")
        primaries = [channel("Season's Greetings (1080p)", "Season's Greetings"),
                     channel("Season's Greetings (720p)", "Season's Greetings")]
        spares = [channel("Art Flix (Backup 1)", "Other Backups"),
                  channel("Retro TV (Backup 1)", "Other Backups")]
        moved = categorize.fold_singleton_groups([spare] + primaries + spares)
        self.assertEqual([("Season's Greetings Backups", "Other Backups")], moved)
        self.assertEqual(spare.attrs["group-title"], "Other Backups")
        self.assertTrue(categorize.is_backup_group(spare.attrs["group-title"]))
        self.assertEqual(spare.category, "Other Backups")
        self.assertNotEqual(spare.attrs["group-title"], "Season's Greetings")
        self.assertEqual({item.attrs["group-title"] for item in primaries},
                         {"Season's Greetings"})

    def test_an_orphan_spare_in_other_backups_becomes_the_channel(self):
        # The 2026-12-24 USA lists held one spare, "Entertains (Backup 1)",
        # after its primary feed left the playlist. A spare only ever shows
        # under its own channel, so alone in Other Backups it was unreachable;
        # it is published as the channel instead (issue #211).
        orphan = channel("Entertains (Backup 1)", "Other Backups",
                         "5e20b730f2f8d5003d739db7-69d57d295a891b1ff36c0c5c")
        shelves = [channel("CW", "Other"), channel("Laff TV", "Other")]
        moved = categorize.fold_singleton_groups([orphan] + shelves)
        self.assertEqual([("Other Backups", "Other")], moved)
        self.assertEqual(orphan.name, "Entertains")
        self.assertEqual(orphan.attrs["group-title"], "Other")
        self.assertFalse(categorize.is_backup_group(orphan.attrs["group-title"]))

    def test_a_spare_in_other_backups_stays_a_spare_while_its_primary_is_listed(self):
        spare = channel("Entertains (Backup 1)", "Other Backups")
        primary = channel("Entertains", "Other")
        shelves = [channel("CW", "Other"), channel("Laff TV", "Other"), primary]
        # No populated spare shelf exists in this fixture, so it stays where it
        # is; once a matching Backups shelf exists it moves there instead of
        # shipping as a one-channel Other Backups group (see the next test).
        self.assertEqual([], categorize.fold_singleton_groups([spare] + shelves))
        self.assertEqual(spare.attrs["group-title"], "Other Backups")
        self.assertTrue(categorize.is_backup_group(spare.attrs["group-title"]))

    def test_a_lone_non_orphan_spare_in_other_backups_joins_its_channel_backups_shelf(self):
        # The 2026-12-25 USA lists held Trace Latina (Backup 6) alone in Other
        # Backups while its primary was still listed. Issue #211: the spare
        # stays a spare, but moves to the populated United States Backups shelf
        # instead of spending a one-channel rail row on Other Backups.
        spare = channel("Trace Latina (Backup 6)", "Other Backups",
                        "TraceLatina.fr", country="US")
        primary = channel("Trace Latina", "Other", "TraceLatina.fr", country="US")
        shelves = [channel("CW", "Other"), channel("Laff TV", "Other"), primary,
                   channel("WGN America", "United States"),
                   channel("TBS", "United States"),
                   channel("WGN America (Backup 1)", "United States Backups"),
                   channel("TBS (Backup 1)", "United States Backups")]
        moved = categorize.fold_singleton_groups([spare] + shelves)
        self.assertEqual([("Other Backups", "United States Backups")], moved)
        self.assertEqual(spare.attrs["group-title"], "United States Backups")
        self.assertEqual(spare.category, "United States Backups")
        self.assertTrue(categorize.is_backup_group(spare.attrs["group-title"]))
        self.assertEqual(spare.name, "Trace Latina (Backup 6)", "it stays a spare")

    def test_a_spare_folded_into_an_empty_other_backups_uses_a_populated_backups_shelf(self):
        # A lone spare arriving from an unfiled Backups label must not create a
        # one-channel Other Backups group while its primary is still listed.
        spare = channel("Trace Latina (Backup 6)", "A Label Nobody Filed Backups",
                        "TraceLatina.fr", country="US")
        primary = channel("Trace Latina", "Other", "TraceLatina.fr", country="US")
        shelves = [channel("TBS", "United States"),
                   channel("WGN America", "United States"),
                   channel("TBS (Backup 1)", "United States Backups"),
                   channel("WGN America (Backup 1)", "United States Backups"), primary]
        moved = categorize.fold_singleton_groups([spare] + shelves)
        self.assertEqual([("A Label Nobody Filed Backups", "United States Backups")], moved)
        self.assertEqual(spare.attrs["group-title"], "United States Backups")

    def test_an_orphan_spare_from_an_unfiled_label_is_not_filed_under_another_backups_shelf(self):
        # With no primary listed it is an orphan, so it must keep the Other
        # Backups fallback rather than being dropped onto United States Backups.
        spare = channel("Mystery Box (Backup 1)", "A Label Nobody Filed Backups",
                        "MysteryBox.us", country="US")
        shelves = [channel("TBS", "United States"),
                   channel("WGN America", "United States"),
                   channel("TBS (Backup 1)", "United States Backups"),
                   channel("WGN America (Backup 1)", "United States Backups")]
        moved = categorize.fold_singleton_groups([spare] + shelves)
        self.assertEqual([("A Label Nobody Filed Backups", "Other Backups")], moved)
        self.assertEqual(spare.attrs["group-title"], "Other Backups")
        self.assertTrue(categorize.is_backup_group(spare.attrs["group-title"]))

    def test_an_empty_destination_folds_onto_the_other_bucket_not_a_largest_shelf(self):
        # The USA playlist has no "Australia" shelf: folding there would just
        # invent another one-channel category, and picking the largest shelf
        # would file the station under an unrelated genre. It joins the
        # defined Other bucket instead (issue #211 follow-up).
        lone = channel("Becker", "Au")
        shelves = [channel("News One", "News"), channel("News Two", "News")]
        moved = categorize.fold_singleton_groups([lone] + shelves)
        self.assertEqual([("Au", "Other")], moved)
        self.assertEqual(lone.attrs["group-title"], "Other")

    def test_a_curated_one_channel_shelf_stays_while_other_and_the_notice_stay(self):
        # A curated shelf is deliberate even with one channel: PBS Kids stays on
        # PBS. Other and the notice are buckets, not stations, and stay too.
        curated = channel("PBS Kids", "PBS")
        other = channel("Something Unfiled", "Other")
        notice = channel("Update PremiumTV", "PremiumTV Notice")
        notice.attrs["tvg-notice"] = "app-update"
        moved = categorize.fold_singleton_groups([curated, other, notice])
        self.assertEqual([], moved)
        self.assertEqual(curated.attrs["group-title"], "PBS")
        self.assertEqual(other.attrs["group-title"], "Other")
        self.assertEqual(notice.attrs["group-title"], "PremiumTV Notice")

    def test_a_curated_genre_shelf_with_one_channel_is_kept_deliberate(self):
        # A small country list can hold one movie channel; it belongs on the
        # Movies shelf, not on an unrelated shelf picked by size or in Other.
        movie = channel("RTSH Film", "Movies")
        spare = channel("RTSH Film (Backup 1)", "Movies Backups")
        shelves = [channel("News One", "News"), channel("News Two", "News"),
                   channel("Sport One", "Sports"), channel("Sport Two", "Sports"),
                   channel("News One (Backup 1)", "News Backups"),
                   channel("News Two (Backup 1)", "News Backups")]
        moved = categorize.fold_singleton_groups([movie, spare] + shelves)
        self.assertEqual([], moved)
        self.assertEqual(movie.attrs["group-title"], "Movies")
        self.assertEqual(spare.attrs["group-title"], "Movies Backups")

    def test_a_lone_spare_of_a_populated_region_shelf_joins_other_backups(self):
        # The 2026-12-23 scrape left one spare in North America Backups while
        # dozens of North America primaries kept their shelf. The populated
        # regional shelf is deliberate, but the lone spare must not spend a rail
        # row on itself; it joins Other Backups instead.
        spare = channel("WRUA-DT1 (Backup 1)", "North America Backups")
        primaries = [channel("Antena 7", "North America"),
                     channel("Canal 10", "North America")]
        buckets = [channel("Unfiled One (Backup 1)", "Other Backups"),
                   channel("Unfiled Two (Backup 1)", "Other Backups")]
        moved = categorize.fold_singleton_groups([spare] + primaries + buckets)
        self.assertEqual([("North America Backups", "Other Backups")], moved)
        self.assertEqual(spare.attrs["group-title"], "Other Backups")
        self.assertEqual(spare.category, "Other Backups")
        self.assertEqual({item.attrs["group-title"] for item in primaries},
                         {"North America"})

    def test_a_lone_local_tv_station_files_onto_news_and_its_spare_onto_news_backups(self):
        # The USA-only lists carry one local station (Boston 25) and its spare.
        # Issue #211: the station stays discoverable under the News parent
        # shelf; the spare follows to News Backups, never onto a primary shelf.
        lone = channel("Boston 25", "Local TV")
        spare = channel("Boston 25 (Backup 1)", "Local TV Backups")
        shelves = [channel("News One", "News"), channel("News Two", "News"),
                   channel("News One (Backup 1)", "News Backups"),
                   channel("News Two (Backup 1)", "News Backups")]
        moved = categorize.fold_singleton_groups([lone, spare] + shelves)
        self.assertEqual([("Local TV", "News"),
                          ("Local TV Backups", "News Backups")], moved)
        self.assertEqual(lone.attrs["group-title"], "News")
        self.assertEqual(spare.attrs["group-title"], "News Backups")

    def test_a_lone_review_label_and_its_spare_file_onto_international(self):
        # The BDIX source labels its Bangladeshi channels "Review". In the USA
        # lists only Biswa Bangla 24 survives, so the label held one channel and
        # its spare held one link - two rail rows for one station.
        lone = channel("Biswa Bangla 24", "Review")
        spare = channel("Biswa Bangla 24 (Backup 1)", "Review Backups")
        shelves = [channel("Channel 24", "International"),
                   channel("ATN Bangla", "International"),
                   channel("Channel 24 (Backup 1)", "International Backups"),
                   channel("ATN Bangla (Backup 1)", "International Backups")]
        moved = categorize.fold_singleton_groups([lone, spare] + shelves)
        self.assertEqual([("Review", "International"),
                          ("Review Backups", "International Backups")], moved)
        self.assertEqual(lone.attrs["group-title"], "International")
        self.assertEqual(spare.attrs["group-title"], "International Backups")

    def test_a_lone_india_channel_files_onto_asia(self):
        # The 2026-12-29 deep check left FloRacing 24/7 alone on the India
        # shelf in the USA-only lists: its source variant carries an IN
        # country, so the merged-playlist grouping files it under India
        # even in a USA list. A lone India entry files onto the parent
        # region shelf Asia when that shelf exists; where it does not (the
        # USA lists carry no Asia shelf) the Other bucket takes it instead,
        # as in the "Au" test above.
        lone = channel("FloRacing 24/7", "India")
        shelves = [channel("NHK World Japan", "Asia"),
                   channel("Arirang TV", "Asia")]
        moved = categorize.fold_singleton_groups([lone] + shelves)
        self.assertEqual([("India", "Asia")], moved)
        self.assertEqual(lone.attrs["group-title"], "Asia")

    def test_a_lone_animals_and_nature_spare_folds_to_documentary_backups(self):
        # The same deep check left "Dog Whisperer with Cesar Millan
        # (Backup 3)" alone in Animals & Nature Backups in the USA lists:
        # its geo-blocked primary is published outside the USA list, so the
        # spare is an orphan on a deliberate shelf. It stays a spare and
        # joins Documentary Backups, like the "animals" label above.
        spare = channel("Dog Whisperer with Cesar Millan (Backup 3)",
                        "Animals & Nature Backups")
        shelves = [channel("Nature Docs", "Documentary"),
                   channel("Planet Earth", "Documentary"),
                   channel("Nature Docs (Backup 1)", "Documentary Backups"),
                   channel("Planet Earth (Backup 1)", "Documentary Backups")]
        moved = categorize.fold_singleton_groups([spare] + shelves)
        self.assertEqual([("Animals & Nature Backups",
                           "Documentary Backups")], moved)
        self.assertEqual(spare.attrs["group-title"], "Documentary Backups")
        self.assertTrue(categorize.is_backup_group(spare.attrs["group-title"]))
        self.assertEqual(spare.name,
                         "Dog Whisperer with Cesar Millan (Backup 3)")

    def test_a_lone_local_now_crime_label_files_onto_drama(self):
        # Local Now's own "Crime & Drama" rail held one channel in the merged
        # playlist: ION Television. It joins the FAST drama shelf instead of
        # spending a rail row on one stream. The label arrives in Unicode small
        # capitals, so the table lookup has to survive that decoration.
        lone = channel("ION Television", "LᴏᴄᴀʟNᴏᴡ: Crime & Drama")
        shelves = [channel("Criminal Minds", "Drama"),
                   channel("Heartland", "Drama"),
                   channel("Rookie Blue", "Drama")]
        moved = categorize.fold_singleton_groups([lone] + shelves)
        self.assertEqual([("LᴏᴄᴀʟNᴏᴡ: Crime & Drama", "Drama")], moved)
        self.assertEqual(lone.attrs["group-title"], "Drama")

    def test_a_lone_spanish_region_label_files_onto_europe(self):
        lone = channel("Junta General del Principado de Asturias", "P. de Asturias")
        shelves = [channel("ARD", "Europe"), channel("TVE", "Europe")]
        moved = categorize.fold_singleton_groups([lone] + shelves)
        self.assertEqual([("P. de Asturias", "Europe")], moved)
        self.assertEqual(lone.attrs["group-title"], "Europe")

    def test_a_lone_valencian_spare_files_onto_europe_backups(self):
        # C. Valenciana keeps its primaries on their own shelf, but its Backups
        # group held one spare after the 2026-12-16 deep check. Filing the
        # region on Europe lets that lone spare join Europe Backups instead of
        # spending a rail row on one stream.
        spare = channel("Intercomarcal TV (Backup 1)", "C. Valenciana Backups")
        primaries = [channel("12tv Alicante", "C. Valenciana"),
                     channel("33TV", "C. Valenciana")]
        shelves = [channel("RTVE", "Europe"),
                   channel("ZDF", "Europe"),
                   channel("RTVE (Backup 1)", "Europe Backups"),
                   channel("ZDF (Backup 1)", "Europe Backups")]
        moved = categorize.fold_singleton_groups([spare] + primaries + shelves)
        self.assertEqual([("C. Valenciana Backups", "Europe Backups")], moved)
        self.assertEqual(spare.attrs["group-title"], "Europe Backups")
        self.assertEqual(spare.category, "Europe Backups")
        self.assertEqual({c.attrs["group-title"] for c in primaries}, {"C. Valenciana"})

    def test_a_lone_catalan_spare_files_onto_europe_backups(self):
        spare = channel("8TV (Backup 1)", "Cataluña Backups")
        primaries = [channel("3Cat", "Cataluña"), channel("24h Catalunya", "Cataluña")]
        shelves = [channel("RTVE", "Europe"), channel("ZDF", "Europe"),
                   channel("RTVE (Backup 1)", "Europe Backups"),
                   channel("ZDF (Backup 1)", "Europe Backups")]
        moved = categorize.fold_singleton_groups([spare] + primaries + shelves)
        self.assertEqual([("Cataluña Backups", "Europe Backups")], moved)
        self.assertEqual(spare.attrs["group-title"], "Europe Backups")
        self.assertEqual({c.attrs["group-title"] for c in primaries}, {"Cataluña"})

    def test_city_and_region_one_offs_fold_onto_their_shelf(self):
        # The merged playlist carried one rail row each for an Adelaide station,
        # a Brisbane station, a New Zealand stream filed under its continent and
        # a Murcia spare.
        adelaide = channel("Channel 44", "Adelaide")
        brisbane = channel("Channel 9 Gold Coast", "Brisbane")
        oceania = channel("Kordia TV", "Oceania")
        murcia = channel("Popular TV Murcia (Backup 1)", "R. de Murcia Backups")
        shelves = [
            channel("ABC", "Australia"),
            channel("SBS", "Australia"),
            channel("ABC (Backup 1)", "Australia Backups"),
            channel("SBS (Backup 1)", "Australia Backups"),
            channel("RTVE", "Europe"),
            channel("ZDF", "Europe"),
            channel("RTVE (Backup 1)", "Europe Backups"),
            channel("Al Jazeera", "International"),
            channel("DW", "International"),
            channel("Unfiled", "Other"),
        ]
        moved = categorize.fold_singleton_groups(
            [adelaide, brisbane, oceania, murcia] + shelves)
        self.assertEqual([("Adelaide", "Australia"),
                          ("Brisbane", "Australia"),
                          ("Oceania", "International"),
                          ("R. de Murcia Backups", "Europe Backups")], moved)
        self.assertEqual(adelaide.attrs["group-title"], "Australia")
        self.assertEqual(brisbane.attrs["group-title"], "Australia")
        self.assertEqual(oceania.attrs["group-title"], "International")
        self.assertEqual(murcia.attrs["group-title"], "Europe Backups")

    def test_an_unfiled_one_off_goes_to_the_other_bucket_not_the_largest_shelf(self):
        # Issue #211 follow-up: the structural guarantee stays, but an unfiled
        # label must not be dropped onto whichever shelf is largest.
        unknown = channel("Mystery Box", "A Label Nobody Filed")
        shelves = [channel("News One", "News"), channel("News Two", "News"),
                   channel("Sport One", "Sports"), channel("Sport Two", "Sports"),
                   channel("Sport Three", "Sports")]
        moved = categorize.fold_singleton_groups([unknown] + shelves)
        self.assertEqual([("A Label Nobody Filed", "Other")], moved)
        self.assertEqual(unknown.attrs["group-title"], "Other")

    def test_an_unfiled_spare_goes_to_the_other_backups_bucket_not_the_largest_one(self):
        spare = channel("Mystery Box (Backup 1)", "A Label Nobody Filed Backups")
        shelves = [channel("News One", "News"), channel("News Two", "News"),
                   channel("Sport One", "Sports"), channel("Sport Two", "Sports"),
                   channel("News One (Backup 1)", "News Backups"),
                   channel("News Two (Backup 1)", "News Backups"),
                   channel("Sport One (Backup 1)", "Sports Backups"),
                   channel("Sport Two (Backup 1)", "Sports Backups")]
        moved = categorize.fold_singleton_groups([spare] + shelves)
        self.assertEqual([("A Label Nobody Filed Backups", "Other Backups")], moved)
        self.assertEqual(spare.attrs["group-title"], "Other Backups")
        self.assertTrue(categorize.is_backup_group(spare.attrs["group-title"]))

    def test_an_unfiled_one_off_joins_an_existing_other_bucket(self):
        unknown = channel("Mystery Box", "A Label Nobody Filed")
        shelves = [channel("Unfiled One", "Other"), channel("Unfiled Two", "Other"),
                   channel("News One", "News"), channel("News Two", "News")]
        moved = categorize.fold_singleton_groups([unknown] + shelves)
        self.assertEqual([("A Label Nobody Filed", "Other")], moved)
        self.assertEqual(unknown.attrs["group-title"], "Other")

    def test_a_one_channel_playlist_keeps_its_only_shelf(self):
        unknown = channel("Mystery Box", "A Label Nobody Filed")
        self.assertEqual([], categorize.fold_singleton_groups([unknown]))
        self.assertEqual(unknown.attrs["group-title"], "A Label Nobody Filed")

    def test_ordering_leaves_no_one_channel_category(self):
        channels = [
            channel("Pet Collective", "Animals"),
            channel("Pet Collective (Backup 1)", "Animals Backups"),
            channel("Bowling TV", "Bowling"),
            channel("Triton Poker", "Card Games"),
            channel("Screen Dreams (720p)", "Relax"),
            channel("3ABN USA", "Religiosos"),
            channel("NFL Network", "Sports"),
            channel("ESPN", "Sports"),
            # An existing Backups shelf: a lone spare must join one of these
            # rather than a primary shelf. Unfiled spares go to Other Backups.
            channel("NFL Network (Backup 1)", "Sports Backups"),
            channel("ESPN (Backup 1)", "Sports Backups"),
            channel("Unfiled One (Backup 1)", "Other Backups"),
            channel("Unfiled Two (Backup 1)", "Other Backups"),
        ]
        ordered = categorize.build_main_order(channels)
        counts = categorize.category_counts(ordered)
        # The Other bucket (and its Backups bucket) is allowed to hold one
        # entry; every real shelf must have more than one channel.
        buckets = {categorize.OTHER, categorize.backup_group(categorize.OTHER)}
        singles = [group for group, count in counts.items()
                   if count == 1 and group not in buckets]
        self.assertEqual([], singles)
        self.assertEqual(len(channels), len(ordered))


if __name__ == "__main__":
    unittest.main()
