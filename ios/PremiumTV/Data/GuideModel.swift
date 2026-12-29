import Foundation

/// The cable-style guide: channels down the left, their listings to the right.
///
/// A port of the parts of `android/app/src/main/kotlin/com/premiumtv/app/ui/GuideModel.kt`
/// this screen needs. Channels follow the published category order, keep their
/// playlist order inside a category, and only appear when something is listed
/// in the window — the rest still play from the Channels tab.
struct GuideRow: Identifiable, Sendable {
    let channel: Channel
    let programmes: [Programme]

    var id: String { channel.key }

    func current(at instant: Date) -> Programme? {
        programmes.first { $0.isOn(at: instant) }
    }

    func following(_ programme: Programme?) -> Programme? {
        guard let programme else { return programmes.first }
        guard let index = programmes.firstIndex(where: { $0.start == programme.start }) else { return nil }
        let next = index + 1
        return next < programmes.count ? programmes[next] : nil
    }
}

enum GuideModel {
    static let slotSeconds: Int64 = 30 * 60
    static let windowSeconds: Int64 = 8 * 60 * 60

    /// The half hour the guide starts at: 7:47 PM shows from 7:30 PM.
    static func windowStart(now: Date) -> Int64 {
        (Int64(now.timeIntervalSince1970) / slotSeconds) * slotSeconds
    }

    static func rows(for library: Library, now: Date) -> [GuideRow] {
        let start = windowStart(now: now)
        let end = start + windowSeconds

        var order: [String: Int] = [:]
        for (index, group) in library.groups.enumerated() where order[group.name] == nil {
            order[group.name] = index
        }

        let indexed = library.primary.enumerated().sorted { left, right in
            let leftOrder = order[left.element.group] ?? Int.max
            let rightOrder = order[right.element.group] ?? Int.max
            if leftOrder != rightOrder { return leftOrder < rightOrder }
            let leftKnown = order[left.element.group] != nil
            let rightKnown = order[right.element.group] != nil
            if leftKnown != rightKnown { return leftKnown }
            if !leftKnown && left.element.group != right.element.group {
                return left.element.group < right.element.group
            }
            return left.offset < right.offset
        }

        var seen = Set<String>()
        var rows: [GuideRow] = []
        rows.reserveCapacity(min(library.primary.count, 400))
        for entry in indexed {
            let channel = entry.element
            let key = channel.id.isEmpty ? channel.url : channel.id
            if key.isEmpty || seen.contains(key) { continue }
            let listed = (library.guide[channel.id] ?? []).filter { $0.end > start && $0.start < end }
            if listed.isEmpty { continue }
            seen.insert(key)
            rows.append(GuideRow(channel: channel, programmes: listed.sorted { $0.start < $1.start }))
        }
        return rows
    }
}
