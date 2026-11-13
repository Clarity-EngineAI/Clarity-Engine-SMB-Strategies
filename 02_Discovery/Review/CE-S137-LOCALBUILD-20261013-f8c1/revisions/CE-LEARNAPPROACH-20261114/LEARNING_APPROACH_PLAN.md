# Learning approach: the whole cycle

Saturday 14 November 2026, 10:49 AM NZDT. Updated Saturday 14 November 2026, 12:51 PM NZDT. Task CE-LEARNAPPROACH-20261114. Writer: Claude (Cursor). Status: PATH CONFIRMED pending specimen match; training-system strategy Review (CE-TRAININGSYSTEM-20261114). Plan only. Nothing is built. Confirming this does not approve building, account changes or client use.

**Done:** Brad confirmed per-topic packs (not three whole courses). Training-system strategy written: `../CE-TRAININGSYSTEM-20261114/TRAINING_SYSTEM_STRATEGY.md`. Specimen updated with Sam assembly and card-currency sketch: `SPECIMEN.md`.
**Next:** Brad confirms the training-system strategy (or names changes).
**Decision needed:** confirm the training-system strategy?

## In plain words

After the big questionnaire with you and the owner, each staff member does a short skills check on their phone. From those answers (and the owner's answers) Clarity Engine makes a personal training plan. Lessons never ask someone to invent from scratch: they get a few ready options, copy and paste, then harder steps only when they show they can. When someone improves a workflow, you check it and share the approved version so the team uses the same steps. You watch progress from Clarity Engine's own records plus, on paid team plans, the AI product's usage screens. Built-in study or learning modes can help practice, but they do not replace the check or the written plan.

Service order stays: assess, make safe, train, then workflows (website strategy stages and the approved training-plan path).

## Recommended path (one line)

Keep the staff check as a form; give each person a private learning project and one shared workflows project; teach with a breadcrumb ladder; use study or learning modes only as optional practice; report progress from Clarity Engine records, not from reading people's chats.

**Why:** the form already has privacy, scoring and a phone shape approved. Chatbots drift, skip questions and do not reliably return structured answers to you. Study mode on ChatGPT cannot run inside Projects or custom GPTs. Product admin screens show who is using the tool, not who finished which lesson.

**Main cons:** more of Clarity Engine still has to be built (staff check, focus pages, progress boxes). An "agent runs the quiz" demo would look faster on day one, then fail privacy, scoring and hand-back. Shared workflow projects need a Business or Team plan (or careful sharing on personal plans with tight limits).

**Alternatives in one line each:**
- Agent-run staff check inside ChatGPT or Claude: lost structured scoring, privacy and a clean hand-back to your Mac.
- One shared learning project for everyone: lost privacy of skill levels and personal starting points.
- Rely on product analytics for training progress: those screens do not show lesson completion or chat contents.
- Skip per-person projects: people restart from scratch and cannot keep their reply style and plan together.

## The full cycle (who does what)

| Step | Who or what does it | How (hand / semi / AI) |
|---|---|---|
| 1. Big questionnaire with the owner | Brad runs it with the owner. Form saves answers. | Hand + form |
| 2. Setup plan (make the account safe) | Clarity Engine builds from finished form + card. Brad reviews and walks the owner through changes. Owner (or IT) changes the account. | Semi-automated |
| 3. Owner training plan version 1 | Clarity Engine builds from form + card. Brad walks the first lessons; owner continues alone. | Semi-automated |
| 4. Staff skills check | Each staff member uses their own link on their phone. Form scores topics. | Semi-automated (form). Not an AI agent on the recommended path |
| 5. Group list and personal focus pages | Clarity Engine builds from check answers + card. Brad reviews. Email drafts wait for Brad to send. | Semi-automated |
| 6. Reply style for staff | Staff pick one of the 4 styles in the check (change to approved strategy). Lesson uses that choice. | Semi-automated |
| 7. Lessons (breadcrumb ladder) | Person follows Do this, Check this, Expected result. Options to copy, then harder steps when ready. | Hand by the learner; Brad only if stuck |
| 8. Optional practice in study / learning mode | Person turns on the mode in a normal chat (see product notes). Feeds their focus topics and materials. | AI-assisted practice |
| 9. Personal learning project | Brad or Clarity Engine creates one private project per person with their plan, style and start topics. Person works inside it for ongoing lessons. | Semi-automated setup; person uses it |
| 10. Shared workflow library | Brad (or Clarity Engine with Brad's check) keeps one shared project of approved workflows. | Semi-automated |
| 11. Staff improves a workflow | Staff copies the approved steps, edits, and sends the new version to Brad (named chat or file). | Hand |
| 12. Brad checks and shares | Brad checks privacy and quality, then replaces the library copy. Staff are told the new version. | Hand |
| 13. Progress Brad can see | Clarity Engine: focus topics, "done once" / "can do it alone", 6-week retest. Product admin: usage only on Team / Business / Enterprise. | Semi-automated records + product screens |
| 14. Retest | Same check after about 6 weeks. Person sees before and after; owner sees group summary only. | Semi-automated |

Nobody is asked to invent a lesson, a workflow or a reply style from a blank page.

## Agent-run questionnaire versus the existing form

| | Form (approved strategy) | AI agent in ChatGPT or Claude |
|---|---|---|
| Setup | Build once inside the existing form; each person gets a link | Custom GPT, Project instructions, or a Skills file per business; recreate when the product changes |
| Reliability | Fixed questions, fixed scores, "I don't know" always allowed | Chat can skip, rephrase, flatter or invent; hard to score the same way twice |
| Answers back to Brad | Saved in the client folder against the `people` list | Export, paste or screenshot; easy to lose structure |
| Cost | Clarity Engine build time; no extra AI seat for the quiz | Uses the person's message limits; custom GPT creation needs a Business / Enterprise / Edu workspace on ChatGPT for new GPTs |
| Failure cases | Link or hosting not ready yet (already an open decision) | Wrong account, shared login, Study mode unavailable in GPTs/Projects, owner reading private chats, incomplete answers |
| Privacy | First screen states who sees what (already approved) | Chat history may sit where admins or shared-account users can see it unless carefully designed |

**Recommend: keep the form for the scored check.** An AI agent is fine later as a practice coach after the check, not as the check itself.

## Shared workflow library

**Where it lives (recommended):** one shared Project named for the business, for example "Approved workflows", inside the business's ChatGPT Business or Claude Team / Enterprise workspace.

- **ChatGPT:** shared projects are available on Free, Go, Plus, Pro, Business, Enterprise and Edu (checked 14 November 2026). Business and Enterprise are still the right home for work so chats stay in the company workspace. File and collaborator limits are tight on Free (5 files, 5 people).
- **Claude:** project sharing with the organisation needs Team or Enterprise. Free and Pro can keep a private project and share copies another way (email or file), which is weaker.

**How an improvement is sent in:** staff duplicate the approved steps into a chat or file named "Proposed: [workflow name]", then tell Brad (or use a private "Inbox for Brad" project only Brad can edit).

**How Brad checks and shares:** Brad reads for privacy, correctness and Clarity Engine brand rules, then replaces the file or project instructions in the shared library and notes the date in a short CHANGE log at the top of the library instructions.

**Version control kept simple:** one current copy only in the shared project. Old versions stay as dated files in Brad's client folder on his Mac, not as many live copies. No Git required for staff.

**Alternatives:** a shared custom GPT (ChatGPT Business+) that only knows approved workflows; or a shared prompts folder outside the AI. Both work; the shared Project is clearer for beginners because files and chats sit together.

## Reporting to Brad

What you can actually see:

### Clarity Engine records (every plan)

- Each person's focus topics and whether a lesson is "done once" or "can do it alone".
- Group summary and retest change (no names on levels for the owner, per D-STAFFCHECK-20261102).
- Setup problems by name (owner must fix the account).

This is the only place that shows training progress. It needs the staff check and focus pages built.

### ChatGPT product screens

| Plan | What Brad can see | Route | Consent note |
|---|---|---|---|
| Free, Go, Plus, Pro | No workspace admin analytics. Only what the person shares. | Person's own account | Tell staff if Brad will look at anything they send |
| Business | Usage analytics and spend controls: active users, messages, credits, member-level usage, project and GPT activity. Not chat text. | Admin console / workspace analytics | Tell staff that usage (not chat contents) is visible to admins |
| Enterprise, Edu | Richer workspace analytics and exports; still not message text in the analytics view. Compliance tools are separate. | Admin Console Usage and Insights | Same; anything beyond usage needs its own authority |

Sources: OpenAI help on study mode, Business overview, Business release notes (workspace analytics for Business, April 2026), Enterprise workspace analytics, Business pricing comparison (Study mode, analytics). Checked 14 November 2026.

### Claude product screens

| Plan | What Brad can see | Route | Consent note |
|---|---|---|---|
| Free, Pro, Max, Ultra | No organisation analytics. Only what the person shares. | Person's own account | Tell staff if Brad will look at anything they send |
| Team | Owners and Primary Owners: usage analytics (active members, chats, projects, skills, and more). Not chat text. | Settings → Analytics | Tell staff that usage is visible to owners |
| Enterprise | Same family of analytics, plus Admin roles and Analytics API. Not chat text in the analytics dashboard. | Settings → Analytics | Same |

Source: Anthropic help "View usage analytics for Team and Enterprise plans". Checked 14 November 2026.

**Do not promise:** reading private chats, automatic lesson completion from the AI vendor, or monitoring anything outside what staff knowingly share.

## Breadcrumb ladder

| Step | What the person does | Ready for the next step when |
|---|---|---|
| 1. Copy and paste | Pick one of a few written options. See what each means and what it must include (for example NZ English, no em dashes). Paste it. | Check this shows the expected result |
| 2. Choose and edit | Same options, change one or two details for their job | They edit without asking what the options mean |
| 3. Fill a skeleton | A short template with blanks (audience, facts, check) | They fill blanks correctly on their own work |
| 4. Write their own | Still with the must-include list beside them | "Can do it alone" at the next check-in |

This replaces teaching-requirements check 12 ("Your turn" with no example). The example stays available; difficulty rises only with evidence.

## Learning modes and per-person projects

### ChatGPT Study mode

- Available across ChatGPT plans on web, iOS and Android (OpenAI help, checked 14 November 2026).
- Guides with questions, layered explanations and quizzes. Can use uploads and Memory when those are on.
- **Not available in Temporary Chats, custom GPTs or Projects.** Practice that needs Study mode must be a normal chat, not inside the learning project.
- You can feed a person's information in the first message (level, topics, reply style) and by upload. Memory may personalise further if enabled and agreed.

### Claude Learning

- Anthropic launched Learning mode for Claude for Education (guides rather than answers), tied to Projects in that announcement.
- Personalisation today is Instructions, Project instructions and Skills (Anthropic help, checked 14 November 2026). Third-party notes say older Styles moved toward Skills and that a Learning skill may remain in the directory; that migration was not re-checked inside a live Claude account today.
- Claude Code has a separate "Learning" output style for developers. That is not the staff training path.

### Matt Pocock /teach (and similar)

- A third-party skill for Claude Code, not an Anthropic business feature. Useful as research; do not make Clarity Engine depend on it without a separate decision.

### Per-person learning project?

**Recommend: yes, one private project per staff member**, plus one shared "Approved workflows" project for the business.

- Holds their focus topics, reply style, and "where we got to" notes.
- On Claude Free, the account limit is five projects, so a small team can hit the ceiling; Business / Team plans are the intended home.
- On ChatGPT, projects are available on free and paid plans; work should still sit in the business workspace when the business has one.

Do not put skill scores in a project the owner can open. Follow the approved privacy rule.

## What changes in work already approved

| Asset | Change if this path is confirmed | Still waits |
|---|---|---|
| Staff skills check (D-STAFFCHECK-20261102) | Add reply-style choice (same 4 options as the owner). Keep form-based delivery. Note optional later "practice coach" is not the check. | Building the check, hosting, sending |
| Outputs plan outputs 2 and 4 (D-OUTPUTSPLAN-20261103) | Output 2 stays owner training plan first; group list still from the check. Output 4 adds reply style and points to the personal learning project. Add a later output or appendix for the shared workflow library process. | Building |
| Training plan path (D-TRAININGPLAN-PATH-20261114) | Still correct for owner version 1. Staff plans follow once the check exists. | Building the training plan after teaching requirements |
| Teaching requirements (on hold) | Rewrite: fix check 12 for breadcrumbs; require options before free writing; lessons driven by that person's answers; staff reply style. Keep sources; keep Do this, Check this, Expected result. | Rewrite session, then Brad's review |

## What confirming permits and what still waits

**Confirming permits:** rewriting the teaching requirements to match this path; planning the small staff-check and outputs-plan wording changes in their own sessions.

**Still waits:** building anything; client use; choosing hosting for the staff check; account changes; turning on monitoring; approving a third-party teach skill as standard.

## What is not checked

- No live click-through of Study mode, Claude Skills directory, or admin analytics inside a real business account today (desk research on vendor pages only).
- Custom GPT creation limits on personal ChatGPT accounts (vendor help says new GPT creation is not available on personal Free, Go, Plus and Pro; Business / Enterprise / Edu depend on workspace settings).
- Exact Claude "Learning" skill availability on every plan after the Styles-to-Skills move.
- Whether the form's assigned link can host the staff check (already open in the staff-check strategy).
- Reader testing with a real beginner or staff member.

## Live sources (checked 14 November 2026)

1. OpenAI Help: Using study mode in ChatGPT — https://help.openai.com/en/articles/11780217-using-study-mode-in-chatgpt
2. OpenAI: Introducing study mode — https://openai.com/index/chatgpt-study-mode/
3. OpenAI Help: Projects in ChatGPT — https://help.openai.com/en/articles/10169521-projects-in-chatgpt
4. OpenAI Help: ChatGPT Business overview — https://help.openai.com/en/articles/8792828-chatgpt-business-overview
5. OpenAI Help: ChatGPT Business release notes (workspace analytics; project sharing) — https://help.openai.com/en/articles/11391654-chatgpt-business-release-notes
6. OpenAI Help: Workspace analytics for ChatGPT Enterprise and Edu — https://help.openai.com/en/articles/10875114-workspace-analytics-for-chatgpt-enterprise-and-edu
7. OpenAI Help: Managing data, sharing, and privacy in ChatGPT Business — https://help.openai.com/en/articles/8798634-managing-data-sharing-and-privacy-in-chatgpt-business
8. OpenAI: Business pricing (feature comparison including Study mode and analytics) — https://openai.com/business/pricing/
9. OpenAI Help: GPTs in ChatGPT — https://help.openai.com/en/articles/8554407-gpts-in-chatgpt
10. Anthropic: Introducing Claude for Education (Learning mode) — https://www.anthropic.com/news/introducing-claude-for-education
11. Anthropic Help: How can I create and manage projects? — https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects
12. Anthropic Help: Understanding Claude's personalization features — https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features
13. Anthropic Help: View usage analytics for Team and Enterprise plans — https://support.claude.com/en/articles/12883420-view-usage-analytics-for-team-and-enterprise-plans
14. Anthropic Docs: Skills overview — https://claude.com/docs/skills/overview

Project sources: staff check strategy; outputs plan; training plan plan; teaching requirements (on hold); `model.py` reply styles; ChatGPT card 1.7 and Claude card 0.7; `00_Governance/PROJECT_SCOPE_SUMMARY.md` (form-first and website stages).
