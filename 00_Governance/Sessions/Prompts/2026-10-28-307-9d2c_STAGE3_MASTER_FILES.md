Logo master files and rules: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Brad's wordmark decision (28 October 2026, end of Stage 2b) - READ FIRST

Brad picked cut 3 on `01_Brand_System/Current/LOGO_BRAND_KIT/WORDMARK_OPTIONS/ALL_FONTS.html`: **PP Neue Gstaad Regular** (`fonts-local/Neue Gstaad - NEWLY ADDED/web/PPNeueGstaad-Regular.woff2`; also .otf/.ttf in that folder), used as the typeface as it is. "3 is the winner - lock it in - lets move on." This replaces the Stage 2 options A to D and the custom round: no custom lettering, and NO dot treatment (Brad rejected the Echo dot and any echoing i dot; keep the i dot plain). Ignore the "If D is picked" carry-over below.

Recorded as D-WORDMARK-307-9d2c in `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/REVIEW.md`. It approves the wordmark choice only. Not yet approved: the master mark files, any master logo file, the logo rules.

Open points to settle first, one question each:
1. Case. Brad saw Title case ("Clarity Engine") by default on the comparison page and did not name another. Confirm Title case with him before building.
2. Lockup spacing, name size against the mark, and the minimum size are not yet set for Neue Gstaad (the ALL_FONTS page used 46 px name beside a 100 px mark, gap 28 px, tracking -0.01em, for looking only). Measure and propose them, then ask.
3. Licence: Neue Gstaad is a Pangram Pangram font. Order number, plan and terms are unknown. Ask Brad for the order email before any master file is called safe to use. Converting the letters to outlines for a logo file needs the terms checked.
4. Mark quality: the page showed the mark clean once it was drawn untouched at whole-pixel size with no transform. Keep to that. Brad asked for the highest quality mark; the SVG in `SOURCE_VECTOR/` is the best source we have. Never redraw, recolour or simplify it.
5. Outlines: `fontTools` is not installed. Ask before installing it.

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 3. Manifest v4.45. Status: waiting on Brad's wordmark pick from Stage 2. Model: Claude Opus 5.5, reasoning high, Mac. Plain NZ English, no em dashes, no emojis; open the report with Done, Next, Decision needed.

Objective: make the master logo files and the logo rules from the wordmark Brad picked. Follow "Stage 3" in the full prompt `00_Governance/Sessions/Prompts/2026-10-28-307-9d2c_LOGO_WORDMARK_BRAND_KIT.md`.

Read first: Brad's pick in chat (record it as a decision before building; if no pick is recorded, stop and ask), then `01_Brand_System/Current/LOGO_BRAND_KIT/WORDMARK_OPTIONS/RECOMMENDATION.md`, `OPTIONS.html` (from a local server, command at the end of the recommendation) and `options.js` (exact sizes, tracking, gap per option), then `AUDIT/DEFECTS.md`.

Sources: the mark from `LOGO_BRAND_KIT/SOURCE_VECTOR/ce-logomark-black-rotated.svg` and the white one. Ask Brad to approve these as the master mark first (they are Review). Never redraw, recolour or simplify the mark.

Carry from Stage 2:
- If D (Echo dot) is picked: draw the two i dots as true outlines, a circle 9.7% of the mark height, the same size as the mark's small dot. The options page only lays a CSS circle over a dotless i.
- Converting text to outlines needs a tool. `fontTools` is not installed in this Python; ask before installing anything.
- Minimum size: the mark 32 px tall in code (64 screen pixels) with the name at about 16 px. Rays merge below that.
- Licence: the Pangram order number, plan and terms are unknown. Ask Brad for the order email before marking any master file safe to use. Option D modifies letter shapes, so check that the terms allow it.

Approvals: Kōwhai approved in chat (not written up). PP Frama and PP Neue Montreal locked. Stage 1 accepted (D-LOGOAUDIT-307-9d2c). Nothing else approved.
Constraints: never edit the website, form, `AGENTS.md`, `CURRENT_DESIGN_GUIDE.md`, `DESIGN_GUIDE_HISTORY.md`; never `git add` `01_Brand_System/Current/fonts/` or `fonts-local/`; no subagents unless Brad says so; use your own server port (not 8765 or 8791; Stage 2 used 18308).
Output: `01_Brand_System/Current/LOGO_BRAND_KIT/MASTER_FILES/`, `LOGO_RULES.md`, logo chapter, HTML and email implementation standard. Checks: crispness and clipping by script for every file (reuse `TESTS/run_tests.sh` methods), viewBox present, whole-pixel sizes.
Approval gate: Brad approves the master files and rules. Then Stage 4, brand kit assembly.
Recommended next-session model: Claude Opus 5.5. Reasoning level: high. Reason: master logo files and strict rules every later output depends on.
