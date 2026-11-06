# CE-S304-BRANDBASICS-20261028-9d2c review record

28 October 2026. Status REVIEW (draft). Manifest v4.40. Brad has not accepted anything here.

## What was made

All in `01_Brand_System/Current/`:
- `BS1-draft-1/BRAND_SYSTEM.md`: the one specification, with the six-line check at the top.
- `ASSET_REGISTER.md` and `assets/` (four copied files, clean names).
- `CONFLICTS.md`: seven real conflicts, each with a recommendation and one example.
- `REVIEW_SHEET.html`: swatches, type, logos, buttons, panels, two sample headers.
- `CONSUMERS.md`: twelve things that must switch later. None changed.

## Checks run

- Hashes: the four copied files match their originals (SHA-256, checked after copying and again at close). Output shown in the session.
- Old kit and sources: no file under `Brand_Kit_v3/`, `Website_v8_1_TypeUI_Working_Copy/`, `CURRENT_DESIGN_GUIDE.md`, `DESIGN_GUIDE_HISTORY.md` or `AGENTS.md` is newer than the copies (`find -newer`, empty result). Git cannot prove this because those paths are untracked (see below).
- Contrast: 28 pairs calculated by script (WCAG formula); table is in section 1 of the specification. Tightest passes: secondary #55525b on pale purple 4.81, muted #676367 on sand 4.78, amber #916600 on warm white 4.74.
- Quoted values: every colour and font in `CONFLICTS.md` was checked against its file and line. Two wrong line citations were found and fixed during the session (S201 rejection, favicon).
- Review sheet: opened in the browser through a local test server. Both brand fonts loaded ("CE Satoshi loaded, CE Instrument loaded"), all nine images loaded, no sideways scroll at 1280 px or 375 px. One small fix made after the phone look (the document header name no longer wraps).
- Fonts on this Mac: Satoshi Variable is installed in `/Library/Fonts`. Instrument Sans and DM Sans are not installed.

## Not tested

Screen reader, printed proof, Word, Google Docs and email rendering, 6 mm print minimum, quarter-width clear space on every use, Instrument Sans in Google Docs (from memory only), the Satoshi licence beyond reading its text (not legal advice). The old kit's `source/` generators were not opened. The checker script is not built.

## Things to know

- `Brand_Kit_v3/`, `CURRENT_DESIGN_GUIDE.md`, `AGENTS.md` and the website working copy show as untracked in git on this branch. They are not saved in the repository history. Recovery notes in `CE-BRAND-RECOVERY-20261028-c62a` cover a backup; I did not re-verify it.
- Nothing from this task is committed. I could not read the save lock (blocked by a rule), so I held the save.
- The review sheet needs the website fonts folder next to it. In the browser pane it only shows images and fonts when served; opening the file directly in a normal browser works because of the relative paths.

## Brad's review

Link: `01_Brand_System/Current/REVIEW_SHEET.html`, then `01_Brand_System/Current/CONFLICTS.md`.
Look for: colours you do not want, Arial as the stand-in outside the website, the right logo files, one solid button and no more than two panels.
Recommendation: accept `BS1-draft-1` as written, because every value comes from your style guide or your website, and only five things are new (marked "proposed").
Trade-off: the form's look changes the most (yellow, ink, lilac, font all go).
Accepting permits: the pointer changes only (AGENTS.md design section, CURRENT_DESIGN_GUIDE.md, DESIGN_GUIDE_HISTORY.md entry). It waits: the form restyle, the website, templates, the checker script, logo changes, publication.

## Paste into Codex (independent check)

Check `01_Brand_System/Current/` in "/Users/admin/Developer/____Clarity Engine Business Setup". Do not edit anything. Report PASS or FAIL for each:
1. The four files in `assets/` match their originals by SHA-256 (originals listed in `ASSET_REGISTER.md`).
2. Every hex colour in `BS1-draft-1/BRAND_SYSTEM.md` section 1 appears in `Approved_Library/Web_and_Print_Style_Guide_v1.0/GUIDE_TEXT.md`, or in the website `style.css` line 2, `experience.css` line 2 or `style.css` line 3, or in the form `web/style.css` line 1, or is tagged "proposed".
3. Recalculate five contrast pairs from section 1 (include secondary on pale purple and muted on sand) and say whether the stated ratio is right to two decimals.
4. In `CONFLICTS.md`, check three quoted file and line citations of your choice.
5. Open `REVIEW_SHEET.html` through a local web server started in `01_Brand_System/` and say whether images and fonts load.
Report anything in the specification that is stated as fact but is not backed by a file.

## Update: draft 2, purchased Pangram Pangram fonts (28 October 2026)

Brad asked for the fonts he bought to go into the plan. `01_Brand_System/Current/BS1-draft-2/BRAND_SYSTEM.md` is the version to review; draft 1 is kept unchanged.

- Records checked: 12 October approval of PP Frama Regular, PP Neue Montreal Regular and Medium (`CE-S102-FOUNDATIONS/APPROVAL_RECORD.md` line 6); 28 October guide v1.0 names Satoshi and Instrument Sans (`GUIDE_TEXT.md` page 3). They disagree; conflict 4 in `CONFLICTS.md` is rewritten and recommends the PP pair as the brand fonts.
- Pack checked: `PPF Fonts - v7.8` holds `Frama/` (Regular and others, `web`, `otf`, `ttf`) and `Neue Montreal v3.0 NEWLY ADDED/` (Regular, Medium, Italic). No licence or receipt document in the pack; only `FSP mockup link.pdf`, which is a mockup download link.
- Tested: all four faces (Frama 400, Montreal 400, 500, 400 italic) report "loaded" in the browser and render on the review sheet, with no sideways scroll at the pane width. Fonts are read in place through the link `Current/fonts-local`; no font file was copied or installed.
- Kept separate: purchase (done), selection (approved 12 October), permission per use (unconfirmed for every production use; section 2c).
- Not done: the live Pangram licence terms could not be re-read (HTTP 429 twice, not retried). Not tested: PP Frama at the guide's heading sizes, Windows, phones, print, the licence beyond the recorded earlier note.
- Brad's part for font files to ship: send the order number, plan name and licence terms from the Pangram account or receipt email.
- The Codex check block above still applies; point item 2 at draft 2 and add: confirm no PP font file exists anywhere under the project folder, and that `Current/fonts-local` is a link.
