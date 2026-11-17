# Research programme plan

In plain words: this is the plan for proving what Claude, ChatGPT, Copilot and Gemini can really do on the desktop, before Clarity Engine writes any more guides. It is a draft. Nothing runs until Brad approves it.

Status: Draft v0.1 for Brad, 18 Nov 2026. Written by Fable 5.2 from `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md` (called "the brief" below).

1. The plan has 56 AI sessions and 8 live tests, in six phases, with a stop after each phase.
2. Codex does the reading and quoting. Claude checks it, makes the calls and writes the standards. Brad approves at five gates.
3. The first question answered is the one that stalled the guides: can one AI session use the company library and a person's own folder together.
4. The prompts, Brad's project guide and the Opus brief are not written yet. Section 15 lists them.
5. Not checked by the planner: section 14.

Everything below this line is detail for the sessions that write and run the programme.

---

## 1. Facts checked on 18 Nov 2026

How these were checked: local files on Brad's Mac were read directly. Web facts are quotes returned by a search tool from the official page. No page was opened in a browser, and nothing was tried in a live account. Re-open a page before its wording goes anywhere word for word.

| # | Fact | Source | Label |
|---|---|---|---|
| 1 | Codex is a mode inside the ChatGPT desktop app. "In the ChatGPT desktop app, open the ChatGPT dropdown and select Codex." There is no separate Codex app on Brad's Mac. | developers.openai.com/codex/environments/modes; app search on the Mac | Documented |
| 2 | A Codex chat runs Local, Worktree or Cloud. "Both Local and Worktree chats run on your computer." | same page | Documented |
| 3 | A Worktree chat starts on no branch. "By default, Codex works in a detached HEAD state." | developers.openai.com/codex/environments/git-worktrees | Documented |
| 4 | Codex can save to git from the app: "commit changes, push a branch, and create a pull request without leaving the app." | developers.openai.com/codex/environments/local-environment | Documented |
| 5 | Codex reads AGENTS.md from the project root down to the folder it works in. "Starting at the project root (typically the Git root), Codex walks down to your current working directory." | developers.openai.com/codex/agent-configuration/agents-md | Documented |
| 6 | Codex Computer Use can drive Mac apps. "On macOS, grant Screen Recording and Accessibility permissions when prompted so ChatGPT can see and interact with the target app." It acts "only in the apps you allow". `Codex Computer Use.app` is on Brad's Mac. | developers.openai.com/codex/computer-use; `~/.codex/computer-use/` | Documented |
| 7 | The cloud agent is now called ChatGPT Work. "Work uses its own browser, running on a separate computer in the cloud, not the browser on your phone or laptop." It cannot see Brad's desktop apps. | developers.openai.com/codex/browser | Documented |
| 8 | Deep research has a monthly allowance that the page does not state. "Deep research usage varies by plan. Your in-product usage counter shows your remaining tasks." It takes chosen websites and uploaded files, shows a plan first, and returns a cited report. | help.openai.com/en/articles/10500283-deep-research-in-chatgpt | Documented |
| 9 | A ChatGPT Business project holds 40 files. "Edu, Pro, Business, Enterprise: 40 files per project". "only 10 files can be uploaded at the same time". | help.openai.com/en/articles/10169521-projects-in-chatgpt | Documented |
| 10 | A Claude chat project: "File size: 30MB per file" and "Number of files: Unlimited, but total content must fit within Claude's context window". | support.claude.com/en/articles/8241126-upload-files-to-claude | Documented |
| 11 | Claude Code has its own Projects with a Library: "up to 1,000 files and 2 GB at a time, with a single file up to 480 MB". Uploads are copies. | code.claude.com/docs/en/claude-projects | Documented |
| 12 | Claude Team needs two members. "Team plans require a minimum of two members." Standard seat "$25 per member per month, billed monthly" (US price). | support.claude.com/en/articles/9266767-what-is-the-team-plan | Documented |
| 13 | ChatGPT Business needs two seats. "Standard ChatGPT seats are billed per user and require a minimum purchase of 2 standard ChatGPT seats." "Monthly plan: $25 per user per month" (USD). | help.openai.com/en/articles/8792536-managing-billing-and-seats-in-chatgpt-business | Documented |
| 14 | "Microsoft 365 Business Standard with Copilot NZ$38.00 user/month, paid yearly". "Price does not include tax." A free one-month trial page exists. | microsoft.com/en-nz/microsoft-365/business/microsoft-365-plans-and-pricing | Documented |
| 15 | Claude computer use: "Computer use is in beta for Pro, Max, and Ultra plans." The Claude Code page adds "It is not available on Team or Enterprise plans." | support.claude.com/en/articles/14128542; code.claude.com/docs/en/computer-use | Documented |
| 16 | Codex model names cached on Brad's Mac (list fetched 17 Nov 2026, 22:47 UTC): GPT-6.2-Sol, GPT-6.2-Astra, GPT-6.1 Terra, GPT-6.1-Sol, GPT-6-Astra, GPT-6-Sol, GPT-6-Luna, GPT-5.6-Sol, GPT-5.6-Terra, GPT-5.6-Luna. Effort levels: low, medium, high, xhigh, max, ultra (Luna stops at max). | `~/.codex/models_cache.json` | Read on the Mac |
| 17 | A second cached list ("work desktop") has no GPT-6.2 model. Its newest are GPT-6.1-Sol and GPT-6-Astra. Brad's Codex is set to `gpt-6.1-sol`, effort `high`. | `~/.codex/models_cache.codex_work_desktop.json`; `~/.codex/config.toml` lines 1 to 2 | Read on the Mac |
| 18 | Apps on Brad's Mac: ChatGPT 26.1111.21308, Claude 5.11492.5, Claude Code 2.1.325, Gemini (in Utilities), Word, Excel, PowerPoint, Outlook, Teams, OneDrive, Edge. Not found: a Microsoft 365 Copilot app, Google Drive for desktop. | app search on the Mac | Read on the Mac |
| 19 | This worktree has no AGENTS.md and no CLAUDE.md. AGENTS.md is in the main folder only. Brad's global Codex file `~/.codex/AGENTS.md` is 43 lines. | `git ls-files`; `wc` | Read on the Mac |

## 2. Where the brief and the project no longer match

1. **"Codex desktop app".** It is now a mode in the ChatGPT desktop app (fact 1). Every prompt and the guide say "ChatGPT desktop app, Codex".
2. **"ChatGPT agent".** The docs call the cloud agent ChatGPT Work (fact 7). The OpenAI track confirms the name.
3. **"Project" has more meanings than the brief lists.** Claude has three: chat Projects in claude.ai, Cowork projects that attach local folders, and Claude Code Projects with a Library (facts 10, 11). Each track defines its terms first.
4. **Codex's role.** AGENTS.md says Codex does "simple, repeatable jobs". This plan gives Codex the desk research. It fits only because the work is reading and quoting official pages into a fixed layout, with scripts that check it. Judgement stays with Claude. Session S09 is the test: if Codex's first four files fail review, desk research moves to Claude Sonnet.
5. **Two model lists.** One list on the Mac has GPT-6.2, the other does not (facts 16, 17). Prompts name the 6.2 model and its fallback.
6. **CE's own format rules disagree.** `USER_GUIDE_FORMAT.md` puts menu paths in key shapes; `DIRECTION_NOTE.md` makes them bold. `GUIDE_AND_DOCUMENT_STYLE.md` has number tiles and a tick box on every step; Brad ruled out boxed numbers on 17 Nov 2026. `WRITING_RULES.md` limits an action line to 12 words; the direction note says 20. Workstreams D and F settle these once, and the decision log records the answer.
7. **The project's close-out routine will not run.** AGENTS.md is not on this branch, so Codex opened on this folder reads only Brad's global file. The programme keeps its own `STATUS.md` and `DECISION_LOG.md` and changes no existing record.
8. **Platform cards.** The setup plan builder already holds checked facts in cards (Claude card v0.10, ChatGPT card v1.11, per `00_Governance/ROADMAP_TRAINING_PLAN.md`). The planner did not open them. The Opus audit must decide how cards are rebuilt from the knowledge base, so two fact stores do not drift.

## 3. Workstreams, and why they are arranged this way

| Brief | In this plan | Why |
|---|---|---|
| A, item 4 (shared plus personal, two folders) | Phase 1a, on its own, first, with a live test per provider | It is the question that stalled the guides, and the cheapest test that could change everything after it. |
| A, the other 11 items | Phase 1c, four sessions per provider | Three topics a session is small enough to finish and check. |
| D writing standard | Phase 1b, straight after set-up | The brief says early. It needs no provider facts. |
| B, C, E | Phase 1d, as General Information | They share sources and one home. C keeps to market evidence; the money plan waits for Brad's numbers in Phase 2. |
| F brand and templates | Phase 1f: F1 assessment, then F2 template system | Too big for one session. F2 waits for D, because the specimen's words must follow the standard. |
| G website | G1 early look in Phase 1f; G2 final strategy in Phase 2 | G2 needs the offer and prices (Phase 2) and the look (F2). |
| New: checkers | Phase 0 | Prose rules have not held. Two scripts make every self-check provable. |
| New: test-account plan and screenshot pilot | Phase 0 | Nothing is bought, and no capture method is relied on, before it is checked. |
| New: Windows pass | Inside every live test | Most client staff use Windows. A "Verified live" fact names its computer. |

Areas added from section 2E of the brief, all filed in General Information: staff offboarding, backup and recovery, data residency, shadow AI, measuring adoption, accessibility, Māori data considerations, insurance and liability, CE's terms and disclaimers, incident response, leaving a provider, cost per seat compared. The six programme needs (keeping current, decision log, budget and stop rule, pilot, CE uses it first, the assess stage) are in section 11.

## 4. Phases, order and gates

```mermaid
flowchart TD
  P0[Phase 0: set up<br>checkers, test accounts, screenshot pilot] --> P1a[Phase 1a: the first question<br>4 desk sessions, review, 4 live tests]
  P0 --> P1b[Phase 1b: writing standard]
  P0 --> F1[F1 brand assessment]
  P0 --> G1[G1 website early look]
  P1a --> G_1{Gate 1: Brad approves<br>the storage pattern per provider}
  P1b --> G_D{Gate D: Brad approves<br>the writing standard}
  G_1 --> P1c[Phase 1c: provider tracks<br>16 desk sessions, 4 reviews]
  G_D --> P1d[Phase 1d: General Information]
  G_D --> F2[F2 template system]
  F1 --> G_F1{Gate F1} --> F2
  F2 --> G_F2{Gate F2: Brad approves<br>the template}
  P1c --> P1e[Phase 1e: live tests of<br>workflows CE will teach]
  P1d --> AUD
  P1e --> AUD[Gate 2: Opus audits the research<br>and re-plans Phase 2]
  G_F2 --> AUD
  AUD --> G_2{Brad approves the Phase 2 plan} --> P2[Phase 2: build client materials and tools]
  P2 --> CE1[CE runs on it first] --> PILOT[Pilot with one friendly client] --> SELL[Sell]
```

One repo writer at a time. A deep research task may run while a Codex or Claude session runs, because it does not write to the repo.

Recommended provider order for Phase 1c and 1e: Claude, ChatGPT, Microsoft, Google, with a stop after the first two. All four get the Phase 1a test, as the brief asks. This order is a business call, so it is Brad's.

## 5. Session register

Tool names: **Codex** means the ChatGPT desktop app with Codex selected, running Local on this folder. **Claude Code** means Claude Code on this folder. **Deep research** means the Deep research tool in ChatGPT. Models are in section 6.

| ID | Session | Tool | Model, effort | Main output |
|---|---|---|---|---|
| S01 | Build the two checkers, with tests | Codex | GPT-6.2-Sol, medium | `Tools/check_topic.py`, `Tools/check_quotes.py` |
| S02 | Review the checkers; try to break them | Claude Code | Sonnet 5.5, medium | review file |
| S03 | Test-account plan: cheapest two-user route per provider, NZ prices, trials, which computers each app runs on | Codex | GPT-6.2-Sol, medium | `Live_Tests/ACCOUNTS_PLAN.md` |
| S04 | Screenshot pilot: can an agent capture five clean steps in the Claude desktop app | Codex with Computer Use, Brad present | GPT-6.1 Terra, medium | `Live_Tests/SCREENSHOT_METHOD.md` |
| S05 | First question, Anthropic: define each kind of project; shared plus personal; two folders; synced and online-only files | Codex | GPT-6.2-Sol, high | `Knowledge/Anthropic/a04-...md`, live test script |
| S06 | First question, OpenAI | Codex | GPT-6.2-Sol, high | same, OpenAI |
| S07 | First question, Microsoft | Codex | GPT-6.2-Sol, high | same, Microsoft |
| S08 | First question, Google (re-verify `GEMINI_FACTS_AND_STEP_MAP.md`) | Codex | GPT-6.2-Sol, high | same, Google |
| S09 | Review S05 to S08: sample quotes, find clashes, judge the test scripts | Claude Code | Sonnet 5.5, high | review file |
| L01 | Live test, Claude Desktop and Cowork | Brad, with the method from S04 | GPT-6.1 Terra, medium | result file, screenshots |
| L02 | Live test, ChatGPT desktop | Brad, by hand or with Claude computer use | Sonnet 5.5, medium | same |
| L03 | Live test, Microsoft 365 Copilot | Brad, with the method from S04 | GPT-6.1 Terra, medium | same |
| L04 | Live test, Gemini and Google Drive | Brad, with the method from S04 | GPT-6.1 Terra, medium | same |
| S10 | Verdict per provider: works, breaks, closest working pattern (Gate 1) | Claude Code | Opus 5.5, high | `Knowledge/General_Information/x01-storage-pattern-verdict.md` |
| S11 | Writing standard: research the sources in brief 2D | Deep research | default | report in `Knowledge/_Inbox/` |
| S12 | Write CE's Instructional Writing Standard, do and don't pairs, check specification, self-check block | Claude Code | Opus 5.5, xhigh | `Knowledge/General_Information/d01` to `d04` |
| S13 | Review the standard against brief 2D; try the check on two existing guides (Gate D) | Codex | GPT-6.2-Astra, high | review file |
| S14 to S17 | Anthropic track: (1) plans, desktop app, limits; (2) storage, team set-up, instructions and memory; (3) skills, automations, connectors, agents; (4) privacy, known failures, roadmap | Codex | GPT-6.2-Sol, high | 11 topic files, glossary, index |
| S18 to S21 | OpenAI track, same four | Codex | GPT-6.2-Sol, high | same |
| S22 to S25 | Microsoft track, same four | Codex | GPT-6.2-Sol, high | same |
| S26 to S29 | Google track, same four | Codex | GPT-6.2-Sol, high | same |
| S30 to S33 | Review one provider's track each | Claude Code | Sonnet 5.5, high | review files |
| S34 | Deep research: proven workflows, common themes, where the tools are heading (B4, B5, B6) | Deep research | default | report |
| S35 | Deep research: what works for teaching adults AI, and delivery through other media (B7, B8) | Deep research | default | report |
| S36 | Deep research: NZ market rates, pricing models, income that scales (C1, C2) | Deep research | default | report |
| S37 | Deep research: the added areas in section 3 | Deep research | default | report |
| S38 | File and verify the S34 and S35 reports as topic files | Codex | GPT-6.2-Sol, high | `b04` to `b08` |
| S39 | File and verify the S36 and S37 reports | Codex | GPT-6.2-Sol, high | `c01`, `c02`, `e01` onward |
| S40 | Prompting best practice and prompt sources, agnostic and per provider (B2, B3) | Codex | GPT-6.2-Sol, high | `b02`, `b03` |
| S41 | NZ AI policy, privacy and security: current official versions, must-do apart from recommended (B9, B10) | Codex | GPT-6.2-Astra, high | `b09`, `b10` |
| S42 | Client management tools compared, billing and what to automate, measuring adoption (C3 evidence, C4) | Codex | GPT-6.2-Sol, high | `c03`, `c04`, `e-adoption` |
| S43 | Merge jobs: combined glossary (B1), cost per seat table | Codex | GPT-6-Luna, medium | `GLOSSARY.md`, `e-cost-per-seat.md` |
| S44 | Review S38 to S40, S42, S43 | Claude Code | Sonnet 5.5, high | review file |
| S45 | Review S41 (NZ law and privacy) | Claude Code | Opus 5.5, high | review file |
| S46 to S49 | Test pack per provider: turn every "Needs live test" line into a test script | Claude Code | Sonnet 5.5, high | `Live_Tests/<Provider>/` scripts |
| L05 to L08 | Run each test pack on the Mac, then the staff steps on Windows | Brad, with the method from S04 | GPT-6.1 Terra, medium | result files, screenshots |
| S50 | F1 brand assessment (Gate F1) | Claude Code, with the impeccable skill | Opus 5.5, xhigh | `Knowledge/General_Information/f01-brand-assessment.md` |
| S51 | F2 document template system and the specimen page | Claude Code | Fable 5.2, high | `f02` specification, specimen HTML |
| S52 | Review F2: recompute every contrast figure, check each rule (Gate F2) | Codex | GPT-6.2-Astra, high | review file |
| S53 | G1 website early look: live site check, buyer's read, competitors | Claude Code, with the impeccable skill | Opus 5.5, high | `g01-website-early-assessment.md` |
| S54 | G2 website final strategy: keep and fix, or restart (Phase 2, after the offer and F2) | Claude Code | Opus 5.5, xhigh | `g02-website-strategy.md` |
| S55 | Opus audit of Phase 1 and the Phase 2 re-plan (Gate 2) | Claude Code | Opus 5.5, xhigh | `AUDIT_PHASE1.md`, Phase 2 plan |
| S56 | Monthly re-check, repeatable | Codex | GPT-6.2-Sol, medium | stale list |
| FIX | Fix only what a review marked FIX (used as needed) | the tool that wrote the work | same as the original | fixed files, result file |

Counts: S01 to S56 is 56 sessions, L01 to L08 is 8 live tests, plus the FIX prompt. That is 65 prompt files.

Why F2 gets Fable: the brand and template work has gone round in circles since October on other models, and every later document is checked against this one specimen. Every other session uses the cheapest model that can do it.

Batch option, not the default: once the Anthropic track proves the prompts, one Codex chat could run a provider's four track sessions through subagents. AGENTS.md says subagents need Brad's recorded yes.

## 6. Models and tools

| Job | Tool | Model, effort | Why this is the cheapest that works |
|---|---|---|---|
| Read official pages, quote them, write topic files | Codex, Local | GPT-6.2-Sol, high (fallback GPT-6.1-Sol, high) | The everyday model. The checkers catch slips, so the top model is not needed. |
| Scripts and merge jobs | Codex, Local | GPT-6.2-Sol, medium; GPT-6-Luna, medium for merges | Small, testable work. |
| NZ law, and second reviews of the standard and template | Codex, Local | GPT-6.2-Astra, high (fallback GPT-6-Astra, high) | A wrong reading here is costly. Astra's allowance is far smaller than Sol's, so it is used in three sessions only (S13, S41, S52). |
| Drive desktop apps and capture screens | Codex with Computer Use | GPT-6.1 Terra, medium | Described in the app as the model that "excels at visual understanding and computer use". |
| Broad reading across many sources | Deep research in ChatGPT | default | Built for it. It cannot write to the repo, so Codex files the report after. |
| Check Codex's research | Claude Code | Sonnet 5.5, high | Sampling and comparing, not designing. |
| Verdicts, the standard, NZ law review, the audit | Claude Code | Opus 5.5, high or xhigh | Judgement and final structure. |
| The template system | Claude Code | Fable 5.2, high | See section 5. |

Not confirmed: whether GPT-6.2 models show in the picker of the ChatGPT Business workspace; the effort labels as the picker words them; whether Deep research lets you pick a model; the model names in ChatGPT's chat picker. The guide tells Brad to pick the fallback if a name is missing.

## 7. Evidence, checkers, screenshots, live tests, accounts

**Labels.** As in brief section 3: Verified live, Documented, Reported, Unconfirmed. A Verified live claim also names the computer (Mac or Windows), the app version, the date and its screenshot file.

**Checkers (built in S01).** `check_topic.py` fails a topic file that lacks the header block, a label on any claim, a source for any label, "Back to index" or Research credits, and prints the claim and label counts. `check_quotes.py` opens each source URL and looks for the quoted words. Three results: found; page not reachable by script (the session must then open it with its own web tool and paste the sentence around the quote); not found (the claim drops to Unconfirmed). Every research prompt ends by pasting both outputs into its result file.

**Screenshots.** S04 decides between two methods. Recommended first: Codex Computer Use captures while Brad watches and approves each app. Fallback: Brad captures by hand from a shot list. Claude's own computer use is not on Team or Enterprise plans (fact 15), so it runs only from Brad's personal plan. Rules for every capture: demo accounts only, a made-up business (Ridgeline Builders, already CE's example), no real email, no client data, other apps closed. Recommended: a separate Mac user account for live tests, so nothing personal can be on screen.

**Live tests.** Each needs two users, an owner and one staff member, or shared-versus-personal cannot be seen. Each test script lists the step, what to look for, and pass or fail. Mac first. The steps a staff member clicks are repeated on Windows before they enter any guide.

**Accounts (S03 confirms before anything is bought).**

1. Claude Team: 2 seats, US$25 each a month (fact 12).
2. ChatGPT Business: 2 seats, US$25 each a month (fact 13). Brad may already have this.
3. Microsoft 365 Business Standard with Copilot: 2 users, NZ$38.00 each a month on yearly billing, before tax; a one-month free trial is offered (fact 14).
4. Google Workspace Business Standard or higher: 2 users. Price not checked. Brad's 18 Nov test showed his current Google account is not on an eligible plan.
5. Still to install on the Mac: the Microsoft 365 Copilot app and Google Drive for desktop (fact 18).

## 8. Folder map and file format

Home: `13_Research_Programme/`, free in both the main folder and this worktree.

```
13_Research_Programme/
  PROGRAMME_PLAN.md            this file
  BRAD_PROJECT_GUIDE.html      Brad's guide (open in Chrome)
  BRAD_PROJECT_GUIDE.md        the same steps for Opus and Codex
  OPUS_ORCHESTRATOR_BRIEF.md
  HANDOFF_PROTOCOL.md          task, result and review formats
  STATUS.md                    one row per session; the queue
  DECISION_LOG.md              one row per approved decision
  Prompts/                     one file per session (S01 to S56, L01 to L08, FIX)
  Format_Reference_Pack/       five examples, format only
  Handoff/Tasks/  Handoff/Results/  Handoff/Reviews/
  Tools/                       the checkers
  Live_Tests/<Provider>/       test scripts, results, screenshots
  Knowledge/
    _Inbox/                    deep research reports as exported
    Anthropic/  OpenAI/  Google/  Microsoft/
    General_Information/
    Processed_Work/
```

Prompts live here, not in `00_Governance/Sessions/Prompts/`, so both tools can be pointed at one folder and 65 files do not flood the governance folder.

**Topic file.** Markdown, one topic per file, named `a01-plans-and-prices.md` (letter of the workstream, number, short name). Parts, in order: title; header block (Topic, Provider, Labels used, Researched on, Re-check by, Author model, Used by); numbered claims, each ending with its label and a source number; "What it means for CE"; "Needs live test" list; "Not checked"; "Back to index"; Research credits (source number, publisher or author, title, URL, date read, the quoted words). Diagrams in Mermaid. Screenshots as PNG beside the topic, `a04-step-01.png`. Each project folder has `INDEX.md`, `GLOSSARY.md` and `PROJECT_INSTRUCTIONS.md`.

**Size rule.** No knowledge project holds more than 40 files, counting index, glossary and instructions. That is the smallest limit checked (fact 9). Screenshots stay in `Live_Tests/` and in the built guides, so they never count against it.

## 9. What goes into each of the six projects

A "project" here is first a folder in this repo. It can then be attached live to a Claude Cowork project, or opened by Codex or Claude Code, with no copies. Uploading the files to a ChatGPT project or a Claude chat project makes copies, so that is done only if Brad wants it, and the copies are replaced when a topic changes.

| Project | Purpose | Instructions to the AI | After Phase 1 | After Phase 2 |
|---|---|---|---|---|
| Anthropic | Proven facts about Claude Desktop, Cowork and Claude Code | Answer only from these files. Give the topic file and its label. Say "not in the knowledge base" when it is not. Never raise a label. Warn when a topic is past its re-check date. | Topics a01 to a12, live test summaries, index, glossary (about 17 files) | Adds a "See also" line to the Claude playbook, guide and prompt library in Processed Work |
| OpenAI | Same, for ChatGPT desktop and Codex | Same | Same shape | Same |
| Google | Same, for Gemini and Google Workspace | Same | Same shape | Same |
| Microsoft | Same, for Copilot and Microsoft 365 | Same | Same shape | Same |
| General Information | What applies to every provider, and CE's own standards | Same, plus: for any writing job, load the writing standard first | b01 to b10, c01 to c04, d01 to d04, the added areas, f01, f02, g01, the storage verdict, combined glossary. Kept under 40 files by grouping the added areas two or three to a file | Unchanged, re-checked on schedule |
| Processed Work | What CE builds from the research | Build only from topics labelled Documented or better. Every file lists the topics it was built from. | Empty | Setup playbooks, client guides, training, prompt libraries, AI policy template, pricing and service packages, back-end tools, template set, the guide checker, the assessment tool |

**How a file moves.** A research topic never moves and is never edited in place; a re-check makes a new dated version. A built file in Processed Work lists the topics it was "Built from". Each topic's "Used by" line lists the built files that depend on it. When the monthly re-check (S56) marks a topic stale, "Used by" names the guides that need a new version. Opus owns that update; Brad approves it.

## 10. Handoff between Claude Code and Codex

Full formats go in `HANDOFF_PROTOCOL.md`. The design:

1. **A prompt is a task file.** Phase 1 task files are the 65 prompts. In Phase 2, Opus writes new ones into `Handoff/Tasks/`. Brad's paste line is always one sentence: "Read [full path] and do exactly what it says."
2. **Task file parts:** the nine in brief section 4 (model, effort and tool; the question set and what is out; read first; sources; outputs; do and don't; self-check; hand-off; size).
3. **Result file** (`Handoff/Results/R-<ID>.md`): what was done, files written, each check with its command and pasted output, claim and label counts, every Unconfirmed item, open items.
4. **Review file** (`Handoff/Reviews/V-<ID>.md`): verdict PASS, FIX or FAIL; what was sampled and how; findings, each with file, line, the problem and a suggested fix.
5. **Pass means:** both checkers exit clean; every sampled quote is on its page (all quotes when a file has 20 or fewer, else 20 at random plus every price); no claim without a label; the layout matches the pack.
6. **The queue:** `STATUS.md`. The next session is the first row marked Ready whose needs are Done. A session edits its own row only.
7. **Disagreement:** both views go in the review file, Claude recommends, Brad decides, the decision log records it.
8. **Git:** each session commits only its own files by name and pushes. Codex runs Local, never Worktree (fact 3).
9. **Pointers for AGENTS.md and CLAUDE.md:** wording is proposed in the protocol file and not applied.

## 11. Budgets, stop rules and the six programme needs

1. **Stop rule per session:** stop at 60 percent of the context or 90 minutes, whichever comes first, and write the result file with what is unfinished.
2. **Fix rounds:** two at most per task. A third goes to Brad with a recommendation.
3. **Stage stops.** Stage 1 is Phases 0, 1a and 1b: 13 sessions and 4 live tests. Brad reviews before Stage 2 (Phases 1c to 1f). Stage 3 is the Opus audit and Phase 2.
4. **Keeping current.** Re-check plans, prices, limits and features monthly; privacy terms and NZ guidance each quarter; teaching research yearly. S56 runs the quote checker over every topic; a quote that is gone marks the topic stale.
5. **Decision log.** `DECISION_LOG.md`, one row per approved decision: date, what, who, where the evidence is. Gates 1, D, F1, F2 and 2 each add a row.
6. **CE uses it first, then a pilot.** Brad's own business runs the approved set-up before a client does. Then one friendly client, before anything is sold.
7. **The assess stage.** CE already has a discovery form. Phase 2 extends it into the assessment tool; it is not started again.

## 12. What Brad must supply for workstream C

Already in the project (`12_Business/Finance/COSTINGS_AND_RATES_SUMMARY.md` in the main folder, 29 Oct 2026): the $200 hourly rate, set-up hours and fees by business size, training hours a month, how the set-up fee is paid.

Still needed. None of these may be guessed:

1. Whether CE is registered for GST.
2. Hours a week Brad can give CE.
3. The income he wants CE to make in a year.
4. CE's running costs each month (AI plans, software, insurance, accounting).
5. Costs passed on to clients (tools, travel).
6. Current clients and anyone in talks, with the stage of each.
7. How many new clients a month he wants, and how many he can serve.
8. The tools he uses now for invoices, accounts, calendar and client records.
9. How much time he would put into courses or templates that sell without him.
10. One friendly client for the pilot.

## 13. Phase 2, as a draft for Opus to change

Order: (1) the guide checker from the D specification; (2) the template set from F2; (3) set-up playbooks per provider; (4) client guides and quick reference cards as new versioned files; (5) training materials; (6) prompt libraries; (7) the NZ AI policy template, as a new version of `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/`; (8) pricing and service packages, from Brad's numbers; (9) back-end tools: client management, billing, repeat-delivery templates; (10) the assessment tool; (11) G2 website strategy; (12) the keep-current routine; (13) CE runs on it; (14) the pilot.

Codex takes: first drafts in bulk from an approved template, the mechanical checks, link and quote checks, first-pass reviews. Claude keeps: structure, anything a client reads before sign-off, and every verdict.

## 14. Not checked, and what could go wrong

1. Nothing was tried in a live account. Every web fact in section 1 is a quote from a search tool.
2. The Google Workspace price and trial.
3. The deep research allowance on Brad's plan. Four tasks are planned here plus one for D.
4. Whether Codex Computer Use can save a named screenshot file. S04 tests it.
5. Whether the checkers can reach provider help pages by script. Some sites block scripts. The fallback is in section 7.
6. The save lock `.git/clarity-engine-save.lock`: a permission rule blocked the planner from looking at it.
7. The platform cards, and whether a CE website is live.
8. The usage cost in dollars on either side. Only seat prices were checked.
9. The planner did not open `11_Training_and_Adoption/Field_Guide/field_guide_source.html`, and read only the first 70 lines of `CE-005_SERVICE_AND_DISCOVERY_PLAN.md`. Part 2 must read the field guide source before it lays out Brad's guide.
10. Sixty-five prompts is a large set. A weak prompt repeats its fault across a track, which is why S05 to S09 run and are reviewed before the other 16 track sessions.

## 15. What is still to be written

Two writing sessions, in this order. Both read this plan first, then the brief's sections 4, 6 and 7.

**Part 1.** `HANDOFF_PROTOCOL.md`, `STATUS.md`, `DECISION_LOG.md`, the five files of `Format_Reference_Pack/`, and all 65 prompts in `Prompts/`.

**Part 2.** `BRAD_PROJECT_GUIDE.html` and `.md`, `OPUS_ORCHESTRATOR_BRIEF.md`, then the checks in brief section 7, item 2.

Blocks every prompt carries (deep research prompts carry them in full, because that tool cannot read this repo):

1. **Top:** the bold line "Open this folder first" with the full worktree path; model, effort and tool, and one line on why it is the cheapest that works; "Paste into Codex" or "Paste into Claude".
2. **Sources.** Official first. Anthropic: support.claude.com, claude.com/docs, code.claude.com/docs, claude.com/pricing. OpenAI: help.openai.com, developers.openai.com/codex, learn.chatgpt.com/docs, chatgpt.com/pricing. Microsoft: learn.microsoft.com, support.microsoft.com, microsoft.com/en-nz. Google: support.google.com, knowledge.workspace.google.com, workspace.google.com, gemini.google. NZ: the Privacy Commissioner, legislation.govt.nz, digital.govt.nz. Then named experts and reputable publications, dated. Avoid content farms, undated listicles and AI-written summaries.
3. **Do not:** invent a URL; quote from memory; fill a gap with a guess; show a third-party price as official; raise a label; edit any file the prompt does not list as an output; change an existing project file.
4. **Self-check:** run both checkers and paste the output; give the claim and label counts; list every Unconfirmed item with what would settle it; re-read the output against the pack; report what was checked.
5. **Traps to name in the right prompts.** Anthropic: three kinds of project; computer use is not on Team plans. OpenAI: Codex is inside the ChatGPT app; Work is the agent; Business was called Team; 40 files a project. Microsoft: Copilot Chat, Microsoft 365 Copilot and Copilot Business are different products; Mac and Windows apps differ. Google: the Gemini app, Gemini in Drive, Gems, Gemini Notebook and Workspace Studio are different things; Gems become "skills" no sooner than 1 March 2027 on Business plans (CE's own facts file). NZ: check whether the Plain Language Act 2022 is still in force before quoting it.
