# Second adversarial audit, part 2: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE (14 Nov 2026, CE-AUDIT2-20261114 part 2; findings P2-01 to P2-20 in the part 2 section of `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-AUDIT2-20261114/REVIEW.md`). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Task ID: CE-AUDIT2-20261114 (part 2). Status: ready. Paste into Claude. Start a new session.

In plain words: part 1 tested the builder, tests, cards and pages in a browser and fixed what it could. Part 2 reads every lesson as a beginner, checks every record and prompt, and proves the fresh-machine setup.

Model: Opus 5.5, high effort, on Mac.
Folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Run all commands from here.

## Read first, in this order

1. `00_Governance/Sessions/Prompts/2026-11-14-ADVERSARIAL_AUDIT_2.md`: the ground rules (all eight still apply), the evidence standard, and audit areas A, E, F and G.
2. `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-AUDIT2-20261114/REVIEW.md`: part 1 result and its "Not checked" list. Do not redo part 1; do try to break its fixes.
3. `00_Governance/ROADMAP_TRAINING_PLAN.md`: open rows. Add to it; never drop a row.

## Part 2 scope (from the original prompt)

1. Area A, lessons: every line of all three built samples (`revisions/CE-TRAININGPLAN-BUILD-20261114/samples/CE-DEMO-0{1,2,3}/outputs/`), the starter on DEMO-02's built page, the 21-check by lesson table with quoted lines, the look-back chain including gaps, every "If you do not see this" fix, reading level with a named tool and score per lesson, NZ English and no dashes, policy wording flagged as template v0.1. Weak spots still open: R-04 (one place to keep things) and R-05 (checks 7 and 12).
2. Area E, records: script a check of every path in `NEXT_SESSION.md`, `PROJECT_MANIFEST.md`, `NEXT_SESSION_MANIFEST.md` and every 14 Nov prompt and checkpoint; every commit hash and count; contradictions; decision IDs (no decision log exists in this worktree, part 1 A2-20); git state (untracked `revisions/CE-FORMCONTEXT-20261113/screenshots/debug-start.png`).
3. The 84 prompt files in `00_Governance/Sessions/Prompts/`: read each; mark done, replaced, still live or wrong. Nothing left saying REVIEW that is not live.
4. `NEXT_SESSION_MANIFEST.md` backfill (R-07, F11), each entry checked against its commit.
5. Fresh machine: a clean worktree, follow `SET_UP_PYTHON.command`, record what a new machine really needs (Pillow, ReportLab, the logo file, the design sqlite file), prove the steps (the "seven failures" story in commit 3706b314).
6. Areas F and G: rules and memory (brand, no teal, no Arial, guide layout, training versus setup split, service order); improvements ranked by benefit to a beginner, then cost. Fix the cheap high-value ones.

## Not safe to build on (carried)

- Cards hold 13 facts the providers' pages contradict (R-01, R-02). Lesson-facing card lines matched.
- No real beginner, no real account, no real computer. Policy wording is template v0.1. Cards v1.8, v1.9 and Claude v0.8 have no approval.
- Fonts show only on this Mac (R-03).

## Close

Add a part 2 section to the same REVIEW.md, update the roadmap, checkpoint, `NEXT_SESSION.md` top block, mark this prompt done, commit and push per git-autonomy. Reply in plain words under 150 words, then the five-line close.
