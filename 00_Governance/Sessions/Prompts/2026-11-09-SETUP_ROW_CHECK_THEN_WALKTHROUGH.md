Setup row check, then walkthrough and brand kit checks: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-09-SETUP_ROW_CHECK_THEN_WALKTHROUGH.md.

Written 9 November 2026, 8:45 PM NZDT. Manifest: top entry of `00_Governance/PROJECT_MANIFEST.md` (9 November 2026, 8:45 PM). Task CE-WEB-V13-DOCSTYLE-20261107, status Review (waiting on Brad). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_SETUP_ROW.md`. Follows `2026-11-09-WALKTHROUGH_CHECK_THEN_BRANDKIT.md` (kept; its questions still stand).

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: Brad's reply is likely wording adjustments across two sections of the home page, which need care to keep claims accurate.

## Objective

Get Brad's verdict on the new "Your AI, set up" row in "What you get", make any wording changes, align "Tailored setup" if he asks, then carry on with the walkthrough check and the brand kit v13 check. No extra scope.

## Sources

1. The checkpoint above.
2. `01_Brand_System/Website_Mockup_v13_Document_Style/index.html`, sections "What you get" and "First safe. Then useful.".
3. `01_Brand_System/Website_Mockup_v13_Document_Style/COPY_CHANGES.md` items 39 to 44.
4. `DESIGN.md` and `PRODUCT.md`.

## Approvals in force

D-WEBV13-LOOK-20261109, D-DOCSTYLE-MASTER-20261107, D-HEADFONT-OBJECT-20261106, the no-decorative-underline rule and the never-one-person rule. Documents stay exactly as they are.

## Questions for Brad

1. Is the "Your AI, set up" wording right? Recommend yes; "drafted in your writing style" is the accurate claim.
2. Should "Tailored setup" list the same five items? Recommend yes, in one short sentence, so the two sections agree.
3. Then the walkthrough and brand kit questions from the earlier prompts.

## Blockers

Email drafting, calendar bookings and the daily brief are described on the page but not yet built or tested as methods. This does not block the mockup; it blocks publication.

## Constraints

v13 website files and their records only. Never edit v12, the v5 animation originals or any document, form, guide or diagram. NZ English, no em dashes, no decorative underlines. Take `.git/clarity-engine-save.lock` before shared records.

## Output and location

Changes in the v13 folder; Brad's answers in the manifest and a checkpoint.

## Checks

Headless Chrome or the Cursor browser at 1440, 768 and 375 px; Impeccable detector on `index.html` and `site.css`.

## Next action

Show Brad the "What you get" section with Done / Next / Decision needed.

## Approval gate

Brad accepts the row. That permits nothing beyond the mockup.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, then a CE-130 save on `claude/website-rethink-20261104`. Do not save `v5/frames/`, `video-source/`, `__pycache__/`, font files or `.impeccable/`.
