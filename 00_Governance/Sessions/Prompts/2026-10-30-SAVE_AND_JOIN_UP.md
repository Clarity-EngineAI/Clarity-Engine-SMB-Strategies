Save and join up: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-10-30-SAVE_AND_JOIN_UP.md.

In plain words: about 1,200 changed or new files in the main folder are not on GitHub, and key work sits on separate branches. This session saves it all safely and joins the key branches, so every later session builds on one copy. Step 1 of the roadmap in `00_Governance/Reviews/CE-MINDMAP-20261030-7b3e/index.html`.

Model: Claude Sonnet 5.5, reasoning medium. Reason: careful, known Git steps, no design work.

## Before starting

- Brad: the save lock `.git/clarity-engine-save.lock` cannot be read because a permission rule blocks it. Brad allows reading it (or confirms no other session is saving) before any save.
- Check no other Claude or Codex session is running in this folder.

## The job

1. Run `git status`. Group the unsaved files: Business folder (`12_Business/`), brand and website review folders, session prompts and checkpoints, governance records, other.
2. Show Brad the groups and anything that must not go to GitHub (secrets, private client material, unclear rights). Follow `00_Governance/CE-130_ROUTINE_SAVING_POLICY.md`.
3. Save the eligible groups on a named `claude/` branch, one commit per group, explicit paths only. Push. Verify on GitHub.
4. Joining branches needs Brad's yes for each: `claude/form-platforms-chatgpt-20261030`, `claude/overnight-organise-prep-20261029`, `claude/website-strategy-20261029-4200`, `claude/magical-wu-ae9b18`, and the Codex daylight photo branch. Recommend an order. No automatic merge, no force push, no deletion.
5. Update the shared records: `PROJECT_MANIFEST.md`, `NEXT_SESSION.md`, `NEXT_SESSION_MANIFEST.md`, `FIND_IT.md`, `WHERE-WE-ARE.md`. Add the mind map and the Mac and Windows work.
6. Do not delete the 195 old branches or the old worktrees. List them for a later tidy-up only.

7. Added 30 October 2026 at Brad's request: read every report in `00_Governance/Reviews/CE-MINDMAP-20261030-7b3e/Session_Reports/` (written by the sweep prompt `2026-10-30-SESSION_SWEEP_PROMPT.md`). Add only what is new or different to the mind map. Do not overwrite. Note any report that says its session left a save lock or unsaved files. Done 30 October by the mind map consolidation session: use `00_Governance/Reviews/CE-MINDMAP-20261030-7b3e/CONSOLIDATION_2026-10-30.md` for the list of every unsaved and held-back file and the lock evidence (the lock is owned by the failed brand-history sweep, per two reports). Save the five reports, the consolidation note and the updated mind map with the rest.

## Approval gate

Brad approves what is saved and each branch join. This approves nothing else.

## Next

Step 2 of the roadmap: Brad's quick reviews (no session needed).
