# S09: Review the first question, all four providers

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: check Codex's first four research files. Are the quotes real, do the files agree with each other, and will the test scripts really prove the answer? Then say whether Codex should keep doing the research.

Paste into Claude. Model: Sonnet 5.5, effort high.
Row in `13_Research_Programme/STATUS.md`: S09. Needs: S05, S06, S07, S08.

---

## 1. Model, effort and tool

1. Tool: Claude Code, opened on this folder.
2. Model and effort: Sonnet 5.5, high.
3. Why this is the cheapest that works: This is sampling, comparing and turning findings into scripts. It is not design work, so Sonnet does it for less than Opus.
4. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. For each of the four `a04` files: is every sampled quote on its page, word for word?
2. Do the four files clash with each other, with plan section 1, with CE's storage explainer, or, for Google, with CE's Gemini facts file? For each clash give both sides and say which source is newer.
3. Did each file answer every numbered question in part 2 of its prompt?
4. Will each test script settle its claims? Check: two users; a pass that a person can see on screen; the Windows column filled in; demo data only; one test for each "Needs live test" line; and a run time Brad can manage in one sitting.
5. On this evidence, should desk research stay with Codex or move to Claude Sonnet? The plan makes this session the test (section 2, item 4).

Out of scope:

1. Fixing the files. Write findings. The FIX prompt does repairs.
2. New research. If a file missed something, say what, and do not go and find it.
3. Running any live test.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S09. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 4, 5, 6, 7, 8, 9 and 11.
3. `13_Research_Programme/Prompts/S05_first-question-anthropic.md`, part 2. The other three prompts ask the same questions.
4. The four result files: `13_Research_Programme/Handoff/Results/R-S05.md` to `R-S08.md`.
5. The four topic files, each named `a04-shared-plus-personal.md`, in `13_Research_Programme/Knowledge/Anthropic/`, `OpenAI/`, `Microsoft/` and `Google/`.
6. The four test scripts, each named `T-a04-shared-plus-personal.md`, in `13_Research_Programme/Live_Tests/Anthropic/`, `OpenAI/`, `Microsoft/` and `Google/`.
7. `13_Research_Programme/PROGRAMME_PLAN.md`, section 1 and section 2.
8. `11_Training_and_Adoption/Field_Guide/GEMINI_FACTS_AND_STEP_MAP.md`, Part 1.
9. `11_Training_and_Adoption/Storage_Explainer/storage_explainer_source.html`: only the part headed "Good to know".

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. Only the pages the four files cite. Open each sampled page with your own web tool, in this session.
2. Do not use the author's hand checks as proof. Open every one of those pages yourself.

## 5. Outputs

1. `13_Research_Programme/Handoff/Reviews/V-S09.md`, with one verdict for each of S05, S06, S07 and S08.

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Run both checkers again on all four files and paste the output.
2. Pick the sample with `python3 13_Research_Programme/Tools/check_quotes.py <file> --list-sample 20 --seed 9`, one file at a time, and paste what it prints. The sample is every quote when a file has 20 or fewer, otherwise 20 plus every price.
3. For each sampled quote, open the page and compare the words. Record: found as quoted, found with different words, or not found.
4. Read each claim against its quote. A quote that is on the page but does not support the claim is a finding.
5. Check that no label is higher than its source allows. Nothing from desk research may be Verified live.
6. Write each finding with its file, its line, the problem and a suggested fix.
7. Under part 5 of the review, give one recommendation on Codex's role, the reason, and its downside. Ask Brad to confirm the recommended path.
8. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
9. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
10. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Edit a topic file or a test script.
2. Give PASS to a file with a quote that is not on its page, or with a label raised above its source.
3. Invent a URL, or quote from memory.
4. Edit any file this prompt does not list as an output.
5. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Paste the output of `python3 13_Research_Programme/Tools/check_topic.py 13_Research_Programme/Knowledge/Anthropic/a04-shared-plus-personal.md 13_Research_Programme/Knowledge/OpenAI/a04-shared-plus-personal.md 13_Research_Programme/Knowledge/Microsoft/a04-shared-plus-personal.md 13_Research_Programme/Knowledge/Google/a04-shared-plus-personal.md`.
2. Paste the output of `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/Anthropic/a04-shared-plus-personal.md 13_Research_Programme/Knowledge/OpenAI/a04-shared-plus-personal.md 13_Research_Programme/Knowledge/Microsoft/a04-shared-plus-personal.md 13_Research_Programme/Knowledge/Google/a04-shared-plus-personal.md --hand-checks 13_Research_Programme/Handoff/Reviews/V-S09.md`.
3. Paste each sample list, and a table of every sampled quote with its result.
4. Count: quotes sampled, quotes found as quoted, findings by level, clashes found.
5. List what you did not open and why.
6. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Reviews/V-S09.md` in the layout in `HANDOFF_PROTOCOL.md` section 4. A review session writes no result file.
2. In `STATUS.md`, set row S09 to Done with the review file name and today's date. In the Review cell of each row you reviewed (S05, S06, S07 and S08), write the verdict and `V-S09`. Where the verdict is FIX or FAIL, set that row's State to Fix. Edit no other cell.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: L01 to L04 each need a PASS for their provider's session before the live test runs.
6. What the next session needs from this one: Brad needs the recommendation on Codex's role before Stage 2 is released.
7. Tell Brad, in plain words and in under 150 words: the four verdicts first, then the worst finding, then the recommendation on Codex's role. Ask Brad to confirm the recommended path.

## 9. Size

1. Four topic files and four test scripts. Work one provider at a time in this order: Anthropic, OpenAI, Microsoft, Google.
2. If the stop rule hits, finish the provider you are on, give its verdict, and list the providers not yet reviewed.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.
