# Learning path specimen: ladder, assembly and currency

Saturday 14 November 2026, 11:46 AM NZDT. Updated Saturday 14 November 2026, 12:51 PM NZDT. Task CE-LEARNAPPROACH-20261114 / CE-TRAININGSYSTEM-20261114. Writer: Claude (Cursor). Status: Review specimen only. Demo content. No client used. Seeing this does not approve building, teaching requirements or client use.

**Done:** path in five lines; one breadcrumb lesson; one made-up focus-page assembly (Sam); how a card change keeps lessons current.
**Next:** Brad looks at the training-system strategy and this specimen.
**Decision needed:** confirm the training-system strategy (see `../CE-TRAININGSYSTEM-20261114/TRAINING_SYSTEM_STRATEGY.md`).

## The path in five lines

1. Big questionnaire with you and the owner (form).
2. Staff skills check on their phone (form, not a chatbot quiz).
3. Personal focus from **topic packs** (not a hand-written course); one private learning project each; one shared "Approved workflows" project for the team.
4. Lessons use a ladder: copy and paste → choose and edit → fill a skeleton → write their own. Solid topics are skipped.
5. You watch progress in Clarity Engine records (and product usage screens on team plans), not by reading chats.

## How currency works (when the vendor changes a menu)

```
Vendor changes UI
       |
       v
Card recheck (help pages) --> bump card version, set recheck_by
       |
       v
Impact list: which topic packs use that feature
       |
       +--> rebuild review samples
       +--> refuse NEW client training docs if card past recheck_by
       +--> rebuild a client's plan when you next issue it (old stamp stays as history)
```

Lesson packs keep the teaching shape. Menu names fill from the card at build time. You do not rewrite nine packs every time OpenAI renames a setting.

## Assembly example: Sam (made up)

Sam did the staff check. Demo only. No real person.

| Topic | Level | What the assembler does |
|---|---|---|
| Privacy | Start here | Put on Sam's focus page; start at ladder step 1 |
| Account instructions | Getting there | Put on focus page; start at ladder step 2 |
| Projects | Solid | Skip for Sam |
| Memory | Solid | Skip for Sam |
| Chat habits | Getting there | Third focus topic (weakest remaining), or group list if half the team is below Solid |
| Asking well | Solid | Skip |
| Ongoing work | Solid | Skip |
| Checking answers | Start here | If group session covers it, Sam still attends; else on focus page after the top two or three |
| Files and apps | Solid | Skip |

### Sketch of Sam's focus page (what you would see)

> **Sam — your focus (demo)**  
> From your skills check. ChatGPT Business card 1.7.  
>
> **Start with these (in order)**  
> 1. Privacy — Start here — Lesson pack: Privacy (ladder step 1)  
> 2. Account instructions — Getting there — Lesson pack: Account instructions (ladder step 2)  
> 3. Chat habits — Getting there — Lesson pack: Chat habits (ladder step 2)  
>
> **Skipped (Solid):** Projects, Memory, Asking well, Ongoing work, Files and apps.  
>
> **Progress**  
> Privacy: not started  
> Account instructions: not started  
> Chat habits: not started  
>
> **If you get stuck:** re-do the current step with the options showing → shorter Check this → write what happened and use the next check-in.  
>
> **Retest:** about 6 weeks. You will see before and after. The owner sees a group summary only, not your scores.

Projects Solid means Sam is **not** sat through a Projects lesson. Privacy Start here means Sam **is** taught Privacy from the start of the ladder. That is the point of per-topic packs.

## Same lesson as before, fixed

Same topic as the held teaching-requirements example: set ChatGPT account instructions. Same made-up plumbing owner who chose "Plain explanation". The old fault was "Your turn" with no options. Here every practice step starts with ready wording to copy.

> **Lesson 2: Tell ChatGPT how you like replies**
> You will set ChatGPT to answer the way you chose, so you stop fixing long replies by hand.
>
> **Quick look back.** Where do you check whether ChatGPT trains on your chats?
> Answer: Settings, then Data controls, then "Improve the model for everyone".
>
> **Account instructions** are standing notes ChatGPT reads before every chat.
>
> **Finished example** (skip this if you have done it before). One owner wrote:
> "I run a plumbing business in Tauranga. Use NZ English. Keep replies short. Explain things plainly: what happened and why, in a few sentences."
>
> ### Ladder step 1: copy and paste
> **Do this**
> 1. Open Settings, then Personalization.
> 2. Check Enable customization is on.
> 3. Copy one of these lines into the Custom Instructions box (pick the one that matches how you want replies):
>    - A. Plain explanation: "Explain things plainly: what happened and why, in a few sentences."
>    - B. Quick update: "Keep replies to one or two short lines. Lead with what happened."
>    - C. Step by step: "Answer in short numbered steps. One action per step."
>    - D. Help me decide: "Give two options, one clear reason for each, then ask which I prefer."
> 4. Save.
>
> **Check this.** Open a new chat and ask: "Why might a supplier quote be late?"
>
> **Expected result.** The answer matches the style you pasted (for A: a few plain sentences, no headings).
> If you do not see this: go back to step 2 and check it is on. Still stuck? Write it in the box below and Brad will help at the next check-in.
>
> ### Ladder step 2: choose and edit (only after step 1 worked)
> Leave out customer names, staff details and money.
>
> **Do this**
> 1. Keep the style line you already pasted.
> 2. Copy one business line below, then change the trade and town to yours:
>    - "I run a plumbing business in Tauranga."
>    - "I run a framing shop in Hamilton."
>    - "I run a garden maintenance business in Nelson."
> 3. Save.
>
> **Check this.** Open a new chat and ask a question you would really ask this week.
>
> **Expected result.** A short answer in your chosen style that fits your business line.
>
> ### Ladder step 3: fill a skeleton (only after step 2 worked)
> Copy this into the box, then fill the blanks. Do not invent a new shape.
>
> "I run a [trade] business in [town]. Use NZ English. [paste your style line from step 1]."
>
> Save. Check this and expected result: same as step 2.
>
> ### Ladder step 4: write your own (only after step 3 worked)
> Still keep these must-includes beside you: NZ English; your trade and town; your style line; no customer, staff, money or health details.
>
> Write your own instructions using those must-includes. Save. Check this and expected result: same as step 2.
>
> **Come back to this.** Where do account instructions live, and what is one line in yours?
>
> **Can do it alone when:** you changed your own instructions and tested them without looking at the example or the option lists.
>
> What happened: [box]

## What this specimen is not

- Not the full teaching requirements rewrite.
- Not a real lesson or focus page for a client.
- Not a check of ChatGPT menus on screen today (names come from the held example and card 1.7).
- Not permission to build.

## If the strategy matches

Confirm the training-system strategy. That locks per-topic packs, card currency, progress and stuck scaffolds. Next session rewrites the teaching requirements. Building still waits.
