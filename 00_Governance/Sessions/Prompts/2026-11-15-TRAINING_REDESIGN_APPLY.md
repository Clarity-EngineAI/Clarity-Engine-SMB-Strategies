# Training plan redesign, part 2: apply the approved layout to every lesson

In plain words: the new lesson layout works as a one-lesson prototype; this session applies it to the start page and all ten lessons, then rewrites the rules and tests that locked the old layout.

Model: Opus 5.5, high effort, on Mac.
Paste into Claude, in the folder `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).

## Before you start

1. Ask Brad in one line: "Did you approve the lesson 1 prototype as it stands?" If he has changes, make them in the prototype first and show him again. Build nothing else until he says approved.
2. If a skill called Modern web guidance is in your skill list, load it and use it for layout. If it is not listed, say so in one line and carry on.

## Where things stand (15 Nov 2026)

- Research note and design brief: approved by Brad ("confirm").
  - `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TRAININGREDESIGN-20261115/RESEARCH_NOTE.md`
  - `.../revisions/CE-TRAININGREDESIGN-20261115/DESIGN_BRIEF.md`
- Prototype (start page and lesson 1, CE-DEMO-01): `.../revisions/CE-TRAININGREDESIGN-20261115/prototype.py`, output in `.../samples/CE-DEMO-01/outputs/`. Brad said it is better. He then asked for two fixes, both made in the prototype:
  - Colours. Use only the approved guide colours: lilac #cec8f4, mint #c5e5cb, yellow #ffd64e, light grey #ebe9ef, ink, slate, rule and white. No deep red, no leaf green, no teal (D-NOTEAL-DOCS-20261110). The prototype overrides the old `.steps` ticked-text green.
  - Notes wording. Brad: a line saying notes are lost when a private window closes is discouraging. The start page now says notes stay in the browser on this computer, ready for check-in. The private-window case is no longer mentioned to the reader.
- `training.py`, `training_lessons.py` and `test_training.py` are unchanged. 267 tests pass.

## The job, in order

1. Move the prototype's layout into `training.py` (`render`, `render_lesson`, styles, the copy-button and print script). Delete `prototype.py` once the real builder makes the same lesson 1.
2. Rewrite every lesson pack in `training_lessons.py` to the new shape: goal line, finished example (Before and After), named ready prompts, blanks prompt, "your prompt needs" list, one recall question. Rules: verb-first actions, one action each, five or fewer per step, 12 words or fewer per action. No "NZ English" inside any prompt. Writing prompts produce drafts the person reads and sends; nothing is sent from the AI app. Card lines (menu names) still come only from the platform card.
3. Update `revisions/CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md`: checks 2, 10, 11, 16, 19 and 20 change. Cite Brad's 15 Nov 2026 decision and DESIGN_BRIEF.md. Keep checks 6, 7 and 21 and the safety gates as they are.
4. Rewrite the tests that locked the old order (`test_training.py`, around lines 99 to 120, 349 to 354, 443, 493 to 495). Add tests for: steps 2 to 4 closed, step 1 open, every closed section opens for print, no retired colour in the page, no "private window" line.
5. Rebuild the three samples (CE-DEMO-01, CE-DEMO-02, CE-DEMO-03 on the Claude card) into a new revision folder. Run the whole suite. Open the samples for Brad with `open`.

About 4 files, about 2 hours, helpers: no. Say this to Brad before step 1 and wait for a yes.

## Open item to raise, not to fix here

The demo answer to form question `ai.help` is a copy of the form's own hint text (`model.py` line 42). The hint may be steering people to give that answer. Worth a look in a later form session.

## Rules that still hold

Safety gates, card-only menu names, brand fonts from `01_Brand_System/Current/`, mobile-first, no emojis, no real client data in demos. Every file named to Brad is a clickable link starting `.claude/worktrees/chatgpt-business/`, and every page he must look at is opened with `open`.

## Be honest in the close

Not tested: a real beginner, any prompt run on a real model, printing from Safari and Edge, the Copy buttons by hand, fonts on Windows.
