import XCTest

/// Launches the app in the simulator and checks that the Live events tab lists
/// both playable games and fixture rows the publish gate marked offline.
final class LiveEventsUITests: XCTestCase {
    override func setUpWithError() throws {
        continueAfterFailure = false
    }

    func testLiveEventsTabShowsPlayableAndOfflineRows() throws {
        let app = XCUIApplication()
        if let repository = ProcessInfo.processInfo.environment["PREMIUMTV_REPOSITORY"],
           !repository.isEmpty {
            app.launchEnvironment["PREMIUMTV_REPOSITORY"] = repository
        }
        app.launch()

        let liveTab = app.tabBars.buttons["Live events"]
        XCTAssertTrue(liveTab.waitForExistence(timeout: 240), "the library did not finish loading")
        liveTab.tap()
        XCTAssertTrue(app.navigationBars["Live events"].waitForExistence(timeout: 15))

        let playable = app.buttons.matching(
            NSPredicate(format: "identifier BEGINSWITH %@", "live-event-playable-")
        ).firstMatch
        XCTAssertTrue(playable.waitForExistence(timeout: 30), "no playable live event row")
        XCTAssertFalse(playable.label.contains("Stream offline"), playable.label)

        let offline = app.buttons.matching(
            NSPredicate(format: "identifier BEGINSWITH %@", "live-event-offline-")
        ).firstMatch
        for _ in 0..<12 {
            if offline.exists { break }
            app.swipeUp()
        }
        XCTAssertTrue(offline.exists, "no offline live event row")
        XCTAssertTrue(offline.label.contains("Stream offline"), offline.label)
        XCTAssertFalse(offline.isEnabled, "an offline row must not play")
    }
}
