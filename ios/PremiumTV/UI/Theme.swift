import SwiftUI

/// The palette from `design/tokens.css`, so the iPhone app looks like the rest
/// of PremiumTV instead of like a different product.
enum Theme {
    static let background = Color(red: 0x14 / 255, green: 0x16 / 255, blue: 0x19 / 255)
    static let surface = Color(red: 0x1c / 255, green: 0x1f / 255, blue: 0x23 / 255)
    static let raised = Color(red: 0x24 / 255, green: 0x28 / 255, blue: 0x2d / 255)
    static let border = Color(red: 0x32 / 255, green: 0x36 / 255, blue: 0x3c / 255)
    static let text = Color(red: 0xf4 / 255, green: 0xf2 / 255, blue: 0xed / 255)
    static let muted = Color(red: 0xa4 / 255, green: 0xa8 / 255, blue: 0xaf / 255)
    static let dim = Color(red: 0x85 / 255, green: 0x8a / 255, blue: 0x92 / 255)
    static let gold = Color(red: 0xed / 255, green: 0xc6 / 255, blue: 0x6d / 255)
    static let goldSoft = Color(red: 0x33 / 255, green: 0x2d / 255, blue: 0x21 / 255)
    static let ok = Color(red: 0x8b / 255, green: 0xd4 / 255, blue: 0xad / 255)
    static let offline = Color(red: 0xf4 / 255, green: 0x9b / 255, blue: 0x94 / 255)
}

/// A channel logo that never leaves a hole: a failed or missing image falls
/// back to the first letter of the category, as the web player does.
struct ChannelLogo: View {
    let url: String
    let name: String
    var size: CGFloat = 44

    var body: some View {
        ZStack {
            RoundedRectangle(cornerRadius: 10, style: .continuous)
                .fill(Theme.raised)
            if let link = URL(string: url), !url.isEmpty {
                AsyncImage(url: link) { phase in
                    if let image = phase.image {
                        image.resizable().scaledToFit().padding(4)
                    } else {
                        fallback
                    }
                }
            } else {
                fallback
            }
        }
        .frame(width: size, height: size)
        .overlay(
            RoundedRectangle(cornerRadius: 10, style: .continuous)
                .stroke(Theme.border, lineWidth: 1)
        )
    }

    private var fallback: some View {
        Text(name.isEmpty ? "?" : String(name.prefix(1)).uppercased())
            .font(.system(size: size * 0.4, weight: .semibold))
            .foregroundStyle(Theme.dim)
    }
}

/// The capsule a shelf or a filter is chosen with.
struct ShelfChip: View {
    let title: String
    var count: Int? = nil
    let selected: Bool
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            HStack(spacing: 6) {
                Text(title)
                    .font(.subheadline)
                    .fontWeight(selected ? .semibold : .regular)
                if let count {
                    Text("\(count)")
                        .font(.caption2)
                        .foregroundStyle(selected ? Theme.background.opacity(0.7) : Theme.dim)
                }
            }
            .foregroundStyle(selected ? Theme.background : Theme.text)
            .padding(.horizontal, 12)
            .padding(.vertical, 7)
            .background(
                Capsule().fill(selected ? Theme.gold : Theme.raised)
            )
            .overlay(
                Capsule().stroke(selected ? Theme.gold : Theme.border, lineWidth: 1)
            )
        }
        .buttonStyle(.plain)
    }
}

/// A section heading with an optional trailing note.
struct SectionHeading: View {
    let title: String
    var note: String? = nil

    var body: some View {
        HStack(alignment: .firstTextBaseline) {
            Text(title.uppercased())
                .font(.caption)
                .fontWeight(.semibold)
                .tracking(1.2)
                .foregroundStyle(Theme.dim)
            Spacer()
            if let note {
                Text(note)
                    .font(.caption2)
                    .foregroundStyle(Theme.dim)
            }
        }
        .padding(.horizontal, 16)
        .padding(.top, 14)
        .padding(.bottom, 6)
    }
}

/// The honest empty state: a sentence, not a spinner forever.
struct EmptyStateView: View {
    let title: String
    let message: String
    var actionTitle: String? = nil
    var action: (() -> Void)? = nil

    var body: some View {
        VStack(spacing: 10) {
            Image(systemName: "tv.slash")
                .font(.system(size: 34, weight: .light))
                .foregroundStyle(Theme.dim)
            Text(title)
                .font(.headline)
                .foregroundStyle(Theme.text)
            Text(message)
                .font(.footnote)
                .multilineTextAlignment(.center)
                .foregroundStyle(Theme.muted)
            if let actionTitle, let action {
                Button(actionTitle, action: action)
                    .buttonStyle(.borderedProminent)
                    .tint(Theme.gold)
                    .foregroundStyle(Theme.background)
                    .padding(.top, 4)
            }
        }
        .padding(28)
        .frame(maxWidth: .infinity)
    }
}

/// The brand line used on the loading screen.
struct BrandMark: View {
    var body: some View {
        VStack(spacing: 6) {
            Text("PremiumTV")
                .font(.system(size: 30, weight: .bold, design: .rounded))
                .foregroundStyle(Theme.text)
            Text("Live channels, on the phone, without a relay")
                .font(.footnote)
                .foregroundStyle(Theme.muted)
        }
    }
}
