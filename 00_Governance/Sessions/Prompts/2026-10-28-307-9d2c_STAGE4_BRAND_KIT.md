Brand kit assembly: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 4. Manifest v4.46. Status: ready to start. Stage 3 approved by Brad 28 October 2026 (D-LOGORULES-307-9d2c). Model: Claude Opus 5.5, reasoning high, Mac. Plain NZ English, no em dashes, no emojis. Open the report with Done, Next, Decision needed.

## Objective

Assemble the one linked HTML brand kit, as set out under "Stage 4" in `00_Governance/Sessions/Prompts/2026-10-28-307-9d2c_LOGO_WORDMARK_BRAND_KIT.md`. Use the master lockup files and follow `01_Brand_System/Current/LOGO_BRAND_KIT/LOGO_RULES.md` exactly.

## Sources, in order

1. `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/REVIEW.md` (last section first: Brad's Stage 3 answer).
2. `01_Brand_System/Current/LOGO_BRAND_KIT/LOGO_RULES.md`, `LOGO_CHAPTER.html`, `HTML_EMAIL_STANDARD.md`, `MASTER_FILES/README.md`.
3. `01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/values.md` (Kōwhai; colour write-up still queued separately), `01_Brand_System/Current/FONT_DECISION.md`.

## Approvals and blockers

- Approved: Title case (D-CASE-307-9d2c), master mark (D-MARKMASTER-307-9d2c), wordmark font (D-WORDMARK-307-9d2c).
- Stage 3 (lockup measurements, LOGO_RULES.md, LOGO_CHAPTER.html, HTML_EMAIL_STANDARD.md, master files) approved: D-LOGORULES-307-9d2c. Reuse LOGO_CHAPTER.html as the kit's logo chapter. If Brad later changes a measurement, edit the constants in `MASTER_FILES/scripts/build_svg.py`, rerun build_svg, render.sh, build_favicon.py and check.sh, quote the check line, and update LOGO_RULES.md section 3.
- Licence: Brad confirmed on 28 October 2026 there is no PP Neue Gstaad Logo Licence. The kit may show the lockup for review but must carry the licence warning, and nothing is published.

## Rules

Never redraw, recolour or simplify the mark. Never edit the website, the form, `AGENTS.md`, `CURRENT_DESIGN_GUIDE.md` or `DESIGN_GUIDE_HISTORY.md`. Never `git add` `01_Brand_System/Current/fonts/` or `fonts-local/`. No subagents. Serve on port 18309. fontTools only in a session venv.

## Output and checks

`01_Brand_System/Current/LOGO_BRAND_KIT/KIT/`. Check every image loads, no faked bold, no sideways scroll at 375 px, logo sizes and grounds match LOGO_RULES.md.

Approval gate: Brad reviews the kit.

Recommended next-session model: Claude Opus 5.5. Reasoning level: high. Reason: a whole brand kit is design judgement across many pages.
