# Apply the forensic audit fix list: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE (14 Nov 2026, CE-FORENSIC-FIXES-20261114). Do not resume from this file. The next job is `2026-11-14-BEGINNER_READ_LESSONS.md`.**

Task ID: CE-FORENSIC-FIXES-20261114. Status: waits for Brad to confirm the fix list in chat. Do not start until he has.

In plain words: the audit found 22 faults (none stops the builder working). This session fixes the ones Brad confirms, rebuilds the three training samples and reruns the tests. Then the beginner read can run.

Model: Sonnet 5.5, medium effort, on Mac.
Folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Run all commands from here.

## Read first, in this order
1. `00_Governance/NEXT_SESSION.md`.
2. `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORENSIC-AUDIT-20261114/REVIEW.md` (the fix list; each row has file, line, evidence and fix).
3. `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md` (the 21 checks the lessons must meet).

## The task (one task only)
1. Make a 5 to 7 step plan and keep a progress note.
2. Apply only the rows Brad confirmed. Recommended set: F2 to F7, F12, F14 to F19, F21, F22. F20 (fonts) waits for client use. F9 is a one-line edit in the main folder's `00_Governance/NEXT_SESSION.md`, done only in a session that works there.
3. F5 and F7 are card work: write facts only from the provider's own help pages, name each page, and keep the card status Review.
4. After code or lesson changes, from `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`: delete the old output HTML, then for each of CE-DEMO-01, 02 and 03 run `.venv/bin/python -c "import training,datetime; training.build('revisions/CE-TRAININGPLAN-BUILD-20261114/samples/CE-DEMO-01', today=datetime.date.today())"`. Then run `.venv/bin/python -m unittest discover -p "test_*.py"` and quote the result. After F2, expect 238 tests.
5. Mark each row in REVIEW.md fixed, skipped (with why) or not needed.

## Not safe to build on
- No real beginner has tried any lesson. Policy wording is template v0.1.
- Nothing tried in a real account or on a real computer. Pages not opened in a browser.
- Cards are in Review. ChatGPT Free and Go Folders, and the Enterprise storage figure, are unconfirmed.
- Client use, staff check, group lists, focus pages and setup builder changes still wait.

## Close
Checkpoint in `00_Governance/Sessions/Checkpoints/`, update the `NEXT_SESSION.md` top block, mark this prompt done, point the beginner-read prompt at the result, commit and push per git-autonomy.
