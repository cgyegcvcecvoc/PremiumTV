import SwiftUI

/// Channels: everything in the published playlist, with favourites, history and
/// the category shelves the web player and the Android app share.
///
/// Backup feeds are not rows of their own (1.1.43's rule): a "Sports Backups"
/// group holds the backup servers of the Sports channels, so the list shows the
/// primary feed and the player walks the rest when it needs to.
struct ChannelsScreen: View {
    @EnvironmentObject private var model: AppModel

    enum Shelf: Hashable {
        case all
        case favorites
        case recent
        case category(String)
    }

    @State private var shelf: Shelf = .all
    @State private var query = ""

    var body: some View {
        NavigationStack {
            VStack(spacing: 0) {
                shelves
                Divider().overlay(Theme.border)
                channelList
            }
            .background(Theme.background.ignoresSafeArea())
            .navigationTitle("Channels")
            .navigationBarTitleDisplayMode(.inline)
            .searchable(text: $query, placement: .navigationBarDrawer(displayMode: .always), prompt: "Search channels")
            .toolbar {
                ToolbarItem(placement: .topBarTrailing) {
                    Button {
                        Task { @MainActor in await model.refresh() }
                    } label: {
                        if model.refreshing {
                            ProgressView()
                        } else {
                            Image(systemName: "arrow.clockwise")
                        }
                    }
                    .tint(Theme.gold)
                    .accessibilityLabel("Refresh the library")
                }
            }
        }
    }

    // MARK: - Shelves

    private var shelves: some View {
        ScrollView(.horizontal, showsIndicators: false) {
            HStack(spacing: 8) {
                ShelfChip(
                    title: "All channels",
                    count: model.library.primary.count,
                    selected: shelf == .all
                ) { shelf = .all }

                ShelfChip(
                    title: "Recently watched",
                    count: model.personal.recents.count,
                    selected: shelf == .recent
                ) { shelf = .recent }

                ShelfChip(
                    title: "Favorites",
                    count: model.personal.favorites.count,
                    selected: shelf == .favorites
                ) { shelf = .favorites }

                ForEach(model.library.groups, id: \.name) { group in
                    ShelfChip(
                        title: group.name,
                        count: group.count,
                        selected: shelf == .category(group.name)
                    ) { shelf = .category(group.name) }
                }
            }
            .padding(.horizontal, 16)
            .padding(.vertical, 10)
        }
        .background(Theme.surface)
    }

    // MARK: - Rows

    private var sourceChannels: [Channel] {
        switch shelf {
        case .all:
            return model.library.primary
        case .favorites:
            return model.favoriteChannels
        case .recent:
            return model.recentChannels
        case .category(let name):
            return model.library.primary.filter { $0.group == name }
        }
    }

    private var rows: [Channel] {
        let trimmed = query.trimmingCharacters(in: .whitespacesAndNewlines)
        if trimmed.isEmpty { return sourceChannels }
        let terms = normalizePlace(trimmed).split(separator: " ").map(String.init)
        return sourceChannels.filter { channel in
            let haystack = normalizePlace(
                [channel.name, channel.group, channel.country, channel.chno, channel.id].joined(separator: " ")
            )
            return terms.allSatisfy { haystack.contains($0) }
        }
    }

    @ViewBuilder
    private var channelList: some View {
        if rows.isEmpty {
            ScrollView {
                EmptyStateView(
                    title: emptyTitle,
                    message: emptyMessage
                )
            }
        } else {
            List(rows, id: \.key) { channel in
                ChannelRow(channel: channel)
                    .listRowBackground(Theme.background)
                    .listRowSeparatorTint(Theme.border)
                    .contentShape(Rectangle())
                    .onTapGesture { model.play(channel) }
            }
            .listStyle(.plain)
            .scrollContentBackground(.hidden)
        }
    }

    private var emptyTitle: String {
        switch shelf {
        case .favorites: return "No favorites yet"
        case .recent: return "Nothing watched yet"
        default: return query.isEmpty ? "No channels here" : "No match"
        }
    }

    private var emptyMessage: String {
        switch shelf {
        case .favorites:
            return "Tap the star on a channel to keep it here."
        case .recent:
            return "Channels you open appear here, newest first."
        default:
            return query.isEmpty
                ? "The published playlist has nothing in this shelf yet."
                : "No channel matches “\(query)”. Try a shorter word, or a category name."
        }
    }
}

/// One channel line: logo, name, what is on now, and the star.
struct ChannelRow: View {
    @EnvironmentObject private var model: AppModel
    let channel: Channel

    var body: some View {
        HStack(spacing: 12) {
            ChannelLogo(url: channel.logo, name: channel.name)

            VStack(alignment: .leading, spacing: 3) {
                Text(channel.name)
                    .font(.subheadline)
                    .fontWeight(.medium)
                    .foregroundStyle(Theme.text)
                    .lineLimit(1)
                Text(subtitle)
                    .font(.caption)
                    .foregroundStyle(Theme.muted)
                    .lineLimit(1)
            }

            Spacer(minLength: 6)

            Button {
                model.toggleFavorite(channel)
            } label: {
                Image(systemName: model.isFavorite(channel) ? "star.fill" : "star")
                    .foregroundStyle(model.isFavorite(channel) ? Theme.gold : Theme.dim)
                    .frame(width: 40, height: 40)
                    .contentShape(Rectangle())
            }
            .buttonStyle(.plain)
            .accessibilityLabel(model.isFavorite(channel) ? "Remove \(channel.name) from favorites" : "Add \(channel.name) to favorites")
        }
        .padding(.vertical, 4)
    }

    private var subtitle: String {
        if let playing = model.nowPlaying(channel) {
            return playing.title
        }
        var parts: [String] = []
        if !channel.group.isEmpty { parts.append(channel.group) }
        if !channel.chno.isEmpty { parts.append("Channel \(channel.chno)") }
        return parts.isEmpty ? "Live channel" : parts.joined(separator: " · ")
    }
}
