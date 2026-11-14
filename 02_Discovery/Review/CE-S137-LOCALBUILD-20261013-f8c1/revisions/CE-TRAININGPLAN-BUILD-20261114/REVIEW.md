# Owner training plan, version 1: build review

Saturday 14 November 2026. Task CE-TRAININGPLAN-BUILD-20261114. Writer: Claude. Status: Approved by Brad, Saturday 14 November 2026 (D-TRAININGPLAN-V1-20261114), task CE-TRAININGPLAN-CONFIRM-20261114. Previously: Review. Authorised by Brad's confirm in chat on 14 November 2026, after the teaching requirements were approved (D-TEACHREQ-20261114). Demo only. No client used, no account changed, nothing sent.

**Done:** the owner training plan builder works. It makes a training plan from a finished form, the platform card and nine lesson packs, plus a starter for people who have never used AI. Three demo samples are built.
**Next:** Brad reads the samples and confirms or sends back the plan. A client cannot use it yet (see "Not safe to build on").
**Decision needed:** one, at the end.

## In plain words

The builder reads the same finished form and card as the setup plan. It prints the lessons that are ready for that business and leaves out the rest, each with one line saying what it waits on. A lesson never prints a menu name of its own. The only menu names come from the card.

## What was built

- [training.py](../../training.py): the builder. Same gates as the setup plan: finished form, permission given, one card per AI service, another client's name stops the build.
- [training_lessons.py](../../training_lessons.py): the packs. Nine topics in the safe order, plus the starter.
- [test_training.py](../../test_training.py): 30 tests, all passing on the run for this review.
- [samples/](samples/): three demo plans. CE-DEMO-01 ChatGPT Business, everything Checked. CE-DEMO-02 ChatGPT Plus, never used AI, only the work account Checked. CE-DEMO-03 Claude Team, policy not signed.

## How a lesson gets left out

| Reason | Printed line | Rule |
|---|---|---|
| No signed AI policy | "after your AI policy is signed" | Leave-out rule in the teaching requirements. No default list is ever printed. |
| A setup step is not Checked | "after your projects are set up and checked" (and the same for voice, memory, apps, work account) | Check 21 |
| Card says Not on this plan | "left out, because the Business plan does not include Files" | Check 7 |
| Card says Not checked, or has no steps for a line the lesson needs | "after we check your plan" | Check 7 |

## The 21 checks, marked on the filled Lesson 1 (CE-DEMO-01)

"Test" means a named test in test_training.py fails if the check fails, and it runs on every lesson. "Read" means I read it and no test can judge it.

| Checks | How marked |
|---|---|
| 1, 4, 5, 10, 11, 13, 15, 16, 17, 18, 19, 20 | Test: `test_a_filled_lesson_has_every_part_in_order`, `test_every_pack_has_the_parts_the_checks_ask_for`. Check 4 is tested only as "no semicolons in a Do this line" and "five lines or fewer", so it is half-tested. |
| 2 | Test: `test_look_back_asks_the_lesson_before_it_with_the_answer` and the "First lesson" line. |
| 6 | Test: `test_no_screen_word_outside_a_card_line` and `test_card_lines_are_the_card_word_for_word`. The word list is mine and short. |
| 7 | Test: the four card-state tests. The real cards have no feature marked Not on this plan, so those tests use a card changed inside a temporary folder. |
| 12 | Test: `test_policy_lines_come_from_the_form_and_the_policy_with_your_business_marks`. The "I don't know" case cannot arise, because the form is incomplete if that answer is given. |
| 21 | Test: `test_nothing_that_relies_on_a_setup_step_prints_until_that_step_is_checked`. |
| 3, 8, 9, 14 | Read only. One habit per lesson, every technical word explained, no pictures, nothing asked that was not shown. |

Lesson 1 in the sample matches the approved worked lesson in wording, with three layout differences: the ready lines are a labelled block above Do this, the policy list comes from the builder, and the stuck path text is the same in every lesson.

## Not safe to build on, and not tested

1. **Nothing reads the change record.** Which setup steps are Checked, and whether the policy is signed, come from a small file by hand: `training_inputs.json` in the client folder. No file means nothing is Checked and no policy is signed, so every lesson is left out. The setup steps plan (still Review) has no builder yet, so there is nothing to read automatically. I chose the names `work_account`, `voice`, `projects`, `memory` and `apps`.
2. **The policy wording is the template v0.1**, not the business's signed copy, and the template is not cleared for a paying client. Compare the list with the signed policy before client use.
3. **Lessons 2 to 9 and the starter were written this session.** Only Lesson 1 matches an approved worked lesson. No beginner read any of them.
4. **Product claims are not checked against the providers:** that a long chat can lose track of early messages (lesson 6), and that some tools can save a request or build an artifact (lesson 7). Lesson 7 says "ask at your next check-in" and names no feature.
5. **The commands table** the replan puts in "Asking well" is not written. No document defines it.
6. **Claude has no card steps for memory or files**, so those two lessons are left out for Claude clients ("after we check your plan").
7. **The voice lesson depends on the voice setup**, which is not built. Whether email drafts can be saved as drafts is still not confirmed (setup steps plan).
8. **Browser:** I opened the Lesson 1 page of CE-DEMO-01 in Chrome and saved a typed box once. Other lessons, printing and phone width were not viewed.
9. **Training icon:** the page uses the setup icon. No training icon exists in the kit.
10. **Overdue card:** the builder warns, as the setup plan does. The stronger "refuse" rule in the training system strategy (phase 4) is not built.
11. **Wider test suite:** the full suite ran 258 tests with 2 failures and 5 errors, in test_opening, test_outputs, test_solo_owner, test_download_permissions and test_four_corrections. None touch the new files and I changed no tracked file. I did not investigate them.

## Decision for Brad

**Recommended path: confirm this review as the owner training plan version 1, with `training_inputs.json` as the hand-kept way to say a setup step is Checked until the setup builder records it.**
- Why: it keeps check 21 mechanical today, and a missing file safely leaves every lesson out.
- Con: someone has to keep the file right by hand. A wrong entry would print a lesson before its setup step is done.
- Lost: wait for the setup builder first. It is cleaner but blocks all training samples for weeks.

## What confirming permits and what still waits

Permits: treating this builder as version 1, and a next session that reads the nine lessons and tidies them.
Still waits: client use, the staff check, group lists, focus pages, the setup builder changes, the button.
