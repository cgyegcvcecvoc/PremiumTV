import Foundation
import UIKit

/// The few facts about this build the app has to print or send.
///
/// The version is never literals in Swift: it comes from the bundle, which
/// `ios/tools/build_project.py` fills from the repository's `VERSION` file.
enum AppInfo {
    static let displayName = "PremiumTV"

    static var version: String {
        (Bundle.main.object(forInfoDictionaryKey: "CFBundleShortVersionString") as? String) ?? "unknown build"
    }

    static var build: String {
        (Bundle.main.object(forInfoDictionaryKey: "CFBundleVersion") as? String) ?? "0"
    }

    static var bundleIdentifier: String {
        Bundle.main.bundleIdentifier ?? "com.premiumtv.app"
    }

    /// "PremiumTV iOS 1.1.45" — the app line a channel report carries.
    static var appVersionLine: String { "PremiumTV iOS \(version)" }

    /// "iOS 17.2" — the platform line a channel report carries.
    static var platformLine: String { "iOS \(UIDevice.current.systemVersion)" }

    /// "iPhone15,2 · iOS 17.2" for Settings.
    static var deviceLine: String { "\(UIDevice.current.model) · iOS \(UIDevice.current.systemVersion)" }
}
