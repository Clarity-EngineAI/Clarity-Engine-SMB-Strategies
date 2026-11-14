# Where things stand: card fixes done; Brad's card approval is next

In plain words: both platform cards are fixed against the providers' own pages (ChatGPT 1.10, Claude 0.9, tests: 253 pass), they stay in Review, and Brad has to read and approve them while six calls wait for him.

Saturday 14 November 2026. Work in `.claude/worktrees/chatgpt-business/` (branch `claude/form-platforms-chatgpt-20261030`). The copy of this file in the main folder is a stop notice that points here; its line 5 is out of date (roadmap R-06). Older handoff blocks are in `00_Governance/Archive/2026-11-14_NEXT_SESSION_history.md`; do not resume from them.

Next: Brad reads `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-CARDFIX-20261115/REVIEW.md` and approves or sends back both cards (R-09). No session prompt is waiting. After that, start from the open rows in the roadmap; the small ones are R-10, R-11, R-13, R-16 (Sonnet 5.5, medium). The card fixes prompt `00_Governance/Sessions/Prompts/2026-11-15-CARD_FIXES_R01_R02.md` is done.

Findings: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-AUDIT2-20261114/REVIEW.md` (part 1: A2-01 to A2-20; part 2: P2-01 to P2-20; both DEFECTIVE, no foundation check failed). Checkpoint `00_Governance/Sessions/Checkpoints/2026-11-14-AUDIT2_PART2_DONE.md`.

Roadmap: `00_Governance/ROADMAP_TRAINING_PLAN.md`. Every open item lives there (R-01 to R-22).

Cards: Claude card v0.9, ChatGPT card v1.10, both Review, no approval on record (R-09). R-01, R-02 and R-12 are done. Still Not checked: ChatGPT Free and Go Folders, ChatGPT Enterprise Files storage, Claude Ultra data use. The audit was wrong on Pro and Max named-people sharing; the review note lists where I did not follow it. Pages were read through search extracts, not in a real account.

Tests: run `.venv/bin/python -m unittest discover -p "test_*.py"` from `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`: 253 pass. A new worktree needs `SET_UP_PYTHON.command` once (internet), plus `web/assets/clarity-engine-logo.png` and `.local/design-blank.sqlite3` copied from the main folder (proven on a clean worktree, 14 Nov). On a Mac without the Codex app the setup stops at the font step (R-21).

Not safe to build on: unapproved cards and the three Not checked rows above; nothing stops a real client getting the uncleared template v0.1 policy wording (R-17); lessons run before the AI policy is signed (R-20); no real beginner, account or computer; ready lines never run on a real model (R-14); brand fonts only show on this Mac (R-03).

Brad's calls waiting (one recommended path each, in the roadmap): R-03 embed fonts in client copies; R-04 add a "shared place" setup step; R-05 checks 7 and 12 not in v1; R-17 builder refuses non-demo clients until the policy is cleared; R-18 copy, paste and send counts as one action; R-20 no training plan until the AI policy is signed.

Recommended next-session model: Sonnet 5.5, medium effort, on Mac (small roadmap rows, after Brad's card approval).
