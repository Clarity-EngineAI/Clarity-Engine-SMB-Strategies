# Where things stand: next is a beginner read of the training plan (starter page and nine lessons)

In plain words: the owner training plan v1 is built and confirmed, and all 258 tests pass. The next job is a fresh beginner-style read of the starter page, the nine lessons and the "Not in your plan yet" section.

Saturday 14 November 2026. Work in `.claude/worktrees/chatgpt-business/` (branch `claude/form-platforms-chatgpt-20261030`). The copy of this file in the main folder is a stop notice that points here. Older handoff blocks are in `00_Governance/Archive/2026-11-14_NEXT_SESSION_history.md`; do not resume from them.

Prompt for the next session: `00_Governance/Sessions/Prompts/2026-11-14-FORENSIC_AUDIT_HANDOFF_AND_TRAINING.md` (a deep audit, Opus high, because Brad does not trust earlier checks found everything). The beginner read prompt `00_Governance/Sessions/Prompts/2026-11-14-BEGINNER_READ_LESSONS.md` waits until the audit fixes are done. Every other prompt dated 2026-11-14 is marked done and must not be used.

Already done: An earlier session ran a first beginner-style read of the lessons that evening (commits e34c952e, 13193477, c34801c0, 6859e34f, 0c4dcfd2) and fixed the gaps it found. The next read must not repeat those fixes.

Cards: Claude card v0.7, ChatGPT card v1.9 (read from `platform_cards/*.json`, line 4). The three training samples were rebuilt on 14 Nov from these cards (ChatGPT samples were one version behind, named 1.8). If a card changes again, rebuild before anyone reads the samples.

Older prompts not checked: four October prompts in `00_Governance/Sessions/Prompts/` (2026-10-29 WEBSITE_AUDIT, FIRST_SCREEN_COPY, PALETTE STEP1_COLOUR_RECORD, and 2026-10-30 CHATGPT_FORM_TO_GUIDE) still say "ready". They belong to the website and form work, not this task. Do not use them without checking them first.

Tests: run `.venv/bin/python -m unittest discover -p "test_*.py"` from `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`. A new worktree needs `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/SET_UP_PYTHON.command` once, plus `web/assets/clarity-engine-logo.png` and `.local/design-blank.sqlite3` copied from the main folder.

Not safe to build on: no real beginner has tried any lesson; policy wording is template v0.1; nothing tried in a real account or on a real computer; sample pages not opened in a browser; ChatGPT Free and Go Folders and the Enterprise storage figure are unconfirmed; client use, staff check, group lists, focus pages and setup builder changes still wait.

Main: Forensic audit first, then the beginner read of the training plan (starter, nine lessons, last section).

Recommended next-session model: Claude Opus 5.5, high effort, on Mac (audit). The beginner read after it: Sonnet 5.5, medium.
