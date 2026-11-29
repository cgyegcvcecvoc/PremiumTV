/**
 * Reports a channel or server that will not play.
 *
 * The app sends the report to the PremiumTV report service, which files the
 * GitHub issue with the repository's own token. A viewer never signs in to
 * GitHub, never leaves the player, and never presses Submit. The service
 * deduplicates by channel and feed, so a repeated report adds a sighting to
 * the one open issue; after the fix closes it, the same feed is not filed
 * again.
 *
 * `issueUrl()` is kept as a fallback builder (and for tests): it produces the
 * old prefilled GitHub form from the same fields. It is no longer the button's
 * action.
 *
 * The same helper is used by the macOS app and the web player; Android builds
 * the same payload from ChannelReport.kt.
 */
(function (root) {
  'use strict';

  const REPORT_ENDPOINT = 'https://premiumtv-reports-ceecjc.freebuff.site/report';
  const ISSUE_URL = 'https://github.com/cgyegcvcecvoc/PremiumTV/issues/new';
  const MAX_BODY = 4200;
  const MAX_URL = 1200;
  const MAX_CHANNEL = 120;
  const MAX_GROUP = 80;
  const MAX_ERROR = 1000;

  function text(value, limit) {
    const cleaned = String(value == null ? '' : value)
      .replace(/\r\n?/g, '\n')
      // A pasted provider error can carry control characters; keep the report
      // readable and never let one break the issue form.
      .replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/g, '')
      .trim();
    return cleaned.length > limit ? cleaned.slice(0, Math.max(0, limit - 1)) + '…' : cleaned;
  }

  function serverPosition(index, count) {
    const number = Number(index);
    const total = Number(count);
    if (!Number.isFinite(number) || !Number.isFinite(total) || total < 1) return 'unknown';
    const current = Math.min(Math.max(0, Math.floor(number)), total - 1) + 1;
    return `${current} of ${total}`;
  }

  /** The JSON body the report service expects. */
  function payload(info) {
    const details = info && typeof info === 'object' ? info : {};
    return {
      channel: text(details.channel || details.name, MAX_CHANNEL),
      group: text(details.group, MAX_GROUP),
      url: text(details.url, MAX_URL),
      error: text(details.error, MAX_ERROR),
      appVersion: text(details.appVersion, 100),
      platform: text(details.platform, 250),
      serverIndex: Number(details.serverIndex) || 0,
      serverCount: Number(details.serverCount) || 1,
    };
  }

  /**
   * Send the report. Resolves with the service's answer (`created`,
   * `duplicate` or `resolved`) and rejects when the report could not be sent.
   */
  async function submit(info, options) {
    const body = payload(info);
    if (!body.channel) throw new Error('A channel name is required.');
    const settings = options && typeof options === 'object' ? options : {};
    const endpoint = settings.endpoint || REPORT_ENDPOINT;
    const fetchImpl = settings.fetch || root.fetch;
    if (typeof fetchImpl !== 'function') throw new Error('This build cannot send reports.');
    const response = await fetchImpl(endpoint, {
      method: 'POST',
      mode: 'cors',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify(body),
    });
    const data = await response.json().catch(() => null);
    if (!response.ok || !data || data.ok !== true) {
      const message = (data && data.error) || `The report service answered ${response.status}.`;
      const error = new Error(message);
      error.status = response.status;
      throw error;
    }
    return data;
  }

  /** One short line the player can put on the report button. */
  function statusMessage(result) {
    const status = result && result.status;
    if (status === 'created') return 'Report sent — thank you.';
    if (status === 'duplicate') return 'Already reported; your sighting was added.';
    if (status === 'resolved') return 'This one is already fixed.';
    return 'Report sent.';
  }

  function failureMessage(error) {
    const message = String((error && error.message) || '');
    if (/not configured|GITHUB_TOKEN/i.test(message)) return 'Reporting is not set up yet.';
    if (/too many/i.test(message)) return 'Too many reports — try again later.';
    return 'Could not send the report. Check your connection.';
  }

  /**
   * Build the old prefilled issue URL.
   *
   * `channel` and `url` are the only required fields; everything else is
   * optional so a caller with less context still produces a useful form.
   */
  function issueUrl(info) {
    const details = info && typeof info === 'object' ? info : {};
    const channel = text(details.channel || details.name, 90) || 'Unknown channel';
    const group = text(details.group, 60);
    const stream = text(details.url, MAX_URL);
    const error = text(details.error, 900);
    const version = text(details.appVersion, 90) || 'unknown build';
    const platform = text(details.platform, 220) || 'unknown platform';
    const server = serverPosition(details.serverIndex, details.serverCount);
    const title = `[Channel report] ${channel} — server ${server} will not play`;

    const lines = [
      '### Channel report',
      '',
      `**Channel:** ${channel}`,
      ...(group ? [`**Category:** ${group}`] : []),
      `**Server:** ${server}`,
      ...(stream ? [`**Stream:** ${stream}`] : []),
      '',
      '**What the player reported:**',
      '',
      '> ' + (error || 'The feed did not play.').replace(/\n/g, '\n> '),
      '',
      '**App:** ' + version,
      '**Platform:** ' + platform,
      '**Reported:** ' + new Date().toISOString(),
      '',
      '_Opened from PremiumTV._',
    ];

    let body = lines.join('\n');
    if (body.length > MAX_BODY) body = body.slice(0, MAX_BODY - 40) + '\n\n_Report shortened._';
    return `${ISSUE_URL}?title=${encodeURIComponent(title)}&body=${encodeURIComponent(body)}`;
  }

  const api = {
    REPORT_ENDPOINT,
    ISSUE_URL,
    issueUrl,
    payload,
    submit,
    statusMessage,
    failureMessage,
    serverPosition,
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.PremiumReport = api;
})(typeof window !== 'undefined' ? window : globalThis);
