Custom wordmark round: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 2b (replaces the Stage 2 pick). 28 October 2026. Model: Claude Opus 5.5, reasoning high, Mac. Plain NZ English, no em dashes, no emojis; open the report with Done, Next, Decision needed. No subagents unless Brad says so.

## Why this exists

Brad was underwhelmed by Stage 2 (`01_Brand_System/Current/LOGO_BRAND_KIT/WORDMARK_OPTIONS/OPTIONS.html`). The four options were fonts typed out, not an ownable Clarity Engine style. Editorial (option C) was far from his taste. He wants a unique wordmark he can own.

Brad then named five fonts to try: Mori, Neue Gstaad, PP Neue York, Pier Sans Medium, Frama. They are shown beside the mark in `WORDMARK_OPTIONS/ROUND2_FONTS.html` (12 cuts, three cases each). Claude's first read: Pier Sans Medium (most character), Neue York Normal Medium (firm), Neue Gstaad Wide Regular (premium, but light); Mori and Frama plain beside the mark.

## First step

Ask Brad which two fonts to build on, if he has not already said. Also ask for the style references he said he would send, and whether `fontTools` may be installed (not installed; needed to turn letters into outlines; otherwise draw by hand in SVG).

## The work

- For each of Brad's two fonts, make two custom wordmarks (four in all): letters reshaped to echo the mark, for example a terminal cut on the ray angle, the i dot as the mark's small dot (9.7% of mark height), counters echoing the round centre, a deliberate ligature. Few, confident changes. Outlined shapes, not live text.
- Show each beside the real mark (`LOGO_BRAND_KIT/SOURCE_VECTOR/ce-logomark-black-rotated.svg` and white; read only) on white, Kōwhai #FCBB20, Tidal ink #051C1F and black, at 96 px and a size ladder, with name at 16 to 24 px.
- Snap every mark to whole device pixels (see the `snap()` script at the end of `OPTIONS.html`); a fractional position made the mark grainy before.
- Re-run checks with `WORDMARK_OPTIONS/checks.html` method (stroke against ray width 3.4 to 6.5%, ink against mark 46.7%, 16 px stroke widths). Recommend one with honest cons.
- Outputs in `LOGO_BRAND_KIT/WORDMARK_OPTIONS/ROUND3_CUSTOM/`.

## Brad's ruling (28 October 2026, start of Stage 2b)

No dot treatment. Brad does not approve the Echo dot (option D) or the i dot echoing the mark's small dot: it makes the wordmark too busy and clashes with the dot in the logo mark. Drop that idea from the custom round. Use other echoes only: terminal cut on the ray angle, counters echoing the round centre, a deliberate ligature. Keep the i dot plain and unchanged from the font. This overrides Stage 2's recommendation of D.

## Rules

Never redraw, recolour or simplify the mark. Never edit the website, the form, `AGENTS.md`, `CURRENT_DESIGN_GUIDE.md`, `DESIGN_GUIDE_HISTORY.md`, or `SOURCE_VECTOR/`. Never `git add` `01_Brand_System/Current/fonts/` or `fonts-local/`. Fonts are read in place from `01_Brand_System/Current/fonts-local/`. Pangram order number, plan and licence terms are unknown: say what each option needs, especially for modified letters. Nothing is approved. Local server: `python3 -m http.server 18308 --bind 127.0.0.1` from the repo root (8765 and 8791 are taken).

## Approval gate

Brad picks one custom wordmark. Then Stage 3, `00_Governance/Sessions/Prompts/2026-10-28-307-9d2c_STAGE3_MASTER_FILES.md`. Do the AGENTS.md close-out.
