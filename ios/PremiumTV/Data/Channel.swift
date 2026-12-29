import Foundation

/// One playable stream, as published by the repository's M3U playlists.
///
/// The fields keep the names `android/app/src/main/kotlin/com/premiumtv/app/data/Model.kt`
/// gives them, so a favourite, a report or a backup lookup means the same thing
/// on every PremiumTV client. `id` is the EPG id (`tvg-id`); a channel's backup
/// feeds share it, which is why it can never be the identity of a *row*.
struct Channel: Hashable, Sendable {
    let id: String
    let name: String
    let logo: String
    let group: String
    let country: String
    let chno: String
    let url: String
    let userAgent: String
    let referrer: String
    let origin: String

    /// Identity of a row or a favourite: the stream URL, because two backup
    /// feeds of one channel differ only there.
    var key: String { url.isEmpty ? id : url }

    /// The headers the provider asked for, as `AVURLAsset` wants them.
    ///
    /// The M3U publishes these as `http-referrer` / `http-user-agent` /
    /// `http-origin` attributes or `#EXTVLCOPT` / `#KODIPROP` lines; a browser
    /// cannot send them, which is one of the reasons this app exists.
    var httpHeaders: [String: String] {
        var headers: [String: String] = [:]
        if !referrer.isEmpty { headers["Referer"] = referrer }
        if !userAgent.isEmpty { headers["User-Agent"] = userAgent }
        if !origin.isEmpty { headers["Origin"] = origin }
        return headers
    }

    var isSecure: Bool { url.lowercased().hasPrefix("https://") }
}

/// One XMLTV listing. `start` and `end` are epoch seconds in UTC, exactly as
/// the Kotlin `Programme` keeps them.
struct Programme: Hashable, Sendable {
    let channelId: String
    let start: Int64
    let end: Int64
    let title: String
    let desc: String
    let category: String
    let icon: String
    let episode: String

    var startDate: Date { Date(timeIntervalSince1970: TimeInterval(start)) }
    var endDate: Date { Date(timeIntervalSince1970: TimeInterval(end)) }

    func isOn(at instant: Date) -> Bool {
        let now = Int64(instant.timeIntervalSince1970)
        return start <= now && now < end
    }
}

/// A category row, counted over the browsable (non-backup) channels.
struct CategoryGroup: Hashable, Sendable {
    let name: String
    let count: Int
}

/// Everything one library load produced.
///
/// `channels` is the whole published playlist; the Channels tab shows
/// `primary` (backups folded into their channel's server list), and the guide
/// is keyed by EPG id because that is what XMLTV lists.
struct Library: Sendable {
    let channels: [Channel]
    let primary: [Channel]
    let groups: [CategoryGroup]
    let guide: [String: [Programme]]
    let index: ChannelIndex
    let localDirectory: LocalDirectory?
    let channelsLoadedAt: Date
    /// Non-fatal guide problem; channels stay usable when the guide is missing.
    let guideWarning: String?
    /// True when at least one file came from the on-disk cache.
    let fromCache: Bool

    static let empty = Library(
        channels: [],
        primary: [],
        groups: [],
        guide: [:],
        index: .empty,
        localDirectory: nil,
        channelsLoadedAt: .distantPast,
        guideWarning: nil,
        fromCache: false
    )

    var programmeCount: Int { guide.values.reduce(0) { $0 + $1.count } }
}

// MARK: - Text the guide and the player print

enum TimeText {
    /// "7:30 PM" in the viewer's own locale.
    static func clock(_ date: Date) -> String {
        date.formatted(.dateTime.hour().minute())
    }

    /// "7:30 – 8:00 PM"; a listing that crosses midnight keeps both clocks.
    static func range(from start: Date, to end: Date) -> String {
        "\(clock(start)) – \(clock(end))"
    }

    /// "2 hr 15 min" for an honest countdown, or "under a minute".
    static func duration(_ seconds: TimeInterval) -> String {
        if seconds <= 0 { return "under a minute" }
        let minutes = Int((seconds + 59) / 60)
        if minutes < 60 { return "\(minutes) min" }
        let hours = minutes / 60
        let rest = minutes % 60
        return rest == 0 ? "\(hours) hr" : "\(hours) hr \(rest) min"
    }

    /// "In 43 min", "Now" or "Finished" for a game card.
    static func kickoff(_ kickoff: Int64?, now: Date) -> String? {
        guard let kickoff else { return nil }
        let seconds = TimeInterval(kickoff) - now.timeIntervalSince1970
        if seconds <= 0 { return "Kick-off passed" }
        return "In \(duration(seconds))"
    }
}
