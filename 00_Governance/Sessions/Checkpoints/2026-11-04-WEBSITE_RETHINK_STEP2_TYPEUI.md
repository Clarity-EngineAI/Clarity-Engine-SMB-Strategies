# Checkpoint: design rethink step 2, TypeUI exploration (CE-WEB-DESIGN-RETHINK)

In plain words: TypeUI was used to pull section patterns. Most were generic and rejected; twelve concrete patterns were kept for the v11 designs.

Date: 4 November 2026. Status: Done. Cloud session, branch `claude/website-rethink-20261104`.

## What was run
- TypeUI connected through a claude.ai connector, signed in. 15 requests used today, no daily limit.
- Catalogue listed: 52 section types (marketing, application, e-commerce).
- Workspace checked: the "Clarity Engine Imported" package online is still the 21 October v8.1 text. The local package (rewritten to the current kit on 29 October, S332) was used instead. Nothing uploaded.
- A full generation workflow was started (8 sections) and stopped after section 1. Reason: its automatic picks did not fit (a hero with a stats row needing invented numbers, an e-commerce footer with certificates), and it requires a blurred floating panel on the page, which is glassmorphism from the anti-slop list.
- Instead, 11 targeted section requests (hero comparison, timeline, workflow sequence, document previews, FAQ, testimonials, CTA, navbar, dropdown, footer).
- TypeUI fundamentals (6 files) turned into a 202-item measurable checklist.

## Outputs
- `01_Brand_System/Website_Mockup_v11_TypeUI_Exploration/TYPEUI_EXPLORATION.md`: every prompt returned, verdict and reason, and the "Kept for v11" list.
- `01_Brand_System/Website_Mockup_v11_TypeUI_Exploration/FUNDAMENTALS_CHECKLIST.md`: the checklist used to build and audit v11.
- `.agents/skills/` in the same folder: the local TypeUI design skill and fundamentals, copied from v10.

## Kept (12)
Ruled timeline band; 8/4 hero split; selected-row panel swap (for the two emails); ruled step detail with an AI / person split; editorial intro with the document fan matched to text height; document button beside the main button; FAQ answers open on the page with a closing "Ask Brad" bar; button then text link on one row; input plus button row; one-bar header; dropdown construction (not used: the menu has no drop-down, T13); calm footer ending in a single bar.

## Not kept
Stats rows, star ratings, logo walls, testimonial cards, icon tiles, badge pills, bento grids and stock illustrations. Reasons in TYPEUI_EXPLORATION.md.

## Decisions taken
- FAQ questions use h3 (the fundamentals files disagree between h3 and h4).
- Heading line height follows the kit (1.09), not the fundamentals' 1.0.

## Next
Step 3: three home page designs on one shared copy deck.
