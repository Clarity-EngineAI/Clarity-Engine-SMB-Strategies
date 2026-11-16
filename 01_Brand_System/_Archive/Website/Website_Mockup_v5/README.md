# Clarity Engine website v5

CE-WEB-001 | Version 5.0 | Status: Review | 10 October 2026, Pacific/Auckland

Purpose: a separate local website for Clarity Engine, an independent business AI setup and training consultancy for owners and teams of 1–30 in Auckland and across New Zealand. Brad Friis is the approval authority.

Authority: current request to execute CE-R069, following D77. This authorises reference assessment, a new local build and checks. Finished design approval, publication, live forms and wider brand adoption remain separate.

## Open and review

Open `index.html`. The site uses ordinary HTML, CSS, JavaScript and local assets. It needs no installation or build step. A local server is useful for browser review; from this directory, run `python3 -m http.server 8895 --bind 127.0.0.1`, then open `http://127.0.0.1:8895/`.

Review evidence: `../Review/CE-S071/`. Start with `REFERENCE_AND_DESIGN.md` and `CHECKS_AND_LIMITS.md`. `hero-320.png`, `hero-390.png`, `hero-768.png`, `hero-1024.png` and `hero-1440.png` show the opening at the specified browser widths. The screenshot tool captures the content area excluding browser scrollbars; actual viewport sizes are recorded in `BROWSER_LAYOUT_CHECKS.json`.

## What changed

- New composition, based on the rendered Clarvos reference. Its charcoal, off-white and yellow palette, curved navigation notch, broad left-aligned hero and light/yellow section rhythm guide this version.
- One opening headline, one explanation and one primary action. Two generated business photographs replace product-dashboard artwork. The reply and working rule are clearly fictional examples.
- DM Sans, already in the project under the SIL Open Font Licence, replaces the reference's PP Frama and Inter. Headings use regular weight. No Inter, italic display heading or v4 styling is used.
- All 21 established routes remain available. Supporting content comes from v3, with a new shared header, palette, typography and spacing. V4 code and styling were not reused. Earlier versions stay unchanged.
- The original Clarity Engine logomark retains its pixels and proportions. On the dark footer, CSS reverses its colour for contrast. See `assets/PROVENANCE.json` for source identity, licensed fonts, provider artwork and generated assets.

## How the parts work

`index.html` is the new home page. `style.css` controls the shared visual system and responsive layout. `site.js` opens and closes the menu, reveals navigation on upward scrolling, sets the public booking URL and handles local form previews. `config.js` holds the same public booking URL as the HTML. `resources/resources.css` keeps long guides readable.

Every booking link uses `https://cal.com/brad-friis/ai-for-business` in the HTML, so it does not depend on JavaScript. No live booking was submitted. Prices remain quote-only.

Forms validate locally and state that nothing was sent or saved. Disabled fieldsets prevent submission when scripts do not load. There is no analytics, browser storage, mailing service, account connection or external font request. Connections remain subject to exact products, plans, permissions, privacy and agreed scope.

The PDF downloads are unchanged copies from v3. Pages disclose their older design and separate correction review. This build does not release them or claim they match v5.

## Checks and limits

All 21 routes passed layout inspection at five widths, including loaded non-lazy images, heading counts, exact booking links and text overflow checks. Menu/Escape/focus, skip navigation, scrolling, enquiry validation and five guide previews passed. Static checks cover 479 local targets/fragments and 112 preserved-file fingerprints. Scoped rendered text contrast passed.

No-JavaScript fallback and reduced-motion rules were checked in source. The supplied browser controls do not expose JavaScript-off or reduced-motion emulation, so those modes have no browser-run result. Full accessibility, real devices, participant feedback, visitor trust, conversion, live delivery and provider-account behaviour were not tested. Detailed scope is in the review notes. A successful browser check does not approve the design.

## One next task

Brad reviews the concrete v5 result and gives a design decision or specific corrections. Keep CE-WEB-001 in Review until that decision is recorded. No publication, activation, commit, push or wider brand adoption follows automatically.
