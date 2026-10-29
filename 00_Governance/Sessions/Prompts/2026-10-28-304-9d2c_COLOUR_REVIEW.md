Colour palette expert review: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Manifest v4.41. Task CE-S304-COLOUR-20261028-9d2c (part of CE-S304-BRANDBASICS-20261028-9d2c), status DRAFT until Brad decides. Model: Claude Opus 5.5, reasoning high. Machine: Mac. Skills worth loading: `impeccable` and `design-audit`.

Why: Brad does not want to change colours or fonts again. Before the palette is signed off, examine it as a high-end graphic designer would and recommend one outcome. Fonts are already locked and are not part of this session.

Locked, do not reopen: fonts (`01_Brand_System/Current/FONT_DECISION.md`: PP Frama Regular headings, PP Neue Montreal Regular, Medium, Italic; Arial fallback). Also fixed: the logo mark (never change or pick a logo file), the guide-designated charcoal and yellow direction unless the analysis shows a real fault.

Read, in order: `01_Brand_System/Current/BS1-draft-2/BRAND_SYSTEM.md` section 1 and 6 to 7 (colour roles, contrast table, panels, web and print differences); `01_Brand_System/Current/CONFLICTS.md` conflicts 1 to 3 and 7; `Approved_Library/Web_and_Print_Style_Guide_v1.0/GUIDE_TEXT.md` page 2; `01_Brand_System/Current/REVIEW_SHEET.html` (serve `01_Brand_System/` with `python3 -m http.server`; PP fonts load through the `Current/fonts-local` link); the website `Website_v8_1_TypeUI_Working_Copy/style.css` line 2 and `experience.css` line 2; the form `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/style.css` lines 1 and 9.

Questions the review must answer, each with evidence (scripts, not impressions):
1. Colour theory: hue relationships and harmony of charcoal, warm white, yellow #ffd64e, mint #c5e5cb, pale purple #cec8f4 and the supporting greys; lightness and saturation balance (use OKLCH or LCH values calculated by script); warm and cool balance; does the family feel like one agency made it.
2. Roles and grouping: which colours are brand, which are neutral, which are functional (focus, error, success, warning, links). Gaps (no mid-tone, no strong accent, no success or warning colours?). Redundancy (two secondary greys #55525b and #676367, two rule greys, sand, amber focus, deep red). What is the minimum set that does the job.
3. Coupling: a pairing matrix of text on background, panel on page, accent beside accent, with allowed, restricted and forbidden. Proportion guide (how much neutral, how much yellow, how much pastel) for web, print, form and email.
4. Accessibility and reproduction: contrast (text 4.5, graphics 3), colour-blind simulation (protan, deutan, tritan) of every pairing and status label, greyscale print, dark backgrounds, white mark on charcoal, low-quality displays and projectors.
5. Fit: does the palette suit a small-business AI setup service for owners with no AI knowledge: warm, trustworthy, clear, not generic tech. Name any cliches or risks.
6. Tints and states: hover, pressed, disabled, selected, focus ring, borders, input boundaries, shadows or none. Derive from the palette by rule, not new picks.
7. Test it in context: one visual sheet comparing the current palette and the recommended palette on the same samples (website header and hero, document header and panels, form screen with notices and errors, email). Brad judges by looking.

Output: `01_Brand_System/Current/COLOUR_REVIEW/` with a plain analysis (`ANALYSIS.md`), the recommended final palette table (`PALETTE_RECOMMENDED.md`: one value per role, pairing matrix, proportions, tint rule), the comparison sheet (HTML), and the scripts used. Record `00_Governance/Reviews/CE-S304-BRANDBASICS-20261028-9d2c/COLOUR_REVIEW.md`. Do not change BS1-draft-2; if the recommendation changes any value, write it as a proposed BS1 draft 3 for Brad's decision.

One recommendation, with the reason and the honest cons. If current colours are right, say so. Ask Brad one question: confirm the recommended palette, with a plain example.

Not allowed: logo change, website edits, form restyle, templates, new fonts, pointer changes, publication.

If Brad confirms the palette: lock it next to the fonts in a `COLOUR_DECISION.md`, accept the whole specification, apply only the pointer changes (AGENTS.md design section, CURRENT_DESIGN_GUIDE.md, DESIGN_GUIDE_HISTORY.md), then the form pass `00_Governance/Sessions/Prompts/2026-10-28-303-f1a3_APPLY_STYLE_GUIDE_TO_FORM.md` (CE-S305-FORMSTYLE-20261028-4e7a).

Still open from before: Pangram order number, plan and licence terms from Brad (permission to use PP files in any file). Pointer files are untracked in git; confirm the backup before saving. Save lock unreadable last session.

Next action: Claude does the colour review. Approval gate: Brad confirms the recommended palette or names changes.
Recommended next-session model: Claude Opus 5.5. Reasoning level: high. Reason: design judgement across colour theory, accessibility and brand fit that every later output depends on.
