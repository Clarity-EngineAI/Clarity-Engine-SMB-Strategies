Website v13 verdict: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-09-WEBSITE_V13_VERDICT.md, then do only this task.

Written 9 November 2026, 5:30 PM NZDT. Manifest: top entry of `00_Governance/PROJECT_MANIFEST.md` (9 November 2026, 5:30 PM). Task CE-WEB-V13-DOCSTYLE-20261107, status Review, waiting on Brad. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_WE_VOICE.md`. Replaces `2026-11-09-WEBSITE_V13_DECISION.md` (kept).

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: Brad's answer is likely small visual or wording adjustments to v13, which need careful judgement against the document style and Impeccable's craft floor.

## Objective

Get Brad's verdict on the website look and act on it within scope. Brad is behind schedule: no extra scope. After the verdict, work returns to the main form, guides and training.

## Sources (read in this order)

1. `01_Brand_System/Website_Mockup_v13_Compare/index.html` (what Brad reviews; v13 shots are current as of 5:25 PM).
2. `01_Brand_System/Website_Mockup_v13_Document_Style/README.md` (changes, copy changes, colour meanings, checks, not tested) and `COPY_CHANGES.md` items 34 to 37.
3. `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`, `DESIGN.md`, `PRODUCT.md`.
4. For any edit: the Impeccable skill (`/Users/admin/.agents/skills/impeccable/SKILL.md`), `scripts/impeccable context --target 01_Brand_System/Website_Mockup_v13_Document_Style/index.html` once, `reference/craft-floor.md` before edits. For browser annotation: `reference/live.md`; `.impeccable/live/config.json` already targets v13 only. In Cursor, re-poll silently on timeouts (loop the poll until a non-timeout event).

## Approvals in force

- D-DOCSTYLE-MASTER-20261107: document style overrules for forms, documents and diagrams; the website follows only if Brad approves a mockup.
- Brad, 9 November 2026: no decorative underlines or highlighter bars under headings or words.
- Brad, 9 November 2026: the enquiry animation is a placeholder; do not redesign it.
- Brad, 4 and 9 November 2026: never present Clarity Engine as a one-person business. Write "we" and "Clarity Engine". "Our team" is allowed (Brad's own words, 9 November). Brad may speak as "I" only in his own introduction.

## The question for Brad

Keep v13's look for the website, keep v12, or adjust (say what). Also: the first screen at 1440 px now has an empty gap in the left column where the Brad line was. Leave it, or close it up?

## What each answer permits

- Keep v13: a separate task updates the brand kit (`01_Brand_System/Current/`, CURRENT_DESIGN_GUIDE.md, colour record) and DESIGN.md to the document-style website. Not publication.
- Keep v12: v13 stays as history; no brand-kit change. The "we" copy changes would still need carrying into whichever version goes forward (ask Brad).
- Adjust: make only the named changes in v13, recheck, refresh shots and the compare page, ask again.

## Open questions

- Whether Brad wants the yellow heading line back on the website (it stays in documents).
- Whether the animation's PP Frama heading should become PP Object Sans (one line, v13 copy only, if Brad allows).
- Whether other pages and documents (forms, guides, v12, `SPEC.md`) should be checked for one-person wording. Not searched yet; ask before widening scope.

## Constraints

Mockup only. Never edit v12 or the v5 originals. No publication, hosting, pricing, form wiring. Brand-kit edits only after Brad says keep v13, as their own task. Colours only from GUIDE_AND_DOCUMENT_STYLE.md; licensed fonts never committed. NZ English, no em dashes. Take `.git/clarity-engine-save.lock` before shared records.

## Output and location

Changes in `01_Brand_System/Website_Mockup_v13_Document_Style/` and `Website_Mockup_v13_Compare/`; decision recorded in PROJECT_MANIFEST.md and a checkpoint.

## Checks

After any visual edit: contrast, one gold per view, sideways scroll at 375/768/1440 px, reduced motion. Refresh screenshots and compare-page slice offsets if section heights change. Contrast, gold and sideways scroll were last run before the 9 November copy changes.

## Next action

Show Brad the compare page with Done / Next / Decision needed and record his answer.

## Approval gate

Brad's verdict. Review is separate from permission to change the brand kit.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, FIND_IT if files move, then a CE-130 save on `claude/website-rethink-20261104`. Do not save `v5/frames/`, `video-source/`, `__pycache__/`, font files or `.impeccable/`.
