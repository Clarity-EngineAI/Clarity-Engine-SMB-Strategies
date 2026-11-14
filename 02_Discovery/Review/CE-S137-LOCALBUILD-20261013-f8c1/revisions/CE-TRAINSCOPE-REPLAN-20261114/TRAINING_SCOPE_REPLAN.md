# Training scope replan: what is setup, what is training

Saturday 14 November 2026. Task CE-TRAINSCOPE-REPLAN-20261114. Writer: Claude. Status: Approved (D-TRAINSCOPE-20261114, Brad confirmed in chat on Saturday 14 November 2026). The report itself changed no document. The four documents are rewritten in the next session. Nothing is built.

**Done:** all ten topics sorted into setup, training or both; the faults in four documents listed by line; Brad's three research questions answered from current OpenAI and Anthropic help pages.
**Next:** rewrite the four documents (prompt `00_Governance/Sessions/Prompts/2026-11-14-TRAINING_SCOPE_DOCUMENTS_REWRITE.md`), then plan the four setup steps.
**Decision:** D-TRAINSCOPE-20261114 confirmed. It replaces the topic list in the Approved strategy (D-TRAININGSYSTEM-20261114, lines 46 to 54) and nothing else in it.

## In plain words

Four of the nine topics teach people to do Clarity Engine's job: change settings, write account instructions, build projects, set memory. Those move to setup. Training keeps the habits: what goes into the AI, how to ask, how to work over days, how to check, and how to use what Clarity Engine set up. The nine-topic shape still works. The topics just change.

## The ten topics, sorted

| # | Topic | Verdict | Setup part (Clarity Engine) | Training part (owner and staff) |
|---|---|---|---|---|
| 1 | Privacy | Training | Training-on-chats and sharing settings (already in the setup plan) | What may and may not go into the AI, from the AI policy |
| 2 | Account instructions and reply style | Both, mostly setup | Guided voice setup: 6 writing samples, voice defined, email connected, drafts only | Test the voice, refine it by editing drafts, the colleague role play |
| 3 | Projects | Both, mostly setup | Build projects from the form, extraction prompt, knowledge, instructions, who sees what | Work inside the right project, add good examples, pass useful results up to company knowledge |
| 4 | Memory | Both | Seed memory, set project-only where needed | Memory is for you, not the business; check and fix it; business facts live in files |
| 5 | Chat habits | Training | None | Merge with 6 (see plan) |
| 6 | Asking well | Training | None | Short, clear requests; refining; standard commands table |
| 7 | Ongoing work | Training | None | Plan mode, context limits, next-session prompt, spec and manifest, when to build a skill or artifact |
| 8 | Checking answers | Training | None | Where and when to check, so checking stays faster than doing it yourself |
| 9 | Files and apps | Both | Owner approves apps and files; each person connects their own accounts in a guided session | Use connected apps safely: read versus change, drafts first |
| 10 | AI Policy | Training (new) | Policy written in setup (template CE-AIPOLICY-20261106-b1e4 exists; `pack.py` line 28 quotes it) | Its rules feed the quiz, the checks and every lesson |

## What each document must change

**1. Training system strategy (Approved, D-TRAININGSYSTEM-20261114).** Needs Brad's new decision before any edit.
- Lines 46 to 54: replace the nine topics with the new list in the plan below.
- Add one rule: a lesson never teaches a step the setup plan already did.
- The four layers, assembler, progress record and stuck path stay as they are.

**2. Training plan plan (Approved path, D-TRAININGPLAN-PATH-20261114).**
- Lines 22 to 31: new topic list. Most topics now have no card feature.
- Line 41: "Lesson 2 has them put their chosen style into the account instructions." Wrong: that is setup. Replace with "the voice lesson tests and refines the voice set up for them".
- Line 55: writing lessons wait on "an accepted voice". That voice now comes from the guided voice setup, so the dependency moves to setup.

**3. Staff check strategy (Approved, D-STAFFCHECK-20261102).**
- The "Look" questions at lines 79, 91, 106, 121 and 192 check settings Clarity Engine owns. Make them setup checks: not scored, sent to the setup plan only. The strategy already has a "setup problem" route (lines 54 and 67), so this is a small change.
- Lines 96 to 100: the best answer is "add it to the account instructions". After setup, the best answer is "edit the draft and let the voice learn". Rewrite.
- Re-cut the questions to the new topics. Add 2 AI policy questions, as Brad asked for privacy.

**4. Teaching requirements (Review, CE-TEACHREQ-20261114).**
- Lines 104 to 182: the worked lesson teaches pasting Custom Instructions. Replace it with a training lesson, for example "What can go into the AI" from the AI policy.
- Line 44: "A lesson that only finds or changes a setting" should go. No lesson should be a settings change.
- Add a check 21: "Teaches use, not setup: no step repeats a setup plan step."
- Line 98 (staff reply style): drop. The voice comes from setup.
- Checks 1 to 20 are sound teaching rules and stay.

**Also affected, not in the four:** the setup plan needs four new service steps that no document holds yet: guided voice setup, project build with knowledge extraction, per-person app connection, and the Admin handoff. A search of the remaining project plan, the service plan and every review folder found only "brand voice" named as a coverage gap (CE-CARD-CHATGPT-BUSINESS-20261104 review, line 109).

## Research answers

### 1. How projects join up so knowledge is not stuck in one place

**What the providers allow today:**
- ChatGPT Business and Enterprise: projects can be shared with workspace members by email, group or workspace link, with chat or edit access, up to 100 people. Workspace owners decide which roles can create or share projects. [P1]
- ChatGPT "company knowledge" (Business, Enterprise, Edu) searches the connected apps (Google Drive, SharePoint, Slack and others) and only shows what each person can already see. [P2, P3]
- Claude Team and Enterprise: a project is either public to the whole organisation or private, with "Can view" or "Can edit" for each person. Enterprise can share with groups (beta). Owners can turn sharing off. [C1, C2]
- Claude "enterprise search" (Team and Enterprise): an "Ask {your business}" project, set up once by an Owner, that searches connected Slack, Google and Microsoft 365 for everyone. [C3]

**Not found on either provider:** a parent project that reads other projects, or a role that sees inside every project automatically. I searched both help centres only, so treat this as not confirmed rather than proven absent.

**What this means:** projects are not joined to each other. They are joined through shared files. Recommended shape:
1. One shared "Company" project: the AI policy, about the business, voice notes, key facts.
2. One shared project per department or job, for that team only.
3. Personal projects for each person's own work.
4. A shared drive folder as the company's real store. Company knowledge (ChatGPT) or enterprise search (Claude) reads it.
5. A habit taught in training: when a project produces something reusable, save it to the shared folder. That is how knowledge grows across departments.

### 2. Project memory and company knowledge

- ChatGPT: project-only memory uses only that project's chats, and keeps them out of memory elsewhere. Shared projects are always project-only. [P4] **Shared projects also cannot see a member's own memory or custom instructions.** [P1]
- Claude: each project has its own memory. Inside a project Claude uses that project's memory plus your memory from outside projects, but never other projects'. You can switch off "Use account memory" per project. Team and Enterprise owners decide if memory is on at all. [C4]
- Not confirmed: whether a shared Claude project's memory is shared between its members.

**What this means:**
1. Memory is per person. It is never the company knowledge base. Company knowledge lives in files.
2. Memory setup: seed each person's own memory with the extraction prompt; leave shared projects as project-only.
3. **A setup risk this research found:** in a shared ChatGPT project, the voice someone set in their account instructions does not apply. The voice must also go into each shared project's instructions. The setup plan should say so.

### 3. Shadowing and the Admin handoff

Recommended: yes, as a defined part of the service.
- Clarity Engine works as an Admin inside the client's workspace until handoff. Both providers have owner and admin roles for this. [P1, C1]
- The business names one Admin (up to two people shadow). They learn the deeper setup from the Complete User Guide, not from staff training.
- At handoff, Clarity Engine's admin access is removed and recorded, the same way the setup plan records other changes.
- **Cons:** Clarity Engine holding admin rights is a trust and privacy risk, so it needs a written agreement and a fixed removal date. A Clarity Engine seat may cost the client; I did not confirm seat pricing. It adds Brad's time.

## Recommended plan

1. **New topic list, still nine** (keeps the assembler and scoring shape):
   1. Privacy and the AI policy (topic 1, 10 and the app rule from 9)
   2. Your voice: test and refine it
   3. Working in projects
   4. Memory habits
   5. Asking well (topics 5 and 6 merged, with the commands table)
   6. Ongoing work (plan mode, context limits, next-session prompt)
   7. Repeat jobs: commands, skills and artifacts (intermediate and advanced; everyone learns it exists)
   8. Checking answers
   9. Using files and apps safely
2. **Setup takes:** all settings, voice setup, project build and extraction, memory setup, app connection, Admin handoff. Voice setup and app connection run as one group session with Brad, showing drafts and the human check. Anyone stuck gets one to one help.
3. **Order of work after confirming:** one session rewrites the four documents; a separate session plans the four new setup steps. Teaching requirements stay at Review until both are done.

**Why:** it moves only what is genuinely Clarity Engine's job, and keeps the approved training machinery. **Con:** the strategy was approved this morning and is reopened the same day; the staff check needs new questions written, which delays it. **Alternative considered:** keep the nine topics and just reword the lessons. Lost: the topic names themselves (Projects, Memory, Account instructions) steer every future lesson back to settings.

## Not done or not checked

- Brad's source file "Training Planning Notes_1.txt" was not found in the repository. This report uses the condensed notes in the session prompt.
- Provider pages were read through search extracts on 14 November 2026, not checked on screen.
- The new topic list is a proposal. No questions or lessons were written for it.

## Sources

- [P1] OpenAI, Projects in ChatGPT: help.openai.com/en/articles/10169521-projects-in-chatgpt
- [P2] OpenAI, Company knowledge in ChatGPT: help.openai.com/en/articles/12628342-company-knowledge-in-chatgpt
- [P3] OpenAI, Introducing company knowledge: openai.com/index/introducing-company-knowledge
- [P4] OpenAI, ChatGPT release notes (project-only memory): help.openai.com/en/articles/6825453-chatgpt-release-notes
- [C1] Anthropic, Manage project visibility and sharing: support.claude.com/en/articles/9519189
- [C2] Anthropic, Control project sharing for your organization: support.claude.com/en/articles/9927533
- [C3] Anthropic, Use enterprise search: support.claude.com/en/articles/12489464-use-enterprise-search
- [C4] Anthropic, Chat search and memory: support.claude.com/en/articles/11817273
