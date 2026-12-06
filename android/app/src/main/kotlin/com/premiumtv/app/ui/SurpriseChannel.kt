package com.premiumtv.app.ui

import com.premiumtv.app.data.Channel
import kotlin.random.Random

/**
 * Surprise me (1.1.37).
 *
 * One channel from the list the viewer is looking at, chosen at random, so a
 * library of four thousand channels has a way in that does not start with
 * scrolling. Two rules make the surprise a channel that actually plays:
 *
 *  - a spare feed ("X (Backup 1)") is never picked, because a failover shown as
 *    a new channel is not a surprise;
 *  - the channel already playing is skipped, so the button always changes what
 *    is on screen. A shelf with nothing else left returns null and the caller
 *    says so instead of reopening the same stream.
 *
 * [random] returns an index below its argument, which the JVM test supplies to
 * make the pick deterministic.
 */
private val BACKUP_FEED = Regex("""\(Backup \d+\)\s*$""")

/** True when the published name marks a spare link rather than a channel. */
internal fun isBackupFeed(channel: Channel): Boolean =
    BACKUP_FEED.containsMatchIn(channel.name)

internal fun surpriseChannel(
    channels: List<Channel>,
    currentUrl: String = "",
    random: (Int) -> Int = { Random.nextInt(it) },
): Channel? {
    val pool = channels.filter { channel ->
        channel.url.isNotBlank() &&
            !isBackupFeed(channel) &&
            (currentUrl.isBlank() || channel.url != currentUrl)
    }
    if (pool.isEmpty()) return null
    return pool[random(pool.size).coerceIn(0, pool.lastIndex)]
}
