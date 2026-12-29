import Foundation

/// Local stations, resolved from `playlists/local-channels.json`.
///
/// A port of `android/app/src/main/kotlin/com/premiumtv/app/data/LocalChannels.kt`
/// (schema 2 of the document `scripts/build_local_channels.py` writes). The
/// document is data, not UI: markets with their stations, a ZIP prefix table, a
/// state table, a city list and a country list. A location fix, a ZIP, a state,
/// a city or a country resolves against it, and the answer is stored on the
/// device only — nothing about where the viewer is ever leaves the phone.
struct LocalStation: Hashable, Sendable {
    let callsign: String
    let network: String
    let name: String
    let city: String
    let channelId: String
    let url: String
    let backupURLs: [String]

    var label: String {
        var call = callsign
        if call.isEmpty {
            if let range = name.range(of: " (") {
                call = String(name[..<range.lowerBound]).trimmingCharacters(in: .whitespaces)
            } else {
                call = name.trimmingCharacters(in: .whitespaces)
            }
        }
        return network.isEmpty ? call : "\(call) · \(network)"
    }
}

/// A market is the unit a viewer is local to: a city with the stations it
/// carries.
struct LocalMarket: Hashable, Sendable {
    let id: String
    let city: String
    let state: String
    let stateName: String
    let latitude: Double
    let longitude: Double
    let stations: [LocalStation]

    var label: String { "\(city), \(state)" }
    var hasPosition: Bool { latitude.isFinite && longitude.isFinite }
}

/// The viewer's answer to "where are you watching from?".
struct LocalSelection: Equatable, Sendable {
    var country: String = "US"
    var state: String = ""
    var zip: String = ""
    var city: String = ""
    var source: String = ""

    static let sourceLocation = "location"
    static let sourceZip = "zip"
    static let sourceState = "state"
    static let sourceCity = "city"
    static let sourceCountry = "country"

    var hasSelection: Bool {
        !country.isEmpty && (!state.isEmpty || !zip.isEmpty || !city.isEmpty)
    }

    var label: String {
        if !city.isEmpty && !state.isEmpty { return "\(city), \(state)" }
        if zip.count >= 3 { return "ZIP \(zip)" }
        if !state.isEmpty { return state }
        if !country.isEmpty && country != "US" { return country }
        return "Not set"
    }
}

struct LocalStateEntry: Hashable, Sendable {
    let code: String
    let name: String
    let marketCount: Int
}

struct LocalCityEntry: Hashable, Sendable {
    let city: String
    let state: String
    let marketId: String
}

/// How far a fix may be from a published market and still be called the
/// viewer's area. The same 120 km rule is in the Android, macOS and web clients,
/// so one number decides "local" on every screen.
let localMarketNearKM: Double = 120.0

func marketIsNear(distanceKM: Double) -> Bool {
    distanceKM.isFinite && distanceKM <= localMarketNearKM
}

/// The one spelling a place is matched by: accents and punctuation folded,
/// "Saint" read as "St".
func normalizePlace(_ name: String) -> String {
    let folded = name.folding(options: [.diacriticInsensitive, .caseInsensitive], locale: nil).lowercased()
    var text = folded.replacingOccurrences(of: "[^a-z0-9]+", with: " ", options: .regularExpression)
    text = text.trimmingCharacters(in: .whitespaces)
    if text.hasPrefix("saint ") {
        text = "st " + text.dropFirst("saint ".count)
    }
    return text
}

struct LocalDirectory: Sendable {
    let markets: [LocalMarket]
    let states: [LocalStateEntry]
    let cities: [LocalCityEntry]
    let countries: [(code: String, name: String)]

    private struct ZipPrefix: Sendable {
        let state: String
        let market: String
        let latitude: Double
        let longitude: Double
    }

    private struct ZipRange: Sendable {
        let low: String
        let high: String
        let state: String
    }

    private let zipPrefixes: [String: ZipPrefix]
    private let zipRanges: [ZipRange]

    var marketCount: Int { markets.count }
    var stationCount: Int { markets.reduce(0) { $0 + $1.stations.count } }
    var stateCodes: [String] { states.map(\.code) }

    init?(data: Data) {
        guard let root = (try? JSONSerialization.jsonObject(with: data)) as? [String: Any] else {
            return nil
        }
        let marketArray = LocalDirectory.dictionaries(root["markets"])

        var markets: [LocalMarket] = []
        for item in marketArray {
            var stations: [LocalStation] = []
            for station in LocalDirectory.dictionaries(item["stations"]) {
                let url = LocalDirectory.string(station["url"])
                if url.isEmpty { continue }
                stations.append(
                    LocalStation(
                        callsign: LocalDirectory.string(station["callsign"]),
                        network: LocalDirectory.string(station["network"]),
                        name: LocalDirectory.string(station["name"]),
                        city: LocalDirectory.string(station["city"]),
                        channelId: LocalDirectory.string(station["channel_id"]),
                        url: url,
                        backupURLs: LocalDirectory.strings(station["backup_urls"])
                    )
                )
            }
            if stations.isEmpty { continue }
            let state = LocalDirectory.string(item["state"]).uppercased()
            let stateNameRaw = LocalDirectory.string(item["state_name"])
            let latitude = LocalDirectory.number(item["latitude"])
            let longitude = LocalDirectory.number(item["longitude"])
            markets.append(
                LocalMarket(
                    id: LocalDirectory.string(item["id"]),
                    city: LocalDirectory.string(item["city"]),
                    state: state,
                    stateName: stateNameRaw.isEmpty ? state : stateNameRaw,
                    latitude: latitude ?? .nan,
                    longitude: longitude ?? .nan,
                    stations: stations
                )
            )
        }
        self.markets = markets

        var prefixes: [String: ZipPrefix] = [:]
        for item in LocalDirectory.dictionaries(root["zip_prefixes"]) {
            let prefix = LocalDirectory.string(item["prefix"])
            if prefix.isEmpty { continue }
            prefixes[prefix] = ZipPrefix(
                state: LocalDirectory.string(item["state"]).uppercased(),
                market: LocalDirectory.string(item["market"]),
                latitude: LocalDirectory.number(item["latitude"]) ?? .nan,
                longitude: LocalDirectory.number(item["longitude"]) ?? .nan
            )
        }
        self.zipPrefixes = prefixes

        // The published table is a list of [low prefix, high prefix, state]
        // triplets; a malformed row is skipped rather than failing the file.
        var ranges: [ZipRange] = []
        for parts in (root["zip_ranges"] as? [Any]) ?? [] {
            guard let entry = parts as? [Any], entry.count >= 3 else { continue }
            let low = String(describing: entry[0])
            let high = String(describing: entry[1])
            let state = String(describing: entry[2]).uppercased()
            if low.isEmpty || high.isEmpty { continue }
            ranges.append(ZipRange(low: low, high: high, state: state))
        }
        self.zipRanges = ranges

        var states: [LocalStateEntry] = []
        for item in LocalDirectory.dictionaries(root["states"]) {
            let code = LocalDirectory.string(item["code"]).uppercased()
            if code.isEmpty { continue }
            let name = LocalDirectory.string(item["name"])
            states.append(
                LocalStateEntry(
                    code: code,
                    name: name.isEmpty ? code : name,
                    marketCount: markets.filter { $0.state == code }.count
                )
            )
        }
        self.states = states.sorted { $0.code < $1.code }

        var cities: [LocalCityEntry] = []
        var seenCities = Set<String>()
        for item in LocalDirectory.dictionaries(root["cities"]) {
            let city = LocalDirectory.string(item["city"])
            let state = LocalDirectory.string(item["state"]).uppercased()
            guard !city.isEmpty else { continue }
            let identity = "\(city.lowercased())|\(state)"
            if seenCities.contains(identity) { continue }
            seenCities.insert(identity)
            cities.append(
                LocalCityEntry(city: city, state: state, marketId: LocalDirectory.string(item["market"]))
            )
        }
        self.cities = cities.sorted {
            if $0.state != $1.state { return $0.state < $1.state }
            return $0.city.lowercased() < $1.city.lowercased()
        }

        var countries: [(String, String)] = []
        for item in LocalDirectory.dictionaries(root["countries"]) {
            let code = LocalDirectory.string(item["code"]).uppercased()
            if code.isEmpty { continue }
            let name = LocalDirectory.string(item["name"])
            countries.append((code, name.isEmpty ? code : name))
        }
        self.countries = countries
    }

    // MARK: - Countries, states, markets

    func countryName(_ code: String) -> String {
        countries.first { $0.code.caseInsensitiveCompare(code) == .orderedSame }?.name ?? code
    }

    func hasCountry(_ code: String) -> Bool {
        countries.contains { $0.code.caseInsensitiveCompare(code) == .orderedSame }
    }

    func markets(inState state: String) -> [LocalMarket] {
        let wanted = state.uppercased()
        return markets.filter { $0.state == wanted }
    }

    func markets(inCity city: String, state: String) -> [LocalMarket] {
        let wanted = normalizePlace(city)
        return markets.filter {
            normalizePlace($0.city) == wanted && (state.isEmpty || $0.state == state.uppercased())
        }
    }

    // MARK: - ZIP

    /// The state a ZIP belongs to, from the per-prefix table first.
    func state(forZip zip: String) -> String? {
        let digits = zip.filter(\.isNumber)
        guard digits.count >= 3 else { return nil }
        let prefix = String(digits.prefix(3))
        if let entry = zipPrefixes[prefix], !entry.state.isEmpty { return entry.state }
        return zipRanges.first { prefix >= $0.low && prefix <= $0.high }?.state
    }

    /// The market a ZIP belongs to, or nil when no published market is inside
    /// `localMarketNearKM` of the ZIP's area.
    func market(forZip zip: String) -> LocalMarket? {
        let digits = zip.filter(\.isNumber)
        guard digits.count >= 3 else { return nil }
        let prefix = String(digits.prefix(3))
        if let entry = zipPrefixes[prefix], !entry.market.isEmpty,
           let market = markets.first(where: { $0.id == entry.market }) {
            return market
        }
        guard let entry = zipPrefixes[prefix], entry.latitude.isFinite, entry.longitude.isFinite else {
            return nil
        }
        guard let hit = nearestMarket(
            latitude: entry.latitude,
            longitude: entry.longitude,
            state: state(forZip: zip)
        ) else { return nil }
        return marketIsNear(distanceKM: hit.distance) ? hit.market : nil
    }

    // MARK: - Distance

    func nearestMarket(latitude: Double, longitude: Double, state: String? = nil) -> (market: LocalMarket, distance: Double)? {
        let wanted = (state ?? "").uppercased()
        var best: LocalMarket?
        var bestDistance = Double.greatestFiniteMagnitude
        for market in markets {
            guard market.hasPosition else { continue }
            if !wanted.isEmpty && market.state != wanted { continue }
            let km = Self.distanceKM(latitude, longitude, market.latitude, market.longitude)
            if km < bestDistance {
                bestDistance = km
                best = market
            }
        }
        guard let best else { return nil }
        return (best, bestDistance)
    }

    /// Every published market within `maxKM` of a fix, nearest first.
    func nearbyMarkets(
        latitude: Double,
        longitude: Double,
        state: String? = nil,
        maxKM: Double = localMarketNearKM
    ) -> [(market: LocalMarket, distance: Double)] {
        let wanted = (state ?? "").uppercased()
        return markets
            .filter { market in
                market.hasPosition && (wanted.isEmpty || market.state == wanted)
            }
            .map { market -> (market: LocalMarket, distance: Double) in
                (market, Self.distanceKM(latitude, longitude, market.latitude, market.longitude))
            }
            .filter { $0.1 <= maxKM }
            .sorted { $0.1 < $1.1 }
    }

    // MARK: - Resolution

    /// The markets a selection points at.
    func markets(for selection: LocalSelection) -> [LocalMarket] {
        if !selection.country.isEmpty && !hasCountry(selection.country) { return [] }
        let wantedState = (selection.state.isEmpty ? (state(forZip: selection.zip) ?? "") : selection.state).uppercased()
        let zipMarket = selection.zip.isEmpty ? nil : market(forZip: selection.zip)
        if let zipMarket, selection.city.isEmpty { return [zipMarket] }
        // A ZIP with no published market near it is an honest "none", not every
        // market in its state.
        if selection.zip.count >= 3 && zipMarket == nil && selection.city.isEmpty { return [] }

        let wantedCity = normalizePlace(selection.city)
        let filtered = markets.filter { market in
            if !wantedState.isEmpty && market.state != wantedState { return false }
            if !wantedCity.isEmpty && normalizePlace(market.city) != wantedCity { return false }
            // A ZIP narrows the answer to its own market unless a city was
            // typed as well.
            if let zipMarket, wantedCity.isEmpty, market.id != zipMarket.id { return false }
            return true
        }
        if !filtered.isEmpty { return filtered }
        if wantedCity.isEmpty, let zipMarket { return [zipMarket] }
        return []
    }

    /// All stations in the given markets, in market order.
    func stations(for selection: LocalSelection) -> [LocalStation] {
        markets(for: selection).flatMap(\.stations)
    }

    /// The loaded channels that belong to the selected market(s).
    ///
    /// Identity is the published EPG id first (WGAL's `NBC.us@WGAL` is stable
    /// across backup feeds) and the stream URL second.
    func channels(for selection: LocalSelection, in channels: [Channel]) -> [Channel] {
        let stations = stations(for: selection)
        if stations.isEmpty { return [] }

        var byID: [String: Channel] = [:]
        var byURL: [String: Channel] = [:]
        for channel in channels {
            if !channel.id.isEmpty, byID[channel.id] == nil { byID[channel.id] = channel }
            if byURL[channel.url] == nil { byURL[channel.url] = channel }
        }

        var out: [Channel] = []
        var seen = Set<String>()
        for station in stations {
            var match: Channel?
            if !station.channelId.isEmpty { match = byID[station.channelId] }
            if match == nil { match = byURL[station.url] }
            if match == nil {
                for backup in station.backupURLs {
                    if let hit = byURL[backup] { match = hit; break }
                }
            }
            guard let channel = match else { continue }
            if seen.insert(channel.url).inserted { out.append(channel) }
        }
        return out.sorted {
            let left = $0.group.lowercased()
            let right = $1.group.lowercased()
            if left != right { return left < right }
            return $0.name.lowercased() < $1.name.lowercased()
        }
    }

    /// A short, honest sentence about what the selection resolves to.
    func summary(for selection: LocalSelection) -> String {
        if !selection.country.isEmpty && !hasCountry(selection.country) {
            return "Local stations are published for \(countries.map(\.name).joined(separator: ", ")) so far."
        }
        if state(forZip: selection.zip) == nil && selection.zip.count >= 3 && selection.state.isEmpty {
            return "That ZIP is not in the published US ZIP table. Check it, or enter a state instead."
        }
        let resolved = markets(for: selection)
        if resolved.isEmpty {
            let state = selection.state.isEmpty ? (state(forZip: selection.zip) ?? "") : selection.state
            if !selection.city.isEmpty {
                let place = state.isEmpty ? "your area" : state
                return "No local station is published in \(selection.city), \(place) yet."
            }
            if !state.isEmpty { return "No local stations are published in \(state) yet." }
            return "Enter a ZIP, state or city to see your local stations."
        }
        let stations = resolved.reduce(0) { $0 + $1.stations.count }
        let places = resolved.map(\.label).joined(separator: ", ")
        return "\(stations) local station\(stations == 1 ? "" : "s") in \(places)."
    }

    // MARK: - Distance helper

    static func distanceKM(_ lat1: Double, _ lon1: Double, _ lat2: Double, _ lon2: Double) -> Double {
        let radius = 6371.0
        let phi1 = lat1 * .pi / 180
        let phi2 = lat2 * .pi / 180
        let dPhi = phi2 - phi1
        let dLambda = (lon2 - lon1) * .pi / 180
        let a = sin(dPhi / 2) * sin(dPhi / 2) + cos(phi1) * cos(phi2) * sin(dLambda / 2) * sin(dLambda / 2)
        return 2 * radius * asin(min(1.0, sqrt(a)))
    }

    // MARK: - JSON helpers

    private static func dictionaries(_ value: Any?) -> [[String: Any]] {
        guard let array = value as? [Any] else { return [] }
        return array.compactMap { $0 as? [String: Any] }
    }

    private static func string(_ value: Any?) -> String {
        if let text = value as? String { return text }
        if let number = value as? NSNumber { return number.stringValue }
        return ""
    }

    private static func strings(_ value: Any?) -> [String] {
        guard let array = value as? [Any] else { return [] }
        return array.compactMap { element in
            let text = string(element)
            return text.isEmpty ? nil : text
        }
    }

    private static func number(_ value: Any?) -> Double? {
        if let number = value as? NSNumber { return number.doubleValue }
        if let text = value as? String { return Double(text) }
        return nil
    }
}
