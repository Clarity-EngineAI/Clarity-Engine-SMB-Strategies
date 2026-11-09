# Checkpoint: brand kit website records updated to v13

9 November 2026, 7:35 PM NZDT. Task CE-BRANDKIT-V13-20261109, status Review (waiting on Brad). Writer: Claude (Cursor). Prompt followed: `00_Governance/Sessions/Prompts/2026-11-09-BRANDKIT_V13_UPDATE.md`. Successor: `00_Governance/Sessions/Prompts/2026-11-09-BRANDKIT_V13_CHECK_THEN_FORM.md`. Authority: D-WEBV13-LOOK-20261109; Brad, 6:54 PM: documents stay as they are.

## Done

- `01_Brand_System/CURRENT_DESIGN_GUIDE.md`: website now follows the document style as shown in v13; v13 folder and `DESIGN.md` named as the website reference; old Kōwhai-and-Tide rule kept as a history line. Notes that the guide and document style's "Where it applies" line is out of date and left unchanged.
- `01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/values.md`: new section "Website, from 9 November 2026" at the end, with what each colour does on the website and seven rules. No existing colour value changed or removed; a header line says which roles the section replaces for the website.
- `DESIGN.md`: rewritten for v13 (white sections, label bands, square corners, no shadows, ink focus ring, Tide for links only). v12's rules kept in a "Superseded on 9 November 2026" section; full earlier file at commit cf844a90. Status stays Review. Written by hand from `site.css` rather than through the Impeccable documenter, so Brad's recorded answers and approval states were kept.
- `01_Brand_System/DESIGN_GUIDE_HISTORY.md`: 9 November row with the decision and the rewind route (v12 folder unchanged; restore `DESIGN.md` cf844a90, `CURRENT_DESIGN_GUIDE.md` f254492f, `values.md` 65a56bad as copies).
- `01_Brand_System/Current/CONSUMERS.md`: rows 14 to 16 (v12 stays as history; v13 `SPEC.md` still describes Tide bands; brand kit preview `kit.css` shows Tide bands).
- `01_Brand_System/Current/CONFLICTS.md`: checked, no website band wording; superseded history, not changed.
- `FIND_IT.md`: website lines now point to v13 as the current look.

## Checks

- Every hex added to the changed records is in v13 `site.css` or `GUIDE_AND_DOCUMENT_STYLE.md` (the retired hexes in `DESIGN.md` are the existing retired list).
- `git diff`: no change to `GUIDE_AND_DOCUMENT_STYLE.md`, `PRODUCT.md`, `FONT_DECISION.md`, v12, v13 or any document, form, guide or diagram file.
- Links in the changed files resolve, except three older `FIND_IT.md` links to files that live on another branch (not changed here).
- Stale wording: only the history row, the history line in `CURRENT_DESIGN_GUIDE.md`, and `GUIDE_AND_DOCUMENT_STYLE.md` line 14 (protected) still say the website stays on Kōwhai and Tide.

## Open for Brad

1. Confirm the updated brand kit reads correctly (approval gate). Does not permit publication or other pages.
2. `GUIDE_AND_DOCUMENT_STYLE.md` line 14 still says "The website: not yet". Leave it (the current design guide says it is out of date) or allow a one-line status change to that file only.
3. Not asked (no extra scope): whether the brand kit preview page (`kit.css`) follows the website or the document style; v13 `SPEC.md` update; the animation's own off-palette pale lilac, noted in neither record by hex.

## Not done

- No rendering or browser check; these are text records. Proportion limits not measured on v13.
- Practical user guide: not changed; this task does not change how anyone uses the solution.

## Save receipt

Content commit 6921d7f2 on `claude/website-rethink-20261104`, pushed 9 November 2026, 7:40 PM NZDT; remote tip read back and matched exactly. Included: the 11 files listed in that commit. Local only, as before: font files; v5 `frames/`, `video-source/`, `__pycache__/`; `.impeccable/`; the two unrelated modified review files already in the working copy (`CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`, `CE-S307-LOGOKIT-20261028-9d2c/REVIEW.md`), not touched or saved here.
