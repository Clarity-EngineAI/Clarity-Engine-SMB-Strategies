# Colour review record

Task CE-S304-COLOUR-20261028-9d2c (part of CE-S304-BRANDBASICS-20261028-9d2c). 28 October 2026. Status: DRAFT until Brad decides. Author: Claude (Opus-class session). No Codex check yet.

## Recommendation

Keep charcoal #1c1b1f, white, warm white #f9f6f0, yellow #ffd64e, mint #c5e5cb and pale purple #cec8f4 unchanged. Merge the website muted grey #676367 into supporting text #55525b. Merge the document rule #d5d1d6 into the rule #d4d0c8. Add written state rules. 12 values, none new. Detail: `01_Brand_System/Current/COLOUR_REVIEW/PALETTE_RECOMMENDED.md`.

## Why

- Hue: warm neutrals and yellow share one family (85 to 92); charcoal, supporting text and pale purple share another (291 to 301). Yellow and violet are near opposites. It reads as one family.
- #676367 fails 4.5 on yellow (4.21), mint (4.34) and pale purple (3.71). #55525b passes all (lowest 4.81).
- Yellow, mint and purple are the same lightness. In greyscale yellow and mint become the same grey (contrast 1.03). Written labels on every panel are the safeguard.

## Honest cons

Website muted text gets darker (5.90 to 7.65 on white). Text-box borders are darker. Fills still cannot be told apart by colour alone. No chart colours. Print unproven (no CMYK).

## Evidence

Script `01_Brand_System/Current/COLOUR_REVIEW/scripts/palette_tests.py`, output `01_Brand_System/Current/COLOUR_REVIEW/results.txt`, analysis `ANALYSIS.md`, sheet `COMPARISON_SHEET.html` (seen in the browser pane, greyscale view tested; PP fonts did not load from the preview pane, Arial showed, no effect on colour). Proposed change list: `PROPOSED_BS1_DRAFT_3_COLOUR_CHANGES.md`.

## Not tested

Real print, real colour-blind readers, email dark mode, a person reading the sheet (Brad's step).

## Not changed

BS1-draft-2, the logo, fonts, website, form, pointer files, templates. Nothing published.

## Gate

Brad confirms the recommended palette or names changes. If confirmed: write `COLOUR_DECISION.md` next to `FONT_DECISION.md`, produce BS1 draft 3, accept the specification, apply pointer changes only, then the form pass `2026-10-28-303-f1a3_APPLY_STYLE_GUIDE_TO_FORM.md` (CE-S305-FORMSTYLE-20261028-4e7a).

## Second pass: background neutrals (28 October 2026)

Brad does not like how yellow sits on the grey-brown background. Covered warm white #f9f6f0, sand #eae7e1 and the form greys #f8f7f3 and #f1f0eb. Best guess of what he means: the warm white page (largest area under the yellow), then sand.

Finding: the neutral is only 7 degrees from yellow in hue (3 to 5 for the form greys) and yellow edge contrast is 1.14 to 1.31, so the page reads as a thin copy of the yellow. A cooler or tinted light page barely changes tone contrast (1.28 to 1.40); only a charcoal canvas does (12.22). A deeper stone is worse (1.09). Nudging the yellow alone does not fix it.

Recommendation: A, Cool white, canvas #fafafc, quiet fill #f0eff4, everything else unchanged, 12 values. Runners-up: B Neutral paper (lowest risk) and F Charcoal canvas (the only one that changes how yellow looks; 13 values unless sand is dropped).

Cons of A: yellow edge only 1.30 to 1.34; cooler and more clinical; departs from the designated guide (warm white, sand), so guide, website and form would need to follow. Not tested: real print, email dark mode, real readers; fonts and logo images did not load in the preview snapshot (paths checked).

Files: `01_Brand_System/Current/COLOUR_REVIEW/BACKGROUND_OPTIONS/` (`COMPARISON_BACKGROUNDS.html`, `ANALYSIS.md`, `PROPOSED_BS1_DRAFT_3_BACKGROUND.md`, `results.txt`, `scripts/`). Unchanged: BS1-draft-2, logo, fonts, website, form, pointers. Not saved to git.
