import SwiftUI

/// TV guide: the next eight hours, channel by channel, as the Android app's
/// cable grid lays them out — with the half hour the viewer is in on the left.
///
/// Only what the guide actually lists is here. Ten thousand listings for
/// channels PremiumTV does not carry were dropped while the XML was still
/// arriving, which is why the screen opens quickly after a load.
struct GuideScreen: View {
    @EnvironmentObject private var model: AppModel

    var body: some View {
        NavigationStack {
            Group {
                if model.guideRows.isEmpty {
                    ScrollView {
                        EmptyStateView(
                            title: "No listings in this window",
                            message: model.library.guideWarning
                                ?? "The guide has nothing listed for these channels in the next eight hours. Channels still play."
                        )
                    }
                } else {
                    grid
                }
            }
            .background(Theme.background.ignoresSafeArea())
            .navigationTitle("TV guide")
            .navigationBarTitleDisplayMode(.inline)
        }
    }

    private var grid: some View {
        ScrollView {
            LazyVStack(spacing: 0, pinnedViews: [.sectionHeaders]) {
                Section {
                    ForEach(model.guideRows) { row in
                        GuideChannelRow(row: row, now: model.now) {
                            model.play(row.channel)
                        }
                        Divider().overlay(Theme.border)
                    }
                } header: {
                    timelineHeader
                }
            }
        }
    }

    private var timelineHeader: some View {
        VStack(alignment: .leading, spacing: 2) {
            let start = Date(timeIntervalSince1970: TimeInterval(GuideModel.windowStart(now: model.now)))
            let end = Date(timeIntervalSince1970: TimeInterval(GuideModel.windowStart(now: model.now) + GuideModel.windowSeconds))
            Text("\(TimeText.clock(start)) – \(TimeText.clock(end)) · times shown in your locale")
                .font(.caption2)
                .foregroundStyle(Theme.muted)
            Text("\(model.guideRows.count) channels listed")
                .font(.caption2)
                .foregroundStyle(Theme.dim)
        }
        .frame(maxWidth: .infinity, alignment: .leading)
        .padding(.horizontal, 16)
        .padding(.vertical, 8)
        .background(Theme.surface)
        .overlay(alignment: .bottom) {
            Rectangle().fill(Theme.border).frame(height: 1)
        }
    }
}

struct GuideChannelRow: View {
    let row: GuideRow
    let now: Date
    let action: () -> Void

    var body: some View {
        HStack(alignment: .top, spacing: 10) {
            Button(action: action) {
                VStack(alignment: .leading, spacing: 4) {
                    Text(row.channel.name)
                        .font(.caption)
                        .fontWeight(.medium)
                        .foregroundStyle(Theme.text)
                        .lineLimit(2)
                        .multilineTextAlignment(.leading)
                    if !row.channel.chno.isEmpty {
                        Text("CH \(row.channel.chno)")
                            .font(.caption2)
                            .foregroundStyle(Theme.dim)
                    }
                }
                .frame(width: 104, alignment: .leading)
                .contentShape(Rectangle())
            }
            .buttonStyle(.plain)

            ScrollView(.horizontal, showsIndicators: false) {
                HStack(spacing: 6) {
                    ForEach(row.programmes, id: \.start) { programme in
                        ProgrammeChip(programme: programme, isOn: programme.isOn(at: now))
                    }
                }
            }
        }
        .padding(.horizontal, 12)
        .padding(.vertical, 8)
    }
}

struct ProgrammeChip: View {
    let programme: Programme
    let isOn: Bool

    var body: some View {
        VStack(alignment: .leading, spacing: 3) {
            Text(programme.title)
                .font(.caption)
                .fontWeight(isOn ? .semibold : .regular)
                .foregroundStyle(isOn ? Theme.background : Theme.text)
                .lineLimit(1)
            Text(TimeText.range(from: programme.startDate, to: programme.endDate))
                .font(.caption2)
                .foregroundStyle(isOn ? Theme.background.opacity(0.7) : Theme.dim)
                .lineLimit(1)
        }
        .padding(.horizontal, 10)
        .padding(.vertical, 7)
        .frame(width: 170, alignment: .leading)
        .background(
            RoundedRectangle(cornerRadius: 8, style: .continuous)
                .fill(isOn ? Theme.gold : Theme.surface)
        )
        .overlay(
            RoundedRectangle(cornerRadius: 8, style: .continuous)
                .stroke(isOn ? Theme.gold : Theme.border, lineWidth: 1)
        )
    }
}
