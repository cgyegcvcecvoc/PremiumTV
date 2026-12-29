import SwiftUI

/// Settings: the library, local channels, the sleep timer, the personal
/// library, and the honest account of what leaves the phone (nothing, until a
/// report is sent).
struct SettingsScreen: View {
    @EnvironmentObject private var model: AppModel
    @State private var confirmingClear = false

    var body: some View {
        NavigationStack {
            Form {
                librarySection
                localSection
                playbackSection
                personalSection
                reportSection
                aboutSection
            }
            .scrollContentBackground(.hidden)
            .background(Theme.background.ignoresSafeArea())
            .navigationTitle("Settings")
            .navigationBarTitleDisplayMode(.inline)
            .confirmationDialog(
                "Clear favorites and recently watched?",
                isPresented: $confirmingClear,
                titleVisibility: .visible
            ) {
                Button("Clear personal data", role: .destructive) {
                    model.clearPersonalData()
                }
                Button("Cancel", role: .cancel) {}
            } message: {
                Text("Favorites and history are stored on this iPhone only. Clearing them cannot be undone.")
            }
        }
    }

    // MARK: - Sections

    private var librarySection: some View {
        Section {
            LabeledContent("Channels", value: "\(model.library.primary.count)")
            LabeledContent("Categories", value: "\(model.library.groups.count)")
            LabeledContent("Guide listings", value: "\(model.library.programmeCount)")
            LabeledContent("Live events", value: "\(liveEventCount)")
            if let lastRefresh = model.lastRefresh {
                LabeledContent("Last load", value: lastRefresh.formatted(date: .abbreviated, time: .shortened))
            }
            LabeledContent(
                "Source",
                value: model.library.fromCache ? "Cached on this iPhone" : "Repository"
            )
            if !model.statusLine.isEmpty {
                Text(model.statusLine)
                    .font(.footnote)
                    .foregroundStyle(Theme.muted)
            }
            Button {
                Task { @MainActor in await model.refresh() }
            } label: {
                HStack {
                    Text(model.refreshing ? "Refreshing…" : "Refresh library")
                    if model.refreshing {
                        Spacer()
                        ProgressView()
                    }
                }
            }
            .disabled(model.refreshing)
        } header: {
            Text("Library")
        } footer: {
            Text("Channel list and guide come from raw.githubusercontent.com; a copy is kept on the phone so the app opens offline.")
        }
    }

    private var localSection: some View {
        Section {
            LabeledContent("Your area", value: model.selection.label)
            Text(model.localSummary)
                .font(.footnote)
                .foregroundStyle(Theme.muted)
            NavigationLink("Choose your area") {
                LocalChannelsScreen()
            }
            if model.selection.hasSelection {
                Button("Clear area", role: .destructive) {
                    model.clearSelection()
                }
            }
        } header: {
            Text("Local channels")
        } footer: {
            Text("Local stations are resolved on the device from playlists/local-channels.json, which PremiumTV publishes. A location fix never leaves this iPhone.")
        }
    }

    private var playbackSection: some View {
        Section {
            Menu {
                ForEach(SleepTimer.choices, id: \.self) { minutes in
                    Button(SleepTimer.choiceLabel(minutes: minutes)) {
                        model.setSleepTimer(minutes: minutes)
                    }
                }
            } label: {
                LabeledContent("Sleep timer", value: model.sleepLabel)
            }
            LabeledContent("Background audio", value: "On")
            LabeledContent("AirPlay", value: "From the player")
            LabeledContent(
                "Picture in Picture",
                value: model.playback.isPictureInPictureSupported ? "Available" : "Not on this device"
            )
            LabeledContent("Codecs", value: "Native HLS (AVFoundation)")
        } header: {
            Text("Playback")
        } footer: {
            Text("The player sends the Referer and User-Agent a feed asks for, reaches plain-HTTP feeds through the app's App Transport Security exceptions, and falls back to a channel's backup servers when a feed fails.")
        }
    }

    private var personalSection: some View {
        Section {
            LabeledContent("Favorites", value: "\(model.personal.favorites.count)")
            LabeledContent("Recently watched", value: "\(model.personal.recents.count)")
            Button("Clear personal data", role: .destructive) {
                confirmingClear = true
            }
            .disabled(model.personal.favorites.isEmpty && model.personal.recents.isEmpty)
        } header: {
            Text("Your library")
        } footer: {
            Text("Favorites and history stay on this iPhone. They are keyed by the channel's feed, so a backup server never becomes a second favourite.")
        }
    }

    private var reportSection: some View {
        Section {
            Text("Report problem is in the player. It sends the channel, the feed address, the app version, the platform and what the player saw to the PremiumTV report service, which files the GitHub issue for you.")
                .font(.footnote)
                .foregroundStyle(Theme.muted)
            Link("How reports are handled", destination: URL(string: ChannelReport.issueURL)!)
                .font(.footnote)
        } header: {
            Text("Reporting")
        } footer: {
            Text("No account, no analytics, no token in the app: the report service holds the repository's own credentials.")
        }
    }

    private var aboutSection: some View {
        Section {
            LabeledContent("Version", value: "\(AppInfo.version) (\(AppInfo.build))")
            LabeledContent("Bundle", value: AppInfo.bundleIdentifier)
            LabeledContent("Device", value: AppInfo.deviceLine)
            LabeledContent("Playlist", value: "categories/USA.m3u")
            LabeledContent("Guide", value: "EPG/PremiumTV.xml")
            Link("PremiumTV on GitHub", destination: URL(string: LibrarySource.repository)!)
        } header: {
            Text("About")
        } footer: {
            Text("PremiumTV plays streams publishers make publicly available. It is not a relay: the phone talks to each provider directly.")
        }
    }

    private var liveEventCount: Int {
        model.library.index.sections.reduce(0) { $0 + $1.events.count }
    }
}
