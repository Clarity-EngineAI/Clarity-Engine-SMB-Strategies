Brand kit review fixes: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 4 review. Manifest v4.47. Status: waiting on Brad's review. Model: Claude Sonnet 5.5, reasoning medium, Mac. Plain NZ English, no em dashes, no emojis. Open with Done, Next, Decision needed.

## Objective

Apply Brad's comments on the brand kit, then record his approval or the changes he wants.

## Sources

1. `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/REVIEW.md`, section "Stage 4, brand kit assembled".
2. `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/README.md` (pages, sources, proposals, checks).
3. `01_Brand_System/Current/LOGO_BRAND_KIT/LOGO_RULES.md`.

## Approvals and blockers

- Approved: Stage 3 (D-LOGORULES-307-9d2c), fonts, wordmark, Title case, master mark, Kōwhai in chat.
- Not approved: the kit, its proposals (idea line, voice qualities, spacing 64 and 96, 4 px corners, button styles, social layouts).
- Open small fix needing Brad's yes: in `LOGO_CHAPTER.html` remove `height:auto` from `.stage img` (part-pixel logos) and add a link back to `KIT/index.html`.
- Licence: no PP Neue Gstaad Logo Licence. Lockup not for public use. Warning stays out of the visual pages at Brad's request.

## Rules

Never redraw, recolour or simplify the mark. Never edit the website, the form, `AGENTS.md`, `CURRENT_DESIGN_GUIDE.md` or `DESIGN_GUIDE_HISTORY.md`. Never `git add` `01_Brand_System/Current/fonts/` or `fonts-local/`. Serve on port 18309.

## Checks

After any edit, rerun `LOGO_BRAND_KIT/TESTS/kit_check.html` in headless Chrome (command in the file) and quote the result lines.

Approval gate: Brad approves the kit. Then the queued colour write-up (`Sessions/Prompts/2026-10-28-306-9d2c_COLOUR_DECISION_WRITEUP.md`) and the form restyle wait for their own go.

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: medium. Reason: small edits to a finished kit from Brad's comments.
