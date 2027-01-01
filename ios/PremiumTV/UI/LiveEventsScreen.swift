import SwiftUI

/// Live events: the games the scrapers publish as playlist entries, grouped by
/// sport, each with every feed carrying it as a server.
///
/// The grouping comes from `LiveEvents.kt`'s rules (`ChannelIndex.build`), so a
/// game published three times shows one card and three servers, and the player
/// falls back between them without the viewer choosing anything.
struct LiveEventsScreen: View {
    @EnvironmentObject private var model: AppModel

    var body: some View {
        NavigationStack {
            Group {
                if sections.isEmpty {
                    ScrollView {
                        EmptyStateView(
                            title: "No live events listed",
                            message: "The playlist carries no game entries right now. Channels and the guide still work."
                        )
                    }
                } else {
                    List {
                        ForEach(sections, id: \.sport) { section in
                            Section {
                                ForEach(section.events, id: \.key) { event in
                                    LiveEventRow(event: event, now: model.now) {
                                        if let first = event.servers.first { model.play(first) }
                                    }
                                    .disabled(event.isOffline)
                                    .listRowBackground(Theme.background)
                                    .listRowSeparatorTint(Theme.border)
                                }
                            } header: {
                                Text(section.sport.uppercased())
                                    .font(.caption)
                                    .fontWeight(.semibold)
                                    .tracking(1.2)
                                    .foregroundStyle(Theme.dim)
                            }
                        }
                    }
                    .listStyle(.plain)
                    .scrollContentBackground(.hidden)
                }
            }
            .background(Theme.background.ignoresSafeArea())
            .navigationTitle("Live events")
            .navigationBarTitleDisplayMode(.inline)
        }
    }

    private var sections: [LiveEventSection] {
        model.library.index.sections
    }
}

struct LiveEventRow: View {
    let event: LiveEvent
    let now: Date
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            HStack(spacing: 12) {
                VStack(alignment: .leading, spacing: 4) {
                    Text(event.title)
                        .font(.subheadline)
                        .fontWeight(.medium)
                        .foregroundStyle(Theme.text)
                        .multilineTextAlignment(.leading)
                    HStack(spacing: 8) {
                        Text(event.sport)
                            .font(.caption2)
                            .foregroundStyle(Theme.muted)
                        if let kickoff = TimeText.kickoff(event.kickoffUTC, now: now) {
                            Text("·")
                                .font(.caption2)
                                .foregroundStyle(Theme.dim)
                            Text(kickoff)
                                .font(.caption2)
                                .foregroundStyle(Theme.gold)
                        }
                        if event.isOffline {
                            Text("·")
                                .font(.caption2)
                                .foregroundStyle(Theme.dim)
                            Text("Stream offline")
                                .font(.caption2)
                                .foregroundStyle(Theme.offline)
                        } else if event.servers.count > 1 {
                            Text("·")
                                .font(.caption2)
                                .foregroundStyle(Theme.dim)
                            Text("\(event.servers.count) feeds")
                                .font(.caption2)
                                .foregroundStyle(Theme.ok)
                        }
                    }
                }
                Spacer(minLength: 6)
                if event.isOffline {
                    Image(systemName: "slash.circle")
                        .font(.title2)
                        .foregroundStyle(Theme.dim)
                } else {
                    Image(systemName: "play.circle.fill")
                        .font(.title2)
                        .foregroundStyle(Theme.gold)
                }
            }
            .padding(.vertical, 6)
            .contentShape(Rectangle())
        }
        .buttonStyle(.plain)
        .accessibilityIdentifier(
            event.isOffline ? "live-event-offline-\(event.key)" : "live-event-playable-\(event.key)"
        )
    }
}
