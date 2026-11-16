# Clarity Engine v5: checks and review limits

CE-WEB-QA-001 | v0.1 Review | CE-S071 | 10 October 2026, Pacific/Auckland

Purpose: record the actual local checks for `../../Website_Mockup_v5/`. Authority: current execution of CE-R069. Brad reviews the finished result; these checks do not approve design, brand adoption or publication.

## Completed

- Rendered Clarvos opening, page sequence, lower sections, footer and mobile menu inspected. Computed palette, type and navigation geometry recorded in `REFERENCE_AND_DESIGN.md`. The mobile menu capture showed duplicated logo/control elements in the live reference; v5 does not reproduce that overlap.
- All 21 v5 routes checked at actual browser viewport widths 320, 390, 768, 1024 and 1440 px. 105 page/width combinations pass. The browser checked horizontal overflow, text clipping, non-lazy image loading, one main heading and exact booking hrefs. Every recorded viewport width matches its intended width. `BROWSER_LAYOUT_CHECKS.json` contains the results.
- Actual hero screenshots inspected at all five widths. Desktop/mobile home, services, guides, article and long-guide layouts inspected; further page-family screenshots cover pricing, about, contact and a provider page. At 320 px the example note was moved below more of the photo and the booking action kept on one line. Supporting-page spacing, line breaks and guide rows were corrected after inspection.
- 26 interaction checks pass: mobile menu, Escape, focus return, empty enquiry, made-up enquiry preview, no entered HTML injection, route staying local, all five provider selections, initially unchecked newsletter choices, local guide previews, keyboard skip link, focus on main, and navigation hiding/returning on scroll. `INTERACTION_CHECKS.json`.
- 1,113 rendered visible leaf-text colour checks pass the applicable 4.5:1 or 3:1 thresholds against resolved solid ancestor backgrounds. Scope excludes text nodes with child elements, images, gradients and full accessibility conformance. `CONTRAST_CHECKS.json`.
- 615 static/preservation checks pass: 479 local files/fragments, unique IDs, form fallbacks, no added JavaScript storage/network/logging calls, no em dashes and unchanged fingerprints for all 112 protected files. `STATIC_CHECKS.json`, `PRESERVED_BEFORE.json` and `check-static.py`.
- Original logomark file is copied intact from v3 and displayed with its width/height ratio. New photographs load locally. DM Sans and its existing licence are local. Generated-image source paths and prompts are recorded in `ASSET_PROVENANCE.json` and the site's `assets/PROVENANCE.json`.
- Booking links are exactly `https://cal.com/brad-friis/ai-for-business`. All local form testing used fictional details, including `test@example.invalid`. No live booking or message was submitted. Browser warning/error logs read at the interaction check were empty.

## Source checks rather than browser-mode tests

The supplied browser controls expose viewport resizing but no JavaScript-off or reduced-motion emulation. No settings changes were made.

- No-JavaScript: actual HTML contains navigation and booking destinations. The menu is visible without the script-added class; the inactive menu button is hidden. Form fieldsets start disabled, and are enabled only after local submit handlers are attached. This was inspected in source, not tested with browser JavaScript disabled.
- Reduced motion: source contains `prefers-reduced-motion: reduce`, disables transitions/animation and changes smooth scrolling to automatic. No reveal animation hides content. The preference was not emulated in the browser.
- No personal-data storage: source has no storage, cookie, network-send or logging calls, and form previews report that nothing was sent or saved. The browser tool's read-only inspection does not expose storage APIs, so no runtime storage API result is claimed.

## Remaining limits and gate

This is a local browser and source review. It is not a participant trial, full accessibility audit, screen-reader test, physical-device test, measured visitor-trust study or conversion test. No live email delivery, provider-account setup, integration, real booking, analytics, publication, installation, settings change, agents, commit or push was performed. No backup claim is made.

The reference's animations can briefly conceal lower-section text; some early full-page reference captures show that state. Subsequent manual scrolling and settled opening captures informed the assessment. Screenshot images omit browser chrome/scrollbars and can be narrower than the recorded CSS viewport; the browser dimensions are preserved in the layout JSON.

Older PDF downloads remain unchanged and separately gated. Provider branding permissions remain a release check. CE-S068 owner-form and CE-S067 monthly-PDF reviews remain pending.

One next task: Brad reviews v5 and gives a design decision or specific corrections. Keep the website in Review. Publication, live handling and master brand adoption need their own authority.
