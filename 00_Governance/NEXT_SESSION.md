# Where things stand: R-19 done and cards Claude 0.10 and ChatGPT 1.11 approved

In plain words: the files lesson now shows how to make its made-up file, and Brad approved the two changed cards, Claude 0.10 and ChatGPT 1.11 (D-CARDS-APPROVED2-20261115). The setup plan question now reads "Who uses it, and on which computer (for example a Mac laptop or a Windows PC)"; samples rebuilt, 261 tests pass.

Sunday 15 November 2026. Work in `.claude/worktrees/chatgpt-business/` (branch `claude/form-platforms-chatgpt-20261030`). The copy of this file in the main folder is a stop notice that points here; its line 5 is out of date. Older handoff blocks are in `00_Governance/Archive/2026-11-14_NEXT_SESSION_history.md`; do not resume from them.

Done this session: card approval recorded (R-09, D-CARDS-APPROVED-20261115). Setup plan plan-name box now says "Plan name shown in your AI Settings" with a date picker for the date checked (commit f1293bad). Readable card pages built in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-CARDVIEW-20261115/`. Plan tailoring (R-23) closed as not an issue: Brad only saw every plan on the card review pages.

Done this session too: R-10, R-11, R-13, R-16 (labels 15.2 px, name check reads visible text only, no-card line, private-window line, lesson wording, tick boxes); training and setup samples rebuilt. R-19 done 15 Nov: three made-up lines and Mac and Windows save steps now print in the files lesson (new `practice_file` on both cards, sources Apple TextEdit and Microsoft Notepad pages); 261 tests pass; samples rebuilt with new names. Windows save steps are thin (Microsoft page covers Save As only inside log-file steps) and not tried in Notepad. Next: Brad's calls below. No session prompt is waiting.

Tests: run `.venv/bin/python -m unittest discover -p "test_*.py"` from `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`: 261 pass (15 Nov, after R-19). A new worktree needs `SET_UP_PYTHON.command` once (internet), plus `web/assets/clarity-engine-logo.png` and `.local/design-blank.sqlite3` copied from the main folder. On a Mac without the Codex app the setup stops at the font step (R-21).

Not safe to build on: the date picker was not looked at in a browser; the new tests were not run against the old code to see them fail; the private-window line was not tried in a real private window; three rows stay Not checked (ChatGPT Free and Go Folders, ChatGPT Enterprise Files storage, Claude Ultra data use); the pages were read through search extracts, not in a real account; nothing stops a real client getting the uncleared template v0.1 policy wording (R-17); lessons run before the AI policy is signed (R-20); no real beginner, account or computer; ready lines never run on a real model (R-14); brand fonts only show on this Mac (R-03).

Brad's calls waiting (one recommended path each, in the roadmap): R-03 embed fonts in client copies; R-04 add a "shared place" setup step; R-05 checks 7 and 12 not in v1; R-17 builder refuses non-demo clients until the policy is cleared; R-18 copy, paste and send counts as one action; R-20 no training plan until the AI policy is signed.

Model: Sonnet 5.5, medium effort, on Mac.
