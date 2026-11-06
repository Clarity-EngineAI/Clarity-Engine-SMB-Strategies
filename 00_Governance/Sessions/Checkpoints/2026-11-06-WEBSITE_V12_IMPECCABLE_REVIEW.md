# Checkpoint: v12 Impeccable review done, waiting on Brad

6 November 2026, 9:15 PM. Task CE-WEB-V12-LAST-ATTEMPT (website to Impeccable). Status: Review. Mockup only, nothing live.

## Brad's answers, in chat
- PRODUCT.md and DESIGN.md: "adhere to them but also be innovative and suggest any ideas that will improve it." Recorded in both files. Status stays Review (not "approved").
- Heading font: "show me both in the v12 page and also add a new font to compare." Not decided.
- North Star name: "I am looking for your feedback in all areas." Not decided; Claude's feedback given in chat.

## Done
- Impeccable context step ran: found both files, read them with no complaint. No surface brief (expected).
- Font comparison on the v12 page, same layout, only headings change: `index.html` (PP Frama), `?type=montreal` (PP Neue Montreal Medium, decision of record), `?type=mori` (PP Mori Semibold, from the Pangram pack; comparison only, web licence not checked). Screenshots `shots/fonts-*-1440.png` and `-375.png`.
- Fixed: the paragraph under "Same business, same question." turned bold under heavier heading fonts (`site.css`, `.proof-sub` weight 400).
- Impeccable critique: 17/24 (71%, Good), 0 P0, 3 P1. Reduced run: one context, no helper agents, because AGENTS.md needs recorded authority for subagents. Detector ran (16 findings: 9 false-positive padding, 3 font, 4 rating-chip colours). Browser overlay not run. Snapshot: `.impeccable/critique/2026-11-06T08-14-25Z__01-brand-system-website-mockup-v12-index-html.md`.

## Not done
- No fixes applied beyond the one weight fix. Brad picks the font and which fixes.
- Keep v12 or stay on v11: not decided.
- Not saved to git yet.

## Files changed
`DESIGN.md`, `PRODUCT.md`, `01_Brand_System/Website_Mockup_v12/site.css`, `index.html`, `README.md`, `shots/fonts-*.png` (new), `.impeccable/critique/` (new).

## Update, 9:45 PM: Brad's second answers and fixes applied
- Brad: font "show me each" (three tabs opened in Chrome for him; still not chosen); fixes "all five"; ideas "open to any ideas or better versions"; North Star "open to new ideas".
- Applied all five fixes (COPY_CHANGES items 24 to 29): Brad's name and photo on the first screen; shorter line above the emails; people picture replaced by an empty frame; close cut to booking button and quiz (cheat sheet moved to footer); rating chips white with coloured borders.
- Ideas: rating count added to the builder lead (better version of "open on the rated view", keeps the before-and-after order). Sticky section headings already existed. "Show what the AI was given" not built: the first screen is already the heaviest part and the tuned email's notes already name each source.
- Checks after fixes: no sideways scroll at 375, 768, 1440; one gold button in every view (1 s settle); no-JS shows all panels; chips computed Leaf, Tide, Tidal ink, Slate on white; detector 13 (9 padding false positives, 3 comparison fonts, 1 chip border false positive: computed colour is correct); 0 em dashes.
- PRODUCT.md corrected: `people-together.webp` is an AI-made scene, not Brad's photo.
- Still waiting: font, North Star, Brad's yes on COPY_CHANGES 25 and 26, keep v12 or v11. Not saved to git (v12 prompt: no push without Brad's go).

## Update, 9:55 PM
- Brad kept COPY_CHANGES 25 and 26 and chose North Star "Plain Paper, Real Work" (recorded in DESIGN.md).
- Brad said the three fonts "all look the same". Cause: macOS `open` drops `?type=` from file addresses, so all three tabs showed Frama. Tabs reset through Chrome directly. Font still open.
- Still waiting: font; keep v12 or v11.

## Update, 10:05 PM
- Brad on Neue Montreal Medium: "a little 'fancy' and not as relatable as another font might provide. for docs this font works well".
- Added `01_Brand_System/Website_Mockup_v12/heading-fonts.html`: seven heading fonts on one page (Frama, Neue Montreal, Mori, Object Sans, Pangram Sans, Pangram Sans Rounded, Pier Sans). Only Frama and Neue Montreal are brand fonts; the rest need a font decision and a web licence check.

## Update, 10:15 PM
- Brad shortlisted PP Object Sans Bold. Added to the full page as `index.html?type=object` (Regular and Bold loaded). Checked at 375, 768, 1440: no sideways scroll, headings fit. Screenshots `shots/fonts-object-*.png`. Not yet a font decision.

Next prompt: `00_Governance/Sessions/Prompts/2026-11-06-WEBSITE_V12_FONT_AND_FIXES.md`.
