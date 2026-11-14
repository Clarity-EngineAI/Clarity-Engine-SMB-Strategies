# Forensic audit of the handoff, prompts and training plan: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Saturday 14 November 2026. Task ID: CE-FORENSIC-AUDIT-20261114. Status: DONE (14 Nov 2026; findings in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORENSIC-AUDIT-20261114/REVIEW.md`; do not resume from this file). Ran BEFORE the beginner read (`2026-11-14-BEGINNER_READ_LESSONS.md`), which waits until this audit is finished.

Model: Claude Opus 5.5, high effort, on Mac. Reason: a wide check across many files where a miss is costly.
Folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Run all commands from here, never from the main folder.

## Why this exists
Brad does not trust that every error has been found. Earlier checks this evening each found new faults (a wrong card version, stale training samples, a prompt that left out the "Start here" page, a stale manifest). That pattern means more are likely. Assume the earlier checks missed things. Do not trust any earlier session's summary, including the claims below. Prove each one yourself.

## Run first
Use the `foundation-audit` skill (Class 0 to 5). Start with Class 0: read the plan and backlog so you know what is scheduled and what is only assumed.

## Scope (one task: find and report; see "What you may change")
A. **Handoff and prompts.** `00_Governance/NEXT_SESSION.md`, `00_Governance/Archive/2026-11-14_NEXT_SESSION_history.md`, every file in `00_Governance/Sessions/Prompts/` (the 23 dated 2026-11-14 and the older ones), `00_Governance/PROJECT_MANIFEST.md` top 30 lines, `00_Governance/NEXT_SESSION_MANIFEST.md`, `FIND_IT.md` (it is in the main folder; check whether the worktree has one), the checkpoints dated 2026-11-14 in `00_Governance/Sessions/Checkpoints/`, and the stop notice at the top of `/Users/admin/Developer/____Clarity Engine Business Setup/00_Governance/NEXT_SESSION.md` (main folder, a different branch; read only, do not edit).
B. **The training plan builder and content.** In `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`: `training.py`, `training_lessons.py`, `test_training.py`, `platform_cards/claude.json`, `platform_cards/chatgpt.json`, and the three built pages under `revisions/CE-TRAININGPLAN-BUILD-20261114/samples/` (CE-DEMO-01, 02, 03).
C. **Git.** Commits from 085d1298 to HEAD. Confirm what each commit message claims against what its diff changed.

## Checks to run (quote the output of each; reading alone is not a check)
1. **Every claim, one by one.** Extract each file path, commit hash, count, version number, date and quoted string from `NEXT_SESSION.md`, the live prompt `2026-11-14-BEGINNER_READ_LESSONS.md`, and the top entry of `PROJECT_MANIFEST.md`. Resolve each with a command. List any that fail.
2. **Prompts that could mislead.** For every prompt in `Sessions/Prompts/`, decide: live, done, or unknown. Check the four October ones still marked "ready" (2026-10-29 WEBSITE_AUDIT, 2026-10-29 FIRST_SCREEN_COPY, 2026-10-29 PALETTE STEP1_COLOUR_RECORD, 2026-10-30 CHATGPT_FORM_TO_GUIDE) against the git history and checkpoints. Say which are done, with the evidence, and which are still live. Look for prompts whose "Next" or "resume from" line points at a file that does not exist or is out of date.
3. **Contradictions between documents.** Compare the handoff, prompt, manifest, checkpoints and the main-folder notice on: card versions, test count, lesson count, what is approved (and for what use), what is "not safe to build on", which branch is live. List every disagreement.
4. **The nine lessons plus "Start here" and "Not in your plan yet".** Read the built DEMO-01 page in full. Then check it against `training_lessons.py` and `TEACHING_REQUIREMENTS.md` (`02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md`, 21 checks). For each lesson: does it meet each requirement, or does a test only appear to prove it? Look for tests that pass without testing the thing (an assertion that cannot fail).
5. **Card facts.** For each claim a lesson or card makes about ChatGPT or Claude (plan names, setting names, where a menu is, what is on by default), find where it came from (the card, the review note, a help page). Mark each as sourced, unsourced or contradicted. Do not look things up on the web unless a claim cannot be sourced from the repo; if you do, say so and give the page.
6. **Sample freshness.** Rebuild each sample into the scratchpad (not over the originals) with `training.build(<copy of sample dir>, today=datetime.date(2026,11,14))` and diff against the saved page. Also check the older setup-plan samples and any other sample in `revisions/` that is built from the same cards and may now be a version behind (search for `chatgpt-1.` and `claude-0.` in file names and compare to the card versions).
7. **Tests.** Run the full suite from the LOCALBUILD folder: `.venv/bin/python -m unittest discover -p "test_*.py"`. Then check the 258 count is real: list the tests per file and look for skipped, empty or duplicated tests.
8. **Wording rules.** The project uses NZ English, no emojis, no em dashes in client documents, plain words a 10-year-old could follow (see `~/.claude/CLAUDE.md`), and no Brad name on client pages. Grep the built pages and the lesson source for breaches.
9. **Risk the handoff does not name.** Ask: what could be wrong that nobody has looked at yet? Examples to test, not conclusions: the "Not in your plan yet" section; `training_inputs.json` marking steps Checked that were never done; the lesson order; links in the HTML that go nowhere; pages that need a font or image that is gitignored or missing; the three samples sharing one wrong fact.

## What you may change
- Fix a plain factual error in a handoff, prompt, manifest or checkpoint (wrong path, version, count, date), and say what you changed.
- Do NOT change lesson wording, card content, code or tests in this task. List each such problem with file, line, what is wrong, and a recommended fix. Brad confirms the fix list first.
- Do NOT start the beginner read, client use, staff check, group lists, focus pages or setup builder changes.
- Do not edit the main-folder files.

## Report (plain words, under 400 words, then a findings file)
Write the full findings to `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-FORENSIC-AUDIT-20261114/REVIEW.md`: a table of every finding with severity (stops work, wrong, untidy), the evidence quoted, and a recommended fix. Say first what is NOT checked. If anything core fails, say so in the first sentence and recommend fix or stop. Then: update `NEXT_SESSION.md` (top block) and add a checkpoint; commit and push per git-autonomy.

## Recommended path once done
Brad confirms the fix list. A separate Sonnet session applies it. Only then run the beginner read prompt.
