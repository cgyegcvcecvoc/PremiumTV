import SwiftUI

/// The four screens the web player has — Channels, Live events, TV guide,
/// Settings — plus the player that any of them can open.
struct RootView: View {
    @EnvironmentObject private var model: AppModel

    enum Tab: Hashable {
        case channels
        case live
        case guide
        case settings
    }

    @State private var tab: Tab = .channels

    var body: some View {
        Group {
            switch model.state {
            case .idle, .loading:
                LoadingView()
            case .failed(let message):
                FailureView(message: message)
            case .ready:
                tabs
            }
        }
        .background(Theme.background.ignoresSafeArea())
        .fullScreenCover(item: $model.playing) { request in
            PlayerScreen(channel: request.channel)
                .environmentObject(model)
                .environmentObject(model.playback)
        }
    }

    private var tabs: some View {
        TabView(selection: $tab) {
            ChannelsScreen()
                .tabItem { Label("Channels", systemImage: "tv") }
                .tag(Tab.channels)
            LiveEventsScreen()
                .tabItem { Label("Live events", systemImage: "sportscourt") }
                .tag(Tab.live)
            GuideScreen()
                .tabItem { Label("TV guide", systemImage: "calendar") }
                .tag(Tab.guide)
            SettingsScreen()
                .tabItem { Label("Settings", systemImage: "gearshape") }
                .tag(Tab.settings)
        }
        .tint(Theme.gold)
    }
}

private struct LoadingView: View {
    @EnvironmentObject private var model: AppModel

    var body: some View {
        VStack(spacing: 22) {
            BrandMark()
            ProgressView()
                .tint(Theme.gold)
            Text(model.statusLine)
                .font(.footnote)
                .foregroundStyle(Theme.muted)
                .multilineTextAlignment(.center)
                .padding(.horizontal, 32)
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity)
    }
}

private struct FailureView: View {
    @EnvironmentObject private var model: AppModel
    let message: String
    @State private var working = false

    var body: some View {
        VStack(spacing: 18) {
            BrandMark()
            EmptyStateView(
                title: "The library could not be loaded",
                message: message
            )
            Button {
                Task { @MainActor in
                    working = true
                    await model.refresh()
                    working = false
                }
            } label: {
                if working {
                    ProgressView().tint(Theme.background)
                } else {
                    Text("Try again")
                }
            }
            .buttonStyle(.borderedProminent)
            .tint(Theme.gold)
            .foregroundStyle(Theme.background)
            .disabled(working)
        }
        .padding(24)
        .frame(maxWidth: .infinity, maxHeight: .infinity)
    }
}
