Website v13 decision: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-09-WEBSITE_V13_DECISION.md, then do only this task.

Written 9 November 2026, 3:15 PM NZDT. Manifest: top entry of `00_Governance/PROJECT_MANIFEST.md` (9 November 2026, 3:15 PM). Task CE-WEB-V13-DOCSTYLE-20261107, status Review, waiting on Brad. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_READY_FOR_BRAD.md`.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: Brad's likely answer is small visual adjustments to v13, which need careful judgement against the document style and Impeccable's craft floor.

## Objective

Get Brad's verdict on the website look and act on it within scope. Brad is behind schedule: no extra scope. After the verdict, work returns to the main form, guides and training.

## Sources (read in this order)

1. `01_Brand_System/Website_Mockup_v13_Compare/index.html` (what Brad reviews).
2. `01_Brand_System/Website_Mockup_v13_Document_Style/README.md` (changes, colour meanings, checks, not tested).
3. `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`, `DESIGN.md`, `PRODUCT.md`.
4. For any edit: the Impeccable skill (`/Users/admin/.agents/skills/impeccable/SKILL.md`), `scripts/impeccable context --target 01_Brand_System/Website_Mockup_v13_Document_Style/index.html` once, `reference/craft-floor.md` before edits.

## Approvals in force

- D-DOCSTYLE-MASTER-20261107: document style overrules for forms, documents and diagrams; the website follows only if Brad approves a mockup.
- Brad, 9 November 2026: no decorative underlines or highlighter bars under headings or words (AGENTS.md). The website's yellow heading lines were removed for this reason.
- Brad, 9 November 2026: the enquiry animation is a placeholder; do not redesign it.

## The question for Brad

Keep v13's look for the website, keep v12, or adjust (say what). Things to look at are listed on the compare page.

## What each answer permits

- Keep v13: a separate task updates the brand kit (`01_Brand_System/Current/`, CURRENT_DESIGN_GUIDE.md, colour record) and DESIGN.md to the document-style website. Not publication.
- Keep v12: v13 stays as history; no brand-kit change.
- Adjust: make only the named changes in v13, recheck (contrast, one gold per view, 375/768/1440 px), refresh shots and the compare page, ask again.

## Open questions

- Whether Brad wants the yellow heading line back on the website (it stays in documents).
- Whether the animation's PP Frama heading should become PP Object Sans to match the page (a one-line change in the v13 copy only, if Brad allows).

## Constraints

Mockup only. Never edit v12 or the v5 originals. No publication, hosting, pricing, form wiring. Brand-kit edits only after Brad says keep v13, as their own task. Colours only from GUIDE_AND_DOCUMENT_STYLE.md; licensed fonts never committed. NZ English, no em dashes. Take `.git/clarity-engine-save.lock` before shared records.

## Output and location

Changes in `01_Brand_System/Website_Mockup_v13_Document_Style/` and `Website_Mockup_v13_Compare/`; decision recorded in PROJECT_MANIFEST.md and a checkpoint.

## Checks

Rerun contrast, one gold per view, sideways scroll and reduced motion after any edit; refresh screenshots and compare-page slice offsets if section heights change.

## Next action

Show Brad the compare page with Done / Next / Decision needed and record his answer.

## Approval gate

Brad's verdict. Review is separate from permission to change the brand kit.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, FIND_IT if files move, then a CE-130 save on `claude/website-rethink-20261104`. Do not save `v5/frames/`, `video-source/`, `__pycache__/` or font files.
