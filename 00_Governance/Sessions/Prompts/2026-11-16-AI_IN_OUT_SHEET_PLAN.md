# Plan: a separate "what goes in and what stays out of AI" sheet

In plain words: Brad wants the What stays out list taken out of the training and made into its own short sheet that goes out with the AI policy; this session makes the plan only, builds nothing.

Model: Opus 5.5, high effort, on Mac.
Paste into Claude, in the folder `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).

## What Brad asked (16 Nov 2026)

"I want to consider having a separate doc with AI 'what to have in and out' and that can be delivered with the AI policy. That then gets the clutter out of the training and makes the focus just the training material."

Brad's wider view of the training: it is for all staff, it should get straight to the point, and it is still too wordy. Plain short lines, one action each.

## Where things stand

- The What stays out list is built inside the training by `_stays_out` in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/training.py` (search `def _stays_out`). It prints under the privacy lesson, "From your AI policy, section 3". It adds the business's own items from the form and the policy contact.
- Every lesson after the starter lists "Your AI policy, open or printed, for its What stays out list" under You need (`POLICY_NEED` in `training.py`).
- Lesson 1 (email voice, `training_lessons.py`, key `voice`) step 2 says "Check each one against the What stays out list". The privacy lesson (key `privacy`) uses `CHECK_LIST` in its step 4.
- The AI policy template and its clearance flag live in `pack.py` (`POLICY_TEMPLATE_CLEARED`, `policy_items`). Find where the policy is generated and delivered. `policies.py` is the discovery privacy text, which is a different thing.
- Teaching rules: `revisions/CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md` (checks 2, 14, 21, 22 and the privacy checks).
- Training tests: `test_training.py` in the same folder. Run with `.venv/bin/python -m unittest test_training -q` (66 tests, about 100 seconds).

## The job (plan only)

1. Read the files above. Report in plain words which outputs exist today and where the AI policy is delivered.
2. Work out what goes in the sheet: what is safe to put in, what stays out, what to do when unsure, and who to ask. Say where each line comes from (the policy, the form answers, the business's own items). Do not invent rules. Flag anything the policy does not say.
3. Decide the format and delivery: one page, printable, with the same brand as the other outputs, delivered with the AI policy. Check how the policy is delivered first.
4. Say what changes in the training once the list is out: the privacy lesson (keep it, shrink it, or merge it into the sheet), every "You need" line, the voice lesson step 2 (it must point to the sheet), and the check wording. List the tests and the rules-file checks that would change.
5. Give a build order, files touched, tests, and how it would be checked. Add what is not tested.
6. End with one recommended path and "Confirm the recommended path". Add a few honest cons.

## Decisions Brad has already made (do not reopen)

- The training is for all staff, not just the owner.
- Lesson 1 is "Set up your email voice". It is a guided setup, with the AI interviewing the person and taking 4 to 6 sent emails. The signature is not in the voice, because the email program adds it. The person saves the voice in their own personal instructions.
- The start page has no "Start here" heading and does not quote the form answer.
- Brand fonts and colours come from `01_Brand_System/Current/`. Never pick colours, fonts or logos yourself.

## Warnings

- Privacy: lesson 1 now has people paste in their own sent emails with names and prices removed. The new sheet is what protects that step, so the plan must say how the two fit.
- The voice builder prompt has not been run on a real model. Do not write the plan as if it has.
- The outputs are still named "owner-training-plan", and `training.py` line 3 still says "Owner only". That is a separate item.

## Not for this session

Building anything. Redesigning the privacy lesson layout in detail (that comes after Brad approves this plan). Real-model tests.
