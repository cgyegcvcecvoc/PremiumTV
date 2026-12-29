#!/usr/bin/env python3
"""
One category system for every published playlist.

The daily scraper inherits whatever ``group-title`` the public indexes happen to
publish, which is why the player playlists ended up with 1647 "General",
872 "Undefined", 162 "TV" and a long tail of emoji-decorated one-offs - and why
NFL Network sat in "TV" instead of Sports.

This module replaces that with a single, ordered taxonomy:

    1. Sports
    2. Lifestyle
    3. Fox Channels
    4. CBS
    5. NBC
    6. NBC Sports Channels
    7. Cartoons
    8. PBS
    9. Game Shows

Every one of them is followed by its own "<category> Backups" group, so a
channel that stops playing has somewhere to fail over to and the player keeps
the two apart. Cartoons, PBS and Game Shows are categories of their own, as
requested; everything else in the library keeps a tidy, normalised group and is
listed *after* the nine curated ones instead of being thrown away.

Order is part of the contract: ``CURATED_CATEGORIES`` is the order the groups
appear in the file, not a set. Change the list and the playlist order changes
with it - no other file needs to be touched.

Usage:

    python scripts/categorize.py --audit playlists/PremiumTV.m3u
    python scripts/categorize.py --audit playlists/PremiumTV.m3u --show 40

    import categorize
    categorize.assign_categories(channels)      # set group-title on each channel
    ordered = categorize.build_main_order(channels)   # primary + backup groups
"""
from __future__ import annotations

import argparse
import collections
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

# --------------------------------------------------------------------------- #
# The taxonomy
# --------------------------------------------------------------------------- #
# The order of this list is the order of the groups in every published playlist.
CURATED_CATEGORIES: tuple[str, ...] = (
    "Sports",
    "Lifestyle",
    "Fox Channels",
    "CBS",
    "NBC",
    "NBC Sports Channels",
    "Cartoons",
    "PBS",
    "Game Shows",
)

BACKUP_SUFFIX = " Backups"
OTHER = "Other"

# Groups the upstream indexes use as a dumping ground. They carry no
# information, so they never survive normalisation - the channel is classified
# by what it actually is instead.
GENERIC_GROUPS = {
    "general", "undefined", "tv", "other", "misc", "miscellaneous", "unknown",
    "channels", "all", "n/a", "none", "default", "various", "diversos", "diverse",
    "varios", "variados", "outros", "otros", "autres", "sonstiges", "buy me a coffee",
    "donate", "support us",
    # Pluto publishes its CC test feed under "Testing" and a mislabeled stream
    # under "Test Test Test"; neither says what the channel is, so both are
    # dumping grounds like the rest of this set (1.1.39: each held a single
    # channel in the 2026-12-15 publish).
    "testing", "test test test",
    "",
}

# A compound group such as "Culture Education" or "Documentary News" is folded
# onto its first meaningful token, so the listing keeps a handful of stable
# labels instead of one group per upstream spelling.
CANONICAL_TOKENS = {
    "movies": "Movies", "movie": "Movies", "films": "Movies", "film": "Movies",
    "cinema": "Movies", "vod": "Movies", "classics": "Movies", "classicos": "Movies",
    "western": "Movies", "terror": "Movies", "horror": "Movies", "thriller": "Movies",
    "news": "News", "music": "Music", "kids": "Kids", "documentary": "Documentary",
    "documentaries": "Documentary", "religious": "Religious", "education": "Education",
    "culture": "Culture", "business": "Business", "entertainment": "Entertainment",
    "sports": "Sports", "sport": "Sports", "series": "Series", "novelas": "Series",
    "telenovelas": "Series", "comedy": "Comedy", "family": "Family",
    "classic": "Classic TV", "weather": "Weather", "legislative": "Legislative",
    "shopping": "Shopping", "shop": "Shopping", "anime": "Anime", "cartoons": "Cartoons",
    "animation": "Cartoons", "lifestyle": "Lifestyle", "travel": "Lifestyle",
    "science": "Documentary", "public": "Public TV", "local": "Local TV",
    "general": "", "tv": "", "and": "", "the": "",
}

# Country-named groups ("Italy", "Greece", "日本 Japan") are regional, not
# genres. The repository already publishes one playlist per country, so inside
# the main playlist they are folded into a single International group.
INTERNATIONAL = "International"

# Last-resort fallback: a channel nobody can classify by name still carries a
# country in its tvg-id ("KosTV.gr@SD"), so it lands in a world region instead
# of one giant "Other" bucket.
COUNTRY_REGION: dict[str, str] = {
    "ad": "Europe", "ae": "Asia", "af": "Asia", "ag": "North America", "al": "Europe",
    "am": "Asia", "ao": "Africa", "ar": "South America", "at": "Europe", "au": "Oceania",
    "aw": "North America", "az": "Asia", "ba": "Europe", "bb": "North America", "bd": "Asia",
    "be": "Europe", "bf": "Africa", "bg": "Europe", "bh": "Asia", "bi": "Africa",
    "bj": "Africa", "bm": "North America", "bn": "Asia", "bo": "South America",
    "bq": "North America", "br": "South America", "bs": "North America", "bt": "Asia",
    "bw": "Africa", "by": "Europe", "bz": "North America", "ca": "North America",
    "cd": "Africa", "cf": "Africa", "cg": "Africa", "ch": "Europe", "ci": "Africa",
    "cl": "South America", "cm": "Africa", "cn": "Asia", "co": "South America",
    "cr": "North America", "cu": "North America", "cv": "Africa", "cw": "North America",
    "cy": "Asia", "cz": "Europe", "de": "Europe", "dj": "Africa", "dk": "Europe",
    "dm": "North America", "do": "North America", "dz": "Africa", "ec": "South America",
    "ee": "Europe", "eg": "Africa", "er": "Africa", "es": "Europe", "et": "Africa",
    "fi": "Europe", "fj": "Oceania", "fo": "Europe", "fr": "Europe", "ga": "Africa",
    "gb": "Europe", "gd": "North America", "ge": "Asia", "gf": "South America", "gh": "Africa",
    "gi": "Europe", "gl": "North America", "gm": "Africa", "gn": "Africa",
    "gp": "North America", "gq": "Africa", "gr": "Europe", "gt": "North America",
    "gu": "Oceania", "gw": "Africa", "gy": "South America", "hk": "Asia",
    "hn": "North America", "hr": "Europe", "ht": "North America", "hu": "Europe", "id": "Asia",
    "ie": "Europe", "il": "Asia", "in": "Asia", "iq": "Asia", "ir": "Asia", "is": "Europe",
    "it": "Europe", "jm": "North America", "jo": "Asia", "jp": "Asia", "ke": "Africa",
    "kg": "Asia", "kh": "Asia", "kn": "North America", "kp": "Asia", "kr": "Asia",
    "kw": "Asia", "ky": "North America", "kz": "Asia", "la": "Asia", "lb": "Asia",
    "lc": "North America", "li": "Europe", "lk": "Asia", "lr": "Africa", "ls": "Africa",
    "lt": "Europe", "lu": "Europe", "lv": "Europe", "ly": "Africa", "ma": "Africa",
    "mc": "Europe", "md": "Europe", "me": "Europe", "mg": "Africa", "mk": "Europe",
    "ml": "Africa", "mm": "Asia", "mn": "Asia", "mo": "Asia", "mq": "North America",
    "mr": "Africa", "mt": "Europe", "mu": "Africa", "mv": "Asia", "mw": "Africa",
    "mx": "North America", "my": "Asia", "mz": "Africa", "na": "Africa", "ne": "Africa",
    "ng": "Africa", "ni": "North America", "nl": "Europe", "no": "Europe", "np": "Asia",
    "nz": "Oceania", "om": "Asia", "pa": "North America", "pe": "South America",
    "pf": "Oceania", "pg": "Oceania", "ph": "Asia", "pk": "Asia", "pl": "Europe",
    "pr": "North America", "ps": "Asia", "pt": "Europe", "py": "South America", "qa": "Asia",
    "re": "Africa", "ro": "Europe", "rs": "Europe", "ru": "Europe", "rw": "Africa",
    "sa": "Asia", "sd": "Africa", "se": "Europe", "sg": "Asia", "si": "Europe", "sk": "Europe",
    "sl": "Africa", "sm": "Europe", "sn": "Africa", "so": "Africa", "sr": "South America",
    "ss": "Africa", "sv": "North America", "sy": "Asia", "sz": "Africa", "td": "Africa",
    "tg": "Africa", "th": "Asia", "tj": "Asia", "tm": "Asia", "tn": "Africa", "tr": "Asia",
    "tt": "North America", "tw": "Asia", "tz": "Africa", "ua": "Europe", "ug": "Africa",
    "us": "North America", "uy": "South America", "uz": "Asia", "vc": "North America",
    "ve": "South America", "vg": "North America", "vi": "North America", "vn": "Asia",
    "vu": "Oceania", "ws": "Oceania", "xk": "Europe", "ye": "Asia", "za": "Africa",
    "zm": "Africa", "zw": "Africa"
}
COUNTRY_REGION.update({"us": "United States", "gb": "UK", "uk": "UK",
                       "ca": "Canada", "au": "Australia", "in": "India"})

# Case-only and punctuation-only duplicate group titles fold onto one
# spelling each. Only these five pairs are aliased: Crime Drama, True Crime,
# Game Show, Daytime + Game Shows, Competition Reality, Animals and Nature
# keep their own labels.
GROUP_ALIASES = {
    "game shows": "Game Shows",
    "reality": "Reality",
    "en español": "En Español",
    "crime": "Crime",
    "animals & nature": "Animals & Nature",
    "animals + nature": "Animals & Nature",
}

# Explicit group-title cleanups for groups that do carry information but are
# spelled inconsistently upstream ("VOD Italy", "Films 📽️", "Tv • Series 📺"...).
GROUP_SYNONYMS = {
    "vod": "Movies",
    "vod italy": "Movies",
    "vod movies": "Movies",
    "vod movies (en)": "Movies",
    "films": "Movies",
    "films • terror & sci-fi": "Movies",
    "films • clássicos & western": "Movies",
    "movies;series": "Movies",
    "series": "Series",
    "tv • series": "Series",
    "doc & history": "Documentary",
    "documentaries": "Documentary",
    "crime files": "Documentary",
    "music • stingray": "Music",
    "animation": "Cartoons",
    "anime": "Anime",
    "news;general": "News",
    "general;news": "News",
    "kids": "Kids",
    "kids 🧒🌎": "Kids",
    "tv • reality": "Lifestyle",
    "tv • lifestyles & travel": "Lifestyle",
    "shop": "Shopping",
    "legislative": "Legislative",
    "live events": "Sports",
    "local": "Local TV",
    "education": "Education",
    "culture": "Culture",
    "religious": "Religious",
    "business": "Business",
    "entertainment": "Entertainment",
    "documentary": "Documentary",
    "comedy": "Comedy",
    "classic": "Classic TV",
    "classic tv": "Classic TV",
    "family": "Family",
    "travel": "Lifestyle",
    "cooking": "Lifestyle",
    "outdoor": "Lifestyle",
}

# --------------------------------------------------------------------------- #
# Matching helpers
# --------------------------------------------------------------------------- #
def norm_text(value: str) -> str:
    """Lowercase, strip accents and punctuation: 'NFL Network (720p)' -> 'nfl network 720p'."""
    text = (value or "").lower()
    text = re.sub(r"[à-ɏ]", lambda m: _strip_accents(m.group()), text)
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def _strip_accents(chunk: str) -> str:
    import unicodedata
    decomposed = unicodedata.normalize("NFKD", chunk)
    return "".join(c for c in decomposed if not unicodedata.combining(c))


def norm_key(value: str) -> str:
    """Squeezed comparison key: 'MeTV Toons' -> 'metvtoons'."""
    return re.sub(r"[^a-z0-9]+", "", norm_text(value))


# ``normalize_group`` compares a cleaned group against GENERIC_GROUPS through
# norm_key, which squeezes spaces out ("Buy Me a Coffee" -> "buymeacoffee"). The
# set is squeezed the same way, otherwise a dumping ground written with spaces
# ("buy me a coffee", "donate", "buy me a coffee") never matches and gets published.
GENERIC_GROUP_KEYS = frozenset(norm_key(item) for item in GENERIC_GROUPS)


def _compile(fragments) -> re.Pattern:
    """Build one case-insensitive regex from fragments with safe word edges."""
    return re.compile(r"(?<![a-z0-9])(?:" + "|".join(fragments) + r")(?![a-z0-9])", re.IGNORECASE)


def _words(text: str) -> str:
    """Normalised text padded with spaces so ^/$ anchors behave like word edges."""
    return f" {norm_text(text)} "


# --------------------------------------------------------------------------- #
# Category vocabularies
# --------------------------------------------------------------------------- #
SPORTS = _compile([
    # US leagues / networks
    r"nfl", r"nba", r"wnba", r"mlb", r"nhl", r"mls", r"nfl network", r"nfl redzone",
    r"nfl red zone", r"nfl network hd", r"ncaa", r"ncaaf", r"ncaab", r"college football",
    r"college basketball", r"college sports", r"espn", r"espn2", r"espn3", r"espnu",
    r"espnews", r"espn plus", r"espn deportes", r"sec network", r"acc network",
    r"longhorn network", r"fox sports", r"fs1", r"fs2", r"fox soccer plus", r"fox deportes",
    r"big ten network", r"btn", r"cbs sports", r"cbs sports network", r"cbssports",
    r"stadium", r"stadium sports", r"bein", r"bein sports", r"bein max", r"dazn",
    r"eurosport", r"sky sports", r"sky sport", r"bt sport", r"tnt sports", r"tnt sport",
    r"premier sports", r"supersport(?:s)?", r"super sport", r"sportklub", r"arena sport",
    r"sport tv", r"sportsnet", r"tsn", r"rds", r"movistar deportes", r"tyc sports",
    r"dsports", r"directv sports", r"espn brasil", r"sportv", r"premiere fc", r"star sports",
    r"sony ten", r"sony six", r"willow", r"hotstar", r"tapmad", r"ptv sports", r"ary sports",
    r"geo super", r"azam sports", r"z sports", r"w-sport", r"fight sports", r"fight network",
    r"fight\+", r"fite",
    # Competitions
    r"fifa", r"uefa", r"champions league", r"europa league", r"premier league", r"la liga",
    r"serie a", r"bundesliga", r"ligue 1", r"eredivisie", r"super lig", r"liga mx",
    r"copa libertadores", r"copa america", r"world cup", r"nrl", r"afl", r"cfl", r"xfl",
    r"usfl", r"ipl", r"big bash", r"super bowl",
    # Combat / motors / endurance
    r"ufc", r"bellator", r"mma", r"pfl", r"one championship", r"wwe", r"aew",
    r"impact wrestling", r"ring of honor", r"roh", r"nxt", r"boxing", r"boxeo",
    r"kickboxing", r"muay thai", r"sumo", r"wrestling", r"lucha libre", r"glory",
    r"nascar", r"indycar", r"indy car", r"formula 1", r"f1", r"formula e", r"motogp",
    r"moto gp", r"motocross", r"supercross", r"speedway", r"world superbike", r"wsbk",
    r"rally tv", r"world rally", r"wrc", r"dakar", r"cycling", r"velo", r"tour de france",
    r"giro d'?italia", r"vuelta", r"triathlon", r"marathon",
    # Racquet / team / field sports
    r"tennis", r"atp", r"wta", r"grand slam", r"wimbledon", r"roland garros", r"golf",
    r"pga", r"lpga", r"ryder cup", r"cricket", r"kabaddi", r"badminton", r"table tennis",
    r"ping pong", r"hockey", r"football", r"futbol", r"futebol", r"soccer", r"baseball",
    r"beisbol", r"basketball", r"basquet", r"volleyball", r"voleibol", r"handball",
    r"balonmano", r"water polo", r"rugby", r"netball", r"lacrosse", r"field hockey",
    r"esports", r"e-sports", r"olympic(?:s)?", r"paralympic(?:s)?", r"pan american games",
    r"commonwealth games", r"horse racing", r"racing", r"turf", r"hipica", r"hipismo",
    r"polo", r"rodeo", r"bull riding", r"pbr", r"darts", r"snooker", r"billiards",
    r"surfing", r"surf", r"wsl", r"skiing", r"ski", r"snowboard(?:ing)?", r"biathlon",
    r"bobsleigh", r"luge", r"skeleton", r"figure skating", r"speed skating", r"curling",
    r"athletics", r"athletic", r"swimming", r"diving", r"gymnastics", r"rowing",
    r"sailing", r"equestrian", r"judo", r"karate", r"taekwondo", r"fencing",
    r"weightlifting", r"archery", r"shooting", r"climbing", r"skateboarding", r"bmx",
    r"体育", r"спорт",
    # Generic sport words (kept last: they only fire when nothing specific did)
    r"sports?", r"deportes", r"deportivos", r"esportes?", r"sporting", r"atletico",
])

NBC_SPORTS = _compile([
    r"nbc ?sports?", r"nbcsn", r"nbc sports network", r"nbc sports philadelphia",
    r"nbc sports boston", r"nbc sports bay area", r"nbc sports chicago",
    r"nbc sports washington", r"nbc sports northwest", r"nbc sports california",
    r"nbc sports philadelphia", r"golf channel", r"golf pass", r"olympic channel",
    r"peacock sports", r"telemundo deportes",
])

NBC_FAMILY = _compile([
    r"nbc", r"msnbc", r"cnbc", r"bravo", r"usa network", r"syfy", r"oxygen",
    r"telemundo", r"universo", r"nbclx", r"nbc news now", r"cozi tv", r"cozi",
    r"dateline", r"nbc american crimetimes", r"e!",
])

CBS_FAMILY = _compile([
    r"cbs", r"cbsn", r"cbs news", r"cbs reality", r"cbs justice", r"cbs drama",
    r"cbs action", r"cbs europa", r"paramount network", r"paramount plus",
])

FOX_FAMILY = _compile([
    r"fox", r"fox news", r"fox business", r"fox weather", r"fox soul", r"fox local",
    r"fox life", r"fox crime", r"fox comedy", r"fox movies", r"fox family",
    r"fox kids", r"fox action movies", r"mynetworktv", r"my network tv", r"movies!",
])

# A+E Networks is one brand family, and its channels belong in one category.
#
# Every A&E / A+E property is in this list - the flagship channels (A&E,
# History, Lifetime, LMN, FYI, VICE, Crime + Investigation), the FAST channels
# (Crime 360, Cold Case Files, The First 48, Storage Wars, Hoarders, 60 Days In,
# Home.Made.Nation, Crime ThrillHer, Live PD Greatest Shifts) and the regional
# feeds (A&E Latin America, History Asia, Lifetime Latin America). They used to
# scatter: "History Channel" and "Lifetime" fell into Documentary and Lifestyle
# because of the words in their names, while "Crime 360" landed in Documentary
# purely because of the word "crime". One rule, one shelf, nothing mixed.
#
# This runs before Documentary, Lifestyle and the long-tail brands, so a title
# like "True History" still needs its own exclusion below to stay a documentary.
# normalize_group() drops "&" and "/" to spaces, so patterns use "a e".
AE_NETWORKS = _compile([
    r"a e", r"a and e", r"ae networks", r"a\+e",
    # The linear channels and their regional feeds.
    r"history", r"lifetime", r"\blmn\b", r"lifetime movie network",
    r"\bfyi\b", r"\bvice\b", r"crime \+?investigation", r"crime and investigation",
    r"home ?made ?nation", r"perform", r"a e latin america",
    # The shows and FAST channels A+E Networks operates.
    r"crime 360", r"biography", r"60 days in", r"storage wars", r"hoarders",
    r"first 48", r"cold case files", r"crimes cults killers", r"chaos on cam",
    r"flipping nation", r"i survived", r"mysteries xplored", r"witness to justice",
    r"crime thrillher", r"beyond scared straight", r"dance moms", r"intervention",
    r"live pd", r"by history", r"history a e", r"classic car auctions by history",
    r"torque presented by history",
    # Library titles A+E Networks operates as channels in their own right. They
    # arrive without a brand word ("Ax Men", "Duck Dynasty"), so the title alone
    # has to place them; the "by A&E"/"by History" feeds matched already.
    r"ax men", r"duck dynasty", r"dog the bounty hunter", r"ice road truckers",
    r"xtreme outdoor", r"inside crime", r"mystery tv", r"world war tv",
])

# A documentary that merely has a brand word in its title is not an A+E channel.
# "History Hit" is a documentary service, "True History" is a documentary shelf;
# neither is operated by A+E Networks. Checked before AE_NETWORKS so the rule
# above can stay broad without swallowing them.
AE_EXCEPTIONS = _compile([
    r"history hit", r"true history", r"autentic history", r"history of",
    # History is a brand A+E licenses; these are other broadcasters' channels
    # and belong on the documentary shelf, not on A+E's.
    r"viasat history", r"viju history", r"history tv ?18", r"beyond history",
    r"history and warfare", r"love crime (?:&|and) history",
])

LIFESTYLE = _compile([
    r"hgtv", r"food network", r"cooking channel", r"tlc", r"travel channel",
    r"discovery life", r"destination america", r"magnolia network", r"magnolia",
    r"hallmark", r"lifetime", r"lmn", r"own", r"oprah", r"we tv", r"home & garden",
    r"home and garden", r"home", r"garden(?:ing)?", r"decor", r"interior", r"design",
    r"renovation", r"property", r"real estate", r"fashion", r"style", r"beauty",
    r"cosmetics", r"health", r"wellness", r"fitness", r"yoga", r"pilates", r"cooking",
    r"cook", r"kitchen", r"recipes", r"food", r"chef", r"grill", r"bbq", r"baking",
    r"wine", r"spirits", r"cocktails", r"travel", r"tourism", r"trip", r"holiday",
    r"adventure", r"outdoor(?:s)?", r"hunt(?:ing)?", r"fish(?:ing)?", r"camping",
    r"hiking", r"boating", r"rv", r"caravan", r"automotive", r"auto", r"cars",
    r"motor(?:cycle)?s?", r"bikes", r"pets", r"parenting", r"wedding", r"bridal",
    r"babies", r"craft(?:ing)?", r"diy", r"hobby", r"collectibles", r"antiques",
    r"auction", r"shopping", r"shop", r"qvc", r"hsn", r"jewel(?:ry)?",
    r"lifestyle", r"life style", r"reality", r"sportsman", r" Pursuit",
])

CARTOONS = _compile([
    r"cartoons?", r"toons?", r"boomerang", r"adult swim", r"toonami", r"cartoonito",
    r"animation", r"animated", r"animaniacs", r"looney tunes", r"anime",
    # Brands whose name does not contain a cartoon word edge ("nickTOONS").
    r"nick ?toons?", r"tom and jerry", r"scooby", r"spongebob", r"pokemon", r"ben 10",
    r"disney junior", r"disney jr", r"dreamworks channel",
])

PBS_CALLSIGNS = (
    "wvia", "witf", "wqed", "whyy", "wpsu", "wnet", "wgbh", "weta", "wedu", "wgte",
    "kqed", "kpbs", "koce", "ketc", "klru", "kcts", "wfyi", "wnit", "wnpt", "wmht",
    "wmfe", "wu ft", "wfsu", "wpbt", "wlrn", "wxel", "wusf", "wgcu", "wjct", "wvpt",
    "wbra", "whro", "wcte", "wljt", "wkno", "wkar", "wcmu", "wfwa", "wnin", "wtiu",
    "wyin", "wvut", "wsec", "wsiu", "will", "wtvp", "wqpt", "wmec", "wusi", "wqln",
    "wskg", "wxxi", "wmht", "wliw", "wliw21", "njmouth", "nj tv", "mpt", "mpbn",
    "iptv", "alabama public television", "wisconsin public television", "pioneer pbs",
    "twin cities pbs", "milwaukee pbs", "detroit public tv", "houston pbs",
)

PBS = _compile([r"pbs", r"public television", r"public tv", r"public broadcasting"] +
               [re.escape(call) for call in PBS_CALLSIGNS])

GAME_SHOWS = _compile([
    r"game shows?", r"game show network", r"gsn", r"buzzr", r"jeopardy",
    r"wheel of fortune", r"family feud", r"price is right", r"millionaire",
    r"deal or no deal", r"match game", r"cash cab", r"the chase", r"pyramid",
    r"quiz(?:zes)?", r"trivia", r"wheel of fortune", r"concentration",
])

# Brand groups for the long tail (after the curated categories, alphabetically
# ordered by size at write time). These keep the library browsable instead of
# dumping thousands of channels into "Other".
BRAND_GROUPS: list[tuple[str, re.Pattern]] = [
    ("Kids", _compile([
        r"nickelodeon", r"nick(?!elodeon)", r"nick jr", r"nick jr\.", r"disney channel",
        r"disney junior", r"disney xd", r"disneyjr", r"baby ?tv", r"babyfirst",
        r"cbeebies", r"cbbc", r"milkshake!", r"kidoodle", r"kids", r"kidz", r"children",
        r"junior", r"teen", r"teen nick", r"teennick", r"nickjr",
    ])),
    ("Movies", _compile([
        r"movies?", r"cinema", r"films?", r"vod", r"box office", r"hollywood",
        r"bollywood", r"nollywood", r"terror", r"thriller", r"horror", r"premiere(?:s)?",
        r"classics?", r"warner tv", r"axn", r"studio universal", r"tcm", r"amc",
        r"showtime", r"hbo", r"starz", r"cinemax", r"epix", r"flix", r"movieplex",
    ])),
    ("Music", _compile([
        r"music", r"mtv(?![a-z])", r"vh1", r"vevo", r"stingray", r"radio", r"karaoke",
        r"jazz", r"country music", r"hip hop", r"rock", r"charts", r"hits", r"tracy",
        r"club mtv", r"mtv live", r"cmt", r"much music",
    ])),
    ("Documentary", _compile([
        r"documentary", r"documentaries", r"discovery", r"history", r"national geographic",
        r"nat geo", r"animal planet", r"science", r"crime", r"investigation", r"wild(?:life)?",
        r"nature", r"smithsonian", r"curiosity", r"war", r"military",
    ])),
    ("Religious", _compile([
        r"church", r"gospel", r"faith", r"christian", r"catholic", r"islam(?:ic)?",
        r"muslim", r"quran", r"koran", r"hindu", r"buddhist", r"jewish", r"spiritual",
        r"prayer", r"bible", r"tbn", r"daystar", r"ewtn", r"religious", r"ministry",
        r"praise", r"worship", r"jesus", r"god tv", r"trinity", r"sikh", r"zoe tv",
    ])),
    ("Education", _compile([
        r"education(?:al)?", r"learning", r"school", r"university", r"lecture",
        r"academic", r"knowledge", r"teach(?:ing)?",
    ])),
    ("Business", _compile([
        r"business", r"bloomberg", r"finance", r"financial", r"markets?", r"trading",
        r"economy", r"forbes", r"invest(?:ing)?",
    ])),
    ("News", _compile([
        r"news", r"cnn", r"bbc", r"sky news", r"al ?jazeera", r"euronews", r"france 24",
        r"dw news", r"rt news", r"ndtv", r"times now", r"zee news", r"aaj tak",
        r"news18", r"news nation", r"newsnation", r"newsmax", r"oann", r"i24",
        r"trt world", r"nhk world", r"press(?:tv)?", r"journal", r"headlines", r"breaking",
    ])),
    ("Entertainment", _compile([
        r"entertainment", r"series", r"sitcom", r"comedy", r"drama", r"variety",
        r"talk show", r"celebrity", r"gossip", r"e! (?:news|entertainment)", r"reality",
        r"general entertainment", r"tv shows?",
    ])),
]

# --------------------------------------------------------------------------- #
# Cross-source group voting
# --------------------------------------------------------------------------- #
# Most channels are published by several indexes at once. When this playlist's
# own index tagged it "General" but three others tagged it "Music", the majority
# wins. The votes are learned from the corpus (playlists/PremiumTV_all.m3u, the
# source caches) by build_group_votes() and installed with set_group_votes().
_GROUP_VOTES: dict[str, collections.Counter] = {}


def set_group_votes(votes: dict[str, collections.Counter] | None) -> None:
    """Install (or clear) the learned group votes used as a fallback."""
    global _GROUP_VOTES
    _GROUP_VOTES = votes or {}


def build_group_votes(channels: list) -> dict[str, collections.Counter]:
    """Learn what each channel is from every index that publishes it."""
    votes: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for channel in channels:
        attrs = channel.attrs if hasattr(channel, "attrs") else {}
        group = normalize_group(str(attrs.get("group-title", "") or ""))
        if not group:
            continue
        key = norm_key(identity_name(_get(channel, "name")))
        if key:
            votes[key][group] += 1
    return votes


def lookup_group_vote(name: str) -> str:
    """The most common non-generic label other indexes gave this channel."""
    key = norm_key(identity_name(name))
    counter = _GROUP_VOTES.get(key)
    if not counter:
        return ""
    label, count = counter.most_common(1)[0]
    return label if count else ""


# Quality/duplication markers stripped from a name to recognise that two entries
# are the same channel, and to give the entry one clean display name.
_NOISE_PARENS = re.compile(
    r"\s*\((?:"
    r"2160[pi]|1440[pi]|1080[pi]|720p|576[pi]|480[pi]|360p|240p|4k|uhd|fhd|hd|sd|hdtv|hevc|h264|h265|"
    r"auto|mobile|high|low|mid|best|main|"
    r"(?:alt|alternate|backup|mirror|feed|link|stream|source|server|cdn)\s*\d*|"
    r"\d{3,4}p"
    r")\)\s*", re.IGNORECASE)
# Distribution platforms that only ever carry another operator's channel.
# "A&E Crime 360 (LG)", "Crime 360 by A&E" and "Crime 360 (720p)" are one
# channel seen through four free providers - LG Channels, Vizio, Xumo, Roku,
# Samsung TV Plus, Pluto TV, Tubi, Plex, Rakuten TV, Local Now - plus the brand
# name the channel's owner writes. Those tags stay in the display name (the
# LG/Xumo/Samsung feed really is a different stream, and a reader wants to know
# which one they picked), but they are ignored when deciding identity, so every
# provider copy folds into one channel with the best feed primary and the rest
# in "<category> Backups".
#
# Only platform words belong here. A word that identifies the broadcaster -
# "UK", "Latin America", "Poland", "Brasil" - must keep two feeds apart, which
# is why "Crime 360 (UK)" stays a second channel while "Crime 360 (Xumo)" does
# not. Tags are matched inside any bracket group, so "A&E Crime 360 (Pluto TV
# Alt)" and "Crime 360 by A&E" both resolve to "Crime 360".
_PROVIDER_TAGS = (
    # Free ad-supported TV services.
    r"pluto(?:\s*tv)?(?:\s*(?:alt|alternate|backup|mirror))?",
    r"(?:samsung|camsung)(?:\s*tv\s*plus)?",
    r"(?:vizio|lg|roku|xumo|plex|tubi|rakuten|stirr|fawesome|film\s*rise|haystack)",
    r"(?:lg|samsung|xumo|vizio)\s*channels?",
    r"local\s*now",
    r"google\s*tv",
    r"tcl(?:\s*tv\+?)?",
    r"freevee|imdb(?:\s*tv)?|amazon\s*(?:freevee|fire\s*tv)",
    r"\bfast\b",
    # The operator's own brand written as a suffix ("by A&E", "by History",
    # "Presented By History", "by A+E Networks (Samsung UK)").
    r"(?:by|from|presented\s*by)\s*(?:a\s*(?:&|\+|and|e)?\s*e(?:\s*networks?)?|history(?:\s*channel)?|lifetime|fyi|vice)",
    # Generic duplicate markers that are not a platform but mean "another copy".
    r"alt|alternate|backup|mirror",
)
_NOISE_PARENS = re.compile(
    r"\s*\(\s*(?:"
    r"2160[pi]|1440[pi]|1080[pi]|720p|576[pi]|480[pi]|360p|240p|4k|uhd|fhd|hd|sd|hdtv|hevc|h264|h265|"
    r"auto|mobile|high|low|mid|best|main|"
    r"(?:(?:" + "|".join(_PROVIDER_TAGS) + r")\s*)+|"
    r"(?:alt|alternate|backup|mirror|feed|link|stream|source|server|cdn)\s*\d*|"
    r"\d{3,4}p"
    r")\s*\)\s*", re.IGNORECASE)
# Status markers the upstream indexes put in square brackets. They say nothing
# about which channel this is, and they stop "NFL Network [Not 24/7]" from
# matching "NFL Network" in the guide.
# Brackets carry the same status markers and the same provider tags as
# parentheses ("WGAL 8 (NBC) - Lancaster PA (720p) [Local Now]"), so a provider
# copy is recognised whichever bracket the index used.
_NOISE_BRACKETS = re.compile(
    r"\s*\[(?:(?:not\s*24/?7|geo[- ]?blocked|offline|down|dead|new|hd|sd)"
    r"|(?:(?:" + "|".join(_PROVIDER_TAGS) + r")\s*)+)\]\s*",
    re.IGNORECASE)

# "by A&E" outside brackets is a brand suffix, not part of the channel's name:
# unwrap it so "Crime 360 by A&E" and "Crime 360 (720p)" are one channel. The
# brand word itself still ends the match early, so "Love Crime & History by
# A&E" and every other A+E property keeps its full name.
# The same brand written in front of a title ("A&E Crime 360", "A&E Live PD:
# Greatest Shifts") is the operator's name, not a different channel. Measured
# against the published library on 2026-11-25: the only names it changes are the
# Crime 360 and Live PD feeds, each of which has an unbranded twin - and it
# leaves a bare "A&E" and regional feeds ("A&E Latin America") alone.
# "A&E Latin America", "A&E Networks Brazil" and the bare "A&E" stay as they are:
# the brand plus a region is the channel's own name, not a prefix on a title.
_BRAND_REGIONS = r"(?:latin\s*america|latam|networks?|brasil|brazil|mexico|caribbean|europe|asia|india)"
_LEADING_BRAND = re.compile(
    r"^(?:a\s*&\s*e'?s?|a\s*e|a\+e|ae(?:\s*networks?)?)\s+(?=\S)(?!" + _BRAND_REGIONS + r"\b)",
    re.IGNORECASE)

_NOISE_BRAND_SUFFIX = re.compile(
    r"\s+(?:by|from|presented\s+by)\s+"
    r"(?:a\s*(?:&|\+|and|e)\s*e(?:\s*networks?)?|history(?:\s*channel)?|fyi|vice|lifetime)"
    r"(?=\s*$)",
    re.IGNORECASE)

_RESOLUTION_SCORE = (
    ("2160", 5), ("4k", 5), ("uhd", 5), ("1440", 4), ("1080", 3), ("720", 2),
    ("576", 1), ("480", 1), ("360", 0), ("240", 0),
)


# --------------------------------------------------------------------------- #
# Group normalisation
# --------------------------------------------------------------------------- #
def clean_group(raw: str) -> str:
    """Strip emoji/decoration from a group-title and collapse separators."""
    text = (raw or "").replace("​", " ").replace("﻿", " ")
    text = re.sub(r"[\U0001F000-\U0001FAFF☀-➿←-⇿️︎]", "", text)
    text = re.sub(r"[\u0300-\u036f]", "", text)
    text = text.replace("•", " ").replace("|", " ").replace("/", " ").replace(";", " ")
    text = re.sub(r"\s+", " ", text).strip(" -–—_:;,.·&")
    return text


_COUNTRY_NAMES: set[str] | None = None


def country_names() -> set[str]:
    """Country names known to the scraper, as squeezed comparison keys."""
    global _COUNTRY_NAMES
    if _COUNTRY_NAMES is None:
        names = set()
        try:
            import scraper
            names.update(scraper.COUNTRY_CODE_MAP.values())
        except Exception:  # noqa: BLE001 - the audit must work without the scraper
            pass
        names.update({
            "USA", "US", "UK", "United States", "United States of America", "International",
            "Columbia", "Turkyie", "Türkiye", "Korea", "South Korea", "North Korea",
            "Czech Republic", "Ivory Coast", "Cape Verde", "Latin America", "Arab World",
            "Caribbean",
        })
        _COUNTRY_NAMES = {norm_key(name) for name in names if name}
    return _COUNTRY_NAMES


def region_labels() -> set[str]:
    """Group names this module generates for a world region."""
    return set(COUNTRY_REGION.values()) | {INTERNATIONAL}


def is_country_group(cleaned: str) -> bool:
    """True when a group-title is really a region ("Italy", "日本 Japan").

    A region this module assigned ("United States", "Europe") is left alone:
    folding it into International would call American channels international.
    """
    whole = norm_key(cleaned)
    if whole in {norm_key(label) for label in region_labels()}:
        return False
    keys = country_names()
    if whole in keys:
        return True
    tokens = [norm_key(token) for token in cleaned.split()]
    return bool(tokens) and all(token in keys for token in tokens)


def fold_group_label(raw: str) -> str:
    """Canonical label for a folded duplicate group title, else ''.

    Handles the five case-only and punctuation-only duplicate pairs, including
    their ``Backups`` companions. Other labels are never matched.
    """
    cleaned = clean_group(raw)
    if not cleaned:
        return ""
    backup = cleaned.endswith(BACKUP_SUFFIX)
    base = cleaned[: -len(BACKUP_SUFFIX)] if backup else cleaned
    canonical = GROUP_ALIASES.get(base.lower())
    if not canonical:
        return ""
    return f"{canonical}{BACKUP_SUFFIX}" if backup else canonical


def normalize_group(raw: str) -> str:
    """Normalise an inherited group-title, or '' when it carries no information."""
    cleaned = clean_group(raw)
    if not cleaned:
        return ""
    key = norm_key(cleaned)
    if key in GENERIC_GROUP_KEYS:
        return ""
    if is_country_group(cleaned):
        return INTERNATIONAL
    lowered = cleaned.lower()
    if lowered in GROUP_SYNONYMS:
        return GROUP_SYNONYMS[lowered]
    if key in GROUP_SYNONYMS:
        return GROUP_SYNONYMS[key]
    folded = fold_group_label(cleaned)
    if folded:
        return folded

    # "Tv • Series 📺" -> "Series", "Music • Stingray" -> "Music",
    # "Culture Education" -> "Culture", "Terror & Sci-Fi" -> "Movies".
    tokens = [token for token in cleaned.split() if token]
    for token in tokens:
        mapped = CANONICAL_TOKENS.get(norm_key(token))
        if mapped:
            return mapped
    return cleaned


# --------------------------------------------------------------------------- #
# Classification
# --------------------------------------------------------------------------- #
_COUNTRY_CODES: dict[str, str] | None = None


def country_code_map() -> dict[str, str]:
    """Country name -> ISO code, built from the scraper's own table."""
    global _COUNTRY_CODES
    if _COUNTRY_CODES is None:
        codes: dict[str, str] = {}
        try:
            import scraper
            for code, name in scraper.COUNTRY_CODE_MAP.items():
                codes.setdefault(norm_key(name), code)
        except Exception:  # noqa: BLE001
            pass
        _COUNTRY_CODES = codes
    return _COUNTRY_CODES


def country_code(tvg_id: str = "", country: str = "") -> str:
    """Two-letter country code for a channel ('KosTV.gr@SD' -> 'gr')."""
    text = (country or "").strip()
    if len(text) == 2 and text.isalpha():
        return text.lower()
    match = re.search(r"\.([a-z]{2})(?:@|$)", (tvg_id or "").strip(), re.IGNORECASE)
    if match:
        return match.group(1).lower()
    if text:
        key = norm_key(text)
        if key in ("international", "unknown", "world", "global", "various"):
            return ""
        return country_code_map().get(key, "")
    return ""


def region_for(tvg_id: str = "", country: str = "") -> str:
    """World region for a channel, used when nothing else identifies its genre."""
    return COUNTRY_REGION.get(country_code(tvg_id, country), "")


def classify(name: str, group: str = "", tvg_id: str = "", url: str = "",
             country: str = "") -> str:
    """Return the category for one channel.

    The channel name decides first - that is what puts NFL Network in Sports
    instead of the "TV" bucket the index shipped it in. The inherited group is
    only consulted when the name is not recognisable.
    """
    name_text = _words(name)
    id_text = _words(tvg_id.replace(".", " ").replace("@", " "))

    # 1. Curated categories, most specific first.
    if PBS.search(name_text) or (tvg_id and PBS.search(id_text)):
        return "PBS"
    if GAME_SHOWS.search(name_text):
        return "Game Shows"
    if CARTOONS.search(name_text):
        return "Cartoons"
    # A&E runs before Lifestyle: "Home.Made.Nation by A&E" and "Xtreme Outdoor
    # by History / A&E" belong to the A&E shelf, not to the home/travel words
    # in their titles. Every A+E Networks property - History, Lifetime, LMN,
    # FYI, VICE, Crime 360 - is on that shelf too.
    if AE_NETWORKS.search(name_text) and not AE_EXCEPTIONS.search(name_text):
        return "A&E Networks"
    if NBC_SPORTS.search(name_text):
        return "NBC Sports Channels"
    if SPORTS.search(name_text) or (tvg_id and SPORTS.search(id_text)):
        return "Sports"
    if LIFESTYLE.search(name_text):
        return "Lifestyle"
    if NBC_FAMILY.search(name_text):
        return "NBC"
    if CBS_FAMILY.search(name_text):
        return "CBS"
    if FOX_FAMILY.search(name_text):
        return "Fox Channels"

    # 2. Recognisable brands in the long tail.
    # BBC America is an entertainment network, not a news channel; without
    # this rule the "BBC" keyword in the long-tail News pattern put it on the
    # News shelf. BBC News and the BBC's other news services still match News.
    if re.search(r"\bbbc america\b", name_text):
        return "Entertainment"
    for label, pattern in BRAND_GROUPS:
        if pattern.search(name_text):
            return label

    # 3. The inherited group can still be a curated one ("Sports 🌍",
    #    "Animation;Kids") even when the channel name is not recognisable.
    #    Folded duplicate labels ("REALITY", "CRIME Backups") resolve first, so
    #    "Reality" is not caught by the broader LIFESTYLE pattern below.
    folded_group = fold_group_label(group)
    if folded_group:
        return base_category(folded_group)
    group_text = _words(group)
    if group_text.strip():
        if PBS.search(group_text):
            return "PBS"
        if GAME_SHOWS.search(group_text):
            return "Game Shows"
        if CARTOONS.search(group_text):
            return "Cartoons"
        if NBC_SPORTS.search(group_text):
            return "NBC Sports Channels"
        if SPORTS.search(group_text):
            return "Sports"
        if LIFESTYLE.search(group_text):
            return "Lifestyle"

    # 4. The inherited group, when it says something else useful. A
    #    "<group> Backups" label is this module's own companion shelf, not a
    #    genre, so an entry that still carries one goes on the base category
    #    rather than starting a "... Backups Backups" group.
    normalized = normalize_group(group)
    if normalized:
        return base_category(normalized)

    # 5. What the other indexes that publish this channel call it.
    vote = lookup_group_vote(name)
    if vote:
        return vote

    # 6. Nothing identified it: fall back to where in the world it broadcasts,
    #    which beats one enormous "Other" bucket in a player.
    return region_for(tvg_id, country) or OTHER


def clean_display_name(name: str) -> str:
    """One stable display name for a channel: drop the quality/duplicate tags.

    The quality tag and the distribution-platform tag are removed so the same
    station seen through several free providers becomes one channel with
    backups ("A&E Crime 360 (LG)", "A&E Crime 360 (Pluto TV)", "Crime 360
    (720p)" -> "A&E Crime 360"), and a brand suffix goes too ("Crime 360 by
    A&E" -> "Crime 360"). Words that identify a *different* channel - a
    country, a region, a numbering - are never tags.
    """
    text = (name or "").strip()
    previous = None
    while previous != text:
        previous = text
        text = _NOISE_PARENS.sub(" ", text)
        text = _NOISE_BRACKETS.sub(" ", text).strip()
        text = _NOISE_BRAND_SUFFIX.sub("", text).strip()
        text = _LEADING_BRAND.sub("", text).strip()
    text = re.sub(r"\s{2,}", " ", text)
    return text or (name or "").strip()


def identity_name(name: str) -> str:
    """The name two entries must share to be the same channel.

    ``clean_display_name`` drops the quality, provider and ``(Backup N)`` tags,
    which is what lets a published spare rejoin its primary on the next rebuild.
    A title with no Latin letters (Chinese, Korean, Cyrillic) cleans down to a
    non-empty name whose ``norm_key`` is empty; identity keeps those letters
    through [identity_key] instead of falling back to the raw text, because the
    raw text still carries the ``(Backup N)`` tag that was just removed. A name
    that cleans down to nothing at all (blank, emoji only) keeps its raw
    spelling and is given a key of its own by the caller.
    """
    cleaned = clean_display_name(name).strip()
    return cleaned or (name or "").strip()


def identity_key(text: str) -> str:
    """Squeeze a display name for comparison, keeping every script's letters.

    ``norm_key`` keeps only ASCII letters and digits, so "КФУ ТВ" and
    "КФУ ТВ (Backup 1)" both key to "" - and the published backup was treated
    as a new channel that happened to share a name: it was promoted to a
    primary of its own, renumbered, and left a duplicate "(Backup 1)" beside a
    non-continuous run of numbers. Identity drops spacing and punctuation but
    keeps the letters, so a spare rejoins its primary in any script.
    """
    return re.sub(r"[\W_]+", "", (text or "").casefold())


def quality_score(name: str) -> int:
    """Higher is better: used to pick which duplicate becomes the main link.

    A tag in parentheses is only a *claim*: "(720p)" is a resolution, while
    "(LG)", "(Xumo)" or "(Pluto TV)" is the free provider the feed comes from.
    The claim is read from the raw name (so two feeds of one station still
    order by what they promise); the penalty below is read from the cleaned
    name, because "Alt"/"Backup" is dropped as a tag and an A+E brand suffix
    such as "by A&E" is not a duplicate marker at all.
    """
    lowered = (name or "").lower()
    score = 0
    for token, value in _RESOLUTION_SCORE:
        if token in lowered:
            score = max(score, value)
    if "hd" in lowered:
        score += 1
    if re.search(r"\b(alt|backup|mirror|feed ?\d|link ?\d)\b", clean_display_name(name).lower()):
        score -= 2
    return score


_URL_WORD = re.compile(r"[a-z0-9]{4,}")


def url_supports_name(name: str, url: str) -> bool:
    """True when a word of the channel name also appears in the URL.

    ``stmv2.srvif.com/nicktoons/...`` supports "NickToons Brasil", not
    "Nickelodeon (Brazil)" - which is how a repeated URL picks its survivor.
    """
    lowered = (url or "").lower()
    return any(word in lowered for word in _URL_WORD.findall(norm_text(name)))


def dedupe_urls(channels: list) -> tuple[list, int]:
    """Keep one entry per URL and return ``(channels, dropped)``.

    The published playlist must not list the same stream twice: the verifier
    calls a repeated URL a structural fault, so a re-publish has to resolve it
    instead of copying it forward. The survivor is the entry whose name the URL
    supports (better metadata wins by default); ties keep the first entry. A
    dropped entry still passes on metadata the survivor is missing, and an entry
    without a URL is dropped outright - it can never play.
    """
    best: dict[str, int] = {}
    output: list = []
    dropped = 0
    for item in channels:
        url = _get(item, "url").strip()
        if not url:
            dropped += 1
            continue
        index = best.get(url)
        if index is None:
            best[url] = len(output)
            output.append(item)
            continue
        dropped += 1
        survivor = output[index]
        if (url_supports_name(_get(item, "name"), url)
                and not url_supports_name(_get(survivor, "name"), url)):
            output[index] = item
            survivor = item
        if hasattr(survivor, "attrs") and hasattr(item, "attrs"):
            for key, value in item.attrs.items():
                if value and not survivor.attrs.get(key):
                    survivor.attrs[key] = value
    return output, dropped


def channel_key(name: str, country: str = "") -> str:
    """Identity of a channel across duplicate links."""
    return f"{norm_key(clean_display_name(name))}|{(country or '').strip().upper()}"


def backup_group(category: str) -> str:
    """The companion group holding the spare links for a category."""
    return f"{category}{BACKUP_SUFFIX}"


def is_backup_group(category: str) -> bool:
    return category.endswith(BACKUP_SUFFIX)


def base_category(category: str) -> str:
    return category[: -len(BACKUP_SUFFIX)] if is_backup_group(category) else category


# Labels an upstream index uses as a scratch pile rather than a category.
#
# ``TEST``, ``IPTV`` and ``USA Channels`` all came in through discovered
# playlists and stayed, because the last line of ``is_canonical_group`` accepts
# any label ``normalize_group`` leaves alone - and an unrecognised word is left
# alone by design, so that ``Italy 🇮🇹``-style regional groups keep their own
# meaning. A channel published under one of these gets a group no player can
# sort by, and three of them cost the published lineup three categories that
# hold one channel each. Listed here instead, they are re-classified from the
# channel name on the next run: METV TOONS lands on Cartoons, NFL Network HD on
# Sports, and the group disappears with nothing left in it.
DUMPING_GROUNDS = frozenset({
    "test", "iptv", "iptv links", "iptv channel", "usa channels", "us channels",
    "all iptv links", "channels", "other channels", "main channels",
})


def is_canonical_group(raw: str) -> bool:
    """True when ``raw`` is a label this module itself would write.

    Used by the offline tools (``rebuild_playlists.py``, ``resort_playlists.py``,
    ``verify_playlists.py``) to tell "already published in the taxonomy" from
    "still carrying an upstream dumping ground". ``General``, ``Undefined``,
    ``Tv • Series 📺`` and ``Italy 🇮🇹`` are not canonical; ``Sports``,
    ``Sports Backups``, ``United States`` and ``Other`` are.

    The test runs on the base of the label, because ``normalize_group`` folds a
    compound group onto its first recognised token (``"Kids Backups"`` would
    normalise to ``"Kids"``) - the `` Backups`` half is this module's own doing,
    so it is taken apart before the label is judged.
    """
    group = (raw or "").strip()
    if not group:
        return False
    base = base_category(group)
    if is_backup_group(group) and backup_group(base) != group:
        return False  # "Sports Backups Extra" is not a group this module writes
    if base in CURATED_CATEGORIES or base in {OTHER, INTERNATIONAL}:
        return True
    if base in region_labels():
        return True
    if base.casefold() in DUMPING_GROUNDS:
        return False
    return normalize_group(base) == base


def needs_normalization(raw: str) -> bool:
    """True when a group-title has to be re-classified before it is published."""
    return not is_canonical_group(raw)


# --------------------------------------------------------------------------- #
# Applying the taxonomy to channels
# --------------------------------------------------------------------------- #
def _get(channel, attr: str) -> str:
    value = getattr(channel, attr, None)
    return value if isinstance(value, str) else ""


def category_of(channel) -> str:
    """The taxonomy category already assigned to a channel ('' when not yet set)."""
    value = getattr(channel, "category", "")
    return value if isinstance(value, str) and value else ""


def is_app_notice(channel) -> bool:
    """True for the end-of-support notice entry, which is not a channel.

    The legacy USA feed carries one sanctioned entry marked
    ``tvg-notice="app-update"``; every current app drops it. It must survive a
    rebuild untouched and must never be classified, moved or counted as a
    category of its own.
    """
    attrs = getattr(channel, "attrs", None)
    return bool(isinstance(attrs, dict) and attrs.get("tvg-notice"))


def assign_categories(channels: list) -> None:
    """Set ``group-title`` on every channel in place, using the taxonomy.

    The result is remembered on the channel as ``.category`` so a second pass
    (the backup split, a re-order) cannot re-interpret an assigned category as
    if it were the raw group the upstream index shipped.
    """
    for channel in channels:
        if is_app_notice(channel):
            continue
        name = _get(channel, "name")
        group = (channel.attrs.get("group-title", "") if hasattr(channel, "attrs") else "") or ""
        tvg_id = (channel.attrs.get("tvg-id", "") if hasattr(channel, "attrs") else "") or ""
        channel.category = classify(name, group, tvg_id,
                                    _get(channel, "url"), country_of(channel))
        channel.attrs["group-title"] = channel.category


def country_of(channel) -> str:
    """Best-effort country for a channel (used only to keep feeds apart)."""
    if hasattr(channel, "country"):
        try:
            return (channel.country or "").strip()
        except Exception:  # noqa: BLE001 - resolve_country can fail on odd metadata
            pass
    if hasattr(channel, "attrs"):
        return (channel.attrs.get("tvg-country", "") or "").strip()
    return ""


_BACKUP_TAG = re.compile(r"\s*\(Backup\s+(\d+)\)\s*$", re.IGNORECASE)


def _member_sort_key(channel) -> tuple:
    """Order one identity group: current primary first, spares in number order."""
    name = _get(channel, "name")
    tag = _BACKUP_TAG.search(name)
    return (
        1 if tag else 0,
        int(tag.group(1)) if tag else 0,
        -quality_score(_BACKUP_TAG.sub("", name)),
        _get(channel, "url"),
        name,
    )


def identity_groups(channels: list) -> list[list]:
    """Group the channels that are the same station across duplicate links.

    Identity is the cleaned display name plus the country, with one deliberate
    relaxation: an unknown country ("International", or blank - what
    ``country_of`` resolves a missing ``tvg-country`` to) is a wildcard, not a
    country of its own. An entry whose upstream source carried no country
    merges with the one named feed that does carry the country, instead of
    standing alone as a second "channel" whose only feed can never fail over.
    Two *different* known countries still never merge - ESPN2 US and ESPN2
    Brazil are different channels and stay separate.

    Groups come out sorted by (name, country) - the order ``channel_key``
    produces - so backup numbering is stable across rebuilds.
    """
    by_name: dict[str, list] = collections.defaultdict(list)
    for channel in channels:
        name_key = identity_key(identity_name(_get(channel, "name")))
        if not name_key:
            # Nothing to compare: the entry stays its own channel rather than
            # joining every other nameless entry.
            name_key = f"\0{id(channel)}"
        by_name[name_key].append(channel)

    groups: list[list] = []
    for name_key in sorted(by_name):
        named = by_name[name_key]
        # A published ``(Backup N)`` is stronger lineage evidence than inferred
        # country metadata.  On the next rebuild its source may omit
        # ``tvg-country`` and let a ``.us`` guide id infer United States while
        # the primary explicitly says Poland (Monster Jam exposed this exact
        # case).  Splitting that already-named backup into a new primary makes
        # the rebuild non-idempotent and leaves a backup in the primary category.
        # Reattach it to an untagged primary with the same guide id when that id
        # identifies exactly one country bucket.  Ambiguous ids still preserve
        # the normal country separation below.
        primary_countries_by_id: dict[str, set[str]] = collections.defaultdict(set)
        for channel in named:
            if _BACKUP_TAG.search(_get(channel, "name")):
                continue
            tvg_id = (channel.attrs.get("tvg-id", "") if hasattr(channel, "attrs") else "") or ""
            if tvg_id.strip():
                primary_countries_by_id[tvg_id.strip().casefold()].add(
                    country_of(channel).strip().upper()
                )

        by_country: dict[str, list] = collections.defaultdict(list)
        for channel in named:
            country = country_of(channel).strip().upper()
            if _BACKUP_TAG.search(_get(channel, "name")):
                tvg_id = (channel.attrs.get("tvg-id", "") if hasattr(channel, "attrs") else "") or ""
                lineage = primary_countries_by_id.get(tvg_id.strip().casefold(), set())
                if len(lineage) == 1:
                    country = next(iter(lineage))
            by_country[country].append(channel)

        # "International"/blank means "unknown", so it can join any single
        # real country but is ambiguous when two real ones are present.
        known = [c for c in by_country if c and c != INTERNATIONAL.upper()]
        if len(known) <= 1:
            # At most one real country: the blank-country entries belong to it.
            members = [ch for c in sorted(by_country) for ch in by_country[c]]
            groups.append(members)
        else:
            for country in sorted(by_country):
                groups.append(by_country[country])
    return groups


def split_primary_backups(channels: list, max_backups: int = 0) -> tuple[list, list]:
    """Split channels into (primary links, backup links).

    Channels that are the same station - same cleaned name and country (a
    blank country counts as matching, see [identity_groups]) - keep one entry
    in the main category; the spare links move to the matching
    "<category> Backups" group instead of cluttering the listing.
    """
    groups = identity_groups(channels)

    primary: list = []
    backups: list = []
    # Number backups per display name across every identity group, not per
    # group. Two feeds of the same station can resolve to the same display name
    # without sharing a country or tvg-id; restarting at 1 for each group then
    # publishes two different streams under one name ("X (Backup 1)"), which a
    # player cannot tell apart. Continuous numbering keeps every name unique.
    backup_numbers: dict[str, int] = {}
    # Sorted identity groups make the numbers independent of the order the
    # upstream playlist happened to arrive in, so rebuilding a rebuilt playlist
    # produces the same names again instead of silently renumbering spares.
    for members in groups:
        if len(members) == 1 and is_app_notice(members[0]):
            # The notice has no feeds to fail over to; it stays exactly as the
            # feed published it instead of being treated as a channel.
            primary.append(members[0])
            continue
        # Keep any existing "(Backup N)" number ahead of the quality ordering:
        # on a rebuild the spares already carry their tag (and renaming erased
        # their original quality tag), so quality alone would reorder and
        # renumber them. Untagged entries still lead, best quality first, so a
        # genuinely better new feed can take the primary slot.
        members = sorted(members, key=_member_sort_key)
        main = members[0]
        # A tagged spare only leads its group when the untagged primary left the
        # playlist. It has to be published under the channel's own name, or the
        # number it still carries collides with the first spare numbered below.
        if _BACKUP_TAG.search(_get(main, "name")):
            main.name = clean_display_name(_get(main, "name"))
        main_category = category_of(main) or classify(
            _get(main, "name"), main.attrs.get("group-title", ""),
            main.attrs.get("tvg-id", ""), _get(main, "url"), country_of(main))
        main.category = main_category
        main.attrs["group-title"] = main_category
        primary.append(main)
        spares = members[1:]
        if max_backups:
            spares = spares[:max_backups]
        display = clean_display_name(_get(main, "name"))
        # Display names can differ only by case between feeds ("MOVIEDOME" vs
        # "Moviedome"); key the counter case-insensitively for the same reason
        # the counter is shared across identity groups: one name must not map
        # to two different streams.
        number_key = display.casefold()
        for spare in spares:
            index = backup_numbers.get(number_key, 0) + 1
            backup_numbers[number_key] = index
            spare.name = f"{display} (Backup {index})"
            spare.category = backup_group(main_category)
            spare.attrs["group-title"] = spare.category
            spare.attrs["tvg-id"] = main.attrs.get("tvg-id", spare.attrs.get("tvg-id", ""))
            spare.attrs["tvg-logo"] = main.attrs.get("tvg-logo", spare.attrs.get("tvg-logo", ""))
            backups.append(spare)
    return primary, backups


# --------------------------------------------------------------------------- #
# One-channel categories
# --------------------------------------------------------------------------- #
# A shelf with a single channel is a dead end in a player: it spends a row of
# the category rail on one stream, tells the viewer nothing about what is in it,
# and hides that channel from the shelf it would be filed under anyway. The
# inherited label that produced it was carrying no information - that is why
# only one channel ever used it - so the lone channel moves onto the genre
# shelf it belongs on, and a lone spare feed follows that shelf's own Backups
# group so a backup never sits among primaries.
#
# A shelf the taxonomy defines is deliberate: a single channel on it is kept
# there, so a small country list still shows its one movie or news channel on
# the right shelf. A lone region spare is kept only while that region shelf has
# at most one primary (the small-country case); on a populated region shelf the
# spare joins Other Backups instead of becoming a one-channel rail group. A
# label in the table below moves to its named parent shelf when that shelf
# exists; any other unfiled label goes to the Other bucket, never to whichever
# shelf happens to be largest.
SINGLETON_FOLDS: dict[str, str] = {
    "ambiance": "Lifestyle",
    "mood + ambiance": "Lifestyle",
    "relax": "Lifestyle",
    "localnow: relaxation": "Lifestyle",
    "la rioja": "Lifestyle",
    "animals": "Documentary",
    # The 2026-12-29 deep check left the USA lists with one spare,
    # "Dog Whisperer with Cesar Millan (Backup 3)", alone in
    # "Animals & Nature Backups" while its geo-blocked primary sits outside
    # the USA list. Like the "animals" label above, the lone spare joins
    # Documentary Backups; in the merged playlist the shelf holds primaries
    # and spares of its own and is untouched.
    "animals & nature": "Documentary",
    "environment": "Documentary",
    "crime": "Documentary",
    "history + docs": "Documentary",
    "localnow: true crime": "Documentary",
    "bowling": "Sports",
    "card games": "Game Shows",
    "gaming & tech": "Entertainment",
    "eventuales": "Entertainment",
    "featured": "Entertainment",
    "online tv": "Entertainment",
    "paranormal": "Entertainment",
    "tv paranormal": "Entertainment",
    "creators": "Entertainment",
    "fast tubi": "Entertainment",
    "tv shows": "Series",
    "latin": "Movies",
    "drama": "Movies",
    "sci-fi": "Movies",
    "westerns": "Classic TV",
    "inspiration + faith": "Religious",
    "religiosos": "Religious",
    "int. otros": "International",
    "int. áfrica": "International",
    "en español": "International",
    "spanish language": "International",
    "pakistani": "International",
    # The BDIX source ships its Bangladeshi channels under a bare "Review"
    # label; in the USA lists that left Biswa Bangla 24 alone on a rail row.
    "review": "International",
    "au": "International",
    "australia": "International",
    "global tv": "News",
    "tv celebrities": "Entertainment",
    "asia": "International",
    "oceania": "International",
    # The 2026-12-29 deep check left one feed, FloRacing 24/7 (filed under
    # "India" from its IN-country source variant), alone on the India shelf
    # in the USA-only lists. India files onto its parent region shelf Asia
    # when that shelf exists there, and onto the Other bucket when it does
    # not (the USA lists carry no Asia shelf); in the merged playlist the
    # India shelf holds 150+ channels and is untouched.
    "india": "Asia",
    # City/region labels that only ever held one stream in the merged playlist:
    # the station broadcasts in Australia or Europe, so it is filed there.
    "adelaide": "Australia",
    "brisbane": "Australia",
    "melbourne": "Australia",
    "sydney": "Australia",
    "localnow: my city": "Local TV",
    # In the USA-only lists "Local TV" can hold one station (Boston 25) and its
    # spare. A parent shelf keeps the station discoverable without spending a
    # one-channel rail row on it; in the merged playlist Local TV has 30+ and
    # keeps its own shelf.
    "local tv": "News",
    # Local Now files ION Television under its own "Crime & Drama" rail. In the
    # merged playlist that label held ION alone, so it joins the Drama shelf
    # those same FAST crime and drama channels are published on.
    "localnow: crime & drama": "Drama",
    # A Spanish regional parliament channel filed under a region label that only
    # this stream uses. The other community labels in this table file onto Europe.
    "p. de asturias": "Europe",
    "aria web channels": "Music",
    "democratic republic of the congo": "Africa",
    "c. foral de navarra": "Europe",
    "castilla y león": "Europe",
    "r. de murcia": "Europe",
    # The Valencian Community keeps its 15 primaries on their own shelf, but
    # after the 2026-12-16 deep check only one spare remained in
    # "C. Valenciana Backups"; filing the region on Europe lets that lone spare
    # join Europe Backups like the other community spares.
    "c. valenciana": "Europe",
    # The 2026-12-20 12:59 EST scrape left one spare in "Cataluña Backups"
    # while 21 primaries kept their Cataluña shelf; like the communities above,
    # the region files on Europe so the lone spare joins Europe Backups.
    "cataluña": "Europe",
    # 1.1.39: the 2026-12-15 scrape re-shuffled these labels down to one
    # member each. Madrid and Asia follow their community/international
    # siblings above and below; True Crime follows "crime" and the Local Now
    # True Crime entry onto Documentary. Season's Greetings maps to itself so
    # its lone backup joins the holiday shelf instead of standing alone -
    # for a backup group the fold only takes "<target> Backups" when that
    # shelf exists, then the backup fallback - it never lands on the primary
    # shelf.
    "c. de madrid": "Europe",
    "int. asia": "International",
    "true crime": "Documentary",
    # The Dec 17 scrape left one USA channel under the alias-folded "Reality"
    # label; a country playlist has no other member to share the row with, so
    # the lone channel joins Lifestyle. In the merged playlist Reality has many
    # channels and keeps its label.
    "reality": "Lifestyle",
    # "Int. Europa" is the Spanish spelling of the International Europe shelf.
    # Its spare feed folds onto International Backups like the other Int. labels.
    "int. europa": "International",
    "season's greetings": "Season's Greetings",
    # 24h filed itself under the Spanish "news bulletins" label after the
    # 2026-12-15 07:42 EST publish; the shelf it belongs on has 1,100+.
    "informativos": "News",
    # NBC Sports Channels is an offshoot of the NBC shelf. A lone entry (or a
    # lone spare feed) joins the NBC shelf instead of spending a one-channel
    # rail row on it in a small country list (issue #211).
    "nbc sports channels": "NBC",
    # Spanish and regional one-offs seen in the 2026-12-20 re-check of the
    # country playlists. "Musicales" holds music channels and "Int. América"
    # holds Latin American channels; the regional labels follow the other
    # Spanish communities above and file onto Europe (or the Other bucket where
    # that playlist has no Europe shelf). "NZ" is New Zealand, in Oceania.
    "musicales": "Music",
    "int. américa": "International",
    "indian bangla": "International",
    "nz": "Oceania",
    # The 2026-12-23 deep link check removed a dead S4C spare and left one
    # feed alone in "UK Backups" while dozens of primaries kept the UK shelf.
    # Like the communities above, a lone UK entry files on Europe, so the
    # spare joins Europe Backups instead of spending a one-channel rail row
    # (issue #211).
    "uk": "Europe",
    "andalucía": "Europe",
    "canarias": "Europe",
    "cantabria": "Europe",
    "país vasco": "Europe",
    "backup": OTHER,
}


# Shelf labels this module defines on purpose: the nine curated categories,
# the brand shelves, the world regions and the canonical genre labels from the
# synonyms/aliases/token tables plus the A&E shelf. A one-channel group on one
# of these shelves stays put; the fold never moves a channel off a deliberate
# shelf and never drops an unmapped label onto one by fallback.
CURATED_SHELVES: frozenset[str] = frozenset(
    set(CURATED_CATEGORIES)
    | {label for label, _ in BRAND_GROUPS}
    | region_labels()
    | set(CANONICAL_TOKENS.values())
    | set(GROUP_SYNONYMS.values())
    | set(GROUP_ALIASES.values())
    | {"A&E Networks"}
) - {""}


# Upstream labels are sometimes dressed in Unicode small capitals ("LᴏᴄᴀʟNᴏᴡ:
# My City"); the fold table is plain lower case, so those letters are folded to
# their ASCII form before the lookup instead of copying the decoration in.
_SMALL_CAPS = str.maketrans({"ᴀ": "a", "ᴄ": "c", "ʟ": "l", "ɴ": "n",
                             "ᴏ": "o", "ᴡ": "w"})


def _fold_key(label: str) -> str:
    return base_category(label).strip().casefold().translate(_SMALL_CAPS)


def _singleton_destination(group: str, counts: collections.Counter) -> str | None:
    """The shelf or bucket a one-channel group should move onto, or None.

    A deliberate primary shelf (CURATED_SHELVES) is left alone. A lone spare
    on a deliberate regional shelf is kept only while that shelf has at most one
    primary (the small-country case); on a populated regional shelf the lone
    spare joins Other Backups so the shelf never ships as a one-channel rail
    group. A mapped label moves to its named parent shelf when that shelf
    already holds channels; otherwise it goes to the Other bucket instead of
    inventing an empty shelf. An unmapped label goes to the Other bucket as
    well. Spare feeds always use a Backups shelf, never a primary shelf, so
    audit_backups.py still sees the primary/backup split it checks.
    """
    backup = is_backup_group(group)
    bucket = backup_group(OTHER) if backup else OTHER
    base = base_category(group)
    target = SINGLETON_FOLDS.get(_fold_key(group))
    if target:
        # An explicit mapping is a deliberate filing decision, even when the
        # source label is also a taxonomy shelf (Local TV joins News when a
        # USA-only list holds one local station).
        mapped = backup_group(target) if backup else target
        if mapped != group and counts.get(mapped):
            return mapped
    elif base in CURATED_SHELVES:
        if not (backup and base in region_labels() and counts.get(base, 0) > 1):
            return None
    # A playlist with no other shelf keeps its only shelf: renaming it to the
    # bucket would not remove the one-channel rail row.
    if not any(count and name != group for name, count in counts.items()):
        return None
    if bucket == group:
        return None
    return bucket


def _promote_orphan_spare(channel, primaries: set) -> str | None:
    """Turn a lone spare with no primary left into the channel itself.

    Returns the primary shelf it now sits on, or None when a primary with the
    same display name still exists (the spare has something to fail over from).
    """
    display = clean_display_name(_get(channel, "name"))
    if not display or display.casefold() in primaries:
        return None
    category = classify(display, "", channel.attrs.get("tvg-id", ""),
                        _get(channel, "url"), country_of(channel)) or OTHER
    if is_backup_group(category):
        category = OTHER
    channel.name = display
    channel.category = category
    channel.attrs["group-title"] = category
    tvg_name = channel.attrs.get("tvg-name")
    if tvg_name:
        channel.attrs["tvg-name"] = clean_display_name(tvg_name)
    return category


def _lone_spare_backups_shelf(channel, primary_groups: dict[str, str],
                              counts: collections.Counter,
                              exclude: set[str]) -> str | None:
    """A populated Backups shelf a lone spare may join, or None.

    A spare whose primary is still listed stays a spare, but it cannot stay
    alone in Other Backups: that ships a one-channel rail row (issue #211).
    Prefer the Backups shelf of the primary's own group, then the Backups shelf
    of the category the channel classifies onto; both must already hold
    channels so the move never creates another singleton.
    """
    display = clean_display_name(_get(channel, "name"))
    if not display:
        return None
    candidates: list[str] = []
    primary_group = primary_groups.get(display.casefold())
    if primary_group:
        candidates.append(backup_group(base_category(primary_group)))
    # The scraper's resolved country can be the three-letter "USA"; classify
    # only recognises two-letter codes (or full country names), so normalise the
    # common short aliases before asking it for a region fallback.
    country = country_of(channel).strip()
    country = {"usa": "US", "uk": "GB"}.get(country.casefold(), country)
    category = classify(display, "", channel.attrs.get("tvg-id", ""),
                        _get(channel, "url"), country) or OTHER
    if not is_backup_group(category):
        candidates.append(backup_group(category))
    for destination in candidates:
        if destination not in exclude and counts.get(destination):
            return destination
    return None


def fold_singleton_groups(channels: list) -> list[tuple[str, str]]:
    """Fold one-channel upstream labels onto a parent shelf or the Other bucket.

    Returns the (from, to) pairs that moved, for an audit and the tests. The
    fold runs after the primary/backup split, so the channel's own name (and
    any ``(Backup N)`` tag) is already final. ``Other`` itself, a shelf in
    CURATED_SHELVES and an entry the app is told to drop (the update notice)
    stay where they are.

    The rule is structural, not an allowlist (issue #211): an unfiled label
    cannot ship as its own one-channel rail group. SINGLETON_FOLDS names the
    parent shelf for labels seen so far; any other one-off joins the Other
    bucket (or Other Backups for a spare feed). No shelf is chosen by size.
    A single-channel playlist keeps its only shelf, because folding it would
    leave the playlist with no group at all.
    """
    counts = category_counts(channels)
    moved: list[tuple[str, str]] = []
    primaries: set[str] = set()
    primary_groups: dict[str, str] = {}
    for channel in channels:
        name = _get(channel, "name")
        if _BACKUP_TAG.search(name):
            continue
        display = clean_display_name(name)
        if display:
            primaries.add(display.casefold())
            primary_groups.setdefault(display.casefold(),
                                      channel.attrs.get("group-title", OTHER))
    for channel in channels:
        group = channel.attrs.get("group-title", OTHER)
        if counts.get(group) != 1:
            continue
        if group == OTHER or is_app_notice(channel):
            continue
        if group == backup_group(OTHER):
            # A spare fails over to a primary. When the primary has left the
            # playlist (a dead feed dropped by the link check) the spare is the
            # only way to watch the channel, so it becomes the primary instead
            # of shipping alone in the Other Backups bucket, which viewers
            # never see because a spare is only shown under its own channel.
            promoted = _promote_orphan_spare(channel, primaries)
            if promoted:
                counts[group] -= 1
                counts[promoted] = counts.get(promoted, 0) + 1
                moved.append((group, promoted))
                primaries.add(clean_display_name(_get(channel, "name")).casefold())
                continue
            # Its primary is still listed, so keep it a spare - but a lone
            # Other Backups entry would still spend a one-channel rail row on
            # itself (Trace Latina (Backup 6), 2026-12-25). Move it to a
            # populated Backups shelf of its own channel instead.
            alternative = _lone_spare_backups_shelf(channel, primary_groups, counts,
                                                    {group})
            if alternative:
                channel.category = alternative
                channel.attrs["group-title"] = alternative
                counts[group] -= 1
                counts[alternative] = counts.get(alternative, 0) + 1
                moved.append((group, alternative))
                continue
        destination = _singleton_destination(group, counts)
        if not destination:
            continue
        if destination == backup_group(OTHER) and not counts.get(destination):
            # Folding into an empty Other Backups bucket would create the same
            # one-channel group; use a populated spare shelf when its primary is
            # still listed. An orphan spare keeps the existing bucket fallback:
            # it must not be filed under an unrelated channel's Backups shelf.
            display = clean_display_name(_get(channel, "name"))
            if display and display.casefold() in primaries:
                alternative = _lone_spare_backups_shelf(channel, primary_groups, counts,
                                                        {group, destination})
                if alternative:
                    destination = alternative
        channel.category = destination
        channel.attrs["group-title"] = destination
        counts[group] -= 1
        counts[destination] = counts.get(destination, 0) + 1
        moved.append((group, destination))
    return moved


def build_main_order(channels: list, max_backups: int = 0) -> list:
    """Full curated ordering: category -> backups -> next category, long tail last."""
    assign_categories(channels)
    primary, backups = split_primary_backups(channels, max_backups=max_backups)
    ordered = primary + backups
    fold_singleton_groups(ordered)
    ordered = order_channels(ordered)
    return ordered


def category_counts(channels: list) -> collections.Counter:
    counts: collections.Counter = collections.Counter()
    for channel in channels:
        counts[channel.attrs.get("group-title", OTHER)] += 1
    return counts


def order_categories(counts: collections.Counter) -> list[str]:
    """Group order for a playlist: curated (each with its backups), then the rest."""
    curated = {category: index for index, category in enumerate(CURATED_CATEGORIES)}
    order: list[str] = []

    def push(category: str) -> None:
        order.append(category)
        backup = backup_group(category)
        if counts.get(backup):
            order.append(backup)

    for category in CURATED_CATEGORIES:
        if counts.get(category) or counts.get(backup_group(category)):
            push(category)

    tail = [
        category for category in counts
        if category not in curated and not is_backup_group(category) and category != OTHER
    ]
    for category in sorted(tail, key=lambda item: (-counts[item], item.lower())):
        push(category)

    if counts.get(OTHER) or counts.get(backup_group(OTHER)):
        push(OTHER)
    return order


def order_key_for(channels: list):
    """The published order as a key function for ``channels`` and its siblings.

    ``order_channels`` is the contract every playlist is written in: the groups
    of *this* set in ``order_categories`` order (curated categories first, each
    followed by its own Backups group, then the long tail by size, ``Other``
    last), then the channel name, then the URL. Exposing the key separately lets
    a caller keep a second list in step with the channels - the block lists of
    ``link_check.py`` and ``resort_playlists.py`` are exactly that - without
    inventing a second, subtly different order.
    """
    counts = category_counts(channels)
    order = order_categories(counts)
    rank = {category: index for index, category in enumerate(order)}

    def key(channel) -> tuple:
        attrs = getattr(channel, "attrs", None)
        # Exactly the value category_counts() keys on, so every group present in
        # the playlist has a rank in order_categories() and nothing sorts adrift.
        group = attrs.get("group-title", OTHER) if isinstance(attrs, dict) else OTHER
        return (rank.get(group, len(rank)),
                norm_text(_get(channel, "name")),
                _get(channel, "url"))

    return key


def order_channels(channels: list) -> list:
    """Sort channels into the published group order, then by name within a group."""
    return sorted(channels, key=order_key_for(channels))


def sort_key(channel):
    """Drop-in replacement for ``scraper.sort_key`` that honours the taxonomy."""
    category = channel.attrs.get("group-title", OTHER) if hasattr(channel, "attrs") else OTHER
    base = base_category(category)
    if base in CURATED_CATEGORIES:
        rank = (0, CURATED_CATEGORIES.index(base))
    elif base == OTHER:
        rank = (2, 0)
    else:
        rank = (1, 0)
    return (rank, is_backup_group(category), norm_text(_get(channel, "name")), _get(channel, "url"))


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def _load(paths: list[str]) -> list:
    import scraper
    channels: list = []
    for raw in paths:
        path = Path(raw)
        if not path.is_file():
            print(f"missing playlist: {path}", file=sys.stderr)
            continue
        parsed, _ = scraper.parse_m3u(path.read_text(encoding="utf-8", errors="replace"),
                                      path.stem)
        channels.extend(parsed)
    return channels


DEFAULT_CORPUS = ("playlists/PremiumTV_all.m3u", "playlists/sources/*.m3u")


def load_corpus(patterns=DEFAULT_CORPUS) -> dict:
    """Learn group votes from every index the repository keeps a copy of."""
    import glob
    corpus: list = []
    for pattern in patterns:
        for match in sorted(glob.glob(pattern)):
            corpus.extend(_load([match]))
    votes = build_group_votes(corpus)
    set_group_votes(votes)
    return votes


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Audit playlist categories.")
    parser.add_argument("playlists", nargs="*", default=["playlists/PremiumTV.m3u"],
                        help="M3U files to audit (default: playlists/PremiumTV.m3u)")
    parser.add_argument("--show", type=int, default=25,
                        help="how many groups to print (0 for all)")
    parser.add_argument("--sample", type=int, default=0,
                        help="print N example channels per group")
    parser.add_argument("--no-corpus", action="store_true",
                        help="do not learn categories from the local corpus")
    args = parser.parse_args(argv)

    channels = _load(args.playlists)
    if not channels:
        print("no channels found", file=sys.stderr)
        return 1
    if not args.no_corpus:
        load_corpus()

    ordered = build_main_order(channels)
    counts = category_counts(ordered)
    order = order_categories(counts)
    print(f"{len(channels)} entries -> {len(ordered)} published "
          f"({sum(counts[c] for c in counts if is_backup_group(c))} backups)")
    print(f"groups in published order ({len(order)}):\n")
    shown = order if not args.show else order[: args.show]
    for index, category in enumerate(shown, 1):
        print(f"{index:>3}. {category:<28} {counts[category]:>6}")
        if args.sample:
            for channel in ordered:
                if channel.attrs.get("group-title") == category:
                    print(f"       - {channel.name}")
                    args.sample -= 1
                    if args.sample <= 0:
                        break
    if args.show and len(order) > args.show:
        print(f"... and {len(order) - args.show} more groups")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
