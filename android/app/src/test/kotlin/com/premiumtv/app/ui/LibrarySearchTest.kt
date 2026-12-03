package com.premiumtv.app.ui

import com.premiumtv.app.data.Channel
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Library-wide search (1.1.35): the index must answer exactly what the old
 * per-keystroke filter answered, in the same playlist order.
 */
class LibrarySearchTest {

    private fun channel(
        name: String,
        group: String = "Group",
        country: String = "US",
        chno: String = "",
    ) = Channel(
        id = "id.$name",
        name = name,
        logo = "",
        group = group,
        country = country,
        chno = chno,
        url = "https://stream/$name",
        userAgent = "",
        referrer = "",
        origin = "",
    )

    private val channels = listOf(
        channel("ESPN", group = "Sports"),
        channel("Sky Sports News", group = "Sports", country = "UK", chno = "12"),
        channel("CNN", group = "News", chno = "21"),
        channel("Cinemax", group = "Movies", chno = "8"),
    )

    private fun names(query: String) = LibrarySearchIndex(channels).matches(query).map { it.name }

    @Test fun `matches a name, a category and a country`() {
        assertEquals(listOf("ESPN", "Sky Sports News"), names("sport"))
        assertEquals(listOf("Cinemax"), names("movies"))
        assertEquals(listOf("Sky Sports News"), names("uk"))
    }

    @Test fun `is case insensitive and ignores surrounding space`() {
        assertEquals(listOf("ESPN"), names("  espn  "))
        assertEquals(names("cnn"), names("CNN"))
    }

    @Test fun `matches an exact channel number, not a partial one`() {
        assertEquals(listOf("Cinemax"), names("8"))
        assertEquals(emptyList<String>(), names("1"))
    }

    @Test fun `keeps playlist order`() {
        // Deliberately not alphabetical: the answer is the playlist's order.
        val ordered = listOf(
            channel("Zeta Sports"),
            channel("Alpha Sports"),
            channel("Mid Sports"),
        )
        assertEquals(
            listOf("Zeta Sports", "Alpha Sports", "Mid Sports"),
            LibrarySearchIndex(ordered).matches("sports").map { it.name },
        )
    }

    @Test fun `an empty or blank query matches nothing`() {
        val index = LibrarySearchIndex(channels)
        assertEquals(emptyList<Channel>(), index.matches(""))
        assertEquals(emptyList<Channel>(), index.matches("   "))
    }

    @Test fun `a query can never span two fields`() {
        // "us" is the country and "news" the category, but never one contiguous
        // run of text: the fields are joined with a newline, not a space.
        val split = listOf(channel("Mid", group = "News", country = "US"))
        assertTrue(LibrarySearchIndex(split).matches("us news").isEmpty())
        assertTrue(LibrarySearchIndex(split).matches("usnews").isEmpty())
        assertEquals(listOf("Mid"), LibrarySearchIndex(split).matches("us").map { it.name })
    }
}
