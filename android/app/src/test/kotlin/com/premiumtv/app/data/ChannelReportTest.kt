package com.premiumtv.app.data

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/** The report payload names the channel, the feed and what the player saw. */
class ChannelReportTest {

    @Test
    fun `a report payload carries the same fields as the other apps`() {
        val body = ChannelReport.payload(
            channelName = "Big Ten Network",
            group = "Sports",
            streamUrl = "http://example.test/live/index.m3u8?token=abc",
            serverIndex = 1,
            serverCount = 3,
            error = "Stopped after ten minutes",
            appVersion = "PremiumTV Android 1.1.28",
            platform = "Android 14",
            faultKind = "stall",
            playedSeconds = 640,
            stallCount = 2,
            recoveryPath = "direct+retry",
        )
        assertTrue(body.startsWith("{"))
        assertTrue(body.contains("\"channel\":\"Big Ten Network\""))
        assertTrue(body.contains("\"url\":\"http://example.test/live/index.m3u8?token=abc\""))
        assertTrue(body.contains("\"serverIndex\":1"))
        assertTrue(body.contains("\"serverCount\":3"))
        assertTrue(body.contains("Stopped after ten minutes"))
        assertTrue(body.contains("\"faultKind\":\"stall\""))
        assertTrue(body.contains("\"playedSeconds\":640"))
        assertTrue(body.contains("\"stallCount\":2"))
        assertTrue(body.contains("\"recoveryPath\":\"direct+retry\""))
    }

    @Test
    fun `structured playback context is bounded`() {
        val body = ChannelReport.payload(
            channelName = "News",
            faultKind = "f".repeat(40),
            playedSeconds = -5,
            stallCount = 50_000,
            recoveryPath = "r".repeat(400),
        )
        assertTrue(body.contains("\"faultKind\":\"" + "f".repeat(23) + "…\""))
        assertTrue(body.contains("\"playedSeconds\":0"))
        assertTrue(body.contains("\"stallCount\":9999"))
        assertTrue(body.length < 7000)
    }

    @Test
    fun `a report payload bounds fields and strips control characters`() {
        val body = ChannelReport.payload(
            channelName = "News\u0007 Channel",
            group = "x".repeat(200),
            streamUrl = "https://example.test/" + "a".repeat(5000),
            error = "bad\u0000news",
        )
        assertTrue(body.length < 7000)
        assertTrue(!body.contains("\u0000"))
        assertTrue(!body.contains("\u0007"))
    }

    @Test
    fun `the service answer becomes one short line`() {
        assertEquals(
            ChannelReport.ReportResult("created", "Report sent — thank you."),
            ChannelReport.parseResult(200, "{\"ok\":true,\"status\":\"created\"}"),
        )
        assertEquals(
            ChannelReport.ReportResult("duplicate", "Already reported; your sighting was added."),
            ChannelReport.parseResult(200, "{\"status\":\"duplicate\"}"),
        )
        assertEquals(
            ChannelReport.ReportResult("resolved", "This one is already fixed."),
            ChannelReport.parseResult(200, "{\"status\":\"resolved\"}"),
        )
        assertTrue(ChannelReport.parseResult(503, "{}").message.contains("not set up"))
        assertTrue(ChannelReport.parseResult(429, "{}").message.contains("Too many"))
        assertTrue(ChannelReport.parseResult(500, "{}").message.contains("Could not send"))
    }
}
