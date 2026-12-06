'use strict';

/**
 * Surprise me (1.1.37).
 *
 * One channel from the list the viewer is looking at, chosen at random. Pure
 * list logic, kept in its own file (like personal.js and live-events.js) so it
 * can be unit tested in a VM without the renderer.
 *
 * Two rules make the surprise a channel that actually plays:
 *  - a spare feed ("X (Backup 1)") is never picked while its primary is on the
 *    shelf, so the viewer is not shown a failover as if it were a new channel;
 *  - the channel already playing is never picked, so pressing the button always
 *    changes what is on screen. A shelf with nothing else left returns null and
 *    the caller says so.
 */
window.PremiumSurprise = (function () {
  const BACKUP_FEED = /\(Backup \d+\)\s*$/i;

  function nameOf(channel) {
    return channel ? String(channel.name || '') : '';
  }

  function isBackupFeed(channel) {
    return BACKUP_FEED.test(nameOf(channel));
  }

  function pick(channels, currentUrl, random) {
    const roll = typeof random === 'function' ? random : Math.random;
    const pool = (Array.isArray(channels) ? channels : []).filter(
      (channel) =>
        channel &&
        typeof channel.url === 'string' &&
        channel.url &&
        !isBackupFeed(channel) &&
        (!currentUrl || channel.url !== currentUrl),
    );
    if (!pool.length) return null;
    const index = Math.floor(roll() * pool.length);
    return pool[Math.min(Math.max(index, 0), pool.length - 1)];
  }

  return { BACKUP_FEED, isBackupFeed, pick };
})();
