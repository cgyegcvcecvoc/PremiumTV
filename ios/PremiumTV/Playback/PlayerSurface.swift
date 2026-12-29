import AVFoundation
import AVKit
import SwiftUI
import UIKit

/// The picture, played by AVPlayerViewController.
///
/// Using the system's view controller rather than a bare `AVPlayerLayer` is what
/// brings AirPlay's route picker, the system playback controls, the Now Playing
/// card and Picture in Picture with it — all of it native, none of it a
/// third-party package.
struct PlayerSurface: UIViewControllerRepresentable {
    let player: AVPlayer?

    func makeUIViewController(context: Context) -> AVPlayerViewController {
        let controller = AVPlayerViewController()
        controller.player = player
        controller.showsPlaybackControls = true
        controller.allowsPictureInPicturePlayback = true
        controller.canStartPictureInPictureAutomaticallyFromInline = true
        controller.updatesNowPlayingInfoCenter = true
        controller.videoGravity = .resizeAspect
        controller.view.backgroundColor = .black
        return controller
    }

    func updateUIViewController(_ controller: AVPlayerViewController, context: Context) {
        if controller.player !== player {
            controller.player = player
        }
    }
}

/// AirPlay's route button, so "send this to the TV" does not require opening
/// the system controls first.
struct AirPlayRoutePicker: UIViewRepresentable {
    func makeUIView(context: Context) -> AVRoutePickerView {
        let view = AVRoutePickerView()
        view.tintColor = .white
        view.activeTintColor = UIColor(red: 0xed / 255.0, green: 0xc6 / 255.0, blue: 0x6d / 255.0, alpha: 1)
        view.prioritizesVideoDevices = true
        return view
    }

    func updateUIView(_ view: AVRoutePickerView, context: Context) {}
}
