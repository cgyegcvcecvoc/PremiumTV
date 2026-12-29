import SwiftUI

/// The full-screen player and the two things a viewer needs when a feed dies:
/// the next server, and someone to tell.
struct PlayerScreen: View {
    @EnvironmentObject private var model: AppModel
    @EnvironmentObject private var playback: PlaybackController
    @Environment(\.dismiss) private var dismiss

    let channel: Channel

    var body: some View {
        ZStack {
            Color.black.ignoresSafeArea()
            PlayerSurface(player: playback.player)
                .ignoresSafeArea()

            VStack {
                topBar
                Spacer()
                bottomBar
            }
            .padding(.horizontal, 16)
            .padding(.vertical, 12)

            if let error = playback.errorMessage {
                errorCard(error)
            }
        }
        .statusBarHidden(true)
        .alert("Report problem", isPresented: reportAlertBinding) {
            Button("OK") { model.clearReportMessage() }
        } message: {
            Text(model.reportMessage ?? "")
        }
        .onDisappear { playback.close() }
    }

    // MARK: - Chrome

    private var topBar: some View {
        HStack(spacing: 10) {
            Button {
                playback.close()
                model.playing = nil
                dismiss()
            } label: {
                Image(systemName: "xmark")
                    .font(.system(size: 15, weight: .bold))
                    .foregroundStyle(.white)
                    .frame(width: 34, height: 34)
                    .background(Circle().fill(Color.black.opacity(0.55)))
            }
            .accessibilityLabel("Close the player")

            VStack(alignment: .leading, spacing: 1) {
                Text(playback.channel?.name ?? channel.name)
                    .font(.subheadline)
                    .fontWeight(.semibold)
                    .foregroundStyle(.white)
                    .lineLimit(1)
                if let server = playback.currentServer {
                    Text(server.isSecure ? server.group : "\(server.group) · plain HTTP")
                        .font(.caption2)
                        .foregroundStyle(.white.opacity(0.7))
                        .lineLimit(1)
                }
            }

            Spacer()

            AirPlayRoutePicker()
                .frame(width: 32, height: 32)
                .accessibilityLabel("AirPlay")

            Button {
                model.toggleFavorite(playback.channel ?? channel)
            } label: {
                Image(systemName: model.isFavorite(playback.channel ?? channel) ? "star.fill" : "star")
                    .foregroundStyle(Theme.gold)
                    .frame(width: 34, height: 34)
                    .background(Circle().fill(Color.black.opacity(0.55)))
            }
            .accessibilityLabel("Favorite")
        }
    }

    private var bottomBar: some View {
        VStack(alignment: .leading, spacing: 8) {
            if let notice = playback.notice {
                Text(notice)
                    .font(.caption)
                    .foregroundStyle(Theme.gold)
            }
            HStack(spacing: 10) {
                if playback.isBuffering && playback.errorMessage == nil {
                    ProgressView()
                        .tint(.white)
                        .scaleEffect(0.8)
                }
                Text(playback.statusLine.isEmpty ? "Playing" : playback.statusLine)
                    .font(.caption)
                    .foregroundStyle(.white.opacity(0.8))
                Spacer()
                if playback.serverCount > 1 {
                    Text(Categories.serverLabel(index: playback.serverIndex, count: playback.serverCount))
                        .font(.caption2)
                        .foregroundStyle(.white.opacity(0.7))
                }
            }

            HStack(spacing: 10) {
                Button {
                    playback.togglePlayPause()
                } label: {
                    Label(
                        playback.isUserPaused ? "Play" : "Pause",
                        systemImage: playback.isUserPaused ? "play.fill" : "pause.fill"
                    )
                    .font(.caption)
                    .foregroundStyle(.white)
                    .padding(.horizontal, 14)
                    .padding(.vertical, 9)
                    .background(Capsule().fill(Color.white.opacity(0.16)))
                }

                if playback.serverCount > 1 {
                    Button {
                        playback.nextServer()
                    } label: {
                        Label("Next server", systemImage: "arrow.triangle.2.circlepath")
                            .font(.caption)
                            .foregroundStyle(.white)
                            .padding(.horizontal, 14)
                            .padding(.vertical, 9)
                            .background(Capsule().fill(Color.white.opacity(0.16)))
                    }
                }

                Button {
                    Task { @MainActor in await model.reportProblem() }
                } label: {
                    Label("Report problem", systemImage: "flag")
                        .font(.caption)
                        .foregroundStyle(Theme.background)
                        .padding(.horizontal, 14)
                        .padding(.vertical, 9)
                        .background(Capsule().fill(Theme.gold))
                }

                Spacer()
            }
        }
        .padding(12)
        .background(
            RoundedRectangle(cornerRadius: 14, style: .continuous)
                .fill(Color.black.opacity(0.55))
        )
    }

    private func errorCard(_ message: String) -> some View {
        VStack(spacing: 12) {
            Image(systemName: "antenna.radiowaves.left.and.right.slash")
                .font(.system(size: 30, weight: .light))
                .foregroundStyle(Theme.offline)
            Text("No signal")
                .font(.headline)
                .foregroundStyle(.white)
            Text(message)
                .font(.footnote)
                .multilineTextAlignment(.center)
                .foregroundStyle(.white.opacity(0.8))
            HStack(spacing: 10) {
                Button("Try again") { playback.retry() }
                    .buttonStyle(.borderedProminent)
                    .tint(Theme.gold)
                    .foregroundStyle(Theme.background)
                Button("Report problem") {
                    Task { @MainActor in await model.reportProblem() }
                }
                .buttonStyle(.bordered)
                .tint(.white)
                .foregroundStyle(.white)
            }
        }
        .padding(24)
        .frame(maxWidth: 340)
        .background(
            RoundedRectangle(cornerRadius: 18, style: .continuous)
                .fill(Theme.surface.opacity(0.96))
        )
        .overlay(
            RoundedRectangle(cornerRadius: 18, style: .continuous)
                .stroke(Theme.border, lineWidth: 1)
        )
    }

    private var reportAlertBinding: Binding<Bool> {
        Binding(
            get: { model.reportMessage != nil },
            set: { presented in if !presented { model.clearReportMessage() } }
        )
    }
}
