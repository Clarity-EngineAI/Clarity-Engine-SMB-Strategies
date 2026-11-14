# Staff skills check: strategy

CE-FORM-STAFFCHECK. 2 November 2026, Pacific/Auckland. Status: APPROVED as a strategy (see Approval record at the end). Topics, questions and setup checks re-cut Saturday 14 November 2026 under D-TRAINSCOPE-20261114 (task CE-TRAINSCOPE-DOCS-20261114; Brad confirmed these changes in chat, Saturday 14 November 2026). A strategy only. Nothing is built. Approving it does not approve building the check, sending anything to staff, hosting or email.

Follows Brad's brief of 30 October 2026, recorded in `00_Governance/Sessions/Prompts/2026-10-30-STAFF_SKILLS_CHECK_STRATEGY.md`. Feeds output 4 (and part of output 2) in the [outputs plan](../CE-FORM-PLATFORMS-MACWIN-20261030/OUTPUTS_PLAN.md).

## In plain words

Each staff member gets a short check on their phone, about 5 minutes. It shows what they already do well with AI and what they need to learn. The results make one group training list (things most people need) and a short plan for each person (the rest). The check uses the same platform card as the setup plan, so the questions match the AI service and plan the business uses.

## What problem it solves

Brad sees the same gaps again and again in real businesses:

- AI not set up: no account instructions, memory never looked at. (Clarity Engine setup now does this. The check only reports it to the setup plan.)
- No projects, so every job starts from scratch.
- Chats that run far too long, and a huge chat list nobody can search.
- Weak requests, and replies that are long and unhelpful.
- Ongoing work restarted every time, with no saved "where we got to" note.

Training everyone on everything wastes time. The check finds who needs what, so nobody sits through what they already know.

## How it links to the main form

1. The owner lists their people in the main form (the `people` list).
2. Each person on that list gets their own link to the check. The form already has a link for each assigned person (`collaboration.py`, "assigned link"). Whether the check can reuse it was not tested.
3. The person's answers are saved in the client's folder against their name on the `people` list.
4. The one button reads those answers, plus the platform card, and makes:
   - the group training list (in output 2, the training plan)
   - one focus page per person (output 4)
   - any setup problems the check found (added to output 1, the setup plan).

The check replaces the single question "How comfortable are you using AI?" proposed in the outputs plan. It gives better evidence than one self-rating.

## How the check works

- About 29 short questions. One question a screen, made for a phone.
- Three opening questions: which AI they use for work, whose account it is, and which computer they use.
- Then 5 setup checks (not scored), 2 questions for each of 9 topics (4 for privacy and the AI policy), and one last opt-in question.
- Two kinds of question:
  - **Look and check (setup checks).** "Open ChatGPT, go to Settings, then Personalization. Is anything written there?" This checks what is actually set up. Since D-TRAINSCOPE-20261114 these are never scored. They go to the setup plan only.
  - **What would you do.** A short everyday situation with 3 or 4 answers. People rate themselves too high, so this checks what they know without asking them to rate themselves.
- Every question has "I don't know". That answer is never wrong. It means "start here".
- Someone who answers "I don't use AI yet" to the first question skips the rest. Their plan starts at the beginning.

## Scoring

- Each answer scores 0, 1 or 2 points. "I don't know" and "I couldn't find it" score 0.
- Each topic gets one of three levels, not a single total:
  - **Start here:** under 40% of the topic's points.
  - **Getting there:** 40% to 79%.
  - **Solid:** 80% or more.
- The person sees their levels as "Solid on 5 of 9 topics". No percentages, no pass or fail.
- Some answers also flag a **setup problem**, separate from the person's skill. Examples: training on chats is on, or they use a personal account for work. These go to the setup plan, not the person's score. Every setup check uses this route.
- The cut points are a starting guess. Tune them after the first real business.

## The 9 topics and sample questions

Re-cut to the new topic list on Saturday 14 November 2026 (D-TRAINSCOPE-20261114). Topics follow the same safe order as the setup plan: protection first.

Words in [square brackets] come from the platform card. For ChatGPT, [AI] is "ChatGPT" and [instructions route] is "Settings, then Personalization". Words in {curly brackets} come from the business's own AI policy (template CE-AIPOLICY-20261106-b1e4): {policy contact} is `policy.contact_name`.

### Opening questions (not scored)

- Which AI do you use for work? ChatGPT / Claude / Copilot / Gemini / Something else / I don't use AI yet
- Whose account is it? The business pays for it / My own free account / My own paid account / I don't know
  - "My own" flags a setup problem: work chats sit outside the business's control.
- What computer do you use for work? Mac / Windows / I mostly use my phone / I don't know

### Setup checks (not scored)

These look at settings Clarity Engine owns. They are never scored and never count against the person. Every answer goes to the setup plan only, through the setup problem route under Scoring. Before setup, they show the starting point. After setup, they confirm setup reached this person.

- Look: open [AI], go to [data use route]. Is [training setting name] on or off?
  - Off / On (setup problem) / I couldn't find it (setup problem) / I don't know (setup problem)
- Look: open [AI], go to [instructions route]. Is anything written there?
  - Yes / It's empty (setup problem) / I couldn't find it (setup problem) / I don't know (setup problem)
- Look: open [AI]. Can you see the projects set up for your work?
  - Yes / I can see a projects area but no projects for my work (setup problem) / I can't see it (setup problem) / I don't know (setup problem)
- Look: open [AI], go to [memory route]. Is memory on?
  - On / Off (setup item: check it matches the setup plan) / I couldn't find it (setup problem) / I don't know (setup problem)
- Look: is [AI] on your work computer or phone, signed in to the work account?
  - Yes, the work account / Yes, but I'm not sure which account (setup problem) / No (setup item) / I don't know (setup problem)

### 1. Privacy and the AI policy

What goes in, what stays out, and what to do if something goes wrong. From the business's AI policy, sections 2, 3 and 6. No card feature: the privacy settings are set in setup.

- Which of these is fine to paste into your work AI?
  - A customer's bank details (0)
  - A newsletter draft with no names in it (2)
  - A note about a staff member's health (0)
  - I don't know (0)
- You want a colleague to see a useful chat. What's safest?
  - Send them a share link straight away (0)
  - Read it through first, then share it with just them, or copy the useful part (2)
  - Screenshot the whole chat to the team group chat (0)
  - I don't know (0)
- You're not sure if a customer's note is OK to put into the AI. What does our AI policy say?
  - Put it in. The work account is private (0)
  - Paste it into my own free account instead (0)
  - Leave it out and ask {policy contact} (2)
  - I don't know (0)
- You realise you pasted a customer's card number into the AI. What do you do first?
  - Delete the chat and say nothing (0)
  - Stop, don't share it any further, and tell {policy contact} the same day (2)
  - Wait and see if anything happens (0)
  - I don't know (0)

### 2. Your voice: test and refine it

Clarity Engine sets up each person's writing voice in setup. This topic checks they test it and make it better. How the voice learns from edits is set by the guided voice setup step, which is not planned yet. Recheck this wording when it is.

- Your AI drafts are always long and full of headings. What's the best fix?
  - Ask for shorter replies every time (1)
  - Edit the draft to how you'd send it, and let the voice learn from it (2)
  - Put up with it (0)
  - I don't know (0)
- How do you check the voice set up for you really sounds like you?
  - Trust it. It was set up for me (0)
  - Send the first draft to a customer and see (0)
  - Ask it to draft a reply you sent last week, and compare the two (2)
  - I don't know (0)

### 3. Working in projects

Using the projects Clarity Engine built in setup.

- You write the newsletter every month. Where should that work happen?
  - A new chat each month, starting from scratch (0)
  - One very long chat that I keep adding to (0)
  - In the Newsletter project, adding each finished issue as an example (2)
  - I don't know (0)
- A project produces something the whole business could use, like a good customer FAQ. What do you do?
  - Leave it in the chat (0)
  - Save it to the shared company folder so others can use it (2)
  - Ask the AI to remember it (0)
  - I don't know (0)

### 4. Memory habits

Memory is for you, not the business. Business facts live in files.

- Where should your current price list live?
  - In the AI's memory (0)
  - In our business system, with a copy added to the project when needed (2)
  - In a chat I can scroll back to (0)
  - I don't know (0)
- The AI says something about you that's wrong or out of date. What do you do?
  - Ignore it (0)
  - Correct it in that chat (1)
  - Open [memory route], find it, and fix or remove it (2)
  - I don't know (0)

### 5. Asking well

The old "Chat habits" and "Asking well" topics, merged. The lesson adds the standard commands table. No card feature.

- Which request will get the more useful reply?
  - "Write an email to a customer." (0)
  - "Write a short, friendly email to Sam, whose order is late. Say sorry, give Friday as the new date, and offer free delivery. Under 100 words." (2)
  - I don't know (0)
- The first reply isn't right. What next?
  - Ask the same thing again (0)
  - Say what to change, like "shorter and less formal" (2)
  - Give up and write it myself (0)
  - I don't know (0)

### 6. Ongoing work

Picking up a job across several days: plan first, watch the chat length, save a next-session note.

- You've used one chat all morning for lots of different things. Replies are getting muddled. Best move?
  - Keep going (0)
  - Start a new chat (1)
  - Ask for a short summary, then start a new chat with it (2)
  - I don't know (0)
- You're halfway through a big job and need to stop for the day. What helps most tomorrow?
  - Leave the chat open (0)
  - Ask the AI for a short "where we got to and what's next" note, and save it in the project (2)
  - Keep it in my head (0)
  - I don't know (0)

### 7. Repeat jobs: commands, skills and artifacts

Everyone learns these exist. Intermediate and advanced people learn to make them. Any menu name comes from the card.

- You write the same weekly report every Friday, with the same long request. Best move?
  - Type the request fresh each week (0)
  - Copy it from an old chat (1)
  - Save it as a repeat job (a command or skill) so it runs the same way each time (2)
  - I don't know (0)
- A workmate shares a saved command that writes quote follow-ups. Before you use it for customers, what do you do?
  - Use it straight away. It works for them (0)
  - Try it on one real quote and check the result (2)
  - I don't know (0)

### 8. Checking answers

- The AI gives you a price for a customer's quote. What do you do?
  - Send it (0)
  - Ask the AI if it's sure (0)
  - Check it against our price list before it goes out (2)
  - I don't know (0)
- "If the AI sounds confident, it's usually right."
  - Agree (0) / Disagree (2) / I don't know (0)

### 9. Using files and apps safely

Card: `files`, `desktop_app`, `phone_app`, for menu names only. App connections are made in setup.

- You need a summary of a 20-page supplier contract. Best way?
  - Retype the important bits (0)
  - Attach the file (1)
  - Check the owner is fine with this file going in, then attach it (2)
  - I don't know (0)
- Your AI is connected to your work email. You ask it to answer a customer. What should happen?
  - It sends the reply for me (0)
  - It writes a draft, and I read and fix it before I send it (2)
  - I don't know (0)

### Last question (opt in)

- Happy to help workmates with things you're already good at? Yes / Not right now

## Group training or one to one

- **Privacy is always in the group session** when anyone is below Solid on it. Protection comes first, and it is short.
- Any other topic goes to the group session when **half or more** of the people who did the check are below Solid on it.
- Group sessions only apply when **5 or more** people did the check. Below that, every topic goes into each person's own plan.
- Each person's plan holds their 2 or 3 weakest topics that are **not** already in the group session, in the safe topic order above.
- People who are Solid on a group topic can skip that part.
- People who said yes to helping, and are Solid on a topic, are listed to the owner as possible helpers for that topic. Nobody is named as a helper without saying yes.
- **Retest after about 6 weeks** with the same questions. Each person sees their before and after. The owner sees the group summary change.
- The 50% and 5-person settings sit in one place and can be changed per business.

## Privacy

A person's skill level is personal information. The check tells them, in one line on the first screen, why it is asked and who sees what. That line is required, not optional.

Recommended:

- **The person** sees their own levels and their own plan.
- **The owner** sees:
  - the group summary: how many people are at each level on each topic, no names
  - the group training list
  - each person's focus topics, so they can give them time to learn
  - setup problems by name, because the owner has to fix the account (the first screen says this)
- **The owner does not see** anyone's answers or levels, and people are never compared or ranked.
- **Clarity Engine** (the person building the plans) sees the full answers, only to build the plans.
- Answers stay in that client's folder. They never go into reusable master material.

## How tailoring uses the platform cards

- **Setup checks** fill their menu route from the card's steps. So do the few scored questions that name a menu (for example [memory route]). One question bank serves every AI. Adding a new AI means adding a card, not new questions.
- If a feature is **Not on this plan**, its setup check is skipped and the setup plan says "not on your plan". Setup checks never score, so nothing scores as weak.
- If a feature is **Not checked**, or the card has no steps for it, its setup check is skipped and the setup plan says "after we check your plan". A scored question that names a menu falls back to plain words with no menu name.
- The training plan lessons use the card's steps for that plan and computer, the same way the setup plan does.
- **An AI with no card** (Copilot, Gemini, others today): the setup checks are skipped and only the "what would you do" questions run. The owner's summary says a card is needed before look questions and tailored lessons.
- **A person using a different AI from the business**: flagged as a setup problem, then treated as above.

Card coverage when this strategy was written (2 November 2026). The cards have moved on since: ChatGPT is now 1.8 and Claude 0.7. Recheck before building:

- ChatGPT 1.1: every feature has steps. All plans Available, except a few Not checked on Go and Enterprise.
- Claude 0.2: only account instructions, projects and the desktop app have steps. Memory, files, training on chats, sharing and the phone app have none. Every plan state except the desktop app is Not checked. So a Claude business today gets mostly "what would you do" questions.

## Template, plug and play

- One question bank file, with [card] slots in place of menu names.
- One settings file: the cut points, 50%, 5 people, 6 weeks.
- Per client, Brad's only job is to check the owner's `people` list and send the links.
- Results, plans and the retest come from the same files with no extra writing.

## Open decisions for Brad

Recommended path first in each.

1. **Who sees what.** Recommended: as set out under Privacy. Owner gets the summary, focus topics and named setup problems, never answers or scores. Con: an owner who wants scores will push back; the answer is that honest answers depend on it.
2. **Replace the comfort question in the outputs plan with this check.** Recommended: yes. Con: output 4 now waits on the check being built.
3. **Group rule settings.** Recommended: half or more, 5 or more people, privacy always in the group. Con: the numbers are a guess until a real business tries it.
4. **Sending the links and hosting.** Not decided here. Recommended: build the check inside the existing form, so it goes wherever the form goes once hosting is decided. Until then it can only be done on a device at the setup visit, which is not the 5-minutes-on-your-phone experience Brad wants.
5. **How long answers are kept.** Recommended: for the support period, then deleted, with the owner told at the start. Needs Brad's call on the period.

## Open items, not decisions

- **Chat list on the cards.** The chat search question was dropped when Chat habits merged into Asking well (D-TRAINSCOPE-20261114), so the check no longer needs a `chat_list` card feature. A lesson that names the chat search menu still would.
- **Claude card gaps** above. Tailoring for Claude stays thin until those are filled.
- **Link to the `people` list.** The existing assigned link was found, not tested for this use.

## Not done or not checked

- No question was tried with a real staff member. The wording was read, not tested.
- The scoring cut points and group rule are untested guesses.
- Look-and-check answers are what the person says they see. Nothing checks the account itself.
- No hosting, email, building or sending was looked at beyond naming it as a decision.

## Approval record

D-STAFFCHECK-20261102. 2 November 2026, Pacific/Auckland. Brad Friis, in chat: "Confirm path", in answer to "Confirm the recommended path for the staff check?"

Approved, as recommended:

1. Who sees what: as set out under Privacy.
2. The check replaces the comfort question in output 4 of the outputs plan.
3. Group rule: half or more, 5 or more people, privacy always in the group.
4. Build the check inside the existing form. Hosting and sending stay undecided.
5. Answers kept for the support period, then deleted, with the owner told at the start. The exact period is set per client in the support agreement.

**Amended** Saturday 14 November 2026 under D-TRAINSCOPE-20261114: the 9 topics re-cut to the new list, Look questions turned into setup checks (not scored, sent to the setup plan only), the voice best answer rewritten, and 2 AI policy questions added. The group rule, privacy rules and who sees what are unchanged. The new questions were read, not tested with staff.

Scope: the strategy only. Still waits for its own approval: the outputs plan as a whole, building the check, the full question bank, sending to staff, hosting, email and any client use.
