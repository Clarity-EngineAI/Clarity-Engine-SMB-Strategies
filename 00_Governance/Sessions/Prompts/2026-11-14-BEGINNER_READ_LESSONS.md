# Beginner read of the nine training lessons: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**REPLACED (14 Nov 2026 by CE-AUDIT2-20261114 part 2, which read every lesson line by line as a beginner and marked all 21 checks per lesson; see the part 2 section of `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-AUDIT2-20261114/REVIEW.md`). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

**Ready. The fix session is done (`2026-11-14-FORENSIC_AUDIT_FIXES.md`); results are in the "Fix session result" part of `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORENSIC-AUDIT-20261114/REVIEW.md`. Read the rebuilt samples: ChatGPT 1.9 and Claude 0.8. Lesson 6 now has one habit, and the files lesson starts with a made-up file.**

In plain words: the nine training lessons are built and tested (253 tests pass after audit 2). A first beginner-style pass by an earlier session already fixed the gaps it found. This session is the next pass: a fresh read as a person new to AI.

Model: Sonnet 5.5, medium effort, on Mac.
Folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).

## Read first, in this order
1. `00_Governance/NEXT_SESSION.md` (now short; older blocks moved to `00_Governance/Archive/2026-11-14_NEXT_SESSION_history.md`, do not read that).
2. `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md` (what a lesson must do).
3. The three built plans: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TRAININGPLAN-BUILD-20261114/samples/CE-DEMO-01/outputs/CE-DEMO-01_chatgpt-1.9_owner-training-plan.html` (also CE-DEMO-02 and CE-DEMO-03 beside it). Read DEMO-01 fully; for the others read only what differs. DEMO-02 is the only one with the starter lesson (owner has not used AI). DEMO-03 is the Claude card.
4. Source of the wording: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/training_lessons.py`. It holds the starter lesson (`STARTER`, titled "What AI is, and where it goes wrong", printed only for an owner who has not used AI, so only in DEMO-02) and the nine lessons. "Start here" is the cover section of every page, built in `training.py`, not the starter: privacy, voice, projects, memory, asking, ongoing, repeat, checking, files. The built page also ends with a "Not in your plan yet" section; read that too.
5. `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TRAININGPLAN-BUILD-20261114/samples/CE-DEMO-01/training_inputs.json` is the hand-kept list of setup steps marked Checked. A wrong entry prints a lesson before its setup step is done. Leave it alone unless a lesson needs it.

## Already done. Do not redo
- Commits e34c952e, 13193477, c34801c0, 6859e34f, 0c4dcfd2 (14 Nov, 8.59 to 9.04 pm) were a first beginner-style read by an earlier session. They fixed: shared folder for reusable results, check order, policy contact person, where to keep requests, voice "no phrase to change" case, memory delete route (leave it for the check-in), "work account" and "check-in" explained in every lesson, "fill a skeleton" renamed "fill in the blanks", project named, card help page pointed to, "trusted source" and "the owner" explained, each step prints its own check, pace line and "Done once" box added, client page no longer names Brad.
- Card versions: the Claude card is v0.8 and the ChatGPT card is v1.9, both status Review (v1.8 and v1.9 have no approval on record, audit F8) (`02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/platform_cards/claude.json` line 4 and `chatgpt.json` line 4). Do not change the cards in this task. The test suite passed at the last run (258 runs, 238 different tests); rerun it before relying on that.

## The task (one task only)
Read "Start here" (the cover), the starter lesson in DEMO-02, then the nine lessons, then "Not in your plan yet", start to finish as someone who has never used AI at work. Do not assume the earlier pass caught everything: it was run by Claude, not by a real beginner.
1. Make a 5 to 7 step plan first, and keep a progress note.
2. For each lesson, list any place a beginner would get stuck: an unexplained word, a step with no check, a step that needs a tool or setting not yet set up, a number or claim you cannot verify from the card.
3. Fix each gap in `training_lessons.py` (or `training.py` if it is shared wording). Then rebuild the three samples: from `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/` run, for each of CE-DEMO-01, CE-DEMO-02, CE-DEMO-03, `.venv/bin/python -c "import training,datetime; training.build('revisions/CE-TRAININGPLAN-BUILD-20261114/samples/CE-DEMO-01', today=datetime.date.today())"` (`today` must be a date, not text; delete the old output html first so no stale copy stays). Then run the suite from `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`: `.venv/bin/python -m unittest discover -p "test_*.py"`. Quote the result.
4. If no gaps are found in a lesson, say so with the lines you checked. Do not invent changes.
5. If Brad can supply a real person new to AI, hand that person the DEMO-01 HTML and record what they say. That beats any Claude read. Ask Brad once at the start.

## Not safe to build on (say so in the reply)
- No real beginner has tried any lesson yet.
- Policy wording is template v0.1.
- Nothing tried in a real account or on a real computer. The sample pages have not been opened in a browser.
- ChatGPT Free and Go Folders, and the Enterprise storage figure, are unconfirmed.
- Client use, staff check, group lists, focus pages and setup builder changes still wait. Do not start them.

## Close
Save a checkpoint in `00_Governance/Sessions/Checkpoints/`, update `00_Governance/NEXT_SESSION.md` top block (add that this beginner-style pass happened), commit and push per git-autonomy. Overwrite this file's status line if it changes; do not make a versioned copy.
