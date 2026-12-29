import Foundation

/// Sends a channel report to the PremiumTV report service, which files the
/// GitHub issue with the repository's own token.
///
/// This is the port of `android/app/src/main/kotlin/com/premiumtv/app/data/ChannelReport.kt`:
/// the same endpoint, the same JSON body — the same keys, the same order, the
/// same field limits — so the worker in `report/worker.js` fingerprints a
/// report from iOS exactly as it does one from Android, macOS or the web. The
/// viewer never signs in to GitHub, never leaves the app, and never presses
/// Submit.
///
/// Nothing here holds a token: the worker keeps it as a Sites secret, and this
/// client only knows the public endpoint.
enum ChannelReport {
    static let endpoint = "https://premiumtv-reports-ceecjc.freebuff.site/report"
    static let issueURL = "https://github.com/cgyegcvcecvoc/PremiumTV/issues/new"

    private static let maxBody = 4200
    private static let maxURL = 1200

    struct Result: Equatable, Sendable {
        let status: String
        let message: String
    }

    private static let networkFailure = Result(
        status: "error",
        message: "Could not send the report. Check your connection."
    )

    /// Strips control characters, trims, and shortens to `limit` characters
    /// with an ellipsis — the same treatment the other clients give a field.
    static func text(_ value: String, limit: Int) -> String {
        let cleaned = value
            .replacingOccurrences(
                of: "[\\u0000-\\u0008\\u000B\\u000C\\u000E-\\u001F\\u007F]",
                with: "",
                options: .regularExpression
            )
            .trimmingCharacters(in: .whitespacesAndNewlines)
        if cleaned.count > limit {
            return String(cleaned.prefix(max(0, limit - 1))) + "…"
        }
        return cleaned
    }

    /// "2 of 3" for a valid position; "unknown" when the walk has no size.
    static func serverPosition(index: Int, count: Int) -> String {
        if count < 1 { return "unknown" }
        let current = min(max(index, 0), count - 1) + 1
        return "\(current) of \(count)"
    }

    private static func jsonString(_ value: String) -> String {
        var out = "\""
        for character in value {
            switch character {
            case "\\": out += "\\\\"
            case "\"": out += "\\\""
            case "\n": out += "\\n"
            case "\r": out += "\\r"
            case "\t": out += "\\t"
            default:
                if let ascii = character.asciiValue, ascii < 32 {
                    out += String(format: "\\u%04x", ascii)
                } else {
                    out.append(character)
                }
            }
        }
        return out + "\""
    }

    /// The JSON body the report service expects.
    ///
    /// The order matters only in that it is the order the Android client sends,
    /// which is what keeps this port honest: the worker reads named fields, and
    /// a test compares the two field lists.
    static func payload(
        channelName: String,
        group: String = "",
        streamURL: String = "",
        serverIndex: Int = 0,
        serverCount: Int = 1,
        error: String = "",
        appVersion: String = "unknown build",
        platform: String = "iOS"
    ) -> String {
        let fields: [(String, String)] = [
            ("channel", text(channelName, limit: 120)),
            ("group", text(group, limit: 80)),
            ("url", text(streamURL, limit: maxURL)),
            ("error", text(error, limit: 1000)),
            ("appVersion", text(appVersion, limit: 100)),
            ("platform", text(platform, limit: 250)),
        ]
        var body = fields
            .map { jsonString($0.0) + ":" + jsonString($0.1) }
            .joined(separator: ",")
        body += ",\"serverIndex\":" + String(max(serverIndex, 0))
        body += ",\"serverCount\":" + String(max(serverCount, 1))
        return "{" + body + "}"
    }

    private static func jsonField(_ body: String, name: String) -> String {
        let pattern = "\"" + name + "\"\\s*:\\s*\"((?:[^\"\\\\]|\\\\.)*)\""
        guard let expression = try? NSRegularExpression(pattern: pattern),
              let match = expression.firstMatch(
                in: body,
                range: NSRange(body.startIndex..<body.endIndex, in: body)
              ),
              let range = Range(match.range(at: 1), in: body) else { return "" }
        return String(body[range])
            .replacingOccurrences(of: "\\n", with: "\n")
            .replacingOccurrences(of: "\\r", with: "\r")
            .replacingOccurrences(of: "\\t", with: "\t")
            .replacingOccurrences(of: "\\\"", with: "\"")
            .replacingOccurrences(of: "\\\\", with: "\\")
    }

    /// Turn the service's answer into the one line the player shows.
    static func parseResult(status code: Int, body: String) -> Result {
        guard (200...299).contains(code) else {
            switch code {
            case 503: return Result(status: "error", message: "Reporting is not set up yet.")
            case 429: return Result(status: "error", message: "Too many reports — try again later.")
            default: return Result(status: "error", message: "Could not send the report.")
            }
        }
        switch jsonField(body, name: "status") {
        case "created": return Result(status: "created", message: "Report sent — thank you.")
        case "duplicate": return Result(status: "duplicate", message: "Already reported; your sighting was added.")
        case "resolved": return Result(status: "resolved", message: "This one is already fixed.")
        default: return Result(status: "error", message: "Could not send the report.")
        }
    }

    /// Never throws: a network failure becomes a `Result` the player can show.
    static func submit(
        channelName: String,
        group: String = "",
        streamURL: String = "",
        serverIndex: Int = 0,
        serverCount: Int = 1,
        error: String = "",
        appVersion: String = "unknown build",
        platform: String = "iOS",
        timeoutSeconds: TimeInterval = 15
    ) async -> Result {
        let body = payload(
            channelName: channelName,
            group: group,
            streamURL: streamURL,
            serverIndex: serverIndex,
            serverCount: serverCount,
            error: error,
            appVersion: appVersion,
            platform: platform
        )
        guard let url = URL(string: endpoint) else { return networkFailure }

        var request = URLRequest(url: url)
        request.httpMethod = "POST"
        request.timeoutInterval = timeoutSeconds
        request.setValue("application/json", forHTTPHeaderField: "Content-Type")
        request.setValue("application/json", forHTTPHeaderField: "Accept")
        request.httpBody = Data(body.utf8)

        do {
            let (data, response) = try await URLSession.shared.data(for: request)
            guard let http = response as? HTTPURLResponse else { return networkFailure }
            return parseResult(status: http.statusCode, body: String(decoding: data, as: UTF8.self))
        } catch {
            return networkFailure
        }
    }
}
