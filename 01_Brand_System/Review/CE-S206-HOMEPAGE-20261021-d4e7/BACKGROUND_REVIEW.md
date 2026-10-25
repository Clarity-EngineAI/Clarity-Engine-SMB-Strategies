# Clarity Engine homepage button proposal

CE-S206-HOMEPAGE-20261021-d4e7. Version 1.0 Review. 21 October 2026, Pacific/Auckland. Brad Friis is the decision maker. Recommendation and separate preview COMPLETE; implementation PENDING Brad's choice. This is not a master standard.

## Authority

Brad asked: "Let’s start with the homepage. Can you recommend one small improvement using TypeUI while keeping the v8.1 look? Show me what you suggest before changing anything."

D-HOME-PROPOSAL-206-d4e7 authorises inspection, recommendation and a separate preview only. No website file edit, TypeUI package refresh, online edit, installation, new layout/theme/framework, original/Minimal change or publication. Every source file in the 71-file original and 95-file working copy including installed guidance remains unchanged. The preview is a temporary browser DOM alteration, captured into separate review files. Current user review-before-edit supersedes any earlier next-task wording that could imply immediate implementation.

## One recommendation

Make the main hero booking anchor use the site's existing yellow primary style instead of its outline variant. Keep "Book a 15-minute intro", href, target, rel, typography, size, position, border radius, artwork and every other element. Specifically, the preview removes only the `outline` class from `.v6-hero-copy a[data-book]`; the remaining class is `button`. Existing CSS supplies yellow/ink default colours and the existing hover/focus states. No new CSS token or selector is proposed.

Reason: a filled action should make the next step easier to spot against the dark hero before visitors move into the artwork. This is a design judgement, not measured conversion/usability evidence. Trade-off: it adds a stronger yellow accent and takes a little more attention than the quieter outline. The top navigation's action remains unchanged and points to the same booking goal. No new action, promise, price or tracking is added.

## TypeUI and source basis

- Installed custom `.agents/skills/typeui-design-system/components/button.md`: existing yellow primary and outline variants, inherited homepage font/spacing rules and booking/focus preservation.
- Installed typography and layout modules: retain Satoshi/Instrument, page geometry, image crop, one reading order and all v8.1 breakpoints.
- Installed `typeui-fundamentals/ux-principles.md`, Universal Rules §2 item 1 and button/control rules: give the primary action visible emphasis, reuse existing tokens before introducing a new treatment, preserve focus and state behaviour. Relevant source sections inspected; no full-guide conformance claim.
- Official pinned [TypeUI UX principles](https://github.com/bergside/typeui/blob/2a977f1f6616ae8a5ea84a478ca35601c67f4322/skills/fundamentals/ux-principles.md) opened in this task. Local custom button specification takes precedence for concrete values; no generic type/grid/radius rules applied.
- Actual homepage HTML, style.css, home.css and experience.css. This is use of installed TypeUI guidance, not a new MCP layout-generation workflow. No TypeUI account, package, theme, generation or settings endpoint invoked in this task.

## Preview and checks

- HOMEPAGE_SUGGESTION.html and RECOMMENDATION.md show the one change, reason, trade-off and exact review question. The HTML uses local screenshots and existing local Instrument Sans; it is separate from the website.
- screenshots/COMPARISON.png contains current/suggested desktop and mobile action areas. Full opening-section views and focus examples are retained alongside it.
- checks/PREVIEW_CHECKS.json: 1440 x 1000, 390 x 1000 and 320 x 900 CSS px in installed Chrome. DOM comparison is exactly one class removal; body text, href/target/rel and button bounds remain unchanged. No page overflow or browser errors. At desktop/mobile the final viewport pixel differences are confined to the button. No real booking clicked; external browser requests were blocked.
- Suggested default text/background contrast 12.2197:1; hover 9.9448:1; existing focus ring against the dark hero 12.2197:1. Focus remains visible with 3 px outline and 5 px offset. These are measured pairs for this proposed variant only, not a full accessibility audit.
- Initial screenshot capture showed font-edge raster differences in the header after an element crop. Capture was warmed consistently and rerun; final comparisons show button-only differences. Initial diagnostics and helper remain local evidence. This was not corrected by modifying product source.
- checks/REVIEW_PAGE.json: separate comparison page rendered at 1440 and 390 px; no horizontal overflow or broken images. Visual inspection confirmed the proposed action and retained context.
- checks/BASELINE.json and final readback confirm all original and copied files remain unchanged. Current shared files were fingerprinted before handover updates.

## Limits and saving

No user attention/conversion test, physical-device/cross-browser test, complete accessibility audit, production implementation or future generation acceptance. Screenshots are static examples of the proposed browser state; implementation has not happened. No app or brand setting was changed.

Under D-SAVE-130-3f82, save only new original text/HTML, neutral checks, guide and current shared handover deltas. Image-bearing screenshots, source fonts/logos/artwork, original/copy trees, raw diagnostics/helpers/before/restore evidence and unrelated/private/client/uncertain-rights backlog stay local. HTML preview dependencies are deliberately local; a saved HTML file alone is not the full visual package or a backup of the website. Exact remote scope/result is in INCLUSION.json, SAVE_RECEIPT.md and REMOTE_VERIFICATION.json.

## Single next action and permission boundary

Brad compares HOMEPAGE_SUGGESTION.html and chooses yellow or the current outline. Question: "Would you like the yellow version applied to the copied homepage only?" A yes would authorise only that one class/variant change, proportionate checks and relevant local guidance updates. Original v8, Minimal, other elements/pages, package refresh, wider redesign, account/settings changes, upload, publication and master-brand adoption still wait. A request to revise the preview is not permission to edit the website.
