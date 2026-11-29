package com.premiumtv.app.ui

import com.premiumtv.app.data.Channel
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Assert.assertSame
import org.junit.Test

/** CH+ / CH- inside the full-screen player (1.1.30). */
class ChannelSurfingTest {

    private fun channel(name: String, url: String = "https://stream/$name") = Channel(
        id = "id.$name",
        name = name,
        logo = "",
        group = "Group",
        country = "US",
        chno = "",
        url = url,
        userAgent = "",
        referrer = "",
        origin = "",
    )

    private val one = channel("One")
    private val two = channel("Two")
    private val three = channel("Three")

    @Test
    fun `CH plus and CH minus move to the neighbouring channels`() {
        val list = listOf(one, two, three)
        assertSame(two, channelSurfTarget(list, one.url, 1))
        assertSame(three, channelSurfTarget(list, two.url, 1))
        assertSame(two, channelSurfTarget(list, three.url, -1))
        assertSame(one, channelSurfTarget(list, two.url, -1))
    }

    @Test
    fun `the walk wraps at both ends so neither key goes dead`() {
        val list = listOf(one, two, three)
        assertSame(one, channelSurfTarget(list, three.url, 1))
        assertSame(three, channelSurfTarget(list, one.url, -1))
    }

    @Test
    fun `a channel published twice is skipped instead of stalling the key`() {
        val duplicate = channel("Two again", two.url)
        val list = listOf(one, two, duplicate, three)
        assertSame(three, channelSurfTarget(list, two.url, 1))
    }

    @Test
    fun `nothing to move to returns null and leaves the key alone`() {
        assertNull(channelSurfTarget(emptyList(), one.url, 1))
        assertNull(channelSurfTarget(listOf(one), one.url, 1))
        assertNull(channelSurfTarget(listOf(one, two), one.url, 0))
    }

    @Test
    fun `a current url outside the browsed list has no neighbour`() {
        assertNull(channelSurfTarget(listOf(one, two), three.url, 1))
    }

    @Test
    fun `the list order is followed, not the library order`() {
        // The viewer opened Three from a shelf ordered Three, One, Two.
        val shelf = listOf(three, one, two)
        assertEquals(two, channelSurfTarget(shelf, one.url, 1))
        assertEquals(three, channelSurfTarget(shelf, one.url, -1))
    }
}
