# Checkpoint: enquiry to booking diagram options built

7 November 2026, 2:30 PM NZDT. Task CE-WORKFLOWMAP-20261107-c3a7 (B2), status Review. Writer: Claude (Cursor). Prompt followed: `00_Governance/Sessions/Prompts/2026-11-07-ENQUIRY_TO_BOOKING_DIAGRAMS.md`. Successor prompt: `00_Governance/Sessions/Prompts/2026-11-07-ENQUIRY_DIAGRAM_CHOICE.md`.

## Done

- Three diagram options of Sam's enquiry to booking workflow, drawn with the diagram-design skill in the document style (D-DOCSTYLE-MASTER-20261107):
  - `09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/enquiry/option-1-swimlane.html`: who does each step (rows for Sarah, the AI assistant and Sam).
  - `.../enquiry/option-2-handovers.html`: what passes from step to step (cards with arcs).
  - `.../enquiry/option-3-sequence.html`: what happens, in order (lifelines for Sarah, Email, Sam, AI assistant, Calendar).
- One form record `enquiry/record_enquiry.json` (`ce-managed-1`, passes `model.validate`), ratings in `enquiry/ai_fit_enquiry.json`, script `enquiry/build_enquiry.py`. No hand-typed diagram text.
- Diagram profile `~/.diagram-design/profiles/clarity-engine.md` rewritten to the document style (outside the project; write approved by Brad in chat). Skill style guide untouched.
- Background: `BACKGROUND.md` section 7b (Sarah decision, materials for "what moves", departures, checks, limits).

## Checks

- `model.validate` passes. `self_check.py` OK on all three. Lowest text contrast 7.0 to 1.
- 1340 px screenshots in `enquiry/shots/`, reviewed; three sequence faults found and fixed.
- True 375 px (browser device emulation): no page sideways scroll; diagram scrolls in its own frame; brand fonts load.
- Wording: no price; draft "Not sent"; "Nothing reaches Sarah until Sam taps send".
- Side by side with the AI policy benchmark at 1340 px: one family.
- Not checked: print, Safari, Firefox, screen reader, reader test, a record with gaps.

## Decisions taken without asking Brad (recorded to overturn)

- Sarah is an outside handover recipient, not a form person.
- Both branches out of the rules check are "only if" links.
- Third option is a sequence diagram.

## Save receipt (CE-130)

- 7 November 2026, 2:35 PM. Commit `f254492f3df15b18d914b7419099fca8639c1e07` on `claude/website-rethink-20261104`, pushed; `git ls-remote` matches; repository private. 23 explicit paths, including the earlier unsaved style lock records (D-DOCSTYLE-MASTER-20261107).
- Local only, by design: licensed font files; `shots/example-a4.pdf` (may carry embedded fonts); the diagram profile in `~/.diagram-design/` (outside the repository). Other untracked files in the folder were not reviewed and are not part of this save.

## Next

Brad picks one option (recommended: option 1, swimlane). Choosing does not approve form changes, a rating field in the form, client use or B2 as a master standard.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: the next step refines the chosen diagram against a locked visual benchmark, where small drift is the failure to avoid.
