Mind map consolidation: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-10-30-MINDMAP_CONSOLIDATE_REPORTS.md.

In plain words: five Codex sessions wrote reports about their work. This session reads them and adds only what is new or different to the mind map. It saves nothing to GitHub until the save lock question is settled.

Model: Claude Sonnet 5.5, medium reasoning. Reason: careful reading and comparison, no design work. (The brand report suggests a low-effort model; that was for its own save recovery, not this job.)

## Read first, in order
1. `00_Governance/Reviews/CE-MINDMAP-20261030-7b3e/index.html` (the mind map and its data).
2. `00_Governance/Reviews/CE-MINDMAP-20261030-7b3e/Session_Reports/README.md`.
3. The five reports in the same `Session_Reports/` folder:
   - `2026-10-30_brand-guide-history-backup-and-claude-handover.md`
   - `2026-10-30_form-platforms-review-and-claude-prompt.md`
   - `2026-10-30_manual-work-photo-series-v2-b2a9.md`
   - `2026-10-30_photo-style-and-manual-work-b2a9.md`
   - `2026-10-30_photo-treatments.md`
   The reports are long. Read the headings and "Items", "Contradicts" and "Not sure" parts first; open detail only where an item is unclear.

## What the first report (brand guide, history, backup) already says
- Historical only: the 28 October web and print style guide v1.0 (nine-page PDF), its history trail, and the Claude handover prompt. Current brand is `01_Brand_System/Current/`. Do not show these as current.
- Finished 28 October: a tested private backup of the brand guide and history (156 files, Drive folder, receipt in `CE-BRAND-RECOVERY-20261028-c62a/RECOVERY_RESULT.md`). It does not cover the later brand kit or the whole workspace. Whether it is still in Drive was not rechecked.
- Not known: whether Claude ever finished the single brand specification and logo list, or whether Codex checked it. Record as "not known", not "done".
- Its own save to GitHub FAILED before commit (a checking error on the PDF, not damage). Report and the PDF are local only. Its isolated worktree is at `/private/var/folders/f7/hd173fmx59x8xtmsc_pjnxqw0000gp/T/ce-session-sweep-brand-oh_ka1tu/worktree`.
- Held out of GitHub: three newer edits (`CURRENT_DESIGN_GUIDE.md`, `DESIGN_GUIDE_HISTORY.md`, `design-guide.md`), duplicate PDF copies, the recovery zip, and local-evidence folders.

## Save lock warning (read before any save)
- The brand-history sweep left `.git/clarity-engine-save.lock` in place, owner `codex/session-sweep-brand-history-20261030`. Its save failed, so it never released the lock.
- Another sweep (form platforms, `CE-SESSION-SWEEP-FORM-20261030-e2c7`) also created its own lock; its final outcome must be read from its report.
- Two photo reports say they found other owners' locks and stopped, so their reports are local only.
- Claude cannot read `.git` here (deny rule). Ask Brad to run `cat .git/clarity-engine-save.lock` in Terminal, and decide with him who owns it. Never remove a lock you did not create. If the owner's session is finished and its save failed, Brad decides whether to clear it.

## The job
1. Read all five reports. For each item, check whether the mind map already has it.
2. Add only what is new or different, keeping the mind map's existing format. Do not overwrite. Mark each added item with its source report.
3. Keep historical items marked as historical. Keep "not known" as "not known".
4. Collect contradictions and unanswered questions from all five reports into one short list for Brad.
5. List every report's unsaved files and held-back files in one table-free list (name, where it is, why held). This feeds the Save and Join Up step.
6. Do not commit, push, merge or touch any lock in this job. Saving is the Save and Join Up task (`2026-10-30-SAVE_AND_JOIN_UP.md`) after Brad settles the lock.

## Approval gate
Brad reviews the updated mind map. This approves nothing else, and no save or branch join.

## Next
Save and Join Up, once the lock owner is confirmed.
