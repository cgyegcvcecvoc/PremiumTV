# Security policy

## Reporting a vulnerability

Please do not open a public issue for a security problem.

Use GitHub's private reporting: **Security** tab → **Report a vulnerability**.
Include the affected path, what an attacker could do, and the smallest steps to
reproduce it. If that option is not shown, open an issue that says only "I have
a security report, please open a private channel", with no details, and the
maintainer will reply.

Expect an acknowledgement within a few days. This is a volunteer project, so
please allow reasonable time before disclosing publicly.

## Scope

In scope:

- `relay/`: SSRF, allowlist bypass, DNS rebinding, resource exhaustion
- `report/`: token exposure, issue spam, payload injection into issue bodies
- `web/`: XSS via channel names or guide data, cache poisoning
- `macos/app/` and `android/`: update-chain integrity, local proxy abuse, path traversal
- `.github/workflows/`: anything that could leak a secret or let a fork push

Out of scope:

- A stream in the playlist being offline, geo-blocked or low quality. That is
  content, not security. Use the player's **Report problem** button.
- Provider-side CORS, DRM or authentication behaviour.

## Known limits

- The Android signing key in `android/keystore/` is public by design. See
  `android/keystore/README.md` for what that means for update trust.
- Release checksums come from the same GitHub release as the installer. They
  detect corruption, not a tampered release.

## Secrets

The report worker's `GITHUB_TOKEN` lives only in the Sites secret store. It is
never committed, never sent to a client, and never written into an issue. If you
believe it has leaked, rotate it there first, then report.
