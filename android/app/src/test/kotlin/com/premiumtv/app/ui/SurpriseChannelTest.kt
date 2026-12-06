package com.premiumtv.app.ui

import com.premiumtv.app.data.Channel
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Surprise me (1.1.37): a random channel from the shelf on screen that is a
 * real channel, not a spare feed, and not the one already playing.
 */
class SurpriseChannelTest {

    private fun channel(name: String, url: String = "https://stream/$name") = Channel(
        id = "id.$name",
        name = name,
        logo = "",
        group = "Entertainment",
        country = "US",
        chno = "",
        url = url,
        userAgent = "",
        referrer = "",
        origin = "",
    )

    private val shelf = listOf(
        channel("NFL Network"),
        channel("ESPN"),
        channel("ESPN (Backup 1)"),
    )

    @Test
    fun `the pick follows the supplied random index`() {
        assertEquals("NFL Network", surpriseChannel(shelf, random = { 0 })?.name)
        assertEquals("ESPN", surpriseChannel(shelf, random = { 1 })?.name)
    }

    @Test
    fun `a spare feed is never the surprise`() {
        assertEquals("ESPN", surpriseChannel(shelf, random = { 1 })?.name)
        assertTrue(isBackupFeed(channel("ESPN (Backup 2)")))
        assertFalse(isBackupFeed(channel("ESPN")))
        assertNull(
            surpriseChannel(
                listOf(channel("ESPN"), channel("ESPN (Backup 1)")),
                currentUrl = "https://stream/ESPN",
                random = { 0 },
            ),
        )
    }

    @Test
    fun `the channel already playing is skipped`() {
        assertEquals(
            "ESPN",
            surpriseChannel(shelf, currentUrl = "https://stream/NFL Network", random = { 0 })?.name,
        )
    }

    @Test
    fun `an empty shelf or one with no playable link has nothing to offer`() {
        assertNull(surpriseChannel(emptyList(), random = { 0 }))
        assertNull(surpriseChannel(listOf(channel("Broken", url = "")), random = { 0 }))
    }
}
