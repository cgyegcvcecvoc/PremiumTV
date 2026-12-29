import Foundation

/// Automatic server backup, ported from
/// `android/app/src/main/kotlin/com/premiumtv/app/ui/ServerFallback.kt`.
///
/// The player walks a channel's server list forward when a feed fails. It never
/// wraps around on its own: wrapping would retry the dead first server forever
/// and leave the viewer on a black screen instead of the honest error card.
/// A person pressing "Next server" may wrap; the automatic walk may not.
enum ServerSwitchReason {
    case failed
    case stalled
}

enum ServerWalk {

    /// The next server the automatic backup walks to, or nil when every feed
    /// for this channel has already been tried.
    static func autoNextIndex(current: Int, count: Int) -> Int? {
        guard count >= 1 else { return nil }
        let next = current + 1
        return next >= 0 && next < count ? next : nil
    }

    /// True when the automatic backup still has somewhere to go.
    static func hasBackup(current: Int, count: Int) -> Bool {
        autoNextIndex(current: current, count: count) != nil
    }

    /// The line the player shows while a backup takes over.
    static func switchNotice(reason: ServerSwitchReason, nextIndex: Int, count: Int) -> String {
        let target = "switching to server \(nextIndex + 1) of \(count)…"
        switch reason {
        case .failed: return "This feed stopped responding — \(target)"
        case .stalled: return "This feed is taking too long — \(target)"
        }
    }

    /// "Server 2 of 3 · automatic backup on" for the player's status line.
    static func statusLine(index: Int, count: Int) -> String {
        let position = "Server \(index + 1) of \(count)"
        return hasBackup(current: index, count: count) ? "\(position) · automatic backup on" : position
    }

    /// What the player says when the walk is over. A channel with one feed does
    /// not get the "all N servers" wording; it never had a backup to try.
    static func exhaustedMessage(count: Int) -> String {
        if count > 1 {
            return "All \(count) servers for this channel were tried."
        }
        return "This channel has only one feed, and it is not answering."
    }
}
