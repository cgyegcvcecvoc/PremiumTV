import AVFoundation
import AVKit
import Combine
import UIKit

/// The one place playback happens.
///
/// The three things that make this app different from the web player live here:
///
///  * an `AVURLAsset` is built with `AVURLAssetHTTPHeaderFieldsKey`, so a feed
///    that demands a `Referer` or a particular `User-Agent` gets it (a browser
///    cannot be made to send either);
///  * the asset is handed to AVFoundation, which decodes HLS natively and
///    reaches the codecs a `<video>` element cannot;
///  * when a feed fails, the player walks the channel's backup servers itself,
///    in the order `ServerWalk` describes, instead of leaving a black screen.
///
/// Nothing here is relayed: the phone talks to the provider directly, which is
/// also why the playlist hosts are named in the app's App Transport Security
/// exceptions (see `ios/README.md`).
enum PlaybackHeaders {
    /// `AVURLAssetHTTPHeaderFieldsKey`. The key is read by AVFoundation from the
    /// asset options; it has no public Swift constant, so it is spelled here.
    static let fields = "AVURLAssetHTTPHeaderFieldsKey"
}

@MainActor
final class PlaybackController: ObservableObject {
    @Published private(set) var player: AVPlayer?
    @Published private(set) var channel: Channel?
    @Published private(set) var servers: [Channel] = []
    @Published private(set) var serverIndex = 0
    @Published private(set) var errorMessage: String?
    /// The technical sentence a report carries; the viewer sees
    /// `errorMessage` instead.
    @Published private(set) var reportDetail = ""
    @Published private(set) var statusLine = ""
    @Published private(set) var notice: String?
    @Published private(set) var isBuffering = true
    /// True while the viewer has deliberately paused, so the chrome does not
    /// show a spinner over a picture they stopped themselves.
    @Published private(set) var isUserPaused = false

    private var ticker: Task<Void, Never>?
    private var observers: [NSObjectProtocol] = []
    private var loadStartedAt: Date?
    private var didStartPlayback = false

    var serverCount: Int { servers.count }

    var currentServer: Channel? {
        servers.indices.contains(serverIndex) ? servers[serverIndex] : nil
    }

    var isPictureInPictureSupported: Bool {
        AVPictureInPictureController.isPictureInPictureSupported()
    }

    /// Background audio, AirPlay and Picture in Picture all need the app to own
    /// a playback session; `UIBackgroundModes` in Info.plist keeps it alive.
    static func activateAudioSession() {
        let session = AVAudioSession.sharedInstance()
        do {
            try session.setCategory(.playback, mode: .moviePlayback, options: [])
            try session.setActive(true)
        } catch {
            // Playback still works without it; only the background behaviour
            // degrades, and the player keeps showing the picture.
        }
    }

    // MARK: - Opening a channel

    func open(channel: Channel, servers: [Channel]) {
        let list = servers.isEmpty ? [channel] : servers
        self.channel = channel
        self.servers = list
        self.serverIndex = list.firstIndex(where: { $0.url == channel.url }) ?? 0
        errorMessage = nil
        reportDetail = ""
        notice = nil
        loadCurrentServer()
    }

    func close() {
        isUserPaused = false
        stopMonitoring()
        removeObservers()
        player?.pause()
        player?.replaceCurrentItem(with: nil)
        player = nil
        channel = nil
        servers = []
        serverIndex = 0
        errorMessage = nil
        reportDetail = ""
        notice = nil
        statusLine = ""
        isBuffering = true
    }

    // MARK: - Controls

    func play() {
        isUserPaused = false
        player?.play()
    }

    func pause() {
        isUserPaused = true
        isBuffering = false
        player?.pause()
    }

    func togglePlayPause() {
        guard let player else { return }
        if isUserPaused || player.timeControlStatus == .paused {
            play()
        } else {
            pause()
        }
    }

    /// Manual switching wraps, because a person pressing "Next server" expects
    /// to cycle.
    func nextServer() {
        guard !servers.isEmpty else { return }
        errorMessage = nil
        reportDetail = ""
        notice = nil
        serverIndex = (serverIndex + 1) % servers.count
        loadCurrentServer()
    }

    /// Tries the selected feed again, then the backups after it.
    func retry() {
        guard let channel else { return }
        errorMessage = nil
        reportDetail = ""
        notice = nil
        serverIndex = servers.firstIndex(where: { $0.url == channel.url }) ?? 0
        loadCurrentServer()
    }

    // MARK: - Loading a feed

    private func loadCurrentServer() {
        guard servers.indices.contains(serverIndex) else { return }
        let feed = servers[serverIndex]
        guard let url = URL(string: feed.url) else {
            fail("The playlist published an address that is not a usable URL: \(feed.url)")
            return
        }

        var options: [String: Any] = [AVURLAssetPreferPreciseDurationAndTimingKey: false]
        let headers = feed.httpHeaders
        if !headers.isEmpty {
            options[PlaybackHeaders.fields] = headers
        }
        let asset = AVURLAsset(url: url, options: options)
        let item = AVPlayerItem(asset: asset)

        let activePlayer: AVPlayer
        if let existing = player {
            existing.replaceCurrentItem(with: item)
            activePlayer = existing
        } else {
            let created = AVPlayer(playerItem: item)
            player = created
            activePlayer = created
        }
        activePlayer.allowsExternalPlayback = true
        activePlayer.preventsDisplaySleepDuringVideoPlayback = true
        activePlayer.automaticallyWaitsToMinimizeStalling = true

        errorMessage = nil
        updateReportDetail("")
        isBuffering = true
        didStartPlayback = false
        isUserPaused = false
        loadStartedAt = Date()
        statusLine = ServerWalk.statusLine(index: serverIndex, count: servers.count)

        observe(item)
        activePlayer.play()
        startMonitoring()
    }

    // MARK: - Watching the feed

    private func observe(_ item: AVPlayerItem) {
        removeObservers()
        let center = NotificationCenter.default
        observers.append(
            center.addObserver(
                forName: .AVPlayerItemFailedToPlayToEndTime,
                object: item,
                queue: .main
            ) { [weak self] notification in
                let error = notification.userInfo?[AVPlayerItemFailedToPlayToEndTimeErrorKey] as? Error
                let detail = error?.localizedDescription ?? "the feed stopped"
                Task { @MainActor in self?.fail("The feed stopped: \(detail)") }
            }
        )
        observers.append(
            center.addObserver(
                forName: .AVPlayerItemPlaybackStalled,
                object: item,
                queue: .main
            ) { [weak self] _ in
                Task { @MainActor in self?.notice = "This feed is catching up…" }
            }
        )
    }

    private func removeObservers() {
        for token in observers {
            NotificationCenter.default.removeObserver(token)
        }
        observers.removeAll()
    }

    /// A half-second poll of the three properties that decide what is on
    /// screen. A task rather than a selector timer, so the class needs no
    /// Objective-C runtime and the loop dies with the view.
    private func startMonitoring() {
        guard ticker == nil else { return }
        ticker = Task { [weak self] in
            while !Task.isCancelled {
                try? await Task.sleep(for: .milliseconds(500))
                guard let self, !Task.isCancelled else { return }
                self.tick()
            }
        }
    }

    private func stopMonitoring() {
        ticker?.cancel()
        ticker = nil
    }

    /// Polling, not KVO: the state that matters is the one on screen, and a
    /// half-second poll of three properties is cheaper than a dozen
    /// subscriptions to keep in step.
    private func tick() {
        guard let player = self.player, errorMessage == nil else { return }
        guard let item = player.currentItem else { return }

        if item.status == .failed {
            fail("The feed stopped: \(item.error?.localizedDescription ?? "it could not be played")")
            return
        }
        if player.timeControlStatus == .playing {
            didStartPlayback = true
            if isBuffering { isBuffering = false }
            if notice != nil { notice = nil }
            return
        }

        // A paused player is not a buffering one: only a feed that has not
        // started yet earns the spinner and the 30 second deadline.
        isBuffering = !isUserPaused
        guard !didStartPlayback, !isUserPaused, let started = loadStartedAt else { return }
        if Date().timeIntervalSince(started) > 30 {
            fail("The feed did not start within 30 seconds.")
        }
    }

    private func fail(_ detail: String) {
        guard errorMessage == nil else { return }
        let count = servers.count
        if let next = ServerWalk.autoNextIndex(current: serverIndex, count: count) {
            notice = ServerWalk.switchNotice(reason: .failed, nextIndex: next, count: count)
            serverIndex = next
            loadCurrentServer()
            return
        }
        player?.pause()
        isBuffering = false
        notice = nil
        errorMessage = ServerWalk.exhaustedMessage(count: count)
        statusLine = ServerWalk.statusLine(index: serverIndex, count: count)
        // One feed failing mid-walk resets the detail, so only the sentence for
        // the feed the viewer is looking at survives to the report.
        updateReportDetail(detail)
    }

    private func updateReportDetail(_ detail: String) {
        reportDetail = detail
    }
}
