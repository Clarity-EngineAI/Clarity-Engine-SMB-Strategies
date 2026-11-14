# Training plan: full redesign of structure and copy

Model: Opus 5.5, high effort, on Mac.
Paste into Claude, in the folder `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).

## The job in one paragraph

Brad rejected the owner training plan as it stands (15 Nov 2026). He has worked in adult education and built courses. His words: the structure, order and copy are confusing, crowded and "a pile of rubbish"; an office staff member would be confused before they started; the research he asked for (psychology of learning, writing and presentation) was not applied. Redesign how a lesson is structured, written and laid out, from first principles, to match industry best practice. Nothing less. This overrides the approved teaching requirements (D-TEACHREQ-20261114) and the tests that lock the old order. Brad has authorised that change.

## What Brad said was wrong (do not argue with any of it)

1. The order is confusing: Look back, Words in this lesson, "Where you start: step 1." (sits between boxes of dense text), Finished example, What stays out, then steps.
2. Too much information per screen, much of it not needed at that moment. No white space.
3. No "Before you start" or "Read this before you begin". Brad wants this as a collapsed accordion so it does not clutter the page.
4. The start page shows "You said you would like help with: How to keep customer details out of it." as if it were a title or a promise. Check where it comes from (it is the form answer `ai.help`, read at `training.py` `render()`, and in the DEMO records it is a mock answer). Decide whether the line belongs at all. If kept, it must read as the owner's own words and must not be a heading. The lesson it points to reads better as "How to use AI and meet the privacy rules in our AI policy".
5. Steps are written as sentences, not as a technical, step-by-step user guide. Wording is poor. Instructions must be verb-first, one action per step.
6. Examples are weak. They should not mention NZ English (custom instructions handle it). They should show smarter use: named commands for repeat jobs (for example `payment-reminder-email`), and the AI writing drafts the person reviews and sends.
7. Email sending from the desktop AI apps is OUT of scope for now. Keep the AI writing drafts; the person sends them.
8. Last session fixed only the surface: list layout, start-page list, NZ English removed, task names. The structure was left alone because tests locked it. That was the wrong call. The structure is the problem.

## How to work (in this order, do not skip ahead)

1. **Research first, written down.** Produce a short evidence note (one page) with sources. Cover at least: Knowles on adult learning; Merrill's first principles of instruction; Gagne's nine events; cognitive load theory and Mayer's multimedia principles (chunking, signalling, segmenting, coherence); Carroll's minimalism; progressive disclosure and accordions (Nielsen Norman Group); Microsoft and Google procedure style (one action per step, verb first, max 7 steps); plain language; accessibility (WCAG reading and structure). Quote what each source says. Say plainly where a source is a secondary summary. Do not claim what you did not find.
2. **Design brief from the research.** One page. For each decision, name the finding that drives it. Include: the lesson skeleton, what is visible and what is in an accordion, the maximum amount per screen, the start page, the "Read this before you begin" accordion, how Look back / Words / Example / privacy list are placed (or dropped), the step format, how Check and If it fails look, and the notes box.
3. **Stop and show Brad the research note and brief.** Wait for "confirm". No building before then.
4. **Build one lesson only** (lesson 1, "What can go into the AI") as a prototype page for CE-DEMO-01. Open it for Brad (see links rule). Brad reviews it.
5. **After Brad approves the prototype**, apply it to all lessons and the start page, update `TEACHING_REQUIREMENTS.md` (note the change and why, citing Brad's 15 Nov 2026 decision), rewrite the tests that locked the old order, rebuild the three samples, run the whole suite.

## Where the code is

Folder: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`.
- `training.py`: layout and wording (`render_lesson`, `render`, `EXTRA_STYLE`).
- `training_lessons.py`: lesson content.
- `test_training.py`: locks the old order around lines 99 to 120, 349 to 354, 443, 493 to 495.
- Approved teaching requirements: `revisions/CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md` (21 checks; keep what still holds, change what does not).
- Rebuilt samples from last session: `revisions/CE-TRAININGPLAN-COPY-20261115/samples/`. Writing rules draft: `revisions/CE-TRAININGPLAN-COPY-20261115/STEP_WRITING_RULES.md`.
- Tests: from that folder run `.venv/bin/python -m unittest discover -p "test_*.py"`. 267 pass now.

## Rules that still hold

- Safety gates stay: policy signed, R-17 template gate, held lines until "shared place" is Checked, no menu names except from a platform card.
- Brand fonts and colours come from `01_Brand_System/Current/`. Do not pick colours, fonts or logos yourself.
- Mobile-first. No emojis. NZ English spelling in the copy Brad reads, but not as an instruction inside example prompts.
- Never put real client data in a demo.

## Links rule (Brad is angry about this)

Every file you name must be a clickable link written in full from the open folder, starting `.claude/worktrees/chatgpt-business/`. Also run `open "<full path>"` on any page Brad must look at. Never give a link you have not made sure opens.

## Be honest in the close

State what was not tested: no real beginner, nothing run on a real model (R-14), fonts not opened on a Windows computer. Brad's own review counts as an expert review, not a beginner trial.
