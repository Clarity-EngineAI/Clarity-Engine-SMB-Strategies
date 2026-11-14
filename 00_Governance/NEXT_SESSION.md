# Where things stand: second audit part 1 done; part 2 is next

In plain words: part 1 of the second audit fixed the page, builder and test faults it found (tests: 251 pass), and put the card faults and three decisions for Brad on a new roadmap; part 2 is next, then the beginner read.

Saturday 14 November 2026. Work in `.claude/worktrees/chatgpt-business/` (branch `claude/form-platforms-chatgpt-20261030`). The copy of this file in the main folder is a stop notice that points here; its line 5 is out of date (roadmap R-06). Older handoff blocks are in `00_Governance/Archive/2026-11-14_NEXT_SESSION_history.md`; do not resume from them.

Next: `00_Governance/Sessions/Prompts/2026-11-14-ADVERSARIAL_AUDIT_2_PART2.md` (Opus 5.5, high). Then `00_Governance/Sessions/Prompts/2026-11-14-BEGINNER_READ_LESSONS.md` (Sonnet 5.5, medium).

Findings: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-AUDIT2-20261114/REVIEW.md` (verdict DEFECTIVE, A2-01 to A2-20). Checkpoint `00_Governance/Sessions/Checkpoints/2026-11-14-AUDIT2_PART1_DONE.md`.

Roadmap: `00_Governance/ROADMAP_TRAINING_PLAN.md`. Every open item lives there (R-01 to R-15), including the first audit's F9 (R-06), F11 (R-07) and F20 (R-03).

Fixed in part 1: two tabs wiped each other's notes; no warning when the browser will not save; repeat lesson steps 3 and 4 asked about a request in a fresh chat; an empty memory list looked like a fail; badly shaped inputs crashed the builder; 10 of 30 deliberate breaks passed the tests (now 34 of 34 caught).

Cards: Claude card v0.8, ChatGPT card v1.9 (`platform_cards/*.json`, line 4), both status Review, no approval on record for v1.8, v1.9 or Claude v0.8 (R-09). Checked against every source page on 14 Nov: the lines lessons use match; 13 other facts do not (R-01, R-02).

Tests: run `.venv/bin/python -m unittest discover -p "test_*.py"` from `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`: 251 tests pass. A new worktree needs `SET_UP_PYTHON.command` once, plus `web/assets/clarity-engine-logo.png` and `.local/design-blank.sqlite3` copied from the main folder (part 2 proves this on a clean worktree).

Not safe to build on: card facts above; no real beginner has tried any lesson; policy wording is template v0.1; nothing tried in a real account or on a real computer; brand fonts only show on this Mac (R-03); client use, staff check, group lists, focus pages and setup builder changes still wait.

Brad's calls waiting (one recommended path each, in the roadmap): R-03 embed fonts in client copies; R-04 add a "shared place" setup step and reword the memory lesson; R-05 record checks 7 and 12 as not in v1.

Recommended next-session model: Opus 5.5, high effort, on Mac (audit part 2).
