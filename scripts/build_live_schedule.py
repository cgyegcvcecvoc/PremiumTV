#!/usr/bin/env python3
"""Build an honest fixture index for the apps from the published playlist.

The playlist does not contain verified start times. Fixture order and generic
competition time slots cannot establish a kickoff, so all times remain null.
The clients may support verified times in future; never guess them here.

A data-identical rebuild keeps the old `generated_utc`, so scheduled workflows
can self-heal without committing a timestamp-only change on every run. `--check`
is read-only, unlike the older help/check flags that used to rewrite the file.

Run: python3 scripts/build_live_schedule.py
     python3 scripts/build_live_schedule.py --check
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
PLAYLIST = REPO_ROOT / "playlists" / "PremiumTV.m3u"
OUT = REPO_ROOT / "playlists" / "live-schedule.json"
# The publish gate's report (scripts/live_event_gate.py). A refused fixture has
# its dead entries removed from the playlist, so this is the only place that
# still knows the game exists. 1.1.43 lists it as `offline` instead of
# dropping it from the Live Events tab.
GATE_REPORT = REPO_ROOT / "playlists" / "checks" / "live-event-gate.json"
# The pre-gate pool patterns used by `pool_offline_fixtures`. Kept for the
# recovery helper and its tests only: the schedule itself reads the current
# gate report, because scanning every source file resurrected games that had
# long finished and showed old fixtures on the Live Events tabs.
POOL_PATTERNS = ("playlists/PremiumTV_all.m3u", "playlists/sources/*.m3u")
# Recovered fixtures have no verified kickoff, so clients list them under
# "Live Now". Bound how long a pool-only or gate-refused game can stay there.
# `offline_first_seen_utc` keeps the first-seen time for every recovered key,
# including expired ones, while a recovery source still names it, so the next
# rebuild cannot treat the game as new and list it again.
OFFLINE_RECOVERY_MAX_AGE = timedelta(hours=24)
TIMESTAMP_FORMAT = "%Y-%m-%dT%H:%M:%SZ"

VERSUS = re.compile(r"\s+vs\.?\s+", re.IGNORECASE)
TRAILER = re.compile(r"\s*\|.*$")
# Source/backup markers the scrapers append to team names, removed anywhere
# they appear (not just at the end): "Torreense (DAMITV) (Backup 1)" and
# "Ferencváros vs Torreense" are one fixture.
MARKERS = re.compile(r"\s*\((?:STRMCNTR|[A-Z0-9]{3,14}|BACKUP|iSTRMEAST|FAWA)\)")
SOURCE_SUFFIX = re.compile(r"\s*\((?:STRMCNTR|[A-Z0-9]{3,14})\)\s*$")
FEED_COPY = re.compile(r"\s+\d{1,2}$")
BRACKET = re.compile(r"^\[([^\]]{2,48})\]\s*(.*)$")
TVG_ID = re.compile(r'tvg-id="([^"]*)"')
NON_ALNUM = re.compile(r"[^a-z0-9]+")

# Team-name variants the scrapers use for the same club, normalized through
# norm_key. Applied before keying so "FC Lugano" vs "Lugano" or
# "Crvena Zvezda vs F.C. København" vs "F.C. København vs Red Star Belgrade"
# merge into a single game card instead of two.
TEAM_ALIASES = {
    "fckbenhavn": "fccopenhagen",
    "fclugano": "lugano",
    "hapoelbeer": "hapoelbeersheva",
    "mjallbyaif": "mjallby",
    "royaleunionsg": "unionstgilloise",
    "univcraiova": "csucraiova",
    "interdescaldes": "interescaldes",
    "staderennais": "rennes",
    "fcnordsjaelland": "nordsjaelland",
    "skbrann": "brann",
    "rigafc": "riga",
    "mjallby": "mjallby",
}


def norm_key(value: str) -> str:
    return NON_ALNUM.sub("", value.lower()).strip()


def team_key(name: str) -> str:
    """Norm key for one team, alias-collapsed so spelling variants match."""
    key = norm_key(name)
    return TEAM_ALIASES.get(key, key)

def clean_team(name: str) -> str:
    """A team name with the feed-copy suffix stripped.

    The same game is often published two or three times ("... vs. … 1",
    "... vs. … 2", "... vs. … 3"); the trailing number names the feed, not a
    different team. Strip it so duplicate feeds of one game merge into one
    card with every stream as a backup.
    """
    return FEED_COPY.sub("", name).strip()


def sport_of_event(sport_tag: str, channel_id: str) -> str:
    """The same sport resolution the apps use (LiveEvents.kt / live-events.js).

    The shared placeholder id (…Dummy.us) is the strongest hint; the bracket
    tag decides everywhere else.
    """
    sport_labels = {
        "soccer": "Soccer",
        "football": "American Football",
        "americanfootball": "American Football",
        "nfl": "American Football",
        "ncaaf": "College Football",
        "collegefootball": "College Football",
        "nhl": "NHL Hockey",
        "nhlhockey": "NHL Hockey",
        "hockey": "Hockey",
        "basketball": "Basketball",
        "nba": "NBA Basketball",
        "ncaabasketball": "College Basketball",
        "mlb": "MLB Baseball",
        "baseball": "Baseball",
        "ufc": "UFC / MMA",
        "mma": "UFC / MMA",
        "boxing": "Boxing",
        "wrestling": "Wrestling",
        "golf": "Golf",
        "tennis": "Tennis",
        "f1": "Formula 1",
        "nascar": "NASCAR",
        "cricket": "Cricket",
        "rugby": "Rugby",
        "sports": "Sports",
    }
    soccer_leagues = {
        "ligamx", "laliga", "premierleague", "epl", "mls", "bundesliga",
        "seriea", "ligue1", "ligaprofesional", "liga1", "championsleague",
        "europaleague", "copa", "eredivisie", "primeiraliga",
        "saudiproleague", "worldcup", "euros",
    }
    from_id = None
    channel_id_lower = (channel_id or "").lower()
    if ".dummy." in channel_id_lower:
        prefix = norm_key(channel_id_lower.split(".dummy.")[0].split(".")[0])
        from_id = {
            "soccer": "Soccer",
            "football": "American Football",
            "nhlhockey": "NHL Hockey",
            "ncaasports": "College Football",
            "ncaa": "College Football",
        }.get(prefix)
    tag_key = norm_key(sport_tag)
    from_tag = sport_labels.get(tag_key)
    if not from_tag and tag_key in soccer_leagues:
        from_tag = "Soccer"
    if from_id:
        return from_id
    return from_tag or sport_tag


def parse_event(display: str, channel_id: str = "") -> dict | None:
    """Parse one published channel name into a stable matchup identity."""
    match = BRACKET.match(display or "")
    if not match:
        return None
    rest = MARKERS.sub(" ", match.group(2))
    rest = TRAILER.sub("", rest).strip()
    rest = SOURCE_SUFFIX.sub("", rest).strip()
    rest = FEED_COPY.sub("", rest).strip()
    parts = VERSUS.split(rest)
    if len(parts) < 2:
        return None
    home = clean_team(parts[0].strip())
    away = clean_team(parts[1].strip())
    if not home or not away:
        return None
    sport = sport_of_event(match.group(1).strip(), channel_id)
    # Identity is order-insensitive: "A vs. B" and "B vs. A" are one game.
    teams = sorted((team_key(home), team_key(away)))
    return {
        "sport": sport,
        "league": match.group(1).strip(),
        "home": home,
        "away": away,
        "title": f"{home} vs. {away}",
        "key": f"{norm_key(sport)}|{teams[0]}|{teams[1]}",
    }


def split_extinf(line: str) -> tuple[str, str] | None:
    """Split an EXTINF line at the comma outside its quoted attributes.

    Competition names may contain a comma (for example
    ``[FIBA World Cup Qualification, Europe]``), so partitioning at the first
    comma would leave the display name truncated and hide the fixture from the
    apps' schedule.
    """
    in_quotes = False
    escaped = False
    for index, character in enumerate(line):
        if character == '"' and not escaped:
            in_quotes = not in_quotes
        elif character == "," and not in_quotes:
            return line[:index], line[index + 1:]
        escaped = character == "\\" and not escaped
    return None


def parse_events(text: str):
    events = []
    for line in text.splitlines():
        if not line.startswith("#EXTINF"):
            continue
        parts = split_extinf(line)
        if parts is None:
            continue
        attrs, display = parts
        id_match = TVG_ID.search(attrs)
        event = parse_event(display, id_match.group(1) if id_match else "")
        if event is not None:
            events.append(event)
    return events


def parse_event_entries(text: str):
    """Yield each parsed event with the URL line that follows its EXTINF."""
    pending = None
    for line in text.splitlines():
        if line.startswith("#EXTINF"):
            parts = split_extinf(line)
            pending = None
            if parts is not None:
                attrs, display = parts
                id_match = TVG_ID.search(attrs)
                pending = parse_event(display, id_match.group(1) if id_match else "")
            continue
        if not line.strip() or line.startswith("#"):
            continue
        if pending is not None:
            yield pending, line.strip()
        pending = None


def assign_kickoffs(events):
    """Collapse duplicate fixture entries without inventing kickoff times."""
    by_key = {}
    for event in events:
        by_key.setdefault(event["key"], event)
    return sorted(
        ({**event, "kickoff_utc": None} for event in by_key.values()),
        key=lambda event: event["title"],
    )


def offline_fixtures(path: Path | None = None) -> list[dict]:
    """Fixtures the publish gate refused, as schedule games marked offline.

    They have no feed left to play, so they carry `offline: true` and no
    kickoff. The apps list them as "stream offline" and never click them.
    """
    source = Path(path or GATE_REPORT)
    try:
        document = json.loads(source.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    fixtures = []
    for item in document.get("refused") or []:
        key = (item or {}).get("key")
        title = (item or {}).get("title")
        if not key or not title:
            continue
        fixtures.append({
            "sport": item.get("sport") or "Sports",
            "league": item.get("sport") or "Sports",
            "home": "",
            "away": "",
            "title": title,
            "key": key,
            "kickoff_utc": None,
            "offline": True,
        })
    return fixtures


def pool_offline_fixtures(published_text: str, patterns=None) -> list[dict]:
    """Fixtures in the pre-gate pool that the published playlist does not carry.

    The publish gate removes every entry of a refused fixture from
    PremiumTV.m3u, so the published playlist no longer names the game. Any
    event fixture that still exists in the archive or a source copy but not in
    the published playlist has no feed left to play and is listed offline
    (issue #233: a no-op gate re-run erased the refused list and left the
    schedule empty, which blocked every scheduled scrape).
    """
    seen = {event["key"] for event in parse_events(published_text)}
    published_urls = {line.strip() for line in published_text.splitlines()
                      if line.strip().startswith(("http://", "https://"))}
    patterns = POOL_PATTERNS if patterns is None else patterns
    fixtures = []
    for pattern in patterns:
        base = Path(pattern)
        if not base.is_absolute():
            base = REPO_ROOT / base
        paths = (sorted(base.parent.glob(base.name))
                 if any(char in base.name for char in "*?[") else [base])
        for path in paths:
            if not path.is_file():
                continue
            try:
                pool_text = path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            for event, url in parse_event_entries(pool_text):
                if event["key"] in seen or url in published_urls:
                    continue
                seen.add(event["key"])
                fixtures.append({
                    "sport": event["sport"],
                    "league": event["league"],
                    "home": event["home"],
                    "away": event["away"],
                    "title": event["title"],
                    "key": event["key"],
                    "kickoff_utc": None,
                    "offline": True,
                })
    return fixtures


def merge_offline_fixtures(offline: list[dict] | None,
                           existing: dict | None) -> list[dict]:
    """Keep prior offline games when the gate report stops naming them.

    A gate report lists only the fixtures present in the playlist when the gate
    runs. After a gate run has removed the entries of a refused fixture, a later
    deep-check rerun sees a cleaned playlist and reports no refused fixtures;
    without carrying the prior offline games forward the apps' offline rows
    vanish. The carried games still expire through ``offline_first_seen_utc``.
    """
    merged = [dict(item) for item in (offline or []) if isinstance(item, dict)]
    seen = {item.get("key") for item in merged if item.get("key")}
    if not isinstance(existing, dict):
        return merged
    fields = ("sport", "league", "home", "away", "title", "key", "offline")
    for game in existing.get("games") or []:
        if not isinstance(game, dict) or not game.get("offline"):
            continue
        key = game.get("key")
        if not key or key in seen:
            continue
        seen.add(key)
        merged.append({name: game.get(name) for name in fields if name in game})
    return merged


def _parse_utc(value: str | None) -> datetime | None:
    if not value:
        return None
    text = str(value).strip()
    if not text:
        return None
    try:
        parsed = datetime.strptime(text, TIMESTAMP_FORMAT)
    except ValueError:
        try:
            parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
        except ValueError:
            return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def _format_utc(value: datetime) -> str:
    return value.astimezone(timezone.utc).strftime(TIMESTAMP_FORMAT)


def build_document(text: str, existing: dict | None = None,
                   offline: list[dict] | None = None,
                   now: datetime | None = None) -> dict:
    """Return the schedule document, preserving a data-identical timestamp.

    Recovered offline games have no kickoff, so bound how long they can stay
    in the schedule. Their first-seen time is tracked by key; expired games
    stay tracked while a recovery source still names them so they do not come
    back as new on the next run.
    """
    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None:
        current = current.replace(tzinfo=timezone.utc)
    current = current.astimezone(timezone.utc)
    events = parse_events(text)
    games = assign_kickoffs(events)
    known = {game["key"] for game in games}
    prior = existing if isinstance(existing, dict) else {}
    prior_first_seen: dict[str, datetime] = {}
    stored = prior.get("offline_first_seen_utc")
    if isinstance(stored, dict):
        for key, value in stored.items():
            when = _parse_utc(value)
            if key and when:
                prior_first_seen[key] = when
    # Schedules written before the age bound have no first-seen map; anchor
    # their offline games at the document's generated time.
    fallback = _parse_utc(prior.get("generated_utc"))
    for game in prior.get("games") or []:
        if not isinstance(game, dict) or not game.get("offline"):
            continue
        key = game.get("key")
        if not key or key in prior_first_seen:
            continue
        seen = _parse_utc(game.get("first_seen_utc")) or fallback
        if seen:
            prior_first_seen[key] = seen
    offline_first_seen: dict[str, str] = {}
    handled: set[str] = set()
    for fixture in offline or []:
        key = (fixture or {}).get("key")
        if not key or key in known or key in handled:
            continue
        handled.add(key)
        seen = prior_first_seen.get(key)
        if seen is None or seen > current:
            seen = current
        # Track expired keys too while the recovery source still names them.
        offline_first_seen[key] = _format_utc(seen)
        if current - seen > OFFLINE_RECOVERY_MAX_AGE:
            continue
        game = dict(fixture)
        game["first_seen_utc"] = _format_utc(seen)
        games.append(game)
        known.add(key)
    games.sort(key=lambda game: game["title"])
    document = {
        "schema": 1,
        "generated_utc": _format_utc(current),
        "source": "Fixture names from the published playlist; verified kickoff times are unavailable.",
        "games": games,
        "offline_first_seen_utc": dict(sorted(offline_first_seen.items())),
    }
    # `generated_utc` changes on every run; it must not make a data-identical
    # document look stale, or --check (and CI) could never pass.
    def without_timestamp(value: dict) -> dict:
        return {key: item for key, item in value.items() if key != "generated_utc"}

    if isinstance(existing, dict) and without_timestamp(existing) == without_timestamp(document):
        document["generated_utc"] = existing.get("generated_utc", document["generated_utc"])
    return document


def render(document: dict) -> str:
    return json.dumps(document, indent=2, ensure_ascii=False) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--source", default=str(PLAYLIST),
                        help="published M3U whose fixture names are indexed")
    parser.add_argument("--out", default=str(OUT),
                        help="schedule document to write or check")
    parser.add_argument("--gate-report", default=str(GATE_REPORT),
                        help="publish-gate report whose refused fixtures are listed offline")
    parser.add_argument("--check", action="store_true",
                        help="exit 1 when the published document is out of date; never write")
    args = parser.parse_args(argv)

    source = Path(args.source)
    out = Path(args.out)
    text = source.read_text(encoding="utf-8", errors="replace")
    existing = None
    if out.is_file():
        try:
            existing = json.loads(out.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            existing = None
    # The gate's refused fixtures belong to the repository playlist only. A
    # synthetic --source (a test fixture) has no gate report of its own. Only
    # the current gate report is trusted: the pre-gate pool holds events from
    # older scrapes, and recovering from it put finished games back on the tab.
    published = source.resolve() == PLAYLIST.resolve()
    offline = (merge_offline_fixtures(offline_fixtures(Path(args.gate_report)), existing)
               if published else [])
    document = build_document(text, existing, offline)
    wanted = render(document)
    current = out.read_text(encoding="utf-8") if out.is_file() else None
    unchanged = current == wanted

    if args.check:
        if not unchanged:
            print(f"{out} is out of date - run scripts/build_live_schedule.py", file=sys.stderr)
            return 1
        print(f"{out} is current ({len(document['games'])} fixtures)")
        return 0

    if not unchanged:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(wanted, encoding="utf-8")

    scheduled = sum(1 for game in document["games"] if game.get("kickoff_utc"))
    print(
        f"{len(parse_events(text))} event entries, {len(document['games'])} fixtures, "
        f"{scheduled} with a verified kickoff -> {out}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
