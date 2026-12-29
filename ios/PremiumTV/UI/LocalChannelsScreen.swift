import Combine
import CoreLocation
import SwiftUI

/// Local channels: a ZIP, a state, a city or a location fix, resolved against
/// the published directory on the device.
///
/// The 120 km rule is the one the Android, macOS and web clients use: a fix
/// inside that radius is treated as local; beyond it the nearest market is
/// offered instead of saved, so a viewer in an unpublished market is not told
/// their area is a city two hours away.
struct LocalChannelsScreen: View {
    @EnvironmentObject private var model: AppModel
    @StateObject private var locationProvider = LocationProvider()
    @State private var draft = LocalSelection()
    @State private var zipText = ""
    @State private var message: String?

    private var directory: LocalDirectory? { model.library.localDirectory }

    var body: some View {
        Form {
            if let directory {
                locationSection(directory)
                placeSection(directory)
                resultSection(directory)
            } else {
                Section {
                    Text("The local-channel directory is not available yet. Refresh the library in Settings and try again.")
                        .font(.footnote)
                        .foregroundStyle(Theme.muted)
                }
            }
        }
        .scrollContentBackground(.hidden)
        .background(Theme.background.ignoresSafeArea())
        .navigationTitle("Local channels")
        .navigationBarTitleDisplayMode(.inline)
        .onAppear {
            draft = model.selection
            zipText = model.selection.zip
        }
        .onChange(of: locationProvider.coordinate) { _, newValue in
            guard let coordinate = newValue, let directory else { return }
            use(coordinate, directory: directory)
        }
    }

    // MARK: - Sections

    private func locationSection(_ directory: LocalDirectory) -> some View {
        Section {
            Button {
                message = nil
                locationProvider.request()
            } label: {
                Label("Use my location", systemImage: "location")
            }
            if let status = locationProvider.status {
                Text(status)
                    .font(.footnote)
                    .foregroundStyle(Theme.muted)
            }
            if let message {
                Text(message)
                    .font(.footnote)
                    .foregroundStyle(Theme.gold)
            }
        } header: {
            Text("Near me")
        } footer: {
            Text("A fix is compared with the published markets on this iPhone. Nothing about where you are is uploaded, logged or reported.")
        }
    }

    private func placeSection(_ directory: LocalDirectory) -> some View {
        Section {
            Picker("State", selection: Binding(
                get: { draft.state },
                set: { newState in
                    draft.state = newState
                    draft.city = ""
                    draft.zip = ""
                    draft.source = LocalSelection.sourceState
                    apply()
                }
            )) {
                Text("Any").tag("")
                ForEach(directory.states, id: \.code) { state in
                    Text("\(state.name) (\(state.code))").tag(state.code)
                }
            }
            .pickerStyle(.menu)

            Picker("City", selection: Binding(
                get: { draft.city },
                set: { newCity in
                    draft.city = newCity
                    if newCity.isEmpty { return }
                    if let city = directory.cities.first(where: { $0.city == newCity && (draft.state.isEmpty || $0.state == draft.state) }) {
                        draft.state = city.state
                    }
                    draft.zip = ""
                    draft.source = LocalSelection.sourceCity
                    apply()
                }
            )) {
                Text("Any").tag("")
                ForEach(availableCities(directory), id: \.self) { city in
                    Text("\(city.city), \(city.state)").tag(city.city)
                }
            }
            .pickerStyle(.menu)

            HStack {
                TextField("ZIP code", text: $zipText)
                    .keyboardType(.numberPad)
                    .textContentType(.postalCode)
                Button("Use ZIP") {
                    applyZip(directory)
                }
                .disabled(zipText.filter(\.isNumber).count < 3)
            }
        } header: {
            Text("Or a place")
        } footer: {
            Text("A ZIP resolves to the published market nearest it; a state lists every market PremiumTV carries there.")
        }
    }

    private func resultSection(_ directory: LocalDirectory) -> some View {
        Section {
            Text(directory.summary(for: draft))
                .font(.footnote)
                .foregroundStyle(Theme.muted)
            let stations = directory.channels(for: draft, in: model.library.channels)
            if stations.isEmpty {
                Text("No carried station matches this area yet.")
                    .font(.footnote)
                    .foregroundStyle(Theme.dim)
            } else {
                ForEach(stations, id: \.key) { channel in
                    Button {
                        model.play(channel)
                    } label: {
                        HStack(spacing: 12) {
                            ChannelLogo(url: channel.logo, name: channel.name, size: 36)
                            VStack(alignment: .leading, spacing: 2) {
                                Text(channel.name)
                                    .font(.subheadline)
                                    .foregroundStyle(Theme.text)
                                    .lineLimit(1)
                                Text(channel.group)
                                    .font(.caption2)
                                    .foregroundStyle(Theme.dim)
                            }
                            Spacer()
                            Image(systemName: "play.circle.fill")
                                .foregroundStyle(Theme.gold)
                        }
                    }
                    .buttonStyle(.plain)
                }
            }
        } header: {
            Text("Your local stations")
        }
    }

    // MARK: - Actions

    private func availableCities(_ directory: LocalDirectory) -> [LocalCityEntry] {
        if draft.state.isEmpty { return directory.cities }
        return directory.cities.filter { $0.state == draft.state }
    }

    private func apply() {
        draft.country = "US"
        model.setSelection(draft)
    }

    private func applyZip(_ directory: LocalDirectory) {
        let digits = String(zipText.filter(\.isNumber).prefix(5))
        guard digits.count >= 3 else { return }
        zipText = digits
        draft.zip = digits
        draft.city = ""
        draft.state = directory.state(forZip: digits) ?? draft.state
        draft.country = "US"
        draft.source = LocalSelection.sourceZip
        message = directory.market(forZip: digits) == nil
            ? "No published market is within \(Int(localMarketNearKM)) km of that ZIP."
            : nil
        apply()
    }

    /// Turns a fix into a saved area, or explains why it is not saved.
    private func use(_ coordinate: LocationProvider.Coordinate, directory: LocalDirectory) {
        let latitude = coordinate.latitude
        let longitude = coordinate.longitude
        if let near = directory.nearbyMarkets(latitude: latitude, longitude: longitude).first {
            draft.country = "US"
            draft.state = near.market.state
            draft.city = near.market.city
            draft.zip = ""
            draft.source = LocalSelection.sourceLocation
            message = "\(near.market.label) is \(Int(near.distance.rounded())) km away."
            apply()
            return
        }
        if let nearest = directory.nearestMarket(latitude: latitude, longitude: longitude) {
            let km = Int(nearest.distance.rounded())
            message = "The nearest published market is \(nearest.market.label), \(km) km away — not close enough to call local. Pick a state or city instead."
        } else {
            message = "No published market has a position, so a fix cannot be resolved."
        }
        locationProvider.clearStatus()
    }
}

/// The one place the app asks for a location fix.
///
/// A fix only ever narrows a market; declining the prompt is a supported answer
/// and the screen says so instead of showing an empty list.
/// Not `@MainActor`: `CLLocationManager` delivers its delegate calls on the run
/// loop the manager was created on, which is the main one, and an isolated
/// initializer could not override `NSObject.init()`.
final class LocationProvider: NSObject, ObservableObject, CLLocationManagerDelegate {
    /// A fix, in the only two numbers this app uses. Its own tiny type because
    /// `onChange` needs an `Equatable` value and `CLLocation` is not one.
    struct Coordinate: Equatable {
        let latitude: Double
        let longitude: Double
    }

    @Published private(set) var coordinate: Coordinate?
    @Published private(set) var status: String?

    private let manager = CLLocationManager()

    override init() {
        super.init()
        manager.delegate = self
        manager.desiredAccuracy = kCLLocationAccuracyThreeKilometers
    }

    func request() {
        switch manager.authorizationStatus {
        case .notDetermined:
            manager.requestWhenInUseAuthorization()
        case .authorizedAlways, .authorizedWhenInUse:
            status = "Getting a fix…"
            manager.requestLocation()
        case .denied, .restricted:
            status = "Location access is off for PremiumTV. Pick a state, city or ZIP instead."
        @unknown default:
            status = nil
        }
    }

    func clearStatus() {
        status = nil
    }

    func locationManagerDidChangeAuthorization(_ manager: CLLocationManager) {
        switch manager.authorizationStatus {
        case .authorizedAlways, .authorizedWhenInUse:
            status = "Getting a fix…"
            manager.requestLocation()
        case .denied, .restricted:
            status = "Location access is off for PremiumTV. Pick a state, city or ZIP instead."
        default:
            break
        }
    }

    func locationManager(_ manager: CLLocationManager, didUpdateLocations locations: [CLLocation]) {
        guard let fix = locations.last else { return }
        status = nil
        coordinate = Coordinate(
            latitude: fix.coordinate.latitude,
            longitude: fix.coordinate.longitude
        )
    }

    func locationManager(_ manager: CLLocationManager, didFailWithError error: Error) {
        status = "Could not get a location fix. Pick a state, city or ZIP instead."
    }
}
