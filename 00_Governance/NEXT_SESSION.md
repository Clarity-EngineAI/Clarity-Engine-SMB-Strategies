# Where things stand: cards approved; small roadmap rows are next

In plain words: both platform cards are approved (Claude v0.9, ChatGPT v1.10), so the small roadmap rows can start.

Sunday 15 November 2026. Work in `.claude/worktrees/chatgpt-business/` (branch `claude/form-platforms-chatgpt-20261030`). The copy of this file in the main folder is a stop notice that points here; its line 5 is out of date. Older handoff blocks are in `00_Governance/Archive/2026-11-14_NEXT_SESSION_history.md`; do not resume from them.

Done this session: card approval recorded (R-09, D-CARDS-APPROVED-20261115). Setup plan plan-name box now says "Plan name shown in your AI Settings" with a date picker for the date checked (commit f1293bad). Readable card pages built in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-CARDVIEW-20261115/`. Plan tailoring (R-23) closed as not an issue: Brad only saw every plan on the card review pages.

Next: pick up the small open rows in `00_Governance/ROADMAP_TRAINING_PLAN.md`: R-10, R-11, R-13, R-16. No session prompt is waiting.

Tests: run `.venv/bin/python -m unittest discover -p "test_*.py"` from `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`: 253 pass (15 Nov, after the date-picker change). A new worktree needs `SET_UP_PYTHON.command` once (internet), plus `web/assets/clarity-engine-logo.png` and `.local/design-blank.sqlite3` copied from the main folder. On a Mac without the Codex app the setup stops at the font step (R-21).

Not safe to build on: the sample setup plans were not rebuilt after the wording and date-picker change, so they show the old text; the date picker was not looked at in a browser; three rows stay Not checked (ChatGPT Free and Go Folders, ChatGPT Enterprise Files storage, Claude Ultra data use); the pages were read through search extracts, not in a real account; nothing stops a real client getting the uncleared template v0.1 policy wording (R-17); lessons run before the AI policy is signed (R-20); no real beginner, account or computer; ready lines never run on a real model (R-14); brand fonts only show on this Mac (R-03).

Brad's calls waiting (one recommended path each, in the roadmap): R-03 embed fonts in client copies; R-04 add a "shared place" setup step; R-05 checks 7 and 12 not in v1; R-17 builder refuses non-demo clients until the policy is cleared; R-18 copy, paste and send counts as one action; R-20 no training plan until the AI policy is signed.

Model: Sonnet 5.5, medium effort, on Mac.
