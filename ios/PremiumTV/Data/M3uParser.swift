import Foundation

/// M3U parser, ported line for line from
/// `android/app/src/main/kotlin/com/premiumtv/app/data/M3uParser.kt`.
///
/// The rules are the repository's, not AVFoundation's: `tvg-*` attributes, the
/// display name after the first comma outside quotes, the `#EXTVLCOPT` /
/// `#KODIPROP` headers some streams need, and the `tvg-notice="app-update"`
/// entry that is a message for old builds rather than a channel. Because the
/// rules are the same, a playlist refreshed from `raw.githubusercontent.com`
/// produces the same records the Android app, the macOS app and the web player
/// show.
enum M3uParser {

    /// Marks the sanctioned update-notice entry `scripts/legacy_sunset.py`
    /// publishes into the legacy playlist. It is never a channel.
    static let noticeAttribute = "tvg-notice"
    static let noticeValue = "app-update"

    struct Result: Sendable {
        let channels: [Channel]
        let guideURL: String
    }

    private static let attributeExpression = makeExpression("([\\w-]+)=\"([^\"]*)\"")
    private static let guideURLExpression = makeExpression("x-tvg-url=\"([^\"]*)\"")
    private static let whitespaceRun = makeExpression("\\s{2,}")

    /// The characters the scrapers decorate names with; they are stripped from
    /// the front of a display name, as `trimStart(*NOISE)` does on Android.
    private static let noise: Set<Character> = [" ", "★", "☆", "⭐", "✨", "•", "▶", "-", "–"]

    static func parse(_ text: String) -> Result {
        var channels: [Channel] = []
        var guideURL = ""

        var id = ""
        var name = ""
        var logo = ""
        var group = "Other"
        var country = ""
        var chno = ""
        var userAgent = ""
        var referrer = ""
        var origin = ""
        var pending = false
        var optionReferrer = ""
        var optionUserAgent = ""
        var optionOrigin = ""
        // Set per #EXTINF line: the entry it belongs to is a notice, not a
        // channel, so its URL line is discarded.
        var skipEntry = false

        func resetEntry() {
            id = ""
            name = ""
            logo = ""
            group = "Other"
            country = ""
            chno = ""
            userAgent = ""
            referrer = ""
            origin = ""
        }

        for rawLine in text.split(whereSeparator: \.isNewline) {
            let line = String(rawLine).trimmingCharacters(in: .whitespacesAndNewlines)
            if line.isEmpty { continue }

            if line.hasPrefix("#EXTM3U") {
                if let value = firstGroup(guideURLExpression, in: line) {
                    guideURL = value
                        .split(separator: ",")
                        .first
                        .map { String($0).trimmingCharacters(in: .whitespaces) } ?? ""
                }
                continue
            }

            if line.hasPrefix("#EXTINF") {
                optionReferrer = ""
                optionUserAgent = ""
                optionOrigin = ""
                let attributes = self.attributes(line)
                id = (attributes["tvg-id"] ?? "").trimmingCharacters(in: .whitespaces)
                logo = (attributes["tvg-logo"] ?? "").trimmingCharacters(in: .whitespaces)
                let rawGroup = (attributes["group-title"] ?? "").trimmingCharacters(in: .whitespaces)
                group = rawGroup.isEmpty ? "Other" : rawGroup
                country = (attributes["tvg-country"] ?? "").trimmingCharacters(in: .whitespaces).uppercased()
                chno = (attributes["tvg-chno"] ?? "").trimmingCharacters(in: .whitespaces)
                userAgent = (attributes["http-user-agent"] ?? "").trimmingCharacters(in: .whitespaces)
                referrer = (attributes["http-referrer"] ?? "").trimmingCharacters(in: .whitespaces)
                origin = (attributes["http-origin"] ?? "").trimmingCharacters(in: .whitespaces)
                name = extinfName(line, attributes: attributes)
                skipEntry = (attributes[noticeAttribute] ?? "")
                    .trimmingCharacters(in: .whitespaces)
                    .caseInsensitiveCompare(noticeValue) == .orderedSame
                pending = !skipEntry
                continue
            }

            var option: String?
            if line.hasPrefix("#EXTVLCOPT:") {
                option = String(line.dropFirst("#EXTVLCOPT:".count))
            } else if line.hasPrefix("#KODIPROP:") {
                option = String(line.dropFirst("#KODIPROP:".count))
            } else {
                option = nil
            }
            if let option {
                if let split = option.firstIndex(of: "="), split > option.startIndex {
                    let key = String(option[option.startIndex..<split])
                        .trimmingCharacters(in: .whitespaces)
                        .lowercased()
                    let value = String(option[option.index(after: split)...])
                        .trimmingCharacters(in: .whitespaces)
                    switch key {
                    case "http-referrer", "referer": optionReferrer = value
                    case "http-user-agent", "user-agent": optionUserAgent = value
                    case "http-origin", "origin": optionOrigin = value
                    default: break
                    }
                }
                continue
            }

            if line.hasPrefix("#") { continue }

            // A URL line: it always closes the entry above it.
            let url = line
            if skipEntry {
                skipEntry = false
                pending = false
                continue
            }
            if !pending {
                resetEntry()
                name = cleanName(lastPathComponent(url))
            }

            let resolvedId = id.isEmpty ? slug(name) : id
            let cleanedName = cleanName(name)
            let fallbackName = lastPathComponent(url)
            channels.append(
                Channel(
                    id: resolvedId,
                    name: cleanedName.isBlank ? fallbackName : cleanedName,
                    logo: logo,
                    group: group,
                    country: country,
                    chno: chno,
                    url: url,
                    userAgent: optionUserAgent.isEmpty ? userAgent : optionUserAgent,
                    referrer: optionReferrer.isEmpty ? referrer : optionReferrer,
                    origin: optionOrigin.isEmpty ? origin : optionOrigin
                )
            )
            pending = false
            optionReferrer = ""
            optionUserAgent = ""
            optionOrigin = ""
            resetEntry()
        }

        return Result(channels: channels, guideURL: guideURL)
    }

    // MARK: - Pieces

    private static func attributes(_ line: String) -> [String: String] {
        var out: [String: String] = [:]
        let range = NSRange(line.startIndex..<line.endIndex, in: line)
        for match in attributeExpression.matches(in: line, range: range) {
            guard let keyRange = Range(match.range(at: 1), in: line),
                  let valueRange = Range(match.range(at: 2), in: line) else { continue }
            out[String(line[keyRange])] = String(line[valueRange])
        }
        return out
    }

    /// The display name is what follows the first comma that is not inside
    /// quotes; `tvg-name` is the fallback.
    private static func extinfName(_ line: String, attributes: [String: String]) -> String {
        var quoted = false
        for index in line.indices {
            switch line[index] {
            case "\"":
                quoted.toggle()
            case ",":
                if !quoted {
                    return String(line[line.index(after: index)...])
                        .trimmingCharacters(in: .whitespaces)
                }
            default:
                break
            }
        }
        return (attributes["tvg-name"] ?? "").trimmingCharacters(in: .whitespaces)
    }

    /// Strips leading decoration and collapses runs of whitespace, keeping the
    /// input when there is nothing but decoration in it.
    static func cleanName(_ raw: String) -> String {
        var start = raw.startIndex
        while start < raw.endIndex, noise.contains(raw[start]) {
            start = raw.index(after: start)
        }
        let trimmed = String(raw[start...])
        let collapsed = replacing(whitespaceRun, in: trimmed, with: " ")
        if collapsed.isBlank {
            return raw.trimmingCharacters(in: .whitespacesAndNewlines)
        }
        return collapsed
    }

    private static func lastPathComponent(_ value: String) -> String {
        guard let index = value.lastIndex(of: "/") else { return value }
        return String(value[value.index(after: index)...])
    }

    /// "30A Golf Kingdom" -> "30a.golf.kingdom"; the id a playlist entry
    /// without a `tvg-id` gets, exactly as Android derives it.
    static func slug(_ value: String) -> String {
        var out = ""
        for character in value.lowercased() {
            out.append(character.isLetter || character.isNumber ? character : ".")
        }
        return out.trimmingCharacters(in: CharacterSet(charactersIn: "."))
    }

    private static func firstGroup(_ expression: NSRegularExpression, in value: String) -> String? {
        let range = NSRange(value.startIndex..<value.endIndex, in: value)
        guard let match = expression.firstMatch(in: value, range: range),
              let groupRange = Range(match.range(at: 1), in: value) else { return nil }
        return String(value[groupRange])
    }

    private static func replacing(_ expression: NSRegularExpression, in value: String, with template: String) -> String {
        let range = NSRange(value.startIndex..<value.endIndex, in: value)
        return expression.stringByReplacingMatches(in: value, range: range, withTemplate: template)
    }

    private static func makeExpression(_ pattern: String) -> NSRegularExpression {
        // The patterns are constants above; a typo must fail loudly in a test,
        // not silently match nothing in the shipped app.
        guard let expression = try? NSRegularExpression(pattern: pattern) else {
            preconditionFailure("invalid regular expression: \(pattern)")
        }
        return expression
    }
}

extension String {
    /// `String.isBlank` from Kotlin: empty, or nothing but whitespace.
    var isBlank: Bool {
        trimmingCharacters(in: .whitespacesAndNewlines).isEmpty
    }
}
