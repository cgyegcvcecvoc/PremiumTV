import Foundation

/// Favourites and history, kept on the device only.
///
/// The web player stores the same two lists in `localStorage`
/// (`web/src/store.js`); the Android app stores them in its private files. Both
/// are keyed by the channel's URL, because that is what tells one backup feed
/// of a channel from another. Nothing here is sent anywhere: a report names one
/// channel only when the viewer presses Report problem.
struct PersonalLibrary: Sendable {
    private(set) var favorites: [String]
    private(set) var recents: [String]

    /// How many recently-watched rows the Channels tab keeps.
    static let recentLimit = 40

    static let favoritesKey = "premiumtv.ios.favorites.v1"
    static let recentsKey = "premiumtv.ios.recents.v1"

    static let empty = PersonalLibrary(favorites: [], recents: [])

    init(favorites: [String] = [], recents: [String] = []) {
        self.favorites = favorites
        self.recents = recents
    }

    static func load(from defaults: UserDefaults = .standard) -> PersonalLibrary {
        let favorites = defaults.stringArray(forKey: favoritesKey) ?? []
        let recents = defaults.stringArray(forKey: recentsKey) ?? []
        return PersonalLibrary(favorites: favorites, recents: recents)
    }

    func isFavorite(_ key: String) -> Bool {
        favorites.contains(key)
    }

    /// Adds or removes a favourite; returns true when it is now a favourite.
    @discardableResult
    mutating func toggleFavorite(_ key: String) -> Bool {
        guard !key.isEmpty else { return false }
        if let index = favorites.firstIndex(of: key) {
            favorites.remove(at: index)
            return false
        }
        favorites.append(key)
        return true
    }

    /// Moves a channel to the front of "Recently watched".
    mutating func noteWatched(_ key: String) {
        guard !key.isEmpty else { return }
        recents.removeAll { $0 == key }
        recents.insert(key, at: 0)
        if recents.count > Self.recentLimit {
            recents.removeLast(recents.count - Self.recentLimit)
        }
    }

    mutating func clear() {
        favorites = []
        recents = []
    }

    func save(to defaults: UserDefaults = .standard) {
        defaults.set(favorites, forKey: Self.favoritesKey)
        defaults.set(recents, forKey: Self.recentsKey)
    }

    /// The rows a saved key still points at, newest first.
    func channels(for keys: [String], in library: Library) -> [Channel] {
        var byKey: [String: Channel] = [:]
        for channel in library.primary {
            if byKey[channel.key] == nil { byKey[channel.key] = channel }
        }
        return keys.compactMap { byKey[$0] }
    }
}

/// The sleep timer: a wall-clock deadline instead of a running task, so it
/// survives the app going to the background, a refresh, or a relaunch.
///
/// The label and the choices are the same ones `SleepTimer.kt` offers.
enum SleepTimer {
    /// Minutes offered in Settings; 0 is the explicit "Off" choice.
    static let choices = [0, 30, 60, 90]

    static let deadlineKey = "premiumtv.ios.sleep.v1"

    static func deadline(from defaults: UserDefaults = .standard) -> Date? {
        let seconds = defaults.double(forKey: deadlineKey)
        guard seconds > 0 else { return nil }
        return Date(timeIntervalSince1970: seconds)
    }

    static func store(deadline: Date?, in defaults: UserDefaults = .standard) {
        guard let deadline else {
            defaults.removeObject(forKey: deadlineKey)
            return
        }
        defaults.set(deadline.timeIntervalSince1970, forKey: deadlineKey)
    }

    /// The countdown line: "Off", "under a minute", "43 min", "1 hr 30 min".
    static func label(remaining: TimeInterval) -> String {
        if remaining <= 0 { return "Off" }
        if remaining < 60 { return "under a minute" }
        let minutes = Int((remaining + 59) / 60)
        if minutes < 60 { return "\(minutes) min" }
        let hours = minutes / 60
        let rest = minutes % 60
        return rest == 0 ? "\(hours) hr" : "\(hours) hr \(rest) min"
    }

    /// The picker's label for a choice in minutes.
    static func choiceLabel(minutes: Int) -> String {
        switch minutes {
        case 0: return "Off"
        case 60: return "1 hour"
        case 90: return "1 hour 30 minutes"
        default: return "\(minutes) minutes"
        }
    }
}
