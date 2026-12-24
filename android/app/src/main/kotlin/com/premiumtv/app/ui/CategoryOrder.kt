package com.premiumtv.app.ui

import com.premiumtv.app.data.CategoryGroup
import com.premiumtv.app.data.Channel

/*
 * Category order and backup folding (1.1.43), the JVM-testable twin of
 * `category-order.js` in the macOS renderer (copied into the web player).
 *
 * Two rules:
 *
 *  - The sidebar is "All channels" first, "Recently watched" pinned second,
 *    then every other category A-Z, compared case-insensitively.
 *  - A "<Category> Backups" playlist is not a category of its own. Its feeds
 *    are the backup servers of the channels in "<Category>", so the group is
 *    folded away and its channels never appear as rows of their own.
 */

private val BACKUP_GROUP = Regex("""^(.+?)\s+Backups$""", RegexOption.IGNORE_CASE)
private val BACKUP_MARKER = Regex("""\(\s*[Bb]ackup(?:\s+\d{1,2})?\s*\)""")

/** True for a "<Category> Backups" group name. */
internal fun isBackupGroup(name: String): Boolean = BACKUP_GROUP.matches(name.trim())

/** "Sports Backups" -> "Sports"; any other name is returned unchanged. */
internal fun parentCategory(name: String): String =
    BACKUP_GROUP.find(name.trim())?.groupValues?.get(1)?.trim() ?: name.trim()

/** True when one entry is a backup feed: a Backups group, or a "(Backup N)" name. */
internal fun isBackupChannel(channel: Channel): Boolean =
    isBackupGroup(channel.group) || BACKUP_MARKER.containsMatchIn(channel.name)

/** The browsable channels: every primary, no backup-only rows. */
internal fun primaryChannels(channels: List<Channel>): List<Channel> =
    channels.filter { !isBackupChannel(it) }

/** Groups without the folded backups, A-Z case-insensitively. */
internal fun sidebarGroups(groups: List<CategoryGroup>): List<CategoryGroup> =
    groups
        .filter { !isBackupGroup(it.name) }
        .sortedWith(compareBy({ it.name.lowercase() }, { it.name }))

/** The small player indicator: "Server 1/2", or "" for a single feed. */
internal fun serverLabel(index: Int, count: Int): String {
    if (count < 2) return ""
    val at = index.coerceIn(0, count - 1)
    return "Server ${at + 1}/$count"
}
