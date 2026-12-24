'use strict';

/**
 * Category order and backup folding (1.1.43), shared by the macOS and web
 * clients. `web/tools/build.py` copies this file into the web player
 * unchanged, and Android's `ui/CategoryOrder.kt` is the same rule.
 *
 * Two rules live here:
 *
 *  - The sidebar is "All Channels" first, "Recently Watched" pinned second,
 *    then every other category A-Z, compared case-insensitively.
 *  - A "<Category> Backups" playlist is not a category of its own. Its feeds
 *    are the backup servers of the channels in "<Category>", so the group is
 *    folded away and its channels never appear as their own rows.
 */
(function (root) {
  const BACKUP_GROUP = /^(.+?)\s+Backups$/i;
  const BACKUP_MARKER = /\(\s*[Bb]ackup(?:\s+\d{1,2})?\s*\)/;

  function text(value) {
    return String(value == null ? '' : value).trim();
  }

  /** True for a "<Category> Backups" group name. */
  function isBackupGroup(name) {
    return BACKUP_GROUP.test(text(name));
  }

  /** "Sports Backups" -> "Sports"; any other name is returned unchanged. */
  function parentCategory(name) {
    const match = BACKUP_GROUP.exec(text(name));
    return match ? match[1].trim() : text(name);
  }

  /**
   * True when one entry is a backup feed: it sits in a "<Category> Backups"
   * group, or the scrapers marked it "(Backup 1)" / "(Backup 2)" in its name.
   */
  function isBackupChannel(channel) {
    if (!channel) return false;
    return isBackupGroup(channel.group) || BACKUP_MARKER.test(text(channel.name));
  }

  /** The browsable channels: every primary, no backup-only rows. */
  function primaryChannels(channels) {
    return (channels || []).filter((channel) => !isBackupChannel(channel));
  }

  const byName = (a, b) =>
    text(a.name).localeCompare(text(b.name), undefined, { sensitivity: 'base' }) ||
    text(a.name).localeCompare(text(b.name));

  /** Groups without the folded backups, A-Z case-insensitively. */
  function sidebarGroups(groups) {
    return (groups || [])
      .filter((group) => !isBackupGroup(group && group.name))
      .slice()
      .sort(byName);
  }

  /** The small player indicator: "Server 1/2", or "" for a single feed. */
  function serverLabel(index, count) {
    const total = Number(count) || 0;
    if (total < 2) return '';
    const at = Math.min(Math.max(Number(index) || 0, 0), total - 1);
    return 'Server ' + (at + 1) + '/' + total;
  }

  const api = {
    isBackupGroup,
    parentCategory,
    isBackupChannel,
    primaryChannels,
    sidebarGroups,
    serverLabel,
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.PremiumCategories = api;
})(typeof window !== 'undefined' ? window : globalThis);
