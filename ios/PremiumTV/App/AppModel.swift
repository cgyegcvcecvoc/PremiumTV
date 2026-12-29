import Combine
import Foundation
import UIKit

/// What the viewer asked to watch: a channel, and the feeds it can fall back to.
struct PlayingRequest: Identifiable {
    let channel: Channel
    let servers: [Channel]
    let id = UUID()
}

/// The app's single source of truth: one library, one personal library, one
/// player, one sleep timer.
///
/// It is deliberately plain `ObservableObject` state. The screens read it and
/// call the few methods below; the loader owns the network, the parsers own the
/// formats, and `PlaybackController` owns AVFoundation.
@MainActor
final class AppModel: ObservableObject {
    enum LoadState: Equatable {
        case idle
        case loading
        case ready
        case failed(String)
    }

    @Published private(set) var state: LoadState = .idle
    @Published private(set) var statusLine = "Loading channels…"
    @Published private(set) var library: Library = .empty
    @Published private(set) var guideRows: [GuideRow] = []
    @Published private(set) var personal: PersonalLibrary
    @Published private(set) var selection: LocalSelection
    @Published private(set) var sleepDeadline: Date?
    @Published private(set) var now = Date()
    @Published private(set) var lastRefresh: Date?
    @Published private(set) var refreshing = false
    @Published private(set) var reportMessage: String?
    @Published var playing: PlayingRequest?

    let playback = PlaybackController()

    private let loader = LibraryLoader()
    private let defaults: UserDefaults
    private var ticker: Task<Void, Never>?
    private var started = false

    private static let selectionKey = "premiumtv.ios.selection.v1"

    init(defaults: UserDefaults = .standard) {
        self.defaults = defaults
        self.personal = PersonalLibrary.load(from: defaults)
        self.selection = Self.loadSelection(from: defaults)
        self.sleepDeadline = SleepTimer.deadline(from: defaults)
    }

    // MARK: - Loading

    func start() async {
        guard !started else { return }
        started = true
        startTicker()
        PlaybackController.activateAudioSession()
        await load(force: false)
    }

    func refresh() async {
        guard !refreshing else { return }
        refreshing = true
        await load(force: true)
        refreshing = false
    }

    private func load(force: Bool) async {
        if library.channels.isEmpty { state = .loading }
        statusLine = force ? "Checking the repository for a new channel list…" : "Loading channels…"
        do {
            let loaded = try await loader.load(forceRefresh: force) { [weak self] line in
                Task { @MainActor in
                    guard let self, self.library.channels.isEmpty else { return }
                    self.statusLine = line
                }
            }
            library = loaded
            guideRows = GuideModel.rows(for: loaded, now: Date())
            lastRefresh = Date()
            state = .ready
            statusLine = loaded.guideWarning ?? ""
        } catch {
            let message = error.localizedDescription
            if library.channels.isEmpty {
                state = .failed(message.isEmpty ? "The library could not be loaded." : message)
            } else {
                statusLine = "Could not refresh: \(message)"
            }
        }
    }

    // MARK: - Playing

    func play(_ channel: Channel) {
        let servers = library.index.servers(for: channel)
        personal.noteWatched(channel.key)
        personal.save(to: defaults)
        PlaybackController.activateAudioSession()
        playback.open(channel: channel, servers: servers)
        playing = PlayingRequest(channel: channel, servers: servers)
    }

    func closePlayer() {
        playback.close()
        playing = nil
    }

    // MARK: - Favourites and history

    func isFavorite(_ channel: Channel) -> Bool {
        personal.isFavorite(channel.key)
    }

    func toggleFavorite(_ channel: Channel) {
        personal.toggleFavorite(channel.key)
        personal.save(to: defaults)
    }

    var favoriteChannels: [Channel] {
        personal.channels(for: personal.favorites, in: library)
    }

    var recentChannels: [Channel] {
        personal.channels(for: personal.recents, in: library)
    }

    func clearPersonalData() {
        personal.clear()
        personal.save(to: defaults)
    }

    // MARK: - Sleep timer

    func setSleepTimer(minutes: Int) {
        guard minutes > 0 else {
            sleepDeadline = nil
            SleepTimer.store(deadline: nil, in: defaults)
            return
        }
        let deadline = Date().addingTimeInterval(TimeInterval(minutes) * 60)
        sleepDeadline = deadline
        SleepTimer.store(deadline: deadline, in: defaults)
    }

    var sleepRemaining: TimeInterval {
        guard let sleepDeadline else { return 0 }
        return sleepDeadline.timeIntervalSinceNow
    }

    var sleepLabel: String {
        guard sleepDeadline != nil else { return "Off" }
        return SleepTimer.label(remaining: sleepRemaining)
    }

    // MARK: - Local channels

    func setSelection(_ selection: LocalSelection) {
        self.selection = selection
        saveSelection()
    }

    func clearSelection() {
        selection = LocalSelection()
        saveSelection()
    }

    var localChannels: [Channel] {
        library.localDirectory?.channels(for: selection, in: library.channels) ?? []
    }

    var localSummary: String {
        guard let directory = library.localDirectory else {
            return "The local-channel directory is unavailable right now."
        }
        return directory.summary(for: selection)
    }

    private func saveSelection() {
        let document: [String: String] = [
            "country": selection.country,
            "state": selection.state,
            "zip": selection.zip,
            "city": selection.city,
            "source": selection.source,
        ]
        defaults.set(document, forKey: Self.selectionKey)
    }

    private static func loadSelection(from defaults: UserDefaults) -> LocalSelection {
        guard let document = defaults.dictionary(forKey: selectionKey) as? [String: String] else {
            return LocalSelection()
        }
        var selection = LocalSelection()
        selection.country = document["country"] ?? "US"
        selection.state = document["state"] ?? ""
        selection.zip = document["zip"] ?? ""
        selection.city = document["city"] ?? ""
        selection.source = document["source"] ?? ""
        return selection
    }

    // MARK: - Reporting

    func reportProblem() async {
        guard let channel = playback.channel else { return }
        let server = playback.currentServer ?? channel
        let error = playback.reportDetail.isEmpty
            ? (playback.errorMessage ?? "")
            : playback.reportDetail
        let result = await ChannelReport.submit(
            channelName: channel.name,
            group: channel.group,
            streamURL: server.url,
            serverIndex: playback.serverIndex,
            serverCount: max(playback.serverCount, 1),
            error: error,
            appVersion: AppInfo.appVersionLine,
            platform: AppInfo.platformLine
        )
        reportMessage = result.message
    }

    func clearReportMessage() {
        reportMessage = nil
    }

    // MARK: - Guide lookups

    func nowPlaying(_ channel: Channel, at instant: Date? = nil) -> Programme? {
        let moment = instant ?? now
        return (library.guide[channel.id] ?? []).first { $0.isOn(at: moment) }
    }

    func upNext(_ channel: Channel) -> Programme? {
        (library.guide[channel.id] ?? []).first { Int64(now.timeIntervalSince1970) < $0.start }
    }

    // MARK: - Ticker

    /// Drives the guide's "now" label and the sleep timer's deadline.
    private func startTicker() {
        guard ticker == nil else { return }
        ticker = Task { [weak self] in
            while !Task.isCancelled {
                try? await Task.sleep(for: .seconds(5))
                guard let self, !Task.isCancelled else { return }
                self.tick()
            }
        }
    }

    private func tick() {
        now = Date()
        if let deadline = sleepDeadline, deadline <= now {
            playback.pause()
            setSleepTimer(minutes: 0)
        }
    }
}
