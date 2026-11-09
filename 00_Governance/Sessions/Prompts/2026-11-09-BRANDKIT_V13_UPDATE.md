Brand kit update to the v13 website look: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-09-BRANDKIT_V13_UPDATE.md, then do only this task.

Written 9 November 2026, 6:55 PM NZDT. Manifest: top entry of `00_Governance/PROJECT_MANIFEST.md` (9 November 2026, 6:55 PM). Task CE-BRANDKIT-V13-20261109, status Not started. Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_KEPT.md`. Replaces `2026-11-09-WEBSITE_V13_VERDICT.md` (kept).

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: rewriting the brand kit's website rules means reconciling several existing records without losing approved history, which needs careful judgement.

## Objective

Make the brand kit match the website look Brad approved (v13, the document style), so every future page builds from one current record. One short session. Brad is behind schedule: no extra scope. After this, work returns to the main form, guides and training.

## Sources (read in this order)

1. `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_KEPT.md` (what Brad approved and what it covers).
2. `01_Brand_System/Website_Mockup_v13_Document_Style/README.md` and `site.css` (the approved look: tokens, rules, colour meanings).
3. `01_Brand_System/CURRENT_DESIGN_GUIDE.md` (line 7 says the website stays on Kōwhai and Tide until Brad approves a document-style mockup; that condition is now met).
4. `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`, `Current/COLOUR_IDENTITY/DIRECTION_A/values.md`, `Current/FONT_DECISION.md`, `Current/CONSUMERS.md`, `Current/CONFLICTS.md`.
5. `DESIGN.md` and `PRODUCT.md` at the project root.
6. `01_Brand_System/DESIGN_GUIDE_HISTORY.md` (how to record the change and the rewind route).

## Approvals in force

- D-WEBV13-LOOK-20261109 (Brad, 9 November 2026): keep v13's look for the website; leave the first-screen gap.
- Brad, 9 November 2026, 6:54 PM: "the documents have a style already and need to remain as is". This task changes website records only. `GUIDE_AND_DOCUMENT_STYLE.md`, the AI policy benchmark and every form, document, guide and diagram template stay exactly as they are, including the yellow topic line.
- D-DOCSTYLE-MASTER-20261107: document style overrules for forms, documents and diagrams.
- D-HEADFONT-OBJECT-20261106: website headings in PP Object Sans Bold.
- Brad, 9 November 2026: no decorative underlines or highlighter bars; no yellow heading line on the website (documents keep it).
- Brad, 4 and 9 November 2026: never present Clarity Engine as one person; "we", "Clarity Engine" and "our team" are fine.

## Do this

1. Update `CURRENT_DESIGN_GUIDE.md`: the website now follows the document style as shown in v13; point to the v13 folder as the website reference. Keep the history note.
2. Add a website section to the colour record (`values.md`) saying what each colour does on the website now: white sections, ink text, Tide for links only if v13 uses it, lilac stage labels, mint timeline labels, one gold button per view. Take values from `site.css`; invent none. Do not change or remove any existing colour value, because documents may rely on it.
3. Update `DESIGN.md` so it describes the v13 website, not v12's teal bands. Use the Impeccable skill's document route if it fits (`impeccable-documenter` derives from the shipped page).
4. Add one entry to `DESIGN_GUIDE_HISTORY.md` with the date, decision ID and how to rewind to v12.
5. Check `CONSUMERS.md` and `CONFLICTS.md` for anything that still says the website uses teal bands; update or flag.

## Constraints

Website records only. Read `GUIDE_AND_DOCUMENT_STYLE.md` as a source; never edit it or any document, form, guide or diagram file. If a website rule seems to need a document change, stop and ask Brad. Never edit v12, v13 page files or the v5 animation originals. No publication, hosting, pricing, form wiring, other pages. Keep superseded wording findable (history, not deletion). Colours only from `GUIDE_AND_DOCUMENT_STYLE.md` and v13 `site.css`. Licensed fonts never committed. NZ English, no em dashes. Take `.git/clarity-engine-save.lock` before shared records.

## Checks

Every colour value in the updated records matches `site.css` or `GUIDE_AND_DOCUMENT_STYLE.md`. `git diff` shows no change to `GUIDE_AND_DOCUMENT_STYLE.md` or any document, form, guide or diagram file. No record still says the website stays on Kōwhai and Tide bands. Links open. `FIND_IT.md` points to the current website reference.

## Next action

Make the updates, then show Brad a short list of what changed with Done / Next / Decision needed.

## Approval gate

Brad confirms the updated brand kit reads correctly. That approval does not permit publication or other pages.

## Next after this

Return to the main form, guides and training. Start by reading `00_Governance/PROJECT_SCOPE_SUMMARY.md` and the manifest's form-track entries (setup plan sample review, ChatGPT Business admin review) and ask Brad which comes first.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, FIND_IT if the current reference changes, then a CE-130 save on `claude/website-rethink-20261104`. Do not save `v5/frames/`, `video-source/`, `__pycache__/`, font files or `.impeccable/`.
