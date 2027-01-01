import Foundation

/// Where the app's two data files live, and who it says it is when it asks.
enum LibrarySource {
    static let defaultRepository = "https://raw.githubusercontent.com/cgyegcvcecvoc/PremiumTV/main"

    /// The simulator UI test points the app at the checked-out commit so it
    /// sees the playlists on the branch under test. Normal launches use main.
    static let repository: String = {
        guard let override = ProcessInfo.processInfo.environment["PREMIUMTV_REPOSITORY"],
              !override.isEmpty else { return defaultRepository }
        return override
    }()

    /// The stable USA lineup, the same file the Android app's bundle is built
    /// from and the web player loads.
    static let playlist = URL(string: repository + "/categories/USA.m3u")!

    /// The merged global guide. It is tens of megabytes, so it is downloaded to
    /// a file and streamed into the parser.
    static let guide = URL(string: repository + "/EPG/PremiumTV.xml")!

    /// Published local stations, written by `scripts/build_local_channels.py`.
    static let localChannels = URL(string: repository + "/playlists/local-channels.json")!

    /// Kick-off times for the games the scrapers publish.
    static let liveSchedule = URL(string: repository + "/playlists/live-schedule.json")!

    static let userAgent = "PremiumTV/\(AppInfo.version) (iOS)"
}

enum LibraryError: LocalizedError {
    case httpStatus(Int, URL)
    case tooLarge(URL)
    case badResponse(URL)
    case emptyPlaylist
    case unreadableGuide(String)

    var errorDescription: String? {
        switch self {
        case .httpStatus(let code, let url):
            return "The server answered HTTP \(code) for \(url.lastPathComponent)."
        case .tooLarge(let url):
            return "\(url.lastPathComponent) is larger than the app's safety limit."
        case .badResponse(let url):
            return "The server's answer for \(url.lastPathComponent) could not be read."
        case .emptyPlaylist:
            return "The channel list came back empty."
        case .unreadableGuide(let detail):
            return detail
        }
    }
}

/// Downloads the playlist, guide, local-channel directory and live schedule,
/// keeps a copy in the app's caches, and turns them into a `Library`.
///
/// The conditional request is the same trick the Android repository uses: the
/// ETag and Last-Modified of the copy on disk go back out as `If-None-Match` /
/// `If-Modified-Since`, so a check during a quiet hour costs two tiny HTTP 304s
/// instead of a 50 MB guide. A stale copy beats an empty screen, so a failed
/// download falls back to the cache when there is one.
final class LibraryLoader {

    private let session: URLSession

    init(session: URLSession = LibraryLoader.makeSession()) {
        self.session = session
    }

    static func makeSession() -> URLSession {
        let configuration = URLSessionConfiguration.default
        configuration.timeoutIntervalForRequest = 60
        configuration.timeoutIntervalForResource = 180
        configuration.waitsForConnectivity = true
        configuration.requestCachePolicy = .reloadIgnoringLocalCacheData
        return URLSession(configuration: configuration)
    }

    // MARK: - Load

    func load(forceRefresh: Bool = false, progress: @escaping (String) -> Void) async throws -> Library {
        progress("Loading the channel list…")
        let playlistFile = try await cachedFile(
            LibrarySource.playlist,
            name: "playlist.m3u",
            maxBytes: 32 * 1024 * 1024,
            maxAge: forceRefresh ? 0 : 6 * 3600
        )
        let playlistText = String(decoding: try read(playlistFile.url), as: UTF8.self)
        let parsed = await Task.detached(priority: .userInitiated) {
            M3uParser.parse(playlistText)
        }.value
        guard !parsed.channels.isEmpty else { throw LibraryError.emptyPlaylist }

        progress("Loading the guide…")
        var guide: [String: [Programme]] = [:]
        var guideWarning: String?
        var guideFromCache = false
        do {
            let guideFile = try await cachedFile(
                LibrarySource.guide,
                name: "guide.xml",
                maxBytes: 160 * 1024 * 1024,
                maxAge: forceRefresh ? 0 : 6 * 3600
            )
            guideFromCache = guideFile.fromCache
            let fileURL = guideFile.url
            let channelIDs = Set(parsed.channels.map(\.id))
            let now = Int64(Date().timeIntervalSince1970)
            let windowStart = now - 3600
            let windowEnd = now + 8 * 3600
            guide = try await Task.detached(priority: .userInitiated) {
                guard let stream = InputStream(url: fileURL) else {
                    throw LibraryError.unreadableGuide("The downloaded guide could not be opened.")
                }
                stream.open()
                defer { stream.close() }
                let result = try XmlTvParser.parse(stream: stream) { channelID, start, end in
                    // Unknown channels and long-finished shows cost nothing.
                    channelIDs.contains(channelID) && end > windowStart && start < windowEnd
                }
                return result.programmes
            }.value
        } catch {
            guide = [:]
            guideWarning = "The programme guide is unavailable: "
                + (error.localizedDescription.isEmpty ? "unknown error." : error.localizedDescription)
        }

        progress("Loading local channels…")
        var localDirectory: LocalDirectory?
        var localFromCache = false
        do {
            let file = try await cachedFile(
                LibrarySource.localChannels,
                name: "local-channels.json",
                maxBytes: 8 * 1024 * 1024,
                maxAge: forceRefresh ? 0 : 24 * 3600
            )
            localFromCache = file.fromCache
            localDirectory = LocalDirectory(data: try read(file.url))
        } catch {
            localDirectory = nil
        }

        var schedule = LiveSchedule()
        do {
            let file = try await cachedFile(
                LibrarySource.liveSchedule,
                name: "live-schedule.json",
                maxBytes: 8 * 1024 * 1024,
                maxAge: forceRefresh ? 0 : 6 * 3600
            )
            schedule = Self.liveSchedule(from: try read(file.url))
        } catch {
            schedule = LiveSchedule()
        }

        progress("Building the shelves…")
        let channels = parsed.channels
        let primary = Categories.primaryChannels(channels)
        let groups = Categories.groups(for: primary)
        let index = await Task.detached(priority: .userInitiated) {
            ChannelIndex.build(
                channels: channels,
                schedule: schedule.kickoffs,
                offline: schedule.offline
            )
        }.value

        return Library(
            channels: channels,
            primary: primary,
            groups: groups,
            guide: guide,
            index: index,
            localDirectory: localDirectory,
            channelsLoadedAt: Date(),
            guideWarning: guideWarning,
            fromCache: playlistFile.fromCache || guideFromCache || localFromCache
        )
    }

    /// `playlists/live-schedule.json`: matchup key -> kick-off instant, plus
    /// the fixtures the publish gate refused (no working feed).
    static func liveSchedule(from data: Data) -> LiveSchedule {
        guard let root = (try? JSONSerialization.jsonObject(with: data)) as? [String: Any],
              let games = root["games"] as? [Any] else { return LiveSchedule() }
        let formatter = ISO8601DateFormatter()
        formatter.formatOptions = [.withInternetDateTime]
        var schedule = LiveSchedule()
        for entry in games {
            guard let game = entry as? [String: Any],
                  let key = game["key"] as? String, !key.isEmpty else { continue }
            if let raw = game["kickoff_utc"] as? String,
               let date = formatter.date(from: raw) {
                schedule.kickoffs[key] = Int64(date.timeIntervalSince1970)
            }
            if (game["offline"] as? Bool) == true {
                let sport = (game["sport"] as? String) ?? ""
                let title = (game["title"] as? String) ?? ""
                schedule.offline.append(LiveEvent(
                    sport: sport.isEmpty ? "Sports" : sport,
                    title: title.isEmpty ? key : title,
                    key: key,
                    servers: [],
                    kickoffUTC: nil
                ))
            }
        }
        return schedule
    }

    // MARK: - Cache

    private struct CacheMeta: Codable {
        var etag: String
        var lastModified: String
        var fetchedAt: Double
        var url: String
    }

    private struct CachedFile {
        let url: URL
        let fromCache: Bool
    }

    private var cacheDirectory: URL {
        let base = FileManager.default.urls(for: .cachesDirectory, in: .userDomainMask).first
            ?? URL(fileURLWithPath: NSTemporaryDirectory())
        return base.appendingPathComponent("premiumtv", isDirectory: true)
    }

    private func ensureCacheDirectory() throws {
        let directory = cacheDirectory
        if !FileManager.default.fileExists(atPath: directory.path) {
            try FileManager.default.createDirectory(at: directory, withIntermediateDirectories: true)
        }
    }

    private func read(_ url: URL) throws -> Data {
        try Data(contentsOf: url)
    }

    private func cachedFile(
        _ remote: URL,
        name: String,
        maxBytes: Int,
        maxAge: TimeInterval
    ) async throws -> CachedFile {
        try ensureCacheDirectory()
        let destination = cacheDirectory.appendingPathComponent(name)
        let metaURL = cacheDirectory.appendingPathComponent(name + ".meta.json")
        let meta = readMeta(metaURL)
        let exists = FileManager.default.fileExists(atPath: destination.path)
        let cacheIsForThisURL = meta?.url == remote.absoluteString

        if exists, cacheIsForThisURL, let meta,
           Date().timeIntervalSince1970 - meta.fetchedAt < maxAge {
            return CachedFile(url: destination, fromCache: true)
        }

        var request = URLRequest(url: remote)
        request.setValue(LibrarySource.userAgent, forHTTPHeaderField: "User-Agent")
        request.timeoutInterval = 90
        if exists, cacheIsForThisURL, let meta {
            if !meta.etag.isEmpty { request.setValue(meta.etag, forHTTPHeaderField: "If-None-Match") }
            if !meta.lastModified.isEmpty {
                request.setValue(meta.lastModified, forHTTPHeaderField: "If-Modified-Since")
            }
        }

        do {
            let (temporary, response) = try await session.download(for: request)
            guard let http = response as? HTTPURLResponse else { throw LibraryError.badResponse(remote) }

            if http.statusCode == 304, exists {
                writeMeta(
                    CacheMeta(
                        etag: meta?.etag ?? "",
                        lastModified: meta?.lastModified ?? "",
                        fetchedAt: Date().timeIntervalSince1970,
                        url: remote.absoluteString
                    ),
                    to: metaURL
                )
                return CachedFile(url: destination, fromCache: true)
            }
            guard (200...299).contains(http.statusCode) else {
                if exists { return CachedFile(url: destination, fromCache: true) }
                throw LibraryError.httpStatus(http.statusCode, remote)
            }
            if http.expectedContentLength > 0, http.expectedContentLength > Int64(maxBytes) {
                throw LibraryError.tooLarge(remote)
            }

            try? FileManager.default.removeItem(at: destination)
            try FileManager.default.moveItem(at: temporary, to: destination)
            if let size = fileSize(destination), size > maxBytes {
                try? FileManager.default.removeItem(at: destination)
                throw LibraryError.tooLarge(remote)
            }
            writeMeta(
                CacheMeta(
                    etag: http.value(forHTTPHeaderField: "ETag") ?? "",
                    lastModified: http.value(forHTTPHeaderField: "Last-Modified") ?? "",
                    fetchedAt: Date().timeIntervalSince1970,
                    url: remote.absoluteString
                ),
                to: metaURL
            )
            return CachedFile(url: destination, fromCache: false)
        } catch {
            // A stale copy beats an empty screen; only a first load can fail.
            if exists { return CachedFile(url: destination, fromCache: true) }
            throw error
        }
    }

    private func fileSize(_ url: URL) -> Int? {
        let attributes = try? FileManager.default.attributesOfItem(atPath: url.path)
        return (attributes?[.size] as? NSNumber)?.intValue
    }

    private func readMeta(_ url: URL) -> CacheMeta? {
        guard let data = try? Data(contentsOf: url) else { return nil }
        return try? JSONDecoder().decode(CacheMeta.self, from: data)
    }

    private func writeMeta(_ meta: CacheMeta, to url: URL) {
        if let data = try? JSONEncoder().encode(meta) {
            try? data.write(to: url, options: .atomic)
        }
    }
}
