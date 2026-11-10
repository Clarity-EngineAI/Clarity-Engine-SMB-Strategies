# Checkpoint: setup plan change plan approved

10 November 2026, 2:45 PM NZDT. Writer: Claude (Cursor). Task CE-SETUPPLAN-CHANGEPLAN-20261110, complete. Follows `2026-11-10-SETUP_PLAN_COVERAGE_AGREED.md`. Successor prompt: `00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_STEP1_BUILD.md`.

## Done

- Change plan: `02_Discovery/Review/CE-SETUPPLAN-COVERAGE-20261110/CHANGE_PLAN.md`. One page for Brad (what changes, what he will see, what waits), then build detail for the next session: steps A to D, files and functions, card keys, form fields, old-record carry-over, refusal rules, tests and limits.
- Main design points: one service keeps seven pages ("Your AI at a glance" replaces Account profile; "Business rules this setup uses" replaces Account instructions and keeps its content); box ids get the card name only when a plan has two or more cards, so existing samples and tests keep their ids; until the several-card join lands, a record with two carded services is refused rather than half built.
- Read the builder branch at 38f165ab (clean). Builder tests: 32 pass. Full Python suite in the worktree: 151 tests, 144 pass; 7 fail because a separate worktree lacks local-only files (PDF and picture add-ons, logo file, blank database), also with the main copy's private Python. Recorded as the baseline; no new failure allowed.

## Brad's decision

D-SETUPPLAN-CHANGEPLAN-20261110 (chat question form, 10 November 2026, 2:38 PM):
1. Form: tick every AI service, then plan, whose account and who can change settings for each, plus the question on apps that work on the computer.
2. New topics: "Check before setting up" with record boxes. Brad added that the workflow may be new for some businesses, so there may be no folder to select, or no folder with the right content. Built in: each topic's first box asks whether there is one yet; nothing is made on the day; making and filling the folder is step 2, guided by the AI policy.
3. Claude Ultra: add now, every topic "Check before setting up".
4. Card recheck: Claude first, then ChatGPT, after step 1 and before step 2.
5. "Approve with my answers above. I am assuming this work begins with the larger primary assessment form?" Yes: build order changed so the main assessment form is step A.

Permits: building step 1 (steps A to D) on `claude/form-platforms-chatgpt-20261030` in its own session. Still waits: card research beyond "Check before setting up", step 2, the writing voice and design rules methods, client use, the training plan and the button.

## Records

Manifest top entry, scope summary v0.39, `FIND_IT.md` one line, NEXT_SESSION and NEXT_SESSION_MANIFEST. CE-136: no new entry; the strongest existing opportunity is unchanged.

## Saves

CE-130 save on `claude/website-rethink-20261104`: commit 4dc57a2e (8 files: change plan, checkpoint, prompt, manifest, scope summary, NEXT_SESSION, NEXT_SESSION_MANIFEST, FIND_IT), committed from a separate index, pushed; remote tip read back and matched exactly. Builder branch `claude/form-platforms-chatgpt-20261030` untouched. Local only: the same unrelated working-copy files as before; nothing merged or published.
