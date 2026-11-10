# Finish the form first, part 1: review

CE-FORMFIRST-PART1-20261110. 10 November 2026, 5:55 PM NZDT. Status: Review. Built from the prompt `00_Governance/Sessions/Prompts/2026-11-10-FORM_FIRST_PART1_BUILD.md`, following the approved plan `02_Discovery/Review/CE-SETUPPLAN-PURPOSE-20261110/CHANGE_PLAN.md` in the main copy (Brad, 10 November 2026, D-SETUPPLAN-FORMFIRST-20261110). Branch `claude/form-platforms-chatgpt-20261030`.

## In plain words

- **One rule for "finished".** A question is still open if it is blank, "I don't know yet", "Leave for later" or "Conflicting answers". "Prefer not to answer" counts as answered. A question that only appears after a choice counts only while it is showing. The form, your screen and, in part 2, every document builder all use this one rule.
- **The owner sees what is left.** Each section starts with "4 questions still open here", each one a link that jumps to the question. The last page lists every open question. "Leaving a question blank is fine" is gone. With questions open, the button says "Save and come back later". "I have finished" only appears when nothing is open.
- **You see where a record is up to**, at the top of the managed record: the owner's part still open (with the count and list), the owner's part complete and waiting for your review (the Summary questions and one workflow walked through), or ready to make documents.
- **Four questions changed.** "When was the plan last seen in the account?" and "What setup checks are still needed?" are no longer asked. "What information needs protecting?" is now a tick list taken from the AI policy's "Never put these into AI" list. Backups and signing in are now choices: me (the owner), someone else in the business, an outside IT company, nobody does this yet.
- **Old answers are kept.** You see each old typed answer next to its new question, so you can pick the new answer with the owner. Nothing is filled in from the old words.

## Look at

10 November 2026, 7:20 PM: the screenshots below are out of date. They were taken without the brand fonts and before the form was moved to the guide and document style with no teal (D-NOTEAL-DOCS-20261110). Retake them before Brad reviews part 1. The wording and logic they show have not changed.

All screenshots are of a made-up business, Moa Joinery, at a 1000 px wide screen and a 375 px phone.

1. What the owner sees at the top of a section: [1000 px](screenshots/01-owner-section-status-1000.png), [phone](screenshots/01-owner-section-status-375.png).
2. The owner's last page with questions still open: [1000 px](screenshots/02-owner-finish-list-1000.png), [phone](screenshots/02-owner-finish-list-375.png). After "Save and come back later": [1000 px](screenshots/03-owner-saved-1000.png), [phone](screenshots/03-owner-saved-375.png).
3. Your three states: [owner's part open](screenshots/04-brad-owner-1000.png), [waiting for your review](screenshots/05-brad-review-1000.png), [ready to make documents](screenshots/06-brad-ready-1000.png). Phone versions end in `-375.png`.
4. The new protection questions with old answers beside them: [1000 px](screenshots/07-brad-earlier-answers-1000.png), and the old answer to a removed question: [1000 px](screenshots/08-brad-retired-answers-1000.png).

Look for:
- Wording on the owner's last page that would worry an owner or make them think they have done something wrong.
- A tick list item an owner would not recognise, or a kind of information a small business keeps that is missing.
- Whether "Waiting for your review" tells you clearly what you still need to do.

## Recommendation

Approve part 1, so part 2 can start: the setup plan refuses an unfinished form, uses the same permission check as the discovery report, drops its "Still to find out" lines and turns the new protection answers into settings. Main reason: the rule now works the same way everywhere it is shown. Trade-off: until part 2, the setup plan still reads the old protection answers, so a record answered only with the new questions shows "I don't know yet" on the plan's "What needs protecting" page.

**Question:** Is part 1 right as it stands, or do you want wording changes first?

## What approval permits

Approving permits using the completeness rule, the open-question screens and the four rewritten questions in the form, and starting part 2 as written in the change plan. It does not permit: client use, card rechecks, backup and export provider research, the training plan, workflow sequences, focus pages, the button, or the "What we found" tidy-up (you said later).

## Choices made while building

1. **New question names for the rewritten questions.** A typed answer cannot turn into a tick list in place, and trying would make every old saved record fail to open. So the three rewritten questions are new questions (`protection.kinds`, `protection.kinds_other`, `protection.backup_by`, `protection.signin_by`) and the old ones are retired, the same way the old one-service platform questions were.
2. **Links sent before this change still ask the protection questions.** A link that asked an old protection question now also asks its new one. Without this, an owner using an older link would silently lose those questions.
3. **"Which other part?" no longer shows as a gap when the whole business is chosen.** The form never showed it in that case, but the discovery report listed it. The report and the form now use the same "is it showing" rule.
4. **A workflow counts once it has a name and at least one task with a name.** The plan said "a name and at least one task"; a task with no name is not a walk-through.
5. **The counts update when answers are saved**, not as each key is pressed. Continue and Save answers both save, so moving to the next section refreshes it. The screen says so.
6. **Your screen counts the managed record.** When you open a shared response with the owner, you see the owner's count for that response instead. Your review always happens in the managed record, and the screen says so.
7. **Your open lists say "items", the owner's say "questions"**, because "walk through one piece of work" is not a question.
8. **Old answers are shown to you only**, not to the owner, as the plan said. Your "Review permitted returned answers" view still shows them too.
9. **The protection section's one-line description changed** to "Say which kinds of private information the business keeps, and who helps with backups and signing in." The old line mentioned "checks still needed", which the form no longer asks.
10. **The setup plan builder (`pack.py`) is unchanged.** It still reads the old protection answers and "plan last seen". It reads them safely: old records still build exactly as before. Part 2 switches it to the new answers.
11. **One older test count changed**: `test_first_corrections.py` walks every question that follows a choice. The new "What else needs keeping private?" adds 7 cases (147 to 154), all passing.

## Found while building, not changed

- "Which towns, regions or countries do you serve?" tells the owner "You can choose I don't know yet below", but owners have no such choice on typed questions (only you have the Answer status menu). An owner who does not know a typed answer can only leave it open. Suggested fix in part 2: remove that sentence from the hint. Tell me if you want it changed now instead.

## Checks

- Python tests, whole suite: 198 before, 221 after. The same 9 fail every time, all needing files this separate copy does not have (PDF fonts and picture add-ons, the logo file, a local blank database). No new failure.
- `test_completeness.py`: 23 new tests. They cover each part of the rule (blank, I don't know yet, Leave for later, conflict, Prefer not to answer, questions shown after a choice, follow-up, staff, permission and retired questions not counted), the two levels, an assigned view counting only its own questions, the server sending the list with the session, each save and shared-response updates, the four rewrites, old records keeping their answers with nothing guessed, older links gaining the new questions, and every saved sample record still opening.
- Browser, made-up record, at 375 px and 1000 px, in Chromium (Playwright) on this Mac: owner section counts, the last page list, clicking an open question put the cursor in that question, "Save and come back later", your three states, old answers beside the new questions. No sideways scrolling at either width. Notes: [BROWSER_NOTES.txt](screenshots/BROWSER_NOTES.txt). The Cursor browser could not be set to an exact width (its captures came out tiled), so Chromium was used instead.
- Read-through of the owner's last page as someone with no AI knowledge. One change made from it: "still counts as open" became "If you chose I don't know yet, that question still needs an answer. Brad can help you find it." This is a read-through, not a trial with an owner.

## Not checked

- The Node browser checks (`test_question_retention.cjs`, `test_save_feedback.cjs`, `browser_check.mjs`), for the same reasons as in step 1.
- A shared response in a browser. The server side is tested; the screen was checked on the managed record and on an owner link only.
- Printing, other browsers, a real phone, a screen reader, a real owner.

## Files

- `model.py`: `shown()`, `open_reason()` and `completeness()`; four questions rewritten, five retired.
- `server.py` and `collaboration.py`: the open list sent with the session, each save and shared-response updates; older links gain the new questions.
- `web/app.js` and `web/style.css`: section counts, the last page list, your three states, old answers beside new questions.
- `test_completeness.py` (new), `test_first_corrections.py` (one count).

Commits: b9612955 (item 1), fa3b5d87 (item 2), e6be6efc (item 3), and the commit holding this file, the screenshots and the last wording change.
