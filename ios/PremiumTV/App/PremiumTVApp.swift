import SwiftUI

/// The app, and the one place the audio session is configured.
///
/// `UIBackgroundModes` = audio in Info.plist plus a `.playback` session is what
/// lets a channel keep playing (and keep feeding AirPlay and Picture in
/// Picture) when the phone locks.
@main
struct PremiumTVApp: App {
    @StateObject private var model = AppModel()

    var body: some Scene {
        WindowGroup {
            RootView()
                .environmentObject(model)
                .preferredColorScheme(.dark)
                .task { await model.start() }
        }
    }
}
