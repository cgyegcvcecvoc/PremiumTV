# PremiumTV design tokens

One palette, two frontends. `design/tokens.css` is the only place a color,
radius, spacing step, shadow, or type size is defined. The web player and the
desktop (macOS/Linux) renderer both load that file:

| Consumer | How it gets the file |
|---|---|
| Web player | `web/src/index.html` links `tokens.css`; `web/tools/build.py` copies `design/tokens.css` into the build; `web/src/sw.js` precaches it |
| Desktop renderer | `macos/app/src/renderer/index.html` links `tokens.css`; `macos/app/tools/copy_assets.js` copies it beside `app.css` at build time (gitignored, like `vendor/`) |

## The rules

1. **Never hardcode a color.** Use `var(--pt-…)` with a token from the table
   below. If you need a color that is not here, add it to `design/tokens.css`
   *and* to this table in the same change — never inline a hex value into a
   stylesheet.
2. **Both frontends alias their legacy names.** `web/src/style.css` and
   `macos/app/src/renderer/app.css` each keep their old variable names
   (`--bg`, `--gold`, …) but define them as `var(--pt-…)` so existing rules
   keep working while the value comes from the one file. New rules should use
   the `--pt-` names directly.
3. **Spacing and type come from the scale.** `--pt-space-1…6` (4px base) and
   `--pt-text-xs…xl`. Do not invent `13px` margins or `12.5px` labels; pick
   the nearest step.
4. **Layout widths are not tokens.** Sidebar/nav widths and grid tracks stay
   local to each app — they are geometry, not palette. The navigation rail's
   *background* is not geometry: both frontends paint it with `--pt-nav`.
5. **Status colors are semantic.** `--pt-live` is on-air, `--pt-ok` is
   confirmed working, `--pt-offline` is dead/error. Do not reuse one for
   another to "make it pop".

### Status vocabulary

Every dot, pill and badge that reports a feed's state reads from this list —
no bespoke reds, golds or greys in either sheet:

| state | token |
|---|---|
| on air now | `--pt-live` (a glow may derive from it with `color-mix`) |
| scheduled / upcoming | `--pt-blue` |
| checking / needs attention | `--pt-gold`, or `--pt-gold-deep` as a fill |
| idle, silent, unlisted | `--pt-text-muted`, or `--pt-surface-raised` as a fill |
| halo around a live dot | `--pt-gold-glow` |

## Token reference

| Token | Value | Use it for |
|---|---|---|
| `--pt-bg` | `#141619` | Page/app background |
| `--pt-nav` | `#17191c` | Side navigation rail (both frontends) |
| `--pt-surface` | `#1c1f23` | Cards, panels, inputs |
| `--pt-surface-raised` | `#24282d` | Hover/raised surfaces, chips |
| `--pt-border` | `#32363c` | Borders, dividers, input outlines |
| `--pt-text` | `#f4f2ed` | Primary text |
| `--pt-text-muted` | `#a4a8af` | Secondary text, counts, hints |
| `--pt-text-dim` | `#858a92` | Eyebrows, footnotes — quietest text |
| `--pt-gold` | `#edc66d` | Brand accent: focus rings, active nav, primary buttons |
| `--pt-gold-deep` | `#a97b16` | Dark gold for text on light gold |
| `--pt-gold-soft` | `#332d21` | Tinted gold background (selected nav) |
| `--pt-on-gold` | `#141619` | Label or icon on a gold fill (primary button, brand plaque) |
| `--pt-gold-glow` | `rgba(237, 198, 109, 0.16)` | Halo around a live status dot |
| `--pt-paper` | `#f7efdc` | Warm paper accent (desktop playbill details) |
| `--pt-blue` | `#4f8cff` | Info accent (search focus, links that are not gold) |
| `--pt-media-bg` | `#07090b` | Video stage and the panels drawn over it — black in **both** themes |
| `--pt-live` | `#e2483c` | LIVE dot / on-air badge |
| `--pt-ok` | `#8bd4ad` | Working/healthy status |
| `--pt-offline` | `#f49b94` | Dead link, error, offline status |
| `--pt-radius-sm` | `6px` | Small controls, tags |
| `--pt-radius-md` | `10px` | Cards, inputs, panels |
| `--pt-radius-lg` | `14px` | Modals, large surfaces |
| `--pt-space-1…6` | `4/8/12/16/24/32px` | Padding, gaps, margins |
| `--pt-motion-fast` | `120ms` | Hover, focus and pressed-state feedback |
| `--pt-motion-slow` | `280ms` | Panels, overlays, progress and layout shifts |
| `--pt-ease` | `cubic-bezier(0.2, 0, 0, 1)` | The one easing curve for UI motion |
| `--pt-shadow-1…3` | subtle → dramatic | Resting, hover lift, modal overlay |
| `--pt-font` | system stack | The one font stack (no new fonts) |
| `--pt-text-xs…xl` | `11/12/14/17/22px` | Type scale |

## Theme

Dark is the shipped theme; every value above is the dark set. The light set
ships as a complete override under `:root[data-theme="light"]` in
`design/tokens.css` — same names, different values — so switching theme is a
matter of setting the attribute, not rewriting components.

**Decision: the theme is an explicit in-app setting, not a stylesheet media
query.** Both frontends offer a `#theme-toggle` control in their header
(`web/src/index.html`, `macos/app/src/renderer/index.html`). The first visit
follows the operating system by reading `prefers-color-scheme` once with
`matchMedia` in JavaScript (`web/src/app.js`, `macos/app/src/renderer/app.js`);
after that the viewer's own choice is stored in `localStorage` under the key
`premiumtv.theme` and wins on every later visit. The script
sets `document.documentElement.dataset.theme` and keeps the
`meta[name="theme-color"]` value in step with `--pt-bg`.

Why not `@media (prefers-color-scheme: light)` in a component sheet: it cannot
be overridden by a viewer who wants dark on a light OS (or the reverse), and
it would duplicate the palette decision in two places. Component sheets must
never contain a `prefers-color-scheme` rule; the media query lives in the app
root script, the colors live in the token file, and nothing else changes.

`--pt-media-bg` is deliberately identical in both blocks: a video stage stays
letterboxed in black whatever the page theme is.

Light-theme contrast is part of the contract, not a matter of taste. Two light
values differ from the dark set for that reason alone: `--pt-gold` is a darker
step of the same hue than the dark set's `--pt-gold-deep` (5.7:1 on `--pt-bg`
and 5.1:1 on `--pt-gold-soft`, rather than 3.4:1 and 3.6:1), and `--pt-on-gold`
flips to white so a label on a gold fill stays readable. `--pt-text-dim` and `--pt-ok` are darkened for the same reason.
`tests/test_light_theme.py::ContrastTest` computes every one of those pairs and
fails below 4.5:1, so a future palette tweak cannot quietly undo it.

## Checklist for reviewers

- New hex/rgb value in a stylesheet that is not `design/tokens.css`? Reject —
  `tests/test_light_theme.py` fails the build for it.
- New token without a row in this table? Reject.
- A `prefers-color-scheme` rule in a component sheet? Reject; the OS default
  is read once in the app-root script, and the viewer's toggle wins.
- A hard-coded `13px`/`16px` spacing where a `--pt-space-` step fits? Ask for
  the token.
- Layout geometry (widths, tracks, breakpoints)? Fine outside the tokens.
