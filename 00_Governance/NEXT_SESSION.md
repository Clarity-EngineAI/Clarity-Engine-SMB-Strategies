# Where things stand: forensic audit fixes applied; the beginner read is next

In plain words: the audit fixes are done (tests: 243 pass), the three samples are rebuilt, and the beginner read can run.

Saturday 14 November 2026. Work in `.claude/worktrees/chatgpt-business/` (branch `claude/form-platforms-chatgpt-20261030`). The copy of this file in the main folder is a stop notice that points here; its "Next" line is out of date (audit F9). Older handoff blocks are in `00_Governance/Archive/2026-11-14_NEXT_SESSION_history.md`; do not resume from them.

Findings: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORENSIC-AUDIT-20261114/REVIEW.md` (verdict DEFECTIVE; 22 rows with evidence and a fix each). Checkpoint `00_Governance/Sessions/Checkpoints/2026-11-14-FORENSIC_AUDIT_DONE.md`.

Fixed this session (CE-FORENSIC-FIXES-20261114): all except F9 (main-folder file, needs a session there), F11 (manifest backfill) and F20 (fonts, client use). Rows marked in the audit REVIEW.md. Old fault list, now fixed: memory lesson check can fail in a good account (F3); lesson 3 relies on a shared folder no setup step makes (F4); Claude clients get no memory or files lesson (F5); cover says setup is done when it is not (F6); card v1.8 has no record (F7); 20 tests run twice, so 258 runs are 238 tests (F2).

Brad asked for a second, harder audit first: `00_Governance/Sessions/Prompts/2026-11-14-ADVERSARIAL_AUDIT_2.md` (Opus 5.5, high). Then `00_Governance/Sessions/Prompts/2026-11-14-BEGINNER_READ_LESSONS.md`. Every other prompt dated 2026-11-14 is marked done.

Cards: Claude card v0.8 (now has Memory and Files steps), ChatGPT card v1.9 (`platform_cards/*.json`, line 4). Both are status Review; v1.8 and v1.9 have no approval on record (F8). The three training samples match a fresh rebuild.

Older prompts: the four October prompts that said "ready" are done or replaced and now marked so, with three more (audit F13). About 50 other old prompts still say REVIEW with no done marker; do not use them without checking.

Tests: run `.venv/bin/python -m unittest discover -p "test_*.py"` from `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`: 243 tests pass. A new worktree needs `SET_UP_PYTHON.command` once, plus `web/assets/clarity-engine-logo.png` and `.local/design-blank.sqlite3` copied from the main folder.

Not safe to build on: no real beginner has tried any lesson; policy wording is template v0.1; nothing tried in a real account or on a real computer; sample pages not opened in a browser; brand fonts only show on this Mac (F20); ChatGPT Free and Go Folders and the Enterprise storage figure are unconfirmed; client use, staff check, group lists, focus pages and setup builder changes still wait.

Main: run the beginner read. Brad still needs to approve cards v1.8, v1.9 and Claude v0.8 for review samples (F8), or not.

Recommended next-session model: Sonnet 5.5, medium effort, on Mac (beginner read).
