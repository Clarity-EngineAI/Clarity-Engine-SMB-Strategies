# Second adversarial and forensic audit: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**PART 1 DONE (14 Nov 2026, CE-AUDIT2-20261114). Do not resume from this file. Part 2: `2026-11-14-ADVERSARIAL_AUDIT_2_PART2.md`. This file stays the rulebook part 2 reads.**

Task ID: CE-AUDIT2-20261114. Status: ready. Paste into Claude. Start a new session.

In plain words: the first audit and its fixes missed things. This session tries to break the owner training plan, the builder, the cards, the tests and the records, from the outside, and fixes or roadmaps every fault. Brad does not trust that the first pass covered everything.

Model: Opus 5.5, high effort, on Mac. (Adversarial work needs the stronger model. Fixes after it can drop to Sonnet 5.5, medium.)
Folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Run all commands from here.

## Ground rules (read before anything)

1. **Do not trust the first audit or its fixes.** `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORENSIC-AUDIT-20261114/REVIEW.md` is the thing under test, not the answer. Every "fixed" row must be re-proven by a command whose output you quote. Every "Checked and sound" line must be tried again by someone trying to make it fail.
2. **Be adversarial.** Assume each claim is wrong until a command shows otherwise. Try to break each thing, not to confirm it. Quote the disconfirming line.
3. **Evidence standard** (global rules `verify-before-build.md` and `verify-own-claims.md`): to claim it exists, cite file and line from a fresh command; to claim it is missing, show the search and its scope; never infer content from a filename or an index; every count, line number and quote is re-run in the same turn it is written.
4. **Run Class 0 to 5 first** (the `foundation-audit` skill): build state, referential integrity, executor existence, wiring, capability, enforcement. Cheapest invalidating check first. If a Class 1 to 3 check fails on something presented as core, stop, say so in the first sentence, and fix or recommend abandon.
5. **No fault gets dropped.** Every fault ends as one of: **fixed** (with the command that proves it), **roadmapped** (a row in the roadmap with owner, blocker and the check that will close it), or **Brad's call** (one recommended path, with its cons, per `recommend-then-confirm.md`). "Noted" is not an outcome.
6. **Do not edit the main folder.** Work only in this worktree. Anything that needs the main folder (audit F9) goes in the roadmap.
7. **Do not invent card facts.** Facts come only from the provider's own help pages, each page named. Card status stays Review. Do not approve anything for Brad.
8. **Plain words, short replies, NZ English, no emojis, links for every file named** (global `CLAUDE.md`). Detail goes in the report file, not the chat.

## Before you start

- Say the shape and wait for a yes: "About N files, about N minutes, helpers: yes/no. Go?" (global rule for big jobs).
- Make a 5 to 7 step plan and keep a progress note (scratchpad `progress.md`): one line per step, with the command and what it returned.
- Token ceiling: warn at 200k, hand off at 300k. If the audit is too big for one session, split by area and hand off from a checkpoint; do not skim to fit.

## What the first pass did NOT cover (start here)

From the first audit's own "Not checked" list, plus gaps found since. These are the known holes:

1. **No card fact was checked against the web.** Re-verify every claim on both cards (ChatGPT 1.9, Claude 0.8) against the provider's own help pages: menu names, step order, plan availability, limits, defaults, Free and Go Folders, Enterprise storage. Fetch the full page (not a search extract) for each source id. Record page, date read, and match or mismatch per step.
2. **No page was opened in a browser.** Open all three built samples (`revisions/CE-TRAININGPLAN-BUILD-20261114/samples/CE-DEMO-0{1,2,3}/outputs/`) in a real browser at phone width (390 px), tablet and desktop. Check layout, overflow, contrast, tap size, focus order, keyboard use, zoom to 200 percent, screen-reader headings, and print preview. Test saving: tick, type, reload, close and reopen, private window, storage blocked, two tabs. Screenshots only where they change a decision.
3. **Fonts and file paths** (F20, skipped): confirm exactly what happens on another computer or when the page is emailed. Decide: embed or ship beside the page. Roadmap it if not fixed.
4. **DEMO-02 and DEMO-03 were read only for differences.** Read all three in full, every lesson, every line.
5. **The starter lesson was read only in source.** Read it on the built page (DEMO-02).
6. **About 50 older prompts were never read.** Read each. For each: done, replaced, still live, or wrong. Mark them with the done marker or move them. Do not leave a prompt that says "REVIEW" and is not live.
7. **`NEXT_SESSION_MANIFEST.md` backfill (F11)** was not done. Backfill every missing entry from git history, each checked against a commit.
8. **The "seven failures" story** in commit 3706b314 was never re-run. Rebuild a clean checkout in a new worktree, follow `SET_UP_PYTHON.command`, and see what a fresh machine really needs. Write the exact steps. Prove them.
9. **F9** (main-folder stop notice) is still stale. Roadmap it with the exact line.
10. **Fix session claims** (this session's own work) are untested by anyone else. Re-run every claim in `00_Governance/Sessions/Checkpoints/2026-11-14-FORENSIC_FIXES_DONE.md`.
11. **Known weak spots left by the fixes** (examine each, do not assume fine):
    - Memory lesson now passes if the list holds no customer name, price or staff matter. Does an empty list pass wrongly? Does the lesson still teach anything?
    - Lesson 3 and others now say "the one place your business keeps things it reuses". No setup step makes that place. Is that now a lesson that relies on an unmade thing (check 21)? Roadmap a setup step or reword.
    - Claude Memory and Files steps came from search extracts and the plan-level text. Verify against full pages. Check the plan-level steps match the new feature-level steps.
    - Claude card has no Folders or connected-apps steps used by any lesson; check the apps lesson on Claude.
    - Teaching checks 7 and 12 have no code and no test (device lines, "I don't know" path). Decide in or out of v1 and record it in `TEACHING_REQUIREMENTS.md` (needs Brad if it changes the approved text).
    - The test suite still has tests that cannot fail. Mutation-test: break the builder in 15 or more ways (drop a lesson part, swap a step order, print a menu word outside a card line, leave a setup step unchecked, wrong plan, missing card, etc.) and confirm a test fails each time. Any break that passes is a missing test: add it.
    - 20 tests that import the HTTP checks are now only run once; confirm with a loader count (all IDs versus unique IDs).

## Audit areas (every one, no skipping)

For each area write: what was tried, what broke, what held.

**A. Lessons (content and teaching)**
- Read every line of every lesson as a nervous 60-year-old tradie who has never used AI. Mark each word that needs explaining, each step that assumes a thing not yet taught, each place two readings are possible.
- Re-score all 21 teaching checks (`revisions/CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md`) on every lesson, in a table: lesson by check, pass or fail with the quoted line. Do not use the earlier table.
- Check each lesson's look-back and come-back chain: does lesson N+1 ask the lesson N question, with its answer, in the right order, including when lessons are left out (a gap in the chain)?
- Check each "If you do not see this" fix actually fixes it and does not send the person somewhere private or wrong.
- Check every ready line: no private detail, works as pasted, works in both ChatGPT and Claude, gives the stated expected result. Run a sample of them on a real model if allowed (no client data); otherwise say not run.
- Check reading level (target: short sentences, everyday words). Measure it with a stated tool and quote the score per lesson.
- NZ English, no dashes (em or en), no emoji, no US spelling outside provider menu names.
- Policy wording: confirm it is the template v0.1 text, flagged as not cleared. Anything that reads as legal advice.

**B. Builder (`training.py`, `training_lessons.py`)**
- Read every line. For each branch, find the test that reaches it; list the branches with none.
- Hostile inputs: empty record, unfinished form, unicode and very long names, HTML and script text in every free-text answer (business name, project name, ai.help, kinds_other, contact, business_never lines), names containing another client's name, a path-like client code, a bad inputs file, wrong types in `training_inputs.json`, setup_checked with duplicates. Confirm all text is escaped, and nothing is printed that should not be. Try to get script into a built page.
- A client with two services; a service with no card; a plan the card does not list; a card with a missing feature; a card whose step list is shorter than the lesson wants.
- Dates: overdue card warning, month and year rollover, a date in the past or far future.
- Idempotence: build twice, diff. Build with other_clients set. Output path collisions.
- Privacy: nothing from one client in another's page; no real client data in samples; the "Brad" name appears nowhere a client sees.

**C. Platform cards (`platform_cards/*.json`)**
- Schema and referential integrity: every source id used exists; every source URL resolves (fetch each; list 404s and redirects); no unused or duplicate sources.
- Every plan has every feature; every "Available" has steps and a source; every "Not checked" says why; no fact without a source.
- Claims versus pages (area 1 above). Recheck dates and `recheck_by` logic.
- Mac and Windows differences present where steps name a screen.
- `checked_by` text: does it still read true, or has it grown into a log nobody can follow? Roadmap a tidy if so.

**D. Tests**
- Run the suite three times and in random order. Any flake, order dependence or state left in the repo is a fault.
- List every skipped, conditional or silently passing test (`grep` for skip, `if`, loops that may not run, `assertTrue(True)`, empty `for`).
- Tests that hard-code versions, dates, counts or file names.
- Tests that need network, local files outside the repo, or fonts, and what happens on a clean machine.
- The four known failure causes on a bare machine: Pillow, ReportLab, the logo file, the design sqlite file. Does the kit say so? Does `SET_UP_PYTHON.command` cover them? Prove it on a clean worktree.

**E. Records and handoffs**
- Every path named in `NEXT_SESSION.md`, `PROJECT_MANIFEST.md`, `NEXT_SESSION_MANIFEST.md`, every 14 Nov prompt and checkpoint: does it exist (script it)? Does each count, commit hash and quote still hold?
- Contradictions between documents (decision log, manifests, handoff, checkpoints, prompts, cards). List every one, even if resolved by judgement.
- Decision IDs: every D-xxx referenced exists and says what is claimed.
- Stale statuses: prompts, plans and reviews marked Ready, Review or Not started whose work is done or replaced.
- The git state: untracked files that should be tracked or ignored; ignored files that should be tracked; large or binary files; leftovers like `debug-start.png`; the main folder versus worktree drift.

**F. Process and rules**
- Check the work against Brad's saved memory and rules (`/Users/admin/.claude/projects/-Users-admin-Developer-----Clarity-Engine-Business-Setup/memory/`): brand single source of truth, no teal, no Arial, guide layout, training versus setup split, service order, website strategy first. Anything in the training pages that breaks one is a fault.
- Do the session-close rules, model tagging and effort tagging appear in every handoff and prompt?
- Anything promised to Brad in earlier handoffs that is not done and not in a roadmap.

**G. Improvements (not just faults)**
- For each area, list what could be better even though it is not wrong: clearer wording, fewer steps, better order, missing lesson, missing check, better error message, better test. Rank by benefit to a real beginner, then by cost. Roadmap each one; fix the cheap high-value ones now.

## Outputs

1. `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-AUDIT2-20261114/REVIEW.md`: verdict (SOUND, DEFECTIVE, BROKEN or UNVERIFIED), a "Not checked" list first, then a findings table (id, severity, what, evidence with quoted command output, fix or roadmap row, status), then "Checked and held" with the check that tried to break each thing, then the 21-check by lesson table, the card-versus-web table and the mutation-test table.
2. **A roadmap file**: `00_Governance/ROADMAP_TRAINING_PLAN.md` (create it; no roadmap exists in this worktree. Read the main folder's `00_Governance/CE_REMAINING_PROJECT_PLAN.md` for context, read only, and link rather than copy). One row per open item: id, what, why it matters, blocked on whom, what closes it, model and effort. Every roadmapped fault from this audit and from the first audit's skipped rows (F9, F11, F20) must be in it. Add a line to `PROJECT_MANIFEST.md` and `NEXT_SESSION.md` pointing to it so nothing is lost.
3. Fixes applied, each with a test that failed before and passes after where code is involved.
4. Rebuilt samples if code, lessons or cards changed (delete old output HTML first; build each of CE-DEMO-01, 02 and 03; quote the test result).
5. Checkpoint in `00_Governance/Sessions/Checkpoints/`, updated `NEXT_SESSION.md` top block, this prompt marked done, commit and push per git-autonomy (stage named files only; no force; no hook bypass).

## Close

Reply in plain words, under 150 words: what now works, what is not tested or not safe (first), whether it was saved, "Your part:". Then the five-line close from the global `CLAUDE.md` (Stay or new, Next, Prompt, Folder, Model with effort). If a foundation check fails, say so in the first sentence and recommend fix or abandon, not a menu.

## Not safe to build on (carry forward unless this audit proves otherwise)

- No real beginner has tried any lesson. Policy wording is template v0.1.
- Nothing tried in a real account or on a real computer.
- Cards are in Review; ChatGPT Free and Go Folders and the Enterprise storage figure are unconfirmed; cards v1.8, v1.9 and Claude v0.8 have no approval on record.
- Client use, staff check, group lists, focus pages and setup builder changes still wait.
