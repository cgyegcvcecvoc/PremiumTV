package com.premiumtv.app.ui

import com.premiumtv.app.data.Channel

/**
 * Where CH+ / CH- lands in the list the viewer was browsing (1.1.30).
 *
 * The full-screen player used to be a dead end: a remote's channel keys did
 * nothing, so changing channel meant leaving the picture, finding a card and
 * pressing OK. [channels] is the list the viewer was looking at when they
 * opened the channel - a category, a shelf or a search result - so the keys
 * move through that list in the order it is shown, not through the whole
 * library behind it.
 *
 * The walk wraps at both ends, like the manual server hop: on the last channel
 * CH+ goes back to the first. Entries that point at the current feed are
 * skipped, so a channel published twice does not make the key look dead.
 *
 * Returns null when there is nowhere to go (fewer than two entries, a current
 * URL that is not in the list, or a no-op delta), and the caller then leaves
 * the key alone.
 */
internal fun channelSurfTarget(
    channels: List<Channel>,
    currentUrl: String,
    delta: Int,
): Channel? {
    if (delta == 0 || channels.size < 2) return null
    val index = channels.indexOfFirst { it.url == currentUrl }
    if (index < 0) return null
    val step = if (delta > 0) 1 else -1
    var next = index
    repeat(channels.size) {
        next = Math.floorMod(next + step, channels.size)
        if (channels[next].url != currentUrl) return channels[next]
    }
    return null
}
