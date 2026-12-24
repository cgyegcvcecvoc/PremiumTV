'use strict';

/**
 * Live games and multi-server playback.
 *
 * The repository's scrapers publish game streams as ordinary playlist
 * entries named "[Sport] Team A vs. Team B | English (SOURCE)". They share
 * placeholder EPG ids ("Football.Dummy.us"), so everything the app can tell
 * a viewer about them lives in the name itself: the sport, the matchup and -
 * when the same game is published more than once - extra servers to fall
 * back to when one feed dies mid-game.
 *
 * Kept in its own file (like player.js) so the parsing and the server
 * grouping can be unit tested in a VM without the rest of the renderer.
 */

window.PremiumLive = (function () {
  const BRACKET_TAG = /^\[([^\]]{2,48})]\s*(.*)$/;
  const VERSUS = /\s+vs\.?\s+/i;
  const TRAILER = /\s*\|.*$/;
  const SOURCE_SUFFIX = /\s*\((?:STRMCNTR|[A-Z0-9]{3,14})\)\s*$/;
  /** Source/backup markers the scrapers append to team names, removed wherever they appear. */
  const MARKERS = /\s*\((?:STRMCNTR|[A-Z0-9]{3,14}|[Bb]ackup(?:\s+\d{1,2})?|iSTRMEAST|FAWA)\)/g;
  const FEED_COPY = /\s+\d{1,2}$/;
  const PARENS = /\([^)]*\)/;

  /** Team-name variants the scrapers use for the same club, normalized through normKey. */
  const TEAM_ALIASES = {
    fckbenhavn: 'fccopenhagen',
    fclugano: 'lugano',
    hapoelbeer: 'hapoelbeersheva',
    mjallbyaif: 'mjallby',
    royaleunionsg: 'unionstgilloise',
    univcraiova: 'csucraiova',
    interdescaldes: 'interescaldes',
    staderennais: 'rennes',
    fcnordsjaelland: 'nordsjaelland',
    skbrann: 'brann',
    rigafc: 'riga',
  };

  function normKey(value) {
    return String(value || '').toLowerCase().replace(/[^a-z0-9]+/g, '');
  }

  /** Norm key for one team, alias-collapsed so spelling variants match. */
  function teamKey(name) {
    return TEAM_ALIASES[normKey(name)] || normKey(name);
  }

  /** One team name with source/backup markers and feed-copy numbers stripped. */
  function cleanTeam(name) {
    let text = String(name || '').replace(MARKERS, ' ').trim();
    text = text.replace(TRAILER, '').trim();
    text = text.replace(SOURCE_SUFFIX, '').trim();
    text = text.replace(FEED_COPY, '').trim();
    return text.replace(/\s{2,}/g, ' ').trim();
  }

  const SPORT_LABELS = {
    soccer: 'Soccer',
    football: 'American Football',
    'american football': 'American Football',
    nfl: 'American Football',
    ncaaf: 'College Football',
    'college football': 'College Football',
    nhl: 'NHL Hockey',
    'nhl hockey': 'NHL Hockey',
    hockey: 'Hockey',
    basketball: 'Basketball',
    nba: 'NBA Basketball',
    'ncaa basketball': 'College Basketball',
    mlb: 'MLB Baseball',
    baseball: 'Baseball',
    ufc: 'UFC / MMA',
    mma: 'UFC / MMA',
    boxing: 'Boxing',
    wrestling: 'Wrestling',
    golf: 'Golf',
    tennis: 'Tennis',
    f1: 'Formula 1',
    nascar: 'NASCAR',
    cricket: 'Cricket',
    rugby: 'Rugby',
    sports: 'Sports',
  };

  // Football-league tags the scrapers use for soccer competitions.
  const SOCCER_LEAGUES = new Set([
    'liga mx', 'ligamx', 'laliga', 'la liga', 'premier league', 'epl', 'mls',
    'bundesliga', 'serie a', 'ligue 1', 'liga profesional', 'liga 1',
    'champions league', 'europa league', 'copa', 'eredivisie', 'primeira liga',
    'saudi pro league', 'world cup', 'euros',
  ]);

  // Section order on the Live Events tab; unlisted sports sort after these.
  const SPORT_ORDER = [
    'Soccer', 'American Football', 'College Football', 'NHL Hockey', 'Hockey',
    'Basketball', 'NBA Basketball', 'College Basketball', 'MLB Baseball',
    'Baseball', 'UFC / MMA', 'Boxing',
  ];

  function normKey(value) {
    return String(value || '').toLowerCase().replace(/[^a-z0-9]+/g, '');
  }

  /**
   * The sport one event entry belongs to, or null when the name is not an
   * event. The placeholder ids the event feeds share ("Soccer.Dummy.us") are
   * the strongest hint; the bracket tag decides everywhere else.
   */
  function sportOfEvent(channel) {
    const id = channel.id || '';
    let fromId = null;
    // Only the scrapers' placeholder ids are trustworthy hints; a real
    // channel id that merely starts with "soccer" says nothing.
    if (id.toLowerCase().includes('.dummy.')) {
      const prefix = normKey(id.split('.Dummy')[0].split('.')[0]);
      fromId = {
        soccer: 'Soccer',
        football: 'American Football',
        nhlhockey: 'NHL Hockey',
        ncaasports: 'College Football',
        ncaa: 'College Football',
      }[prefix] || null;
    }
    const match = BRACKET_TAG.exec(channel.name || '');
    if (!match) return null;
    const tag = match[1].trim();
    const tagKey = normKey(tag);
    let fromTag = SPORT_LABELS[tagKey] || null;
    if (!fromTag && SOCCER_LEAGUES.has(tag.toLowerCase().trim())) fromTag = 'Soccer';
    if (fromId) {
      // The id knows the discipline; the tag may only name the league -
      // except "[Football]", which the scrapers also use for soccer games.
      if (!fromTag || (fromTag === 'American Football' && fromId === 'Soccer')) return fromId;
      return fromTag;
    }
    return fromTag || tag;
  }

  /**
   * Splits a matchup title into its two team names, in playlist order.
   * "Arsenal vs. Chelsea" -> ["Arsenal", "Chelsea"]. Returns null when the
   * title is not a two-team matchup (a boxing card keeps its full title).
   */
  function teamsOf(title) {
    const parts = String(title || '').split(VERSUS);
    if (parts.length < 2) return null;
    const first = parts[0].trim();
    const second = parts.slice(1).join(' vs. ').trim();
    if (!first || !second) return null;
    return [first, second];
  }

  /** Up to two initials for a team's badge (same rule on Android). */
  function initialsFor(name) {
    const words = String(name || '').trim().split(/\s+/).filter(Boolean);
    if (!words.length) return '?';
    if (words.length === 1) return words[0].slice(0, 2).toUpperCase();
    return (words[0][0] + words[1][0]).toUpperCase();
  }

  /**
   * A stable hue in 0..360 for a team name: the same team always wears the
   * same drawn badge, with no network request and nothing to load in.
   */
  function teamHue(name) {
    let hash = 7;
    const text = String(name || '').toLowerCase().trim();
    for (let i = 0; i < text.length; i += 1) hash = (hash * 31 + text.charCodeAt(i)) | 0;
    return ((hash % 360) + 360) % 360;
  }

  /** The badge's gradient pair as CSS colors, in the app's saturation band. */
  function crestColorsFor(name) {
    const hue = teamHue(name);
    const hsl = (h, s, l) => `hsl(${Math.round(h)}, ${Math.round(s)}%, ${Math.round(l)}%)`;
    return [hsl(hue, 58, 44), hsl((hue + 26) % 360, 52, 28)];
  }

  /** One parsed game: { sport, title, key } or null. */
  function parseLiveEvent(channel) {
    const sport = sportOfEvent(channel);
    if (!sport) return null;
    const match = BRACKET_TAG.exec(channel.name || '');
    const title = cleanTeam(match ? match[2] : '');
    const parts = title.split(VERSUS);
    if (parts.length < 2) return null;
    const home = parts[0].trim();
    const away = parts.slice(1).join(' vs. ').trim();
    if (!home || !away) return null;
    // Identity is order-insensitive: "A vs. B" and "B vs. A" are one game.
    const teams = [teamKey(home), teamKey(away)].sort();
    return {
      sport,
      title: `${home} vs. ${away}`,
      key: `${normKey(sortKey(sport))}|${teams[0]}|${teams[1]}`,
    };
  }

  function sortKey(value) {
    return normKey(value);
  }

  /**
   * Every game in the playlist, grouped into sport sections, each game with
   * all of its streams as servers (playlist order kept, URLs deduplicated).
   * `schedule` maps matchup keys to kickoff epoch milliseconds (from the
   * bundled live-schedule.json); matches are annotated on the returned events.
   * Returns [{ sport, events: [{ sport, title, key, servers, kickoffMs }] }].
   */
  function buildSections(channels, schedule = {}) {
    const events = new Map();
    for (const channel of channels || []) {
      const parsed = parseLiveEvent(channel);
      if (!parsed) continue;
      let event = events.get(parsed.key);
      if (!event) {
        event = {
          sport: parsed.sport,
          title: parsed.title,
          key: parsed.key,
          servers: [],
          kickoffMs: schedule[parsed.key] ? schedule[parsed.key] * 1000 : null,
        };
        events.set(parsed.key, event);
      } else if (schedule[parsed.key] && event.kickoffMs == null) {
        event.kickoffMs = schedule[parsed.key] * 1000;
      }
      if (!event.servers.some((server) => server.url === channel.url)) {
        event.servers.push(channel);
      }
    }
    if (!events.size) return [];
    const bySport = new Map();
    for (const event of events.values()) {
      const list = bySport.get(event.sport) || [];
      list.push(event);
      bySport.set(event.sport, list);
    }
    const sections = [];
    for (const [sport, list] of bySport) {
      list.sort((a, b) => a.title.localeCompare(b.title));
      sections.push({ sport, events: list });
    }
    sections.sort((a, b) => {
      const ia = SPORT_ORDER.indexOf(a.sport);
      const ib = SPORT_ORDER.indexOf(b.sport);
      const ra = ia < 0 ? SPORT_ORDER.length : ia;
      const rb = ib < 0 ? SPORT_ORDER.length : ib;
      return ra - rb || a.sport.localeCompare(b.sport);
    });
    return sections;
  }

  /**
   * How long one fixture stays on the tab after its kickoff (1.1.43).
   * The schedule carries kickoffs, not final whistles, so this is the honest
   * window a game is still worth showing: four hours covers a long match plus
   * stoppage, and a game older than that is treated as ended and hidden.
   */
  const EVENT_WINDOW_MS = 4 * 60 * 60 * 1000;

  /**
   * Where one game stands on the tab right now.
   * 'live' - kickoff reached (or no verified kickoff), still in the window;
   * 'upcoming' - kickoff is still in the future; 'ended' - past the window.
   */
  function eventPhase(event, nowMs) {
    const now = Number.isFinite(nowMs) ? nowMs : Date.now();
    const kickoff = Number((event && event.kickoffMs) || 0);
    // No verified kickoff: the scrapers list a feed that is playing now, and
    // dropping it because the time is unknown is exactly the bug this release
    // fixes. It is shown under Live Now.
    if (!kickoff) return 'live';
    if (kickoff > now) return 'upcoming';
    return kickoff + EVENT_WINDOW_MS > now ? 'live' : 'ended';
  }

  /**
   * Every scheduled fixture for the tab, from the playlist and the schedule.
   *
   * A fixture with no working feed is still a fixture: the publish gate keeps
   * it out of the playlist but records it as `offline` in the schedule, and it
   * is listed here with `servers: []` so the tab can say "stream offline"
   * instead of silently dropping the game. Items are returned in playlist
   * order of their first feed, then by title.
   */
  function buildSchedule(channels, scheduleDoc) {
    const games = (scheduleDoc && scheduleDoc.games) || [];
    const seconds = {};
    const offline = new Set();
    const byKey = new Map();
    for (const game of games) {
      if (!game || !game.key) continue;
      byKey.set(game.key, game);
      if (game.offline) offline.add(game.key);
      const at = Date.parse(game.kickoff_utc || '') / 1000;
      if (Number.isFinite(at)) seconds[game.key] = at;
    }
    const events = [];
    const seen = new Set();
    for (const section of buildSections(channels, seconds)) {
      for (const event of section.events) {
        seen.add(event.key);
        events.push({
          ...event,
          phase: 'live',
          offline: offline.has(event.key) || event.servers.length === 0,
        });
      }
    }
    // A fixture the gate refused has no playlist entry left, so it is rebuilt
    // from the schedule document alone: listed, never clickable.
    for (const [key, game] of byKey) {
      if (seen.has(key) || !offline.has(key)) continue;
      const at = Date.parse(game.kickoff_utc || '') / 1000;
      events.push({
        sport: game.sport || 'Sports',
        title: game.title || key,
        key,
        servers: [],
        kickoffMs: Number.isFinite(at) ? at * 1000 : null,
        phase: 'live',
        offline: true,
      });
    }
    return events;
  }

  /**
   * The tab's two time sections: "Live Now", then "Upcoming". Ended games are
   * hidden. Each list keeps the sport order the cards were grouped in, and
   * upcoming games run from the next kickoff forward.
   */
  function eventSections(events, nowMs) {
    const now = Number.isFinite(nowMs) ? nowMs : Date.now();
    const live = [];
    const upcoming = [];
    for (const event of events || []) {
      const phase = eventPhase(event, now);
      if (phase === 'live') live.push({ ...event, phase });
      else if (phase === 'upcoming') upcoming.push({ ...event, phase });
    }
    const rank = (sport) => {
      const index = SPORT_ORDER.indexOf(sport);
      return index < 0 ? SPORT_ORDER.length : index;
    };
    live.sort((a, b) => rank(a.sport) - rank(b.sport) || a.title.localeCompare(b.title));
    upcoming.sort((a, b) => (a.kickoffMs || 0) - (b.kickoffMs || 0) || a.title.localeCompare(b.title));
    const sections = [];
    if (live.length) sections.push({ phase: 'live', title: 'Live Now', events: live });
    if (upcoming.length) sections.push({ phase: 'upcoming', title: 'Upcoming', events: upcoming });
    return sections;
  }

  /** Maps every event feed's URL to its game, for the LIVE labels. */
  function indexByChannel(channels) {
    const index = new Map();
    for (const section of buildSections(channels)) {
      for (const event of section.events) {
        for (const server of event.servers) index.set(server.url, event);
      }
    }
    return index;
  }

  /** "Pluto TV Kids (Spain) (720p)" -> "pluto tv kids": the name backups share. */
  function baseDisplayName(name) {
    let text = String(name || '');
    let previous;
    do {
      previous = text;
      text = text.replace(PARENS, ' ');
    } while (text !== previous);
    return text.replace(/\s{2,}/g, ' ').trim().toLowerCase();
  }

  /**
   * The playable server list for a channel: the game's other feeds when it
   * is an event, otherwise the channel's backup feeds (same EPG id, same base
   * name), with the selected feed first.
   */
  function serversFor(channel, channels) {
    const event = indexByChannel(channels).get(channel.url);
    let pool;
    if (event) {
      pool = event.servers;
    } else {
      const base = baseDisplayName(channel.name);
      pool = [channel].concat((channels || []).filter((other) => (
        other.url !== channel.url &&
        other.id && other.id === channel.id &&
        baseDisplayName(other.name) === base
      )));
    }
    const ordered = [channel];
    for (const candidate of pool) {
      if (candidate.url !== channel.url && !ordered.some((item) => item.url === candidate.url)) {
        ordered.push(candidate);
      }
    }
    return ordered;
  }

  /**
   * The live-or-not state of one game right now.
   * 'live' - a feed is answering; 'notlive' - kickoff is still in the future;
   * 'silent' - kickoff passed and nothing answers; 'checking' - not probed yet.
   */
  function eventStatus(status, kickoffMs, nowMs) {
    if (status === 'live') return 'live';
    if (status === 'checking') return 'checking';
    if (kickoffMs && kickoffMs > nowMs) return 'notlive';
    return 'silent';
  }

  /** Seconds remaining until kickoff, as "mm:ss", "h:mm:ss" or "dd hh:mm:ss". */
  function countdownText(seconds) {
    seconds = Math.max(0, seconds | 0);
    if (seconds < 3600) {
      const m = (seconds / 60) | 0;
      return String(m).padStart(2, '0') + ':' + String(seconds % 60).padStart(2, '0');
    }
    if (seconds < 86400) {
      const h = (seconds / 3600) | 0;
      return h + ':' + String((seconds % 3600) / 60 | 0).padStart(2, '0') +
        ':' + String(seconds % 60).padStart(2, '0');
    }
    const d = (seconds / 86400) | 0;
    const h = ((seconds % 86400) / 3600) | 0;
    return d + 'd ' + h + ':' + String((seconds % 3600) / 60 | 0).padStart(2, '0') +
      ':' + String(seconds % 60).padStart(2, '0');
  }

  /**
   * A scheduled kickoff as a time of day, e.g. "5:45 PM".
   *
   * Read in `timeZone` when one is given and in the device's own zone when it
   * is not, so the Live Events clock and its cards can never disagree.
   */
  function kickoffLabel(kickoffMs, timeZone) {
    const options = { hour: 'numeric', minute: '2-digit' };
    const zone = String(timeZone || '');
    if (zone) options.timeZone = zone;
    let df;
    try {
      df = new Intl.DateTimeFormat(undefined, options);
    } catch (_error) {
      df = new Intl.DateTimeFormat(undefined, { hour: 'numeric', minute: '2-digit' });
    }
    return df.format(new Date(kickoffMs));
  }

  /**
   * The clock zone every time on the Live Events tab is read in.
   *
   * The device's own zone is the answer unless the viewer picked another one;
   * an unknown or blank choice falls back to the device rather than throwing,
   * which is what a saved value written by a newer build can look like.
   */
  function resolveTimeZone(choice, deviceZone) {
    const wanted = String(choice || '').trim();
    if (wanted) {
      try {
        new Intl.DateTimeFormat(undefined, { timeZone: wanted }).format(0);
        return wanted;
      } catch (_error) {
        // not a zone this runtime knows: use the device's own
      }
    }
    const device = String(deviceZone || '').trim();
    if (device) {
      try {
        new Intl.DateTimeFormat(undefined, { timeZone: device }).format(0);
        return device;
      } catch (_error) {
        return '';
      }
    }
    return '';
  }

  /** The zone the device is actually in, as an IANA name when it knows one. */
  function deviceTimeZone() {
    try {
      return Intl.DateTimeFormat().resolvedOptions().timeZone || '';
    } catch (_error) {
      return '';
    }
  }

  /**
   * How one zone stands against the device right now: its offset label
   * ("GMT-5"), whether it is ahead, behind or the same, and what its clock
   * reads. `nowMs` is passed in so a ticker can repaint without re-reading
   * the system clock for every zone.
   */
  function zoneOffset(nowMs, timeZone) {
    const at = Number.isFinite(nowMs) ? nowMs : Date.now();
    const zone = String(timeZone || '') || deviceTimeZone();
    const options = zone ? { timeZone: zone } : {};
    let label = '';
    let minutes = 0;
    try {
      const parts = new Intl.DateTimeFormat('en-US', {
        ...options, timeZoneName: 'shortOffset', hour: 'numeric',
      }).formatToParts(new Date(at));
      label = (parts.find((part) => part.type === 'timeZoneName') || {}).value || '';
      const match = /(?:GMT|UTC)([+-])(\d{1,2})(?::?(\d{2}))?/.exec(label);
      if (match) {
        minutes = (Number(match[2]) * 60 + Number(match[3] || 0)) * (match[1] === '-' ? -1 : 1);
      }
    } catch (_error) {
      label = '';
    }
    let deviceMinutes = 0;
    try {
      const deviceLabel = new Intl.DateTimeFormat('en-US', {
        timeZoneName: 'shortOffset', hour: 'numeric',
      }).formatToParts(new Date(at)).find((part) => part.type === 'timeZoneName');
      const match = /(?:GMT|UTC)([+-])(\d{1,2})(?::?(\d{2}))?/.exec((deviceLabel || {}).value || '');
      if (match) deviceMinutes = (Number(match[2]) * 60 + Number(match[3] || 0)) * (match[1] === '-' ? -1 : 1);
    } catch (_error) {
      deviceMinutes = 0;
    }
    const delta = minutes - deviceMinutes;
    return {
      timeZone: zone,
      label: label || 'GMT+0',
      minutes,
      /** Minutes ahead of the device's own clock; negative when it is behind. */
      deltaMinutes: delta,
      clock: clockText(at, zone),
    };
  }

  /** The time of day in one zone, e.g. "7:42:05 PM", or "" if unknown. */
  function clockText(nowMs, timeZone) {
    const at = Number.isFinite(nowMs) ? nowMs : Date.now();
    try {
      return new Intl.DateTimeFormat(undefined, {
        timeZone: String(timeZone || '') || undefined,
        hour: 'numeric', minute: '2-digit', second: '2-digit',
      }).format(new Date(at));
    } catch (_error) {
      return '';
    }
  }

  /**
   * Kickoff time plus the clock's offset, e.g. "5:45 PM · GMT-5". The short
   * form the cards use, where the countdown is already on the same line.
   */
  function kickoffStamp(kickoffMs, timeZone) {
    if (!kickoffMs) return '';
    const zone = String(timeZone || '') || deviceTimeZone();
    const label = kickoffLabel(kickoffMs, zone);
    const offset = zoneOffset(Date.now(), zone).label;
    return offset ? label + ' · ' + offset : label;
  }

  /**
   * Kickoff time with the clock it is read in, e.g.
   * "5:45 PM GMT-5 · in 01:12:30" - the same instant, said twice, so a
   * viewer in another zone never has to convert it in their head.
   */
  function kickoffClockLabel(kickoffMs, nowMs, timeZone) {
    if (!kickoffMs) return '';
    const zone = String(timeZone || '') || deviceTimeZone();
    const parts = [kickoffLabel(kickoffMs, zone)];
    const offset = zoneOffset(nowMs, zone).label;
    if (offset) parts.push(offset);
    const remaining = (kickoffMs - (Number.isFinite(nowMs) ? nowMs : Date.now())) / 1000;
    if (remaining >= 0) parts.push('in ' + countdownText(remaining));
    return parts.join(' · ');
  }

  /**
   * The device's UTC offset right now, in the "+05:30" shape used to render
   * an extra grid column. Empty when the runtime cannot say.
   */
  function deviceOffsetLabel(nowMs) {
    return zoneOffset(Number.isFinite(nowMs) ? nowMs : Date.now(), '').label;
  }

  /** Official crest URL for a team, from the bundled schedule metadata. */
  function teamLogoUrl(doc, name) {
    const logos = (doc && doc.team_logos) || {};
    return logos[teamKey(name)] || null;
  }

  /** "Mon 24 Dec · 5:45 PM GMT-5" - a kickoff with its date, for Upcoming. */
  function kickoffDateTime(kickoffMs, timeZone) {
    if (!kickoffMs) return '';
    const zone = String(timeZone || '') || deviceTimeZone();
    const options = {
      weekday: 'short', day: 'numeric', month: 'short',
      hour: 'numeric', minute: '2-digit',
    };
    if (zone) options.timeZone = zone;
    let df;
    try {
      df = new Intl.DateTimeFormat(undefined, options);
    } catch (_error) {
      df = new Intl.DateTimeFormat(undefined, { hour: 'numeric', minute: '2-digit' });
    }
    return df.format(new Date(kickoffMs));
  }

  return {
    EVENT_WINDOW_MS,
    sportOfEvent,
    parseLiveEvent,
    buildSections,
    buildSchedule,
    eventSections,
    eventPhase,
    kickoffDateTime,
    indexByChannel,
    serversFor,
    baseDisplayName,
    teamsOf,
    initialsFor,
    crestColorsFor,
    teamHue,
    cleanTeam,
    teamKey,
    eventStatus,
    countdownText,
    kickoffLabel,
    kickoffStamp,
    kickoffClockLabel,
    resolveTimeZone,
    deviceTimeZone,
    zoneOffset,
    clockText,
    deviceOffsetLabel,
    teamLogoUrl,
  };
})();
