import Foundation

/// Live games, backup servers and the category rules, ported from
/// `android/app/src/main/kotlin/com/premiumtv/app/ui/LiveEvents.kt` and
/// `CategoryOrder.kt`.
///
/// The scrapers publish game streams as ordinary playlist entries named
/// `[Sport] Team A vs. Team B | English (SOURCE)`. They share placeholder EPG
/// ids, so everything the app can tell a viewer about them lives in the name:
/// the sport, the matchup, and — when a game is published more than once — the
/// extra servers to fall back to when a feed dies mid-game.
///
/// The same file holds `ChannelIndex`, which is the whole library's answer to
/// "what are this channel's other servers?" in two dictionary lookups. Android
/// 1.1.17 learned that re-parsing 5,000 names inside the tap that opens a
/// channel is a visible stutter; the index is built once, off the main thread.

// MARK: - One game

struct LiveEvent: Hashable, Sendable {
    let sport: String
    let title: String
    /// Stable identity of the matchup, shared by all of its servers.
    let key: String
    let servers: [Channel]
    /// Kick-off instant in epoch seconds, when `playlists/live-schedule.json`
    /// knows it.
    let kickoffUTC: Int64?

    /// A fixture the publish gate refused: listed, never clickable.
    var isOffline: Bool { servers.isEmpty }
}

/// The bundled live data: kick-off times by matchup key, and the fixtures the
/// publish gate refused (no working feed).
struct LiveSchedule: Sendable {
    var kickoffs: [String: Int64] = [:]
    var offline: [LiveEvent] = []
}

struct LiveEventSection: Hashable, Sendable {
    let sport: String
    let events: [LiveEvent]
}

enum LiveEvents {

    // MARK: vocabulary

    /// Canonical section labels, keyed by the playlist's own bracket tag.
    /// Kept verbatim from the Android table, lookups included.
    static let sportLabels: [String: String] = [
        "soccer": "Soccer",
        "football": "American Football",
        "american football": "American Football",
        "nfl": "American Football",
        "ncaaf": "College Football",
        "college football": "College Football",
        "nhl": "NHL Hockey",
        "nhl hockey": "NHL Hockey",
        "hockey": "Hockey",
        "basketball": "Basketball",
        "nba": "NBA Basketball",
        "ncaa basketball": "College Basketball",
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
    ]

    /// Football-league tags the scrapers use for soccer competitions.
    static let soccerLeagues: Set<String> = [
        "liga mx", "ligamx", "laliga", "la liga", "premier league", "epl", "mls",
        "bundesliga", "serie a", "ligue 1", "liga profesional", "liga 1",
        "champions league", "europa league", "copa", "eredivisie", "primeira liga",
        "saudi pro league", "world cup", "euros",
    ]

    /// Section order on the Live Events screen; unlisted sports sort after these.
    static let sportOrder = [
        "Soccer",
        "American Football",
        "College Football",
        "NHL Hockey",
        "Hockey",
        "Basketball",
        "NBA Basketball",
        "College Basketball",
        "MLB Baseball",
        "Baseball",
        "UFC / MMA",
        "Boxing",
    ]

    /// Team-name variants the scrapers use for the same club, normalized
    /// through `normKey` so one game gets one card.
    static let teamAliases: [String: String] = [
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
    ]

    // MARK: expressions

    private static let bracketTag = makeExpression("^\\[([^\\]]{2,48})]\\s*(.*)$", caseInsensitive: false)
    private static let versus = makeExpression("\\s+vs\\.?\\s+", caseInsensitive: true)
    private static let trailer = makeExpression("\\s*\\|.*$", caseInsensitive: false)
    private static let markers = makeExpression(
        "\\s*\\((?:STRMCNTR|[A-Z0-9]{3,14}|[Bb]ackup(?:\\s+\\d{1,2})?|iSTRMEAST|FAWA)\\)",
        caseInsensitive: false
    )
    private static let feedCopy = makeExpression("\\s+\\d{1,2}$", caseInsensitive: false)
    private static let nonAlphanumeric = makeExpression("[^a-z0-9]+", caseInsensitive: false)
    private static let parentheses = makeExpression("\\([^)]*\\)", caseInsensitive: false)
    private static let doubleSpace = makeExpression("\\s{2,}", caseInsensitive: false)

    /// "Arsenal vs. Chelsea" -> "arsenallfield|arsenal|chelsea", the identity a
    /// game's several feeds share.
    static func normKey(_ value: String) -> String {
        replacing(nonAlphanumeric, in: value.lowercased(), with: "")
            .trimmingCharacters(in: .whitespacesAndNewlines)
    }

    static func teamKey(_ name: String) -> String {
        let key = normKey(name)
        return teamAliases[key] ?? key
    }

    /// One team name with source/backup markers and feed-copy numbers removed.
    private static func cleanTeam(_ name: String) -> String {
        var text = replacing(markers, in: name, with: " ").trimmingCharacters(in: .whitespaces)
        text = replacing(trailer, in: text, with: "").trimmingCharacters(in: .whitespaces)
        text = replacing(feedCopy, in: text, with: "").trimmingCharacters(in: .whitespaces)
        return replacing(doubleSpace, in: text, with: " ").trimmingCharacters(in: .whitespaces)
    }

    /// The sport one playlist entry belongs to, or nil when it is not an event.
    static func sport(of channel: Channel) -> String? {
        var idPrefix = ""
        if channel.id.range(of: ".Dummy.", options: .caseInsensitive) != nil {
            let beforeDummy = channel.id.components(separatedBy: ".Dummy").first ?? channel.id
            let first = beforeDummy.components(separatedBy: ".").first ?? beforeDummy
            idPrefix = normKey(first)
        }
        let fromId: String?
        switch idPrefix {
        case "soccer": fromId = "Soccer"
        case "football": fromId = "American Football"
        case "nhlhockey": fromId = "NHL Hockey"
        case "ncaasports", "ncaa": fromId = "College Football"
        default: fromId = nil
        }

        guard let tag = firstGroup(bracketTag, in: channel.name)?.trimmingCharacters(in: .whitespaces),
              !tag.isEmpty else { return nil }
        let tagKey = normKey(tag)
        let fromTag: String?
        if let known = sportLabels[tagKey] {
            fromTag = known
        } else if soccerLeagues.contains(tag.lowercased().trimmingCharacters(in: .whitespaces)) {
            fromTag = "Soccer"
        } else {
            fromTag = nil
        }

        if let fromId {
            if fromTag == nil || (fromTag == "American Football" && fromId == "Soccer") {
                return fromId
            }
            return fromTag
        }
        return fromTag ?? tag.trimmingCharacters(in: .whitespaces)
    }

    struct ParsedEvent: Hashable, Sendable {
        let sport: String
        let title: String
        let key: String
    }

    /// One parsed game, or nil when the channel name is not an event entry.
    static func parseEvent(_ channel: Channel) -> ParsedEvent? {
        // `sportName`, not `sport`: a local named after the function it calls
        // reads like a shadowing bug and compilers have opinions about it.
        guard let sportName = sport(of: channel) else { return nil }
        // Group 2 is the matchup after the bracket tag. Reading group 1 here
        // took the sport name as the title, so no matchup ever parsed and the
        // Live Events tab stayed empty on iOS.
        let body = group(bracketTag, at: 2, in: channel.name) ?? ""
        let title = cleanTeam(body)
        let parts = split(versus, title)
        guard parts.count >= 2 else { return nil }
        let home = parts[0].trimmingCharacters(in: .whitespaces)
        let away = parts.dropFirst().joined(separator: " vs. ").trimmingCharacters(in: .whitespaces)
        guard !home.isEmpty, !away.isEmpty else { return nil }
        let clean = "\(home) vs. \(away)"
        let teamKeys = [teamKey(home), teamKey(away)].sorted()
        return ParsedEvent(
            sport: sportName,
            title: clean,
            key: "\(normKey(sportName))|\(teamKeys[0])|\(teamKeys[1])"
        )
    }

    /// Splits a matchup title into its two team names, in playlist order.
    static func teams(of title: String) -> (String, String)? {
        let parts = split(versus, title)
        guard parts.count >= 2 else { return nil }
        let first = parts[0].trimmingCharacters(in: .whitespaces)
        let second = parts.dropFirst().joined(separator: " vs. ").trimmingCharacters(in: .whitespaces)
        guard !first.isEmpty, !second.isEmpty else { return nil }
        return (first, second)
    }

    /// Every game in the playlist, grouped into sport sections, its duplicate
    /// feeds collected as the game's server list.
    static func group(_ channels: [Channel], schedule: [String: Int64] = [:]) -> [LiveEventSection] {
        var order: [String] = []
        var parsedByKey: [String: ParsedEvent] = [:]
        var servers: [String: [Channel]] = [:]

        for channel in channels {
            guard let parsed = parseEvent(channel) else { continue }
            if parsedByKey[parsed.key] == nil {
                parsedByKey[parsed.key] = parsed
                order.append(parsed.key)
                servers[parsed.key] = [channel]
            } else if servers[parsed.key]?.contains(where: { $0.url == channel.url }) == false {
                servers[parsed.key]?.append(channel)
            }
        }
        if order.isEmpty { return [] }

        var bySport: [String: [LiveEvent]] = [:]
        for key in order {
            guard let parsed = parsedByKey[key] else { continue }
            let event = LiveEvent(
                sport: parsed.sport,
                title: parsed.title,
                key: key,
                servers: servers[key] ?? [],
                kickoffUTC: schedule[key]
            )
            bySport[parsed.sport, default: []].append(event)
        }

        return bySport
            .map { sport, events in
                LiveEventSection(
                    sport: sport,
                    events: events.sorted { $0.title.lowercased() < $1.title.lowercased() }
                )
            }
            .sorted { left, right in
                let leftIndex = sportOrder.firstIndex(of: left.sport) ?? sportOrder.count
                let rightIndex = sportOrder.firstIndex(of: right.sport) ?? sportOrder.count
                if leftIndex != rightIndex { return leftIndex < rightIndex }
                return left.sport.lowercased() < right.sport.lowercased()
            }
    }

    /// "Pluto TV Kids (Spain) (720p)" -> "pluto tv kids": the name backup
    /// feeds share.
    static func baseDisplayName(_ name: String) -> String {
        var text = name
        while true {
            let next = replacing(parentheses, in: text, with: " ").trimmingCharacters(in: .whitespaces)
            if next == text { break }
            text = next
        }
        return replacing(doubleSpace, in: text, with: " ")
            .trimmingCharacters(in: .whitespaces)
            .lowercased()
    }

    // MARK: helpers

    private static func firstGroup(_ expression: NSRegularExpression, in value: String) -> String? {
        group(expression, at: 1, in: value)
    }

    private static func group(_ expression: NSRegularExpression, at index: Int, in value: String) -> String? {
        let range = NSRange(value.startIndex..<value.endIndex, in: value)
        guard let match = expression.firstMatch(in: value, range: range),
              match.numberOfRanges > index,
              let groupRange = Range(match.range(at: index), in: value) else { return nil }
        return String(value[groupRange])
    }

    private static func split(_ expression: NSRegularExpression, _ value: String) -> [String] {
        let range = NSRange(value.startIndex..<value.endIndex, in: value)
        var parts: [String] = []
        var cursor = value.startIndex
        for match in expression.matches(in: value, range: range) {
            guard let matchRange = Range(match.range, in: value) else { continue }
            parts.append(String(value[cursor..<matchRange.lowerBound]))
            cursor = matchRange.upperBound
        }
        parts.append(String(value[cursor...]))
        return parts
    }

    private static func replacing(_ expression: NSRegularExpression, in value: String, with template: String) -> String {
        let range = NSRange(value.startIndex..<value.endIndex, in: value)
        return expression.stringByReplacingMatches(in: value, range: range, withTemplate: template)
    }

    private static func makeExpression(_ pattern: String, caseInsensitive: Bool) -> NSRegularExpression {
        let options: NSRegularExpression.Options = caseInsensitive ? [.caseInsensitive] : []
        guard let expression = try? NSRegularExpression(pattern: pattern, options: options) else {
            preconditionFailure("invalid regular expression: \(pattern)")
        }
        return expression
    }
}

// MARK: - Categories

enum Categories {
    private static let backupGroup = makeExpression("^(.+?)\\s+Backups$", caseInsensitive: true)
    private static let backupMarker = makeExpression("\\(\\s*[Bb]ackup(?:\\s+\\d{1,2})?\\s*\\)", caseInsensitive: false)

    /// True for a "<Category> Backups" group name.
    static func isBackupGroup(_ name: String) -> Bool {
        let value = name.trimmingCharacters(in: .whitespacesAndNewlines)
        let range = NSRange(value.startIndex..<value.endIndex, in: value)
        return backupGroup.firstMatch(in: value, range: range) != nil
    }

    /// "Sports Backups" -> "Sports"; any other name is returned unchanged.
    static func parentCategory(_ name: String) -> String {
        let value = name.trimmingCharacters(in: .whitespacesAndNewlines)
        let range = NSRange(value.startIndex..<value.endIndex, in: value)
        guard let match = backupGroup.firstMatch(in: value, range: range),
              let groupRange = Range(match.range(at: 1), in: value) else { return value }
        return String(value[groupRange]).trimmingCharacters(in: .whitespacesAndNewlines)
    }

    /// True when one entry is a backup feed: a Backups group, or a "(Backup N)"
    /// name.
    static func isBackupChannel(_ channel: Channel) -> Bool {
        if isBackupGroup(channel.group) { return true }
        let range = NSRange(channel.name.startIndex..<channel.name.endIndex, in: channel.name)
        return backupMarker.firstMatch(in: channel.name, range: range) != nil
    }

    /// The browsable channels: every primary, no backup-only rows.
    static func primaryChannels(_ channels: [Channel]) -> [Channel] {
        channels.filter { !isBackupChannel($0) }
    }

    /// Category rows over the browsable channels, A-Z case-insensitively, with
    /// `All channels` left to the screen that shows it.
    static func groups(for channels: [Channel]) -> [CategoryGroup] {
        var counts: [String: Int] = [:]
        for channel in channels {
            let name = channel.group.isEmpty ? "Other" : channel.group
            counts[name, default: 0] += 1
        }
        return counts
            .map { CategoryGroup(name: $0.key, count: $0.value) }
            .sorted { left, right in
                let leftName = left.name.lowercased()
                let rightName = right.name.lowercased()
                if leftName != rightName { return leftName < rightName }
                return left.name < right.name
            }
    }

    /// The small player indicator: "Server 1/2", or "" for a single feed.
    static func serverLabel(index: Int, count: Int) -> String {
        if count < 2 { return "" }
        let at = min(max(index, 0), count - 1)
        return "Server \(at + 1)/\(count)"
    }

    private static func makeExpression(_ pattern: String, caseInsensitive: Bool) -> NSRegularExpression {
        let options: NSRegularExpression.Options = caseInsensitive ? [.caseInsensitive] : []
        guard let expression = try? NSRegularExpression(pattern: pattern, options: options) else {
            preconditionFailure("invalid regular expression: \(pattern)")
        }
        return expression
    }
}

// MARK: - The library's server lookup

/// One library's live-game and backup-feed lookups, derived once.
struct ChannelIndex: Sendable {
    /// The Live Events tab's sport sections, in the published order.
    let sections: [LiveEventSection]
    /// Every live-game feed URL to the game it carries.
    let byURL: [String: LiveEvent]
    /// A channel's base display name to the rows that share it.
    private let byBaseName: [String: [Channel]]

    static let empty = ChannelIndex(sections: [], byURL: [:], byBaseName: [:])

    /// The live game this feed carries, or nil for an ordinary channel.
    func event(for channel: Channel) -> LiveEvent? { byURL[channel.url] }

    /// The playable server list for a channel: the game's other feeds when it
    /// is an event, otherwise the channel's backup feeds, with the selected
    /// feed moved to the front.
    func servers(for channel: Channel) -> [Channel] {
        if let event = byURL[channel.url] {
            return ordered(channel, pool: event.servers)
        }
        let base = LiveEvents.baseDisplayName(channel.name)
        let backups = (byBaseName[base] ?? []).filter { candidate in
            candidate.url != channel.url && sameChannel(as: candidate, channel)
        }
        return ordered(channel, pool: backups)
    }

    /// Two feeds count as the same channel when they share the base display
    /// name and either the same EPG id or the same known country — the
    /// repository folds duplicate links by name and country.
    private func sameChannel(as candidate: Channel, _ channel: Channel) -> Bool {
        (!candidate.id.isEmpty && candidate.id == channel.id) ||
            (!candidate.country.isEmpty && candidate.country == channel.country)
    }

    /// The selected feed first, then the rest of the pool, each URL once.
    private func ordered(_ channel: Channel, pool: [Channel]) -> [Channel] {
        var out: [Channel] = [channel]
        for candidate in pool {
            if candidate.url != channel.url && !out.contains(where: { $0.url == candidate.url }) {
                out.append(candidate)
            }
        }
        return out
    }

    /// Builds the index for one library: one pass for the backup groups, one
    /// for the live games. Pure, and expensive enough to belong off the main
    /// thread.
    static func build(channels: [Channel], schedule: [String: Int64],
                      offline: [LiveEvent] = []) -> ChannelIndex {
        var byBaseName: [String: [Channel]] = [:]
        byBaseName.reserveCapacity(channels.count * 2)
        for channel in channels {
            byBaseName[LiveEvents.baseDisplayName(channel.name), default: []].append(channel)
        }
        var sections = LiveEvents.group(channels, schedule: schedule)
        // A fixture the gate refused has no playlist entry left; list it under
        // "Offline" with no servers, exactly as the Android and macOS tabs do.
        let playing = Set(sections.flatMap { $0.events.map(\.key) })
        let refused = offline
            .filter { !playing.contains($0.key) }
            .sorted { $0.title.lowercased() < $1.title.lowercased() }
        if !refused.isEmpty {
            sections.append(LiveEventSection(sport: "Offline", events: refused))
        }
        var byURL: [String: LiveEvent] = [:]
        for section in sections {
            for event in section.events {
                for server in event.servers { byURL[server.url] = event }
            }
        }
        return ChannelIndex(sections: sections, byURL: byURL, byBaseName: byBaseName)
    }
}
