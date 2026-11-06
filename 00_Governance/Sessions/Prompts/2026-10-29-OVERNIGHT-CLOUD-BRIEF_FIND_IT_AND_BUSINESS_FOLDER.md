Overnight cloud job: build the Find it page and the business folder, resume Clarity Engine from this file.

Paste into Claude (cloud session). Model: Sonnet, medium reasoning. Reason: sorting and listing files, not design.

In plain words: Brad is asleep. Do Parts 1 and 2 of `00_Governance/Sessions/Prompts/2026-10-29-ORGANISE-FILES_FIND_IT_AND_CLEANUP.md` on your own, using the answers below. Do not do Part 3. Do not wait for anyone.

## Where you are
- Repository: Clarity-EngineAI/Clarity-Engine-SMB-Strategies (private). Start from branch `claude/overnight-organise-prep-20261029`.
- Save your work to a new branch `claude/overnight-organise-run-20261029` and push it. Do not merge. Do not open a pull request. Do not push to any other branch.
- You can only see files saved in GitHub. Many files exist only on Brad's Mac. Never guess their content.

## Read first, in this order
1. `AGENTS.md` (the rules).
2. `00_Governance/Sessions/Prompts/2026-10-29-ORGANISE-FILES_FIND_IT_AND_CLEANUP.md` (Parts 1 and 2 only).
3. `WHERE-WE-ARE.md`, `00_Governance/PROJECT_SCOPE_SUMMARY.md`, `PROJECT_MAP.md`, `README.md`.

## Answers already given (use these instead of asking)
- "About N files, about N minutes, helpers: yes/no. Go?" Answer: Brad said yes. No helpers.
- Copy list for Part 2: copy the files named in the prompt, plus any other current working file named in `WHERE-WE-ARE.md` or `PROJECT_SCOPE_SUMMARY.md` that exists on this branch. Write the list you used to `12_Business/COPY_LIST.md` with one line per file and why. Do not wait for a yes.
- Copy, never move. Leave originals in place. Add the "Current copy:" line at the top of each original you copied.
- Never copy: client or pilot material, fonts, zips, keys, anything marked private, anything not on this branch.
- Where a file exists only on Brad's Mac, say so in `FIND_IT.md` in one plain line ("on Brad's Mac, not saved yet") and do not link it.
- `AGENTS.md`: you may add the short `FIND_IT.md` close-out step and the `12_Business` library line, as the prompt says. Change nothing else in it.
- Do NOT edit `00_Governance/PROJECT_MANIFEST.md`, `NEXT_SESSION.md` or `NEXT_SESSION_MANIFEST.md`. Brad's Mac holds newer unsaved changes in them, and an edit here would clash. Skip the usual close-out steps that touch them. Write `MORNING_REPORT.md` in the project root instead.
- Quote sheet: the fonts it points to are not in GitHub. Fix the font paths so they point correctly from `12_Business/Sales/`, then check the sheet opens and the sums still work with the fallback font. Say plainly in the report that the brand fonts were not checked.
- Do not edit anything under `01_Brand_System/`.

## Part 1 and Part 2
Follow the original prompt, with the answers above.

## If something goes wrong
Do not stop the whole job. Record the problem in `MORNING_REPORT.md`, skip that item, and carry on. Never invent a file, a link or a fact to fill a gap.

## Before you finish
1. Every link in `FIND_IT.md` points to a file that exists on this branch. Run a check and quote the result.
2. Every file in `12_Business/` is listed in `COPY_LIST.md`.
3. Commit with explicit file paths only (no `git add -A`). Push. Confirm the remote branch tip matches your commit.

## `MORNING_REPORT.md` (plain words, under 150 words)
Start with: Done, Next, Decision needed. Then: what is now where, what was skipped and why, what was not checked. Link every file named.

Do not do Part 3 (clean-up). Brad does that on his Mac.
