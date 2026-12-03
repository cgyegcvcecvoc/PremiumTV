package com.premiumtv.app.ui

import com.premiumtv.app.data.Channel

/**
 * Library-wide channel search, indexed once per library load (1.1.35).
 *
 * The browser used to fold the name, group and country of every channel to
 * lower case inside the filter itself, so every keystroke on the search field
 * allocated three lower-case strings per channel — on a TV stick, sixteen
 * thousand short strings per letter, on the same thread that has to repaint
 * the grid. Folding the same text once, when the library arrives, leaves the
 * keystroke with a substring test per channel and nothing else.
 *
 * The three fields are joined with a newline, never a space: a query can then
 * match inside one field but can never be assembled out of the end of one and
 * the start of the next ("us news" must not match country `US` plus a group
 * beginning with `News`).
 */
internal class LibrarySearchIndex(channels: List<Channel>) {

    /** Channel and its lower-cased, searchable text, in playlist order. */
    private val entries: List<Pair<Channel, String>> = channels.map { channel ->
        channel to searchableText(channel)
    }

    /** Matches in playlist order; an empty query matches nothing. */
    fun matches(query: String): List<Channel> {
        val trimmed = query.trim()
        if (trimmed.isEmpty()) return emptyList()
        val needle = trimmed.lowercase()
        return entries.mapNotNull { (channel, text) ->
            if (needle in text || channel.chno == trimmed) channel else null
        }
    }
}

/** The text one channel is searched by: name, category and country. */
internal fun searchableText(channel: Channel): String =
    listOf(channel.name, channel.group, channel.country).joinToString("\n").lowercase()
