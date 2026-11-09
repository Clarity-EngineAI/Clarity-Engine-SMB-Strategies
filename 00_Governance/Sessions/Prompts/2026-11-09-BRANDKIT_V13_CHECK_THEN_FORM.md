Brand kit v13 check, then back to the form: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-09-BRANDKIT_V13_CHECK_THEN_FORM.md.

Written 9 November 2026, 7:35 PM NZDT. Manifest: top entry of `00_Governance/PROJECT_MANIFEST.md` (9 November 2026, 7:35 PM). Task CE-BRANDKIT-V13-20261109, status Review (waiting on Brad). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-09-BRANDKIT_V13_UPDATED.md`. Replaces `2026-11-09-BRANDKIT_V13_UPDATE.md` (kept).

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: the session is Brad's short confirmation, then reading the form-track entries and asking which comes first, which is light work.

## Objective

Get Brad's confirmation that the brand kit's website records read correctly, settle one small question, then return to the main form, guides and training. Brad is behind schedule: no extra scope.

## Sources

1. `00_Governance/Sessions/Checkpoints/2026-11-09-BRANDKIT_V13_UPDATED.md` (what changed and what is open).
2. `01_Brand_System/CURRENT_DESIGN_GUIDE.md` and the website section at the end of `01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/values.md` (the two things Brad reads).
3. For the form track: `00_Governance/PROJECT_SCOPE_SUMMARY.md` and the manifest's form-track entries (setup plan sample review, ChatGPT Business admin review).

## Approvals in force

- D-WEBV13-LOOK-20261109 (Brad, 9 November 2026): keep v13's look for the website.
- Brad, 9 November 2026, 6:54 PM: "the documents have a style already and need to remain as is". `GUIDE_AND_DOCUMENT_STYLE.md` and every document, form, guide and diagram stay unchanged.
- D-DOCSTYLE-MASTER-20261107, D-HEADFONT-OBJECT-20261106, the no-decorative-underline rule and the never-one-person rule all stand.

## Questions for Brad

1. Does the updated brand kit read correctly? Yes permits nothing beyond the records themselves: no publication, hosting, pricing, form wiring or other pages.
2. `GUIDE_AND_DOCUMENT_STYLE.md` line 14 still says the website is "not yet" in the document style. Recommend: leave it, because the current design guide already says it is out of date and the file stays untouched. Alternative: allow a one-line status change to that file only.
3. Which form-track item comes first: the setup plan sample review or the ChatGPT Business admin review?

## Constraints

Website records only for any correction to the brand kit update. Never edit `GUIDE_AND_DOCUMENT_STYLE.md` unless Brad picks the one-line option in question 2, and then only line 14. Never edit v12, v13 page files or the v5 animation originals. NZ English, no em dashes. Take `.git/clarity-engine-save.lock` before shared records.

## Output and location

Record Brad's answers in the manifest and a checkpoint. If he asks for corrections, make them in the same files as the checkpoint lists. Then start the form item he picks, from its own handover.

## Checks

Any correction keeps colour values to `site.css` or `GUIDE_AND_DOCUMENT_STYLE.md`. `git diff` shows no change to document, form, guide or diagram files.

## Next action

Show Brad the two records and ask the three questions with Done / Next / Decision needed.

## Approval gate

Brad confirms the brand kit update. That approval does not permit publication or other pages.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, FIND_IT if a current file moves, then a CE-130 save on `claude/website-rethink-20261104`. Do not save `v5/frames/`, `video-source/`, `__pycache__/`, font files or `.impeccable/`.
