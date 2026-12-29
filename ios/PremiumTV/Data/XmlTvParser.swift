import Foundation

/// XMLTV parser, ported from
/// `android/app/src/main/kotlin/com/premiumtv/app/data/XmlTvParser.kt`.
///
/// The repository's merged guide (`EPG/PremiumTV.xml`) is tens of megabytes, so
/// the document is streamed with `XMLParser` instead of being held as a tree.
/// The `keep` filter is asked about a listing before its text is read: listings
/// for channels this app does not carry, and listings that finished hours ago,
/// then cost only the walk over their tags.
enum XmlTvParser {

    struct Result: Sendable {
        /// Listings by EPG channel id, each sorted by start time.
        let programmes: [String: [Programme]]
        let channelCount: Int
        let programmeCount: Int
    }

    enum ParserError: LocalizedError {
        case unreadable(String)

        var errorDescription: String? {
            switch self {
            case .unreadable(let detail):
                return detail.isEmpty ? "The guide could not be read." : detail
            }
        }
    }

    /// Parses a guide as it arrives.
    ///
    /// - Parameter keep: asked once per `programme` element, with the channel
    ///   id, start and end (epoch seconds). A listing that returns false is
    ///   skipped without reading its text.
    static func parse(
        stream: InputStream,
        keep: @escaping (String, Int64, Int64) -> Bool
    ) throws -> Result {
        let parser = XMLParser(stream: stream)
        let delegate = Delegate(keep: keep)
        parser.delegate = delegate
        parser.shouldProcessNamespaces = false
        parser.shouldResolveExternalEntities = false
        guard parser.parse() else {
            let detail = parser.parserError?.localizedDescription ?? "The guide ended unexpectedly."
            throw ParserError.unreadable(detail)
        }

        var grouped: [String: [Programme]] = [:]
        for programme in delegate.programmes {
            grouped[programme.channelId, default: []].append(programme)
        }
        for (channelId, listings) in grouped {
            grouped[channelId] = listings.sorted { $0.start < $1.start }
        }
        return Result(
            programmes: grouped,
            channelCount: grouped.count,
            programmeCount: delegate.programmes.count
        )
    }

    // MARK: - Time

    private static let timeExpression = makeExpression("^(\\d{14})(?:\\s*([+-])(\\d{2})(\\d{2}))?$")

    /// XMLTV timestamps look like `20261011043000 +0000`. They become epoch
    /// seconds in UTC so the app can compare them with the device clock; 0
    /// means "not a timestamp", which the caller drops.
    static func parseTime(_ raw: String?) -> Int64 {
        guard let raw else { return 0 }
        let value = raw.trimmingCharacters(in: .whitespacesAndNewlines)
        let range = NSRange(value.startIndex..<value.endIndex, in: value)
        guard let match = timeExpression.firstMatch(in: value, range: range),
              let stampRange = Range(match.range(at: 1), in: value) else { return 0 }
        let stamp = String(value[stampRange])
        guard stamp.count == 14, stamp.allSatisfy({ $0.isASCII && $0.isNumber }) else { return 0 }

        func field(_ offset: Int, _ length: Int) -> Int? {
            let start = stamp.index(stamp.startIndex, offsetBy: offset)
            let end = stamp.index(start, offsetBy: length)
            return Int(stamp[start..<end])
        }
        guard let year = field(0, 4), let month = field(4, 2), let day = field(6, 2),
              let hour = field(8, 2), let minute = field(10, 2), let second = field(12, 2) else {
            return 0
        }
        guard year >= 1, (1...12).contains(month), (1...31).contains(day),
              (0...23).contains(hour), (0...59).contains(minute), (0...59).contains(second) else {
            return 0
        }

        var sign: Int64 = 0
        var offsetHours = 0
        var offsetMinutes = 0
        if match.range(at: 2).location != NSNotFound {
            guard let signRange = Range(match.range(at: 2), in: value),
                  let hoursRange = Range(match.range(at: 3), in: value),
                  let minutesRange = Range(match.range(at: 4), in: value),
                  let hours = Int(value[hoursRange]), let minutes = Int(value[minutesRange]) else {
                return 0
            }
            guard hours <= 23, minutes <= 59 else { return 0 }
            sign = value[signRange] == "-" ? -1 : 1
            offsetHours = hours
            offsetMinutes = minutes
        }

        var components = DateComponents()
        components.year = year
        components.month = month
        components.day = day
        components.hour = hour
        components.minute = minute
        components.second = second

        var calendar = Calendar(identifier: .gregorian)
        calendar.timeZone = TimeZone(secondsFromGMT: 0) ?? TimeZone.current
        guard let date = calendar.date(from: components) else { return 0 }
        // `Calendar` normalizes an impossible date (30 February) instead of
        // refusing it; Android's parser is non-lenient, so compare the parts
        // back and drop what the calendar changed.
        let check = calendar.dateComponents([.year, .month, .day, .hour, .minute, .second], from: date)
        guard check.year == year, check.month == month, check.day == day,
              check.hour == hour, check.minute == minute, check.second == second else {
            return 0
        }

        var epoch = Int64(date.timeIntervalSince1970)
        if sign != 0 {
            epoch -= sign * (Int64(offsetHours) * 3600 + Int64(offsetMinutes) * 60)
        }
        return epoch
    }

    // MARK: - Streaming delegate

    private final class Delegate: NSObject, XMLParserDelegate {
        private let keep: (String, Int64, Int64) -> Bool
        private(set) var programmes: [Programme] = []

        private var inProgramme = false
        private var channelId = ""
        private var start: Int64 = 0
        private var end: Int64 = 0
        private var title = ""
        private var desc = ""
        private var episode = ""
        private var icon = ""
        private var categories: [String] = []
        private var textElement: String?
        private var textBuffer = ""

        init(keep: @escaping (String, Int64, Int64) -> Bool) {
            self.keep = keep
            super.init()
        }

        func parser(
            _ parser: XMLParser,
            didStartElement elementName: String,
            namespaceURI: String?,
            qualifiedName qName: String?,
            attributes attributeDict: [String: String]
        ) {
            if elementName == "programme" {
                beginProgramme(attributeDict)
                return
            }
            guard inProgramme else { return }
            if elementName == "icon" {
                if let source = attributeDict["src"], !source.isEmpty { icon = source }
                return
            }
            switch elementName {
            case "title", "desc", "sub-title", "category":
                textElement = elementName
                textBuffer = ""
            default:
                break
            }
        }

        func parser(_ parser: XMLParser, foundCharacters string: String) {
            guard inProgramme, textElement != nil else { return }
            textBuffer += string
        }

        func parser(
            _ parser: XMLParser,
            didEndElement elementName: String,
            namespaceURI: String?,
            qualifiedName qName: String?
        ) {
            if elementName == "programme" {
                if inProgramme { finishProgramme() }
                inProgramme = false
                textElement = nil
                textBuffer = ""
                return
            }
            guard inProgramme, let element = textElement, element == elementName else { return }
            let value = collapse(textBuffer)
            switch element {
            case "title":
                title = value
            case "desc":
                desc = value
            case "sub-title":
                episode = value
            case "category":
                if !value.isEmpty && !categories.contains(value) { categories.append(value) }
            default:
                break
            }
            textElement = nil
            textBuffer = ""
        }

        private func beginProgramme(_ attributes: [String: String]) {
            inProgramme = false
            textElement = nil
            textBuffer = ""
            let id = (attributes["channel"] ?? "").trimmingCharacters(in: .whitespacesAndNewlines)
            let begin = XmlTvParser.parseTime(attributes["start"])
            guard !id.isEmpty, begin != 0 else { return }
            var stop = XmlTvParser.parseTime(attributes["stop"])
            if stop <= begin { stop = begin + 1800 }
            guard keep(id, begin, stop) else { return }

            channelId = id
            start = begin
            end = stop
            title = ""
            desc = ""
            episode = ""
            icon = ""
            categories = []
            inProgramme = true
        }

        private func finishProgramme() {
            programmes.append(
                Programme(
                    channelId: channelId,
                    start: start,
                    end: end,
                    title: title.isBlank ? "(no title)" : title,
                    desc: desc,
                    category: categories.joined(separator: "; "),
                    icon: icon,
                    episode: episode
                )
            )
        }

        private func collapse(_ value: String) -> String {
            XmlTvParser.replacing(XmlTvParser.whitespaceExpression, in: value, with: " ")
                .trimmingCharacters(in: .whitespacesAndNewlines)
        }
    }

    private static let whitespaceExpression = makeExpression("\\s+")

    private static func replacing(_ expression: NSRegularExpression, in value: String, with template: String) -> String {
        let range = NSRange(value.startIndex..<value.endIndex, in: value)
        return expression.stringByReplacingMatches(in: value, range: range, withTemplate: template)
    }

    private static func makeExpression(_ pattern: String) -> NSRegularExpression {
        guard let expression = try? NSRegularExpression(pattern: pattern) else {
            preconditionFailure("invalid regular expression: \(pattern)")
        }
        return expression
    }
}
