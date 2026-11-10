# Checkpoint: setup plan step 1 built, ready for Brad

10 November 2026, 3:35 PM NZDT. Writer: Claude (Cursor). Task CE-SETUPPLAN-STEP1-20261110, built, Review. Follows `2026-11-10-SETUP_PLAN_CHANGE_PLAN_APPROVED.md`. Successor prompt: `00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_STEP1_REVIEW.md`.

## Done

Step 1 of the setup plan coverage, built as `02_Discovery/Review/CE-SETUPPLAN-COVERAGE-20261110/CHANGE_PLAN.md` says, on `claude/form-platforms-chatgpt-20261030` in worktree `.claude/worktrees/chatgpt-business`. One commit per step, each pushed and read back from GitHub:

- Step A, c476f3eb: the main assessment form asks for every AI service (tick all), then plan, whose account and who can change settings for each, and which work apps are used. "None yet", "None of these" and "I don't know yet" stand alone. Claude Ultra added (card 0.5, every topic Not checked). Old records carry their one-service answers into the new questions and keep the old answers.
- Step B, c08da06e: three new topics under Protect first on every plan (Connected apps, Folders the AI can open, How much it may do without asking), each "Check before setting up", first box asking whether there is one yet. "Your AI at a glance" and "Business rules this setup uses" pages. Cards: ChatGPT 1.4, Claude 0.5.
- Step C, 945bf043: one plan from several cards. Box ids carry the card name only when there are two or more. Refusals: card left out, card for an unticked service, plan not on its card, same card twice; nothing saved. A service without a card gets one line and no steps.
- Step D, d35e6f35: Brad's review file `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-SETUPPLAN-STEP1-20261110/REVIEW.md` with three samples: CE-DEMO-03 (ChatGPT Business, 1.4), CE-DEMO-02 (Claude Team, 0.5), CE-DEMO-04 (ChatGPT Business and Claude Pro).

## Checks

- Whole Python suite before and after each step, with the main copy's private Python: 183, 190, 195, 198 tests. The same 9 fail every time, all from local-only files a worktree lacks. The plan's baseline (151 and 7) was out of date; 2 extra need the PDF font. No new failure.
- `test_coverage.py` 15 tests pass (plan tests 1 to 11; test 12 replaced by test 5 in step C).
- One-service samples rebuilt byte for byte the same after step C.
- Cursor browser: form questions (step A); CE-DEMO-03 at 1000 px (step B); CE-DEMO-04 at 375 px and 1000 px with typing, picking, reload, print view and header (step D). Test answers cleared; preview servers stopped; browser size reset.
- Not run: the Node browser checks (one already fails on unchanged code; two need settings and a runtime the worktree lacks). Not done: paper print, other browsers, real phone, screen reader, real account, real owner.

## Choices made while building

Recorded in REVIEW.md "Choices made while building", 11 items. The ones Brad should know: Codex cannot show "not known" once the apps question is answered (shows "Not used. Ask before anyone starts using it."); same card twice is refused; two-service "who uses it" boxes and warnings name their service; one older test (`test_first_corrections.py`) changed its question count.

## Records

Manifest top entry, NEXT_SESSION, NEXT_SESSION_MANIFEST, `FIND_IT.md` one line. Scope summary unchanged (v0.39): the build stayed inside D-SETUPPLAN-CHANGEPLAN-20261110. CE-136: no new entry; routine build work.

## Approval gate

Brad reviews the three samples. Approval permits using the new form questions, topics, pages and two-service plans in setup plans. Still waits: client use, step 2, card research beyond "Check before setting up" (Claude recheck first, then ChatGPT, before step 2), writing voice and design rules methods, training plan, button.

## Saves

CE-130 save on `claude/website-rethink-20261104`: commit de29830f (6 files: manifest, NEXT_SESSION, NEXT_SESSION_MANIFEST, FIND_IT, this checkpoint, the review prompt), committed from a separate index, pushed; remote tip read back and matched exactly. Builder branch `claude/form-platforms-chatgpt-20261030` at d35e6f35, also matched on GitHub. Local only: the same unrelated working-copy files as before; nothing merged or published.
