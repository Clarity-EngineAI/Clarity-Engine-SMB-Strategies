# Checkpoint: three website mockup approaches built (CE-WEB-MOCKUP-V10-THREE)

In plain words: three new mockups (Editorial, Rail, Tiles) are built, each with its own layout and its own way of writing. Brad picks one, or a mix. The live website is not touched.

Date: 4 November 2026. Status: Review. Model used: Claude Opus 5.5 with three helper agents (one per version), authorised by Brad in chat ("Yes, go" to a plan that named helpers).

## Brad's change to the brief
Brad, in chat on 4 November 2026: "also apply a different approach with the copy approach". This replaced the prompt's "same words" rule. Brad confirmed the recommended plan:
- Editorial: fuller, story-led paragraphs.
- Rail: plain question and answer, one visitor question per chapter.
- Tiles: very short, one idea per tile.
Kept fixed in all three (D-FIRSTWORDS-336-9d2c): hero heading "AI setup and training for your business.", closing heading "Let's start with your business.", its 15-minute line and the "Book a 15-minute intro" button. Same pages, section order, photos, links and calls to action. No new facts or prices.

## Outputs
- `01_Brand_System/Website_Mockup_v10a_Editorial/` (home and services changed; README records the approach)
- `01_Brand_System/Website_Mockup_v10b_Rail/` (adds `rail.css`, `rail.js`)
- `01_Brand_System/Website_Mockup_v10c_Tiles/`
- `01_Brand_System/Website_Mockup_v10_Compare/index.html`

## Checks
Run by each helper and reported with numbers in each folder README: no sideways scroll at 1440 and 375 px; scripted contrast check of every visible text node, 0 below 4.5:1 at both widths on home and services; images load; all local links return 200; tabs, reveal and cover buttons work; impeccable audit, distill, polish and harden run, fixes listed in the README.
Checked by Claude: fixed words present and no em dashes or "mockup"/"draft" words on the reader-facing pages of all three (grep); full-length home pictures viewed; a white line across the Rail hero photo was a screenshot stitching fault, not on the page (retaken in one frame, photo continuous).

## Not checked
Two caption lines over photo gradients (contrast not measurable by script); screen readers; real phones; pages other than home and services. The new wording has not been reviewed by Brad.

## Next
Brad chooses a version (or a mix) from the comparison page. Choosing approves the look and copy approach for the mockup only.
