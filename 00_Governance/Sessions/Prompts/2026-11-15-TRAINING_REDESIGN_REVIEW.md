# Training plan redesign, part 3: Brad's review of the full build

In plain words: the signed-off lesson layout is now built into the real builder for the start page and all ten lessons, with the new voice lesson; this session takes Brad's review of the three samples and fixes what he flags.

Model: Sonnet 5.5, medium effort, on Mac. (Use Opus 5.5, high, only if Brad asks for a layout change across all lessons.)
Paste into Claude, in the folder `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).

## Status

- Built (CE-TRAININGREDESIGN-APPLY-20261115): `training.py`, `training_lessons.py`, `test_training.py`, `revisions/CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md` (checks 2, 10, 11, 13, 16, 19, 20 changed; check 22 voice comparison added).
- Samples: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TRAININGREDESIGN-APPLY-20261115/samples/CE-DEMO-01` (ChatGPT, all lessons), `CE-DEMO-02` (ChatGPT, starter, setup mostly not checked), `CE-DEMO-03` (Claude card).
- Tests: 276 pass with `.venv/bin/python -m unittest discover -q` from the LOCALBUILD folder.
- Browser check (headless Chrome only): `revisions/CE-TRAININGREDESIGN-20261115/browser_check_save.mjs` on CE-DEMO-01 passed.

## Decisions taken in the build (tell Brad, he may overrule)

1. Start page also explains "a chat", next to "work account" and "check-in".
2. Every lesson after the starter lists "Your AI policy, open or printed" under You need, so later lessons point back to the What stays out list.
3. The ongoing lesson's "long chat summary" tip moved into Read this before you begin (the optional practice line is gone).
4. The voice lesson's skip line says "Do step 1, then go straight to step 3", because step 3 rewrites the step 1 draft.
5. The lesson 1 Before example keeps its made-up "$2,400" price (prototype as signed off). The no-prices test skips the Before box only.
6. Files lesson: the Mac and Windows save lists have their own saved ticks but do not count towards Done on the step bar.

## The job

1. Ask Brad for his review of the three samples. Fix what he flags.
2. Rebuild the samples, run the suite and the browser check, open the samples with `open`.

## Open items, not for this session

- `pack.STYLE` still holds red, leaf green and teal for the setup plan. Training filters them out (`training.training_style`). Changing the setup plan is its own item.
- Form question `ai.help`: the demo answer is a copy of the form's own hint (`model.py` line 42). The hint may steer answers.
- A test in the suite writes "claude" onto the front of `revisions/CE-SETUPPLAN-PART2-20261114/sample/CE-DEMO-02/outputs/CE-DEMO-02_claude-0.5_setup-plan.html`. Restored by hand this session; find the test and stop it.
- `pack.STYLE` button colour is kowhai (#FCBB20), which is not on the guide colour list. Training buttons override it to white.

## Not tested

Safari, Edge, phones, a real beginner, any prompt run on a real model, printing, buttons pressed by hand, fonts on Windows.
