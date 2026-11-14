Impeccable full audit, session 2 (public website): resume Clarity Engine from 00_Governance/NEXT_SESSION.md and run session 2 of the audit.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: 2e59c7e2; Checkpoints/2026-10-29-319-9d2c_AUDIT_S2_DONE.md). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 independent audit, session 2 of 7. Written 29 October 2026 (S318). Status: audit only, nothing approved. Model: Claude Sonnet 5.5, reasoning high, on the Mac. Plain NZ English, no em dashes, no emojis. Open every report with Done, Next, Decision needed.

## Objective

Do session 2 only: the public website. Follow the method in `00_Governance/Sessions/Prompts/2026-10-29-317-9d2c_IMPECCABLE_FULL_AUDIT.md` (this file's Sources line points there). Read-only: change only the ledger, the session findings file and the handoff files.

## Sources, in order

1. `00_Governance/NEXT_SESSION.md` (top block, by range).
2. `00_Governance/Sessions/Prompts/2026-10-29-317-9d2c_IMPECCABLE_FULL_AUDIT.md` (method, checklist, limits, session table).
3. `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S1_KIT_PAGES.md` and `AUDIT_LEDGER.md` (session 1 results; add your rows below its "Later sessions" line before you look at anything).
4. Memory note "Website current state" and `00_Governance/PROJECT_MANIFEST.md`: confirm the current site is `01_Brand_System/Website_v8_1_TypeUI_Working_Copy`. Read `Website_Mockup_v3` only to confirm it is not the current site.
5. `01_Brand_System/CURRENT_DESIGN_GUIDE.md`.

## What session 1 learned that helps here

- Look at the real page in the built-in browser. Tall viewport trick: resize to 375 x 2800 (or 1200 x 3000) and take a screenshot at 0.7 scale; scroll with `window.scrollTo` for the next slice. Lazy images in a hidden test frame show as broken: confirm with the page open.
- An in-page script that loads every page in an iframe at 375 and 1200 px and measures overflow, tap targets, text size, contrast, alt text and landmarks is fast. Rebuild it; it was not saved.
- The impeccable detector ran in reduced mode (parser modules missing). Say so again if it still does, and treat the result as an undercount. Chrome DevTools tools would not connect, so reduced motion could not be emulated: try another way or record "not possible" with what would make it possible.
- Check the same things on the live site that session 1 found in the kit: phone menu that hides the current page, fixed-width frames, build notes and file names in reader text, tap targets under 24 px, footer sender details on emails and forms, invented numbers.
- Port 18309 for any local server. Never `git add` `01_Brand_System/Current/fonts/` or `fonts-local/`. No helper agents unless Brad says so.

## Output

`00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S2_WEBSITE.md` (starts "In plain words:"), the updated `AUDIT_LEDGER.md` with row counts (listed, looked at, findings, not checked), normal close-out, and the session 3 prompt (the discovery form and other web applications, per the session table).

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: high. Reason: careful looking and measuring across many website pages, no building.
