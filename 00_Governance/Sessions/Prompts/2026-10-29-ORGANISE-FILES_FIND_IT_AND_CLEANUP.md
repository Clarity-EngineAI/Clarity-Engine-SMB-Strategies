Organise project files: build a Find it page, a business folder and a clean-up list, resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-10-29-ORGANISE-FILES_FIND_IT_AND_CLEANUP.md.

Paste into Claude.

Recommended model: Claude Sonnet 5.5, medium reasoning. Reason: sorting and listing files, not design.

## Why
Brad is losing track of files. The project has about 954 saved files and 52 review folders under `00_Governance/Reviews`. Current work (for example the quote sheet) sits in review folders, not by business area. Brad also wants space back on his Mac.

## Before you start
1. Read `AGENTS.md` (one writer at a time; preserve originals; no deletion without a recorded decision).
2. Check `git status`. If another session has unsaved edits in `PROJECT_MANIFEST.md`, `NEXT_SESSION.md` or `NEXT_SESSION_MANIFEST.md`, do not edit those files; say so and carry on with the rest.
3. Tell Brad the size in this shape and wait for a yes: "About N files, about N minutes, helpers: yes/no. Go?"

## Part 1. Find it page
- Create `FIND_IT.md` in the project root. One page, plain words, no tables.
- Groups: Sales, Marketing, Operations, Finance, Brand, Website, Client setup (form, guides), Project records.
- Each item: one line saying what it is, and a clickable link to the current copy only.
- Add a line to the session close-out steps so every session updates `FIND_IT.md` (put the rule in `AGENTS.md`, Mandatory close-out, as a short new step; tell Brad you changed `AGENTS.md`).
- Link `FIND_IT.md` from `README.md` and `WHERE-WE-ARE.md`.

## Part 2. Business folder
- Create `12_Business/` with `Sales/`, `Marketing/`, `Operations/`, `Finance/`, each with a one-paragraph `README.md` saying what belongs there.
- Copy (do not move) current working files in. Known so far:
  - Sales: `00_Governance/Reviews/CE-OFFERPRICING-20261029-4200/OFFER_AND_PRICING_FRAMEWORK.md` and `QUOTE_WORKSHEET.html` (fix the font paths in the sheet after copying, then open it to check it still works).
  - Marketing: `00_Governance/Reviews/CE-WEBSTRATEGY-20261029-4200/WEBSITE_STRATEGY.md` and its diagrams file.
  - Operations: placeholder for the AI policy task (to-do, not yet written).
  - Finance: empty for now, README only.
- Find any other current working files by reading `NEXT_SESSION.md`, `PROJECT_SCOPE_SUMMARY.md` and `WHERE-WE-ARE.md`. List what you plan to copy and get Brad's yes first.
- At the top of each original, add one line: "Current copy: <path in 12_Business>". Mark the copy in `FIND_IT.md` as the current one.
- Add `12_Business` to the library list in `AGENTS.md` and to `PROJECT_MAP.md`.

## Part 3. Clean-up list (delete nothing yet)
- Measure disk use: the project folder by top-level item (`du -sh`), and the biggest files (over 10 MB).
- Look first at likely duplicates in the root: `Clarity_Engine_Complete_Handover.zip`, `Clarity_Engine_OpenAI_Setup_Transfer.zip`, `Clarity_Engine_Transfer`, `Clarity_Engine_Transfer 2`, `LIve files`, `Archive`, and repeated `originals/` and `local-evidence/` copies inside `01_Brand_System/Review/`.
- For each candidate, check: is it saved in git or on GitHub, is there another copy, does anything link to it (search for its name). Never infer content from a filename; open it.
- Write `00_Governance/Reviews/CE-CLEANUP-<date>/CLEANUP_LIST.md`: each candidate, its size, why it looks unneeded, where the other copy is, and a recommendation (remove, keep, or move to an external drive). Total space it would free.
- Never touch: `.git`, `.local`, private client material, keys, the brand kit in `01_Brand_System/Current/`, anything linked from `AGENTS.md` or `NEXT_SESSION.md`.
- Show Brad the list and the total. Remove only what he approves, by moving it to the Mac Trash (not permanent deletion), so he can restore it. Record his approval and what was removed in the clean-up file.
- Do not delete Mac files outside this project folder. If Brad wants more space elsewhere, list the biggest folders and tell him how to check them himself.

## Close
- Update `FIND_IT.md` last, so it matches what was done.
- Do the close-out in `AGENTS.md`, including the routine save under `CE-130_ROUTINE_SAVING_POLICY.md` for the new files (never commit private client material or large zips).
- Report: what is now where, how much space was freed, what is still held and why.
