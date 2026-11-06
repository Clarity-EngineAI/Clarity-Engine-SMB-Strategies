# Checkpoint: v12 heading font decided

6 November 2026, 10:12 PM. Task CE-WEB-V12-LAST-ATTEMPT. Status: Review. Mockup only, nothing live. Follows `2026-11-06-WEBSITE_V12_IMPECCABLE_REVIEW.md`.

## Decision
D-HEADFONT-OBJECT-20261106. Brad, chat: "Yes, Object Sans Bold for all website headings", after a seven-font comparison (`01_Brand_System/Website_Mockup_v12/heading-fonts.html`) and a full-page look. On Neue Montreal Medium: "a little 'fancy' and not as relatable ... for docs this font works well". Documents unchanged by this decision.

## Done
- `FONT_DECISION.md`: new section and header update. `fonts/web/PPObjectSans-Bold.woff2` copied (SHA-256 matches; kept out of git); `fonts/README.md` notes the fifth web face. `CURRENT_DESIGN_GUIDE.md` fonts line updated.
- `DESIGN.md`: tokens, typography and open list updated; North Star "Plain Paper, Real Work".
- v12: Object Sans Bold is the default for headings, statement lines and timeline labels; Brad's large paragraph moved to Neue Montreal. All `?type=` switches removed, including the Google Fonts reference set. `SPEC.md` and `README.md` updated. `heading-fonts.html` kept as the record of the choice.
- Checks: no sideways scroll at 375, 768, 1440; fonts loaded (Object Sans 700, Neue Montreal 400 and 500); one visible gold button per view (the two-gold reading at the foot of the phone page is the close button hidden under the header); no-JS shows all panels; detector 10 (9 padding and 1 chip border, both false positives); 0 em dashes.

## Waiting on Brad
Keep v12 or stay on v11; go-ahead to save to GitHub; Pangram web licence; a real team photo; PRODUCT.md and DESIGN.md as standards.

## Update, 10:17 PM
Brad: keep v12 as the website direction, and save today's work to GitHub. The keep-or-drop prompt is no longer needed. Next task: B1 AI policy template.

Next prompt: `00_Governance/Sessions/Prompts/2026-11-06-AI_POLICY_TEMPLATE_B1.md`.
