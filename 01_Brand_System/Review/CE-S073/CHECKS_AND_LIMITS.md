# Clarity Engine v6: checks and limits

CE-WEB-QA-006 | Version 1.0 | Review | CE-S073 | 10 October 2026, Pacific/Auckland

Purpose: record actual checks of the local v6 result. Authority: D81. Brad reviews the finished design next.

## Completed

- Live reference rendered at desktop, phone and tablet sizes. Numbered 04 and the complete containing section were identified visually. Boundary and computed measurements saved in `REFERENCE_BOUNDARY_AND_COMPARISON.md` and `reference/measurements-1440.json`.
- All 21 routes rendered at 320, 390, 768, 1024 and 1440 px: 105 route/width combinations passed checks for horizontal overflow, clipped heading/body/control text, loaded non-lazy images, one main heading and exact booking destinations. `ROUTE_LAYOUT_CHECKS.json`.
- Home page full renders saved and inspected at all five widths. All four numbered illustrations, the overview and hero were compared with the reference. Final home checks show no overflow, clipped text or missing images. `HOME_LAYOUT_CHECKS.json`, `implementation/` and `comparisons/`.
- 25 interaction checks passed: skip link focuses main, menu opens, Tab enters the first menu link, focus outline appears, Escape closes/returns focus, keyboard route navigation, empty enquiry validation, honest fictional enquiry preview and all five provider guide previews. Newsletter choices start unchecked. `INTERACTION_CHECKS.json`. An unavailable read-only browser validity method was replaced by checking actual invalid-field states after pressing submit.
- 1,182 rendered leaf-text contrast checks passed the applicable 4.5:1 or 3:1 thresholds against resolved solid ancestor backgrounds. Scope excludes compound text nodes, image text and full accessibility conformance. `CONTRAST_CHECKS.json`. New SVG artwork uses the documented dark text on white/paper/pastel palette; its wording is also summarised in the HTML image alternatives.
- 804 static/preservation checks passed: local targets/fragments, unique IDs, exact booking links, valid SVGs, no em dashes, unchanged downloads, no added form network/storage/logging calls, no scroll or reveal handlers, and all 155 protected earlier-version files unchanged. `STATIC_CHECKS.json`, `PRESERVED_BEFORE.json`, `check-static.py`. Seven stale links to removed home sections were redirected to the existing Services connections section or Contact page.
- Authentic logomark byte copy verified. Local DM Sans licence and graphic/photo provenance retained. Five PDFs remain unchanged copies of v5, with their existing separate review caveat.
- Browser warnings/errors were empty when checked. Local HTTP preview returned 200. All booking links remain exactly https://cal.com/brad-friis/ai-for-business. No live booking, message or guide request was submitted.

## Source checks and unrun checks

JavaScript-off and reduced-motion behaviour were inspected in source. The available browser controls do not expose those emulation settings, so no browser-run result is claimed. Navigation remains available without JavaScript. Form fieldsets start disabled and are enabled only after local submit handlers are installed. Forms clearly say nothing was sent or saved; scripts contain no network-send, browser-storage or logging calls. No runtime storage inspection is claimed.

This is not a participant trial, screen-reader test, full accessibility audit, physical-device check, conversion test, provider-capability audit or live-delivery test. Retained supporting guide procedures and PDFs were preserved rather than freshly verified against all provider products. No privacy controls, mailbox, business connection or live service were activated.

Initial broad startup reads were truncated, and wrong root-level manifest/context paths failed. Routed authoritative files and relevant bounded sections were recovered. An unavailable system image library was resolved by using the existing bundled Python runtime, without installation. Raw screenshot capture limitations and remaining visual differences are recorded in the comparison note.

No publication, live form service, installations, settings changes, agents, commit, push, irreversible deletion or backup claim. Forms/privacy work under D80 remains authorised separately and untouched. V6, its content and master brand remain Review.

One next task: Brad reviews the rendered v6 and records acceptance or precise corrections. Do not self-authorise publication or dependent work.
