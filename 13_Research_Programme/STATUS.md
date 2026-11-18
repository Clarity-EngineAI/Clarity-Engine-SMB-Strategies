# Status: the research programme queue

In plain words: one row for each session. The State column says where each one is up to. The next session to run is the first row marked Ready whose needs are met.

How to use this file: `13_Research_Programme/HANDOFF_PROTOCOL.md` section 8 has the rules. A session edits its own row only, with the four exceptions listed there. States: Waiting, Ready, Running, Done, Stopped, Fix.

Prompts are in `13_Research_Programme/Prompts/`. Each file name starts with the ID in the first column.

## Stage 1: Phases 0, 1a and 1b

These rows are cleared to run. Each one runs when everything in its Needs cell is met.

| ID | Session | Tool | Model, effort | Needs | State | Result | Review | Date |
|---|---|---|---|---|---|---|---|---|
| S01 | Build the two checkers, with tests | Codex | GPT-6.2-Sol, medium | none | Done | Handoff/Results/R-S01.md | | 2026-11-18 |
| S02 | Review the checkers; try to break them | Claude Code | Sonnet 5.5, medium | S01 | Ready | | | |
| S03 | Test-account plan: cheapest two-user route per provider, NZ prices, trials, which computers each app runs on | Codex | GPT-6.2-Sol, medium | S01 PASS | Ready | | | |
| S04 | Screenshot pilot: can an agent capture five clean steps in the Claude desktop app | Codex with Computer Use, Brad present | GPT-6.1 Terra, medium | Brad at the Mac (Brad) | Ready | | | |
| S05 | First question, Anthropic: define each kind of project; shared plus personal; two folders; synced and online-only files | Codex | GPT-6.2-Sol, high | S01 PASS | Ready | | | |
| S06 | First question, OpenAI: define each kind of project; shared plus personal; two folders; synced and online-only files | Codex | GPT-6.2-Sol, high | S01 PASS | Ready | | | |
| S07 | First question, Microsoft: define each kind of project; shared plus personal; two folders; synced and online-only files | Codex | GPT-6.2-Sol, high | S01 PASS | Ready | | | |
| S08 | First question, Google: define each kind of project; shared plus personal; two folders; synced and online-only files (re-verify `GEMINI_FACTS_AND_STEP_MAP.md`) | Codex | GPT-6.2-Sol, high | S01 PASS | Ready | | | |
| S09 | Review S05 to S08: sample quotes, find clashes, judge the test scripts | Claude Code | Sonnet 5.5, high | S05, S06, S07, S08 | Ready | | | |
| L01 | Live test, Claude Desktop and Cowork | Brad, with the method from S04 | GPT-6.1 Terra, medium | S03, S04, S05 PASS, Claude test accounts (Brad) | Ready | | | |
| L02 | Live test, ChatGPT desktop | Brad, by hand or with Claude computer use | Sonnet 5.5, medium | S03, S04, S06 PASS, ChatGPT test accounts (Brad) | Ready | | | |
| L03 | Live test, Microsoft 365 Copilot | Brad, with the method from S04 | GPT-6.1 Terra, medium | S03, S04, S07 PASS, Microsoft test accounts (Brad) | Ready | | | |
| L04 | Live test, Gemini and Google Drive | Brad, with the method from S04 | GPT-6.1 Terra, medium | S03, S04, S08 PASS, Google test accounts (Brad) | Ready | | | |
| S10 | Verdict per provider: works, breaks, closest working pattern (Gate 1) | Claude Code | Opus 5.5, high | L01, L02, L03, L04 (each Done or Stopped) | Ready | | | |
| S11 | Writing standard: research the sources in brief 2D | Deep research | default | none | Ready | | | |
| S12 | Write CE's Instructional Writing Standard, do and don't pairs, check specification, self-check block | Claude Code | Opus 5.5, xhigh | S01 PASS, S11 report saved in `Knowledge/_Inbox/` (Brad) | Ready | | | |
| S13 | Review the standard against brief 2D; try the check on two existing guides (Gate D) | Codex | GPT-6.2-Astra, high | S12 | Ready | | | |

## Stage 2: Phases 1c to 1f, the first two providers and the shared work

Held until Brad has reviewed Stage 1 and released Stage 2.

| ID | Session | Tool | Model, effort | Needs | State | Result | Review | Date |
|---|---|---|---|---|---|---|---|---|
| S14 | Anthropic track 1: plans, desktop app, limits | Codex | GPT-6.2-Sol, high | Gate 1 | Waiting | | | |
| S15 | Anthropic track 2: storage, team set-up, instructions and memory | Codex | GPT-6.2-Sol, high | S14 | Waiting | | | |
| S16 | Anthropic track 3: skills, automations, connectors, agents | Codex | GPT-6.2-Sol, high | S15 | Waiting | | | |
| S17 | Anthropic track 4: privacy, known failures, roadmap | Codex | GPT-6.2-Sol, high | S16 | Waiting | | | |
| S18 | OpenAI track 1: plans, desktop app, limits | Codex | GPT-6.2-Sol, high | Gate 1 | Waiting | | | |
| S19 | OpenAI track 2: storage, team set-up, instructions and memory | Codex | GPT-6.2-Sol, high | S18 | Waiting | | | |
| S20 | OpenAI track 3: skills, automations, connectors, agents | Codex | GPT-6.2-Sol, high | S19 | Waiting | | | |
| S21 | OpenAI track 4: privacy, known failures, roadmap | Codex | GPT-6.2-Sol, high | S20 | Waiting | | | |
| S30 | Review the Anthropic track (S14 to S17) | Claude Code | Sonnet 5.5, high | S14, S15, S16, S17 | Waiting | | | |
| S31 | Review the OpenAI track (S18 to S21) | Claude Code | Sonnet 5.5, high | S18, S19, S20, S21 | Waiting | | | |
| S34 | Deep research: proven workflows, common themes, where the tools are heading (B4, B5, B6) | Deep research | default | Gate D | Waiting | | | |
| S35 | Deep research: what works for teaching adults AI, and delivery through other media (B7, B8) | Deep research | default | Gate D | Waiting | | | |
| S36 | Deep research: NZ market rates, pricing models, income that scales (C1, C2) | Deep research | default | Gate D | Waiting | | | |
| S37 | Deep research: the added areas in section 3 | Deep research | default | Gate D | Waiting | | | |
| S38 | File and verify the S34 and S35 reports as topic files | Codex | GPT-6.2-Sol, high | Gate D, S34 and S35 reports saved in `Knowledge/_Inbox/` (Brad) | Waiting | | | |
| S39 | File and verify the S36 and S37 reports | Codex | GPT-6.2-Sol, high | Gate D, S36 and S37 reports saved in `Knowledge/_Inbox/` (Brad) | Waiting | | | |
| S40 | Prompting best practice and prompt sources, agnostic and per provider (B2, B3) | Codex | GPT-6.2-Sol, high | Gate D | Waiting | | | |
| S41 | NZ AI policy, privacy and security: current official versions, must-do apart from recommended (B9, B10) | Codex | GPT-6.2-Astra, high | Gate D | Waiting | | | |
| S42 | Client management tools compared, billing and what to automate, measuring adoption (C3 evidence, C4) | Codex | GPT-6.2-Sol, high | Gate D | Waiting | | | |
| S43 | Merge jobs: combined glossary (B1), cost per seat table | Codex | GPT-6-Luna, medium | S30 PASS, S31 PASS, and S32 PASS and S33 PASS unless the decision log pauses Microsoft and Google | Waiting | | | |
| S44 | Review S38 to S40, S42, S43 | Claude Code | Sonnet 5.5, high | S38, S39, S40, S42, S43 | Waiting | | | |
| S45 | Review S41 (NZ law and privacy) | Claude Code | Opus 5.5, high | S41 | Waiting | | | |
| S46 | Test pack, Anthropic: turn every "Needs live test" line into a test script | Claude Code | Sonnet 5.5, high | S14 PASS, S15 PASS, S16 PASS, S17 PASS | Waiting | | | |
| S47 | Test pack, OpenAI: turn every "Needs live test" line into a test script | Claude Code | Sonnet 5.5, high | S18 PASS, S19 PASS, S20 PASS, S21 PASS | Waiting | | | |
| L05 | Run the Anthropic test pack on the Mac, then the staff steps on Windows | Brad, with the method from S04 | GPT-6.1 Terra, medium | S46, S04, Claude test accounts (Brad) | Waiting | | | |
| L06 | Run the OpenAI test pack on the Mac, then the staff steps on Windows | Brad, with the method from S04 | GPT-6.1 Terra, medium | S47, S04, ChatGPT test accounts (Brad) | Waiting | | | |
| S50 | F1 brand assessment (Gate F1) | Claude Code, with the impeccable skill | Opus 5.5, xhigh | S01 PASS | Waiting | | | |
| S51 | F2 document template system and the specimen page | Claude Code | Fable 5.2, high | Gate F1, Gate D | Waiting | | | |
| S52 | Review F2: recompute every contrast figure, check each rule (Gate F2) | Codex | GPT-6.2-Astra, high | S51 | Waiting | | | |
| S53 | G1 website early look: live site check, buyer's read, competitors | Claude Code, with the impeccable skill | Opus 5.5, high | S01 PASS | Waiting | | | |

## Stage 2, after the provider stop: Microsoft and Google

Held until Brad releases the second pair of providers. The plan stops after Claude and ChatGPT.

| ID | Session | Tool | Model, effort | Needs | State | Result | Review | Date |
|---|---|---|---|---|---|---|---|---|
| S22 | Microsoft track 1: plans, desktop app, limits | Codex | GPT-6.2-Sol, high | Gate 1 | Waiting | | | |
| S23 | Microsoft track 2: storage, team set-up, instructions and memory | Codex | GPT-6.2-Sol, high | S22 | Waiting | | | |
| S24 | Microsoft track 3: skills, automations, connectors, agents | Codex | GPT-6.2-Sol, high | S23 | Waiting | | | |
| S25 | Microsoft track 4: privacy, known failures, roadmap | Codex | GPT-6.2-Sol, high | S24 | Waiting | | | |
| S26 | Google track 1: plans, desktop app, limits | Codex | GPT-6.2-Sol, high | Gate 1 | Waiting | | | |
| S27 | Google track 2: storage, team set-up, instructions and memory | Codex | GPT-6.2-Sol, high | S26 | Waiting | | | |
| S28 | Google track 3: skills, automations, connectors, agents | Codex | GPT-6.2-Sol, high | S27 | Waiting | | | |
| S29 | Google track 4: privacy, known failures, roadmap | Codex | GPT-6.2-Sol, high | S28 | Waiting | | | |
| S32 | Review the Microsoft track (S22 to S25) | Claude Code | Sonnet 5.5, high | S22, S23, S24, S25 | Waiting | | | |
| S33 | Review the Google track (S26 to S29) | Claude Code | Sonnet 5.5, high | S26, S27, S28, S29 | Waiting | | | |
| S48 | Test pack, Microsoft: turn every "Needs live test" line into a test script | Claude Code | Sonnet 5.5, high | S22 PASS, S23 PASS, S24 PASS, S25 PASS | Waiting | | | |
| S49 | Test pack, Google: turn every "Needs live test" line into a test script | Claude Code | Sonnet 5.5, high | S26 PASS, S27 PASS, S28 PASS, S29 PASS | Waiting | | | |
| L07 | Run the Microsoft test pack on the Mac, then the staff steps on Windows | Brad, with the method from S04 | GPT-6.1 Terra, medium | S48, S04, Microsoft test accounts (Brad) | Waiting | | | |
| L08 | Run the Google test pack on the Mac, then the staff steps on Windows | Brad, with the method from S04 | GPT-6.1 Terra, medium | S49, S04, Google test accounts (Brad) | Waiting | | | |

## Stage 3: the audit and Phase 2

Held until Brad has reviewed Stage 2 and released Stage 3.

| ID | Session | Tool | Model, effort | Needs | State | Result | Review | Date |
|---|---|---|---|---|---|---|---|---|
| S55 | Opus audit of Phase 1 and the Phase 2 re-plan (Gate 2) | Claude Code | Opus 5.5, xhigh | S30 PASS, S31 PASS, S32 PASS, S33 PASS, S44, S45, L05, L06, L07, L08, S53, Gate F2 (a provider the decision log pauses is audited as missing) | Waiting | | | |
| S54 | G2 website final strategy: keep and fix, or restart (Phase 2, after the offer and F2) | Claude Code | Opus 5.5, xhigh | Gate 2, Gate F2, S53, offer and prices approved in Phase 2 (Brad) | Waiting | | | |
| S56 | Monthly re-check, repeatable | Codex | GPT-6.2-Sol, medium | S55 (run again each month) | Waiting | | | |

## As needed

Not part of the run order. Used whenever a review says FIX.

| ID | Session | Tool | Model, effort | Needs | State | Result | Review | Date |
|---|---|---|---|---|---|---|---|---|
| FIX | Fix only what a review marked FIX (used as needed) | the tool that wrote the work | same as the original | a review file with a FIX verdict | Ready | | | |
