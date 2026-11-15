# Week 1 mock visit notes

In plain words: I ran the rating card and the policy page on a made-up client and ten made-up tasks. The ratings mostly worked. Eight places in the wording tripped, and five of them are real fixes.

Status: 15 November 2026. Paper test only. Made-up client, no real owner, not timed. Nothing in the two drafts has been changed.

Files tested: [CE_WEEK1_RATING_CARD_DRAFT.md](CE_WEEK1_RATING_CARD_DRAFT.md), [CE_WEEK1_POLICY_QUESTIONS_DRAFT.md](CE_WEEK1_POLICY_QUESTIONS_DRAFT.md).

## The made-up client

Kauri Ridge Electrical. Six staff. Owner "Dave". An office manager "Sam" does quotes, email and invoices. They use ServiceM8 for jobs and Xero for invoices. Work account on the setup plan: "Claude Team".

## Ten tasks, rated in card order (first yes wins)

| # | Task, in Dave's words | Checker | Rating | Why |
|---|---|---|---|---|
| T1 | Pricing a switchboard upgrade | none | Keep it human | Q1: a price. |
| T2 | Writing up a variation after extra work | Dave | Fit with checks | Template's own example. Price and sign-off stay with a person. |
| T3 | Working out why a circuit keeps tripping | none | Keep it human | Q1: judgement on site. |
| T4 | Texting the customer "job finished" | none | Use your software | Q2: ServiceM8 sends this with a setting. |
| T5 | Drafting a safety plan (SWMS) for a job | Dave | Keep it human | Q1, by the "more careful" rule. See trip 4. |
| B1 | Replying to routine booking emails | Sam | Fit with checks | Q3: dates and promises. |
| B2 | Chasing overdue invoices | none | Use your software | Q2: Xero sends reminders. |
| B3 | Writing a job ad | Dave | Fit with checks | Q3: pay and hours are relied on. |
| B4 | Comparing supplier price lists | none | Keep it human | Q1: supplier prices came up in policy Q6 as "would hurt if it got out". |
| B5 | Weekly social post about a finished job | Sam | Good fit | Nothing relied on. See trip 7. |

Choosing the three: only four tasks are eligible (T2, B1, B3, B5). Pick B1 (often, Sam checks), T2 (Dave checks), B5 (quick). B3 waits because a job ad is rare.

What this shows: the tradie side was one eligible task out of five. The office side was three out of five. A client who mostly does site work may have a thin list. This is one made-up sample, not a pattern.

## Where the wording trips

Real fixes first.

1. **Blank checker clashes with Keep it human.** The card says to stop and leave the task out if "Who checks it" is blank ([card line 17](CE_WEEK1_RATING_CARD_DRAFT.md#L17)). T1, T3, T4, B2 and B4 have no checker by design, because AI stays out. Read literally, they get dropped before they are rated. Then there is nothing to say aloud (card line 46) and nothing to feed policy question 8. Fix: say the blank-checker rule applies only to Fit with checks and Good fit.
2. **Task counts disagree.** Policy question 5 collects "three to five" tasks and says "do not add new ones" ([policy line 15](CE_WEEK1_POLICY_QUESTIONS_DRAFT.md#L15)). The card says rate "five to eight" ([card line 43](CE_WEEK1_RATING_CARD_DRAFT.md#L43)). If the setup plan names three tasks, there is nothing to choose between. Fix: question 5 collects the long list. The card then cuts it to three.
3. **Questions 5, 7 and 8 repeat the card.** Question 7 asks "who reads the AI's work" for each task. That is the card's "Who checks it". Question 8 ("what should never be done") is the Keep it human pile. Dave would be asked the same thing twice. Fix: run the card between questions 5 and 7, then copy its answers across. Also point question 8's "if missing" line at the card, not a workflow map the lean offer does not make ([policy line 36](CE_WEEK1_POLICY_QUESTIONS_DRAFT.md#L36) already flags this).
4. **Card question 1 does not say where safety paperwork falls.** For T5 (a safety plan), "a judgement on site" fits, but Dave would want it drafted and checked. The "more careful" rule gave Keep it human, which could cost goodwill. A tradie will often raise safety documents, so the card needs a one-line call on them. That call is Brad's.
5. **"First yes wins" and "use the more careful one" overlap.** T2 (variation note) hits question 1 first because it holds a price. Taken literally it is Keep it human. The template says Fit with checks ([card line 53](CE_WEEK1_RATING_CARD_DRAFT.md#L53)). The card needs one sentence: question 1 is about who decides the price, not who types it.

Smaller ones.

6. **Policy question 2 is vague.** "Who decides what happens if something goes wrong?" Dave could mean a job going wrong, or an AI slip. Add "with AI". Question 3 then overlaps it, and both got "Dave".
7. **No prompt for customer privacy.** B5 rated Good fit, but a post may show a customer's house, name or number plate. The card never asks. This is also true of T4 and B1 if the AI sees customer details.
8. **Card question 2 is a guess.** "Could it with a setting" needs Brad to know ServiceM8 and Xero well. For a tool he does not know, he cannot answer on the spot. Say "I'll check" and rate it Fit with checks for now.

Policy question 4 ("Which AI accounts did we set up") has a "Stop" if none exist ([policy line 14](CE_WEEK1_POLICY_QUESTIONS_DRAFT.md#L14)). The drafts do not say if accounts exist before the visit. Not tested here, so the order is unknown.

## Not tested

- Real timing. Ten tasks in a half-day was not timed.
- A real owner's reactions, or whether they use the words "checker" or "rating".
- Whether the four ratings feel fair to a real client.

## Your part

Decide the safety paperwork call (trip 4). The other seven are edits I can make.

---

# Round 2: re-run on the edited drafts

In plain words: the five real fixes from round 1 hold. The safety call, the blank checker and the task counts now work. I found five new places where the wording trips, and two of them are real.

Status: 15 November 2026. Paper test only. Same made-up client (Kauri Ridge Electrical), same ten tasks. Drafts tested are the edited ones from commit 886762c0. Nothing in the drafts has been changed in this round.

## Ratings after the edits

| # | Task | Checker | Rating now | Changed from round 1? |
|---|---|---|---|---|
| T1 | Pricing a switchboard upgrade | none | Keep it human | No. Now fine with no checker. |
| T2 | Variation note | Dave | Fit with checks | No. The price line (card line 24) fixes the old clash. |
| T3 | Why a circuit keeps tripping | none | Keep it human | No. |
| T4 | Texting "job finished" | none | Use your software | No, if Brad knows ServiceM8. See trip 5. |
| T5 | Safety plan (SWMS) | Dave | Fit with checks | Yes. Was Keep it human. Card line 25 now sets this. |
| B1 | Routine booking emails | Sam | Fit with checks | No, but see trip 1. |
| B2 | Chasing overdue invoices | none | Use your software | No, if Brad knows Xero. See trip 5. |
| B3 | Job ad | Dave | Fit with checks | No. |
| B4 | Supplier price lists | none | Keep it human | No. Depends on policy question 6. See trip 2. |
| B5 | Weekly social post | Sam | Fit with checks | Yes. Was Good fit. The customer details box now applies. See trip 3. |

Count: 3 Keep it human, 2 Use your software, 5 Fit with checks, 0 Good fit. Five of ten are eligible (T2, T5, B1, B3, B5), up from four. The three to choose are still B1, T2, B5.

Round 1 fixes that now hold: blank checker (trip 1), task counts (trip 2), card between questions 5 and 7 (trip 3), safety paperwork (trip 4), price versus typing (trip 5), customer privacy (trip 7), "I'll check" for unknown software (trip 8), "with AI" in policy question 2 (trip 6).

## New wording trips

Real fixes.

1. **Promises have the same clash prices had.** Card question 1 says "a promise to a customer" is a Keep it human step ([card line 22](CE_WEEK1_RATING_CARD_DRAFT.md#L22)). Question 3 says AI may draft facts, prices, dates or promises, with a checker ([card line 29](CE_WEEK1_RATING_CARD_DRAFT.md#L29)). Question 1 is asked first. So B1 (booking emails, which confirm dates) can be read as Keep it human, and question 3 never gets to "promises". The price bullet (line 24) fixes this for prices only. Fix: say the same for promises. If a person decides the date or promise and AI only writes it up, question 1 is not a yes.
2. **Card question 1 depends on policy question 6, and the order does not say so.** B4 is Keep it human only because supplier prices came up in question 6 ("would hurt if it got out"). The policy page says to run the card between questions 5 and 7 ([policy line 9](CE_WEEK1_POLICY_QUESTIONS_DRAFT.md#L9)). Question 6 sits in that gap. Run before question 6, B4 has nothing to hold it back and drifts to Fit with checks. Fix: run the card after question 6, so between 6 and 7.

Smaller ones.

3. **Customer details asks what the AI sees, not what the post shows.** The box reads "will the AI see a customer's name, address, phone, photo or number plate" ([card line 15](CE_WEEK1_RATING_CARD_DRAFT.md#L15)). For B5, the AI may only write the words, while the photo goes straight on the page. Dave says "no", and the house or number plate goes public unchecked. Add "or will it be shown in what we publish".
4. **Fewer than three eligible tasks has no rule.** The card says pick three from Good fit and Fit with checks ([card line 48](CE_WEEK1_RATING_CARD_DRAFT.md#L48)). It does not say what to do with two, one or none. Round 1 warned a site-work client may have a thin list. Not hit here, because five were eligible. Also, policy question 5's fallback is "use the tasks agreed in the setup plan" ([policy line 17](CE_WEEK1_POLICY_QUESTIONS_DRAFT.md#L17)). If that is three tasks, there is nothing to cut. Fix: say that two is fine, one is fine, and none means the visit ends with the policy only. That call is Brad's.
5. **"I'll check" can quietly drop a task.** If Brad does not know Xero or ServiceM8, card line 28 rates it Fit with checks. T4 and B2 have no checker, so line 18 says leave them out. They are then never confirmed as Use your software, and the kind line about it ([card line 50](CE_WEEK1_RATING_CARD_DRAFT.md#L50)) is never said. Fix: for an "I'll check" task with no checker, write "check later" and keep it on the list, out of the three.

Also noticed, not worth a fix on its own.

- Ten tasks went past "five to eight" (card line 47). The card does not say what to do. Dave's list is made up, so this is only a note.
- Policy question 7 says "for each task". It does not say whether that means the three chosen or every eligible task. B3 and T5 were eligible and not chosen.
- Policy question 3 ("who should people ask before trying something new") has no "with AI". Dave's likely answer is the same as question 2, so it may feel asked twice.

## Not tested

- Real timing. Ten tasks in a half-day was not timed.
- A real owner's reactions, or whether they use the words "checker" or "rating".
- Whether the five Fit with checks ratings feel fair to a real client, or whether too many ratings landing there makes the card feel blunt.
- Policy question 4 ("Which AI accounts did we set up"): the drafts still do not say if accounts exist before the visit.

## Your part

Decide trip 4 (what to do with fewer than three eligible tasks). The other four are edits I can make.

---

# Round 3: re-run after the round 2 edits and the rename

In plain words: the round 2 fixes hold and the ratings are the same as round 2. The rename to "Human in the loop" creates one real new trip, and the pricing task is unclear in one place.

Status: 15 November 2026. Paper test only. Same made-up client (Kauri Ridge Electrical), same ten tasks. Drafts tested are the edited ones from commit d47706a8, with "Keep it human" renamed to "Human in the loop" in the two drafts. Rounds 1 and 2 above use the old name. Nothing in the drafts has been changed in this round.

## Ratings now

| # | Task | Checker | Rating | Changed from round 2? |
|---|---|---|---|---|
| T1 | Pricing a switchboard upgrade | none | Human in the loop | No, but see trip 1. |
| T2 | Variation note | Dave | Fit with checks | No. |
| T3 | Why a circuit keeps tripping | none | Human in the loop | No. |
| T4 | Texting "job finished" | none | Use your software, or "check later" | No. "Check later" now keeps it on the list. |
| T5 | Safety plan (SWMS) | Dave | Fit with checks | No. |
| B1 | Routine booking emails | Sam | Fit with checks | No. The promise line (card line 25) fixes the old clash. |
| B2 | Chasing overdue invoices | none | Use your software, or "check later" | No. Same as T4. |
| B3 | Job ad | Dave | Fit with checks | No. |
| B4 | Supplier price lists | none | Human in the loop | No. Now safe, because the card runs after policy question 6. |
| B5 | Weekly social post | Sam | Fit with checks | No. The published-details wording catches the photo. |

Count: 3 Human in the loop, 2 Use your software, 5 Fit with checks, 0 Good fit. Same as round 2. Eligible: T2, T5, B1, B3, B5. The three to choose are still B1, T2, B5.

Round 2 fixes that now hold: promises (trip 1), card after question 6 (trip 2), published details (trip 3), fewer than three tasks (trip 4), "check later" (trip 5).

## New wording trips

Real fixes.

1. **The new name says the opposite of what the rating means.** "Human in the loop" usually means AI does the work and a person checks it. That is Fit with checks. This rating means AI stays out ([card line 23](CE_WEEK1_RATING_CARD_DRAFT.md#L23)). Said aloud to Dave, B1 (AI drafts, Sam checks) sounds like "human in the loop", and T1 (AI stays out) sounds the same. Policy question 8 asks what should "never be done with AI" and copies from this pile ([policy line 20](CE_WEEK1_POLICY_QUESTIONS_DRAFT.md#L20)). A label that reads as "AI is involved" sits under a question about what AI never does. Also, the card quotes the workflow map template, which still says "Keep it human" ([template line 41](../09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/WORKFLOW_MAP_TEMPLATE_v0.1_Review.md#L41)). The old name is also on the website mockups and the strategy, so the card and those documents no longer match. Fix: a name that says AI stays out, such as "Human only". Or keep the new name and add "AI stays out" every time it is said aloud.
2. **"Pricing a switchboard upgrade" can land in two ratings.** The price line says a person who sets the price and signs it off, with AI only writing it up, is not Human in the loop ([card line 24](CE_WEEK1_RATING_CARD_DRAFT.md#L24)). T1, as Dave words it, could mean working out the number (AI stays out) or writing up the quote after Dave sets the number (Fit with checks). Same task, two ratings, depending on a word. Fix: when a task has a price in it, ask "who works out the number?" If AI would, rate it Human in the loop. If only the write-up, split it into its own task.

Smaller one.

3. **The safety line does not say whether question 2 still applies.** Card line 26 says rate safety paperwork Fit with checks. It does not say if software that already does the step (a ServiceM8 safety form) can still make it Use your software. Same rating for T5 either way, so no effect here.

Still open from round 2: policy question 7 says "for each task" without saying the three chosen or all eligible. Ten tasks went past "five to eight". Policy question 3 has no "with AI".

## Not tested

- Real timing. Ten tasks in a half-day was not timed.
- A real owner's reactions, or whether they use the words "checker" or "rating". The new name makes this one more important to test.
- Whether five Fit with checks ratings feel fair to a real client.
- Policy question 4: the drafts still do not say if accounts exist before the visit.

## Your part

Confirm the recommended path for trip 1: rename to "Human only". The con is that you chose "Human in the loop" on purpose, and it fits if you plan to use it more widely, since that phrase is common in AI talk. I can make the trip 2 edit once you say so.

## Round 3 follow-up

Brad confirmed "Human only" (15 November 2026). Trip 1 is fixed by the rename in the two drafts, and trip 2 by a new price bullet ([card line 25](CE_WEEK1_RATING_CARD_DRAFT.md#L25)). Not re-run. The workflow map template, the website mockups and the strategy still say "Keep it human", so the card no longer matches them.
