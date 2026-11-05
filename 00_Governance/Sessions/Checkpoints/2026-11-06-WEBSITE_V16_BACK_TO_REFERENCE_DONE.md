# Website v16 part 4: back to the reference, done

In plain words: all five pages now follow the Brilliant Noise layout with no numbers, no lines between text and no boxes; Pricing is four short sections; the footer has its space back. One question is open: what goes on the right of the Home headline.

6 November 2026. Branch `claude/sweet-shannon-g621v3`. Preview: https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5 (version 13, private).

## Done
1. Style sheet `12_Business/Marketing/WEBSITE_V16_STYLE_SHEET.md` and Pricing words `12_Business/Marketing/WEBSITE_V16_PRICING_COPY.md`. Brad: "Yes, build it" (6 Nov 2026).
2. Hero animation deleted (`shared/hero.js`, markup, styles).
3. Numerals, lines between text, Home stage boxes and icons, "made-up" captions removed on all pages.
4. "Work" came from the Brilliant Noise wording switch in the preview bar. `shared/preview.js` and `shared/copy-bn.js` deleted.
5. AI Clarity Diagnostic page: dark top and dark reasons band made light; timeline connecting line removed.
6. Pricing rebuilt to the approved words.
7. Footer: a stronger rule had set its top padding to 0. Now 96px (72px on phone), no line, reference sizes.

## Checks (run 6 Nov 2026, built-in browser, all five pages at 1440 and 390)
- Word limits: 0 over. Sideways overflow: none. Console errors: none. Lines between text: none (only circles left: timeline nodes and review initials).
- Grep: no "made up", no 01 to 09 labels, no lw-, hero.js, preview.js or copy-bn.js. Menu identical on all pages.
- `site-check.js` not run: Playwright is not installed on this Mac. The same checks were run by script in the browser instead.

## Open
- Home hero right side is empty. The reference has a short product video there. Waiting on Brad.
- The two reviews on the Diagnostic page are still invented (Brad's 4 Nov layout decision). Launch blocker.
- Pictured documents still carry sample labels such as "Plumbing company, 9 staff" inside the images.
