# Training plan redesign: design brief

In plain words: each lesson becomes a short page that shows one step at a time, with background tucked into a "Read this before you begin" section the person can open.

Status: For Brad's review, 15 November 2026. Nothing is built yet. Evidence: [RESEARCH_NOTE.md](RESEARCH_NOTE.md) (numbers in brackets below point to its sections).
Replaces the lesson order in D-TEACHREQ-20261114, on Brad's decision of 15 November 2026.

## The lesson, top to bottom

```
Lesson 1
How to use AI and meet the privacy rules in our AI policy
After this lesson you can get a draft from ChatGPT without putting anything
private into it.

[+] Read this before you begin                     (closed)

See a finished example
  Before: "Write to John Smith at 12 Rose Street ... his card payment failed."
  After:  "Write a short, friendly payment reminder to a customer whose payment
           did not go through. Under 80 words. Keep it a draft."
  The After version has no name, address or card details. You read the
  draft and send it yourself.

What stays out of the AI (your AI policy, section 3)
  - ...  (the business's own list)

[-] Step 1 of 4: Send a ready prompt               (open)
      payment-reminder-email   [prompt text in a copy box]
      running-late-text        [prompt text in a copy box]
      1. Open a new chat in your work account.
      2. Copy one prompt from the box above.
      3. Paste it into the chat.
      4. Send it.
      Check: You see a short draft. Your prompt has no name, address,
             phone number or money detail.
      Not right? Copy the prompt again exactly and send it in a new chat.

[+] Step 2 of 4: Change one detail to fit a real job      (closed)
[+] Step 3 of 4: Fill in the blanks                        (closed)
[+] Step 4 of 4: Write your own                            (closed)
[+] Stuck? What to do                                      (closed)

Finish the lesson
  Question for your next check-in: name three things your AI policy keeps
  out of the AI.
  Step you reached: 1 2 3 4     [ ] Done   [ ] Stuck
  What happened: [box]
```

## Each decision and the finding behind it

1. **Goal first, one line, with the why.** Adults want to know why (1). Objectives come before instruction (3). The aim goes at the start of each chunk (9).
2. **"Read this before you begin" is one closed section** at the top. It holds: what you need open (work account, your AI policy), a one-line recap of last lesson with its answer, "Done this before? Go to step 3", and the help page link. Hiding background helps beginners focus (6). Recall stays, but small (3).
3. **"Words in this lesson" box is dropped.** Each new word is explained in brackets where it first appears. Pretraining helps (4), and putting the word next to its use cuts a separate box (4, weeding).
4. **Finished example stays visible, before any doing, and is short:** Before, After, one line. Show before do (2). No "skip this" label; the skip moves into the section above.
5. **"What stays out" list shows in lesson 1 only,** straight after the example. It is the subject of that lesson. Other lessons point back to it.
6. **"Where you start: step 1" is dropped.** Everyone starts at step 1; the line added nothing (4, coherence).
7. **Steps show one at a time.** Step 1 is open. Steps 2 to 4 are closed, each with a heading that says the task. The person opens the next one when ready. Learner-paced segments (4). Clear headings so hidden content is still findable (6, 9).
8. **Step format.** Heading "Step N of 4: verb + task". Ready prompts sit inside the step that uses them. Numbered actions, one action each, verb first, place before action, five or fewer (7, 9). Words per action: 12 or fewer (our rule).
9. **Ready prompts are named commands,** like `payment-reminder-email`, each in a copy box. The name says what it is for, so the old "what it is for" line goes. This shows the habit of naming repeat jobs. No "NZ English" inside any prompt.
10. **Check and If not.** Every step ends with "Check:" (what you will see, one or two lines) and "Not right?" (one fix). Error recognition and recovery (5).
11. **Stuck path is one closed section** after step 4, three numbered lines. Optional practice is dropped (4, coherence).
12. **Finish block is visible:** one recall question, step reached, Done and Stuck ticks, notes box. The "done once" and "can do it alone" explanation moves to the start page, said once.
13. **Drafts only.** Every writing example ends with the person reading and sending the draft. No sending email from the AI apps.

## The start page

- Business name, then one line: "This plan teaches you to use ChatGPT at work, one short lesson at a time."
- "Your lessons": numbered list.
- "How it works": three steps. Do one lesson at a time. Do its steps in order; move on when the check works. At the end, tick Done or Stuck and write what happened.
- **The form answer.** It comes from form question `ai.help`, "What would you like help understanding?" ([model.py:42](../../model.py#L42)). The demo answer is a copy of the form's own hint text. Recommended: keep it as one plain line under the lesson list, in quote marks, never as a heading: You asked in your form: "How to keep customer details out of it." We will go over it at your first check-in. Why: it shows the plan listened (1). Risk: the form hint may be steering people to give that exact answer; worth a look in a later form session.
- "Read this before you begin", closed: where notes save, private windows, no deadline, what done once and can do it alone mean, setup still in progress, and AI services not in this plan.

## Limits per screen (our rules, inside the research)

- Before step 1, a lesson shows 90 words or fewer of visible text.
- A step shows five actions or fewer, one check, one fix.
- White space between every block (9).

## Rules that do not change

Policy signed, R-17 template gate, held lines until "shared place" is Checked, menu names only from the platform card, lessons left out until setup is Checked. Colours and fonts come from the existing page style built on `01_Brand_System/Current/`; the brief adds no new colour.

## Risks to test in the prototype

- Closed sections may not print. The build adds a rule that opens them all for printing, and tests it in Chrome and Safari.
- A beginner may not open a closed step. The heading wording is the only cue. Brad's review checks this; no beginner has tried it.
- Teaching checks 2, 10, 11, 16, 19 and 20 change. The rewrite of `TEACHING_REQUIREMENTS.md` and the tests waits for prototype approval.
