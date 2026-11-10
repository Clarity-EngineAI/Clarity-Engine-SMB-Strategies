# Setup plan coverage assessment: background

10 November 2026, 2:05 PM NZDT. CE-SETUPPLAN-COVERAGE-20261110. Status: assessment complete; recommended coverage agreed by Brad (D-SETUPPLAN-COVERAGE-20261110, chat question form, 10 November 2026, all five recommended options). Scope of that agreement: planning the setup plan changes only. Writer: Claude (Cursor). Companion to [ASSESSMENT.md](ASSESSMENT.md).

## 1. Scope and authority

- Brad's request (chat, 10 November 2026, 12:57 PM), recorded in `00_Governance/Sessions/Checkpoints/2026-11-10-SETUP_PLAN_COVERAGE_HANDOVER.md`: assess what happens when a business uses Cowork, Claude Desktop, Claude Code, ChatGPT desktop or browser, Codex; where the trusted folder linked to a desktop project is recorded; where the business voice and design style rules are; whether separate documents exist and whether the setup plan names them.
- Prompt: `00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_COVERAGE_ASSESSMENT.md`. Assessment only. No builder, card or sample changed.
- Approvals in force and kept: D-DOCHEADER-20261110 (header and setup plan look), D-OUTPUTSPLAN-20261103, D-PLATFORMCARDS-20261030, D-DOCSTYLE-MASTER-20261107, D-FORMNEXT-20261109, D-AIPOLICY-B1-20261107. Setup plan contents are not approved.

## 2. Local sources read

| Source | What it showed |
|---|---|
| Worktree `.claude/worktrees/chatgpt-business`, branch `claude/form-platforms-chatgpt-20261030` at 38f165ab: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/pack.py` | Eight topics in `FEATURES`; `SETUP_ORDER` groups them Protect first (training on chats, sharing, memory), Then set up (account instructions, projects, files), Apps last (desktop, phone). Optional workspace admin block. Profile, protection and consent pages. One card per plan (`card_for` picks by provider). No topic for folders, connected apps, permission mode, skills, voice or design rules |
| Same folder, `model.py` lines 43 to 55 | `platform.provider` is a single choice: "Pick the one the business uses most. You can add others later." `platform.devices`: Web browser, Mac app, Windows app, iPhone or iPad app, Android app, I don't know yet. No question about Cowork, Work, Codex, Claude Code, folders or connected apps |
| `platform_cards/chatgpt.json` v1.3, checked 4 November 2026 | Plans Free, Go, Plus, Pro, Business, Enterprise. Steps for all eight topics. Business admin block (members, roles, invites, discovery, auto-accept). Mac and Windows install notes. No apps, Work, Codex or folders |
| `platform_cards/claude.json` v0.4, checked 3 November 2026 | Plans Pro, Max, Team. Feature steps only for account instructions, projects and desktop app. Memory, files, training on chats, sharing and phone app have empty feature steps; Team adds memory, training and sharing steps. Pro and Max mostly Not checked. Source A3 (merged chat and Cowork) is cited but no topic covers Cowork |
| `revisions/CE-FORM-PLATFORMS-MACWIN-20261030/OUTPUTS_PLAN.md` (Approved as a plan, D-OUTPUTSPLAN-20261103) | Setup plan is output 1 of four; protection first, apps last; reads one client record and one card |
| `instruction_templates.py` line 18 | Instruction labels already include "Accepted voice" and "Permitted sources" |
| `09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/`, latest Mac guide `continuations/2026-10-25-f6a3-all-page-corrections/example/Claude_Setup_Mac_v0.8_Review.html` and pair `continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.2/` | Review, never accepted (S294 guide acceptance pending). Has "Find your working folder" and "Select only the checked folder" steps, a prepared workspace pack (`00 System` to `08 Drop Zone`, `HOW-THIS-WORKS.md`), `01 About Me/writing-voice.md`, `information-rules.md`, `05 Templates/brand-guide.md`, a "Writing voice and visual guidance" companion and a "Shared setup record" with "Workspace and reading" and "Voice and visual review" sections. Fictional example client only |
| `11_Training_and_Adoption/Review/CE-S259-GUIDE-STRATEGY-20261025-f7c2/STRATEGY_v0.1_Review.md` | Separates client material (accepted voice, brand guidance), product instructions and guide presentation, each versioned separately. Supports keeping voice and design rules as their own documents |
| `02_Discovery/Review/CE-S219-PLAN-EXAMPLE-20261022-d4b8/SETUP_AND_LEARNING_PLAN.md` | Earlier plan example asked "Where will work be saved?" (folder, readers, keeping period, recovery) and "the voice guide still needs testing" |
| `06_Project_Architecture/Assessments/CE-UI-103_PLATFORM_ASSESSMENT_REVIEW.md` (12 October 2026) | Connectors, plugins, Cowork and Claude Code mods described as separate product layers; read and write permissions are separate decisions |
| `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/AI_POLICY_TEMPLATE_v0.1_Review.md` | Approved master (D-AIPOLICY-B1-20261107), not cleared for a first paying client until Brad's own check. Part A: "Fill this in from the setup plan". Needs `{{policy.tools}}`. Section 1: ask before connecting AI to email, files or other software. Sections 2 and 3: what goes in and what stays out |
| `03_Security/CE-004_SECURITY_BASELINE.md` v0.2 (approved for the assessment specification only) | S02 data minimisation, S05 handling and destinations, S07 access and human control: intended versus available access, selected or excluded connections |
| `00_Governance/CE-136_WORKFLOW_SKILL_OPPORTUNITIES.md`, CE-OPP-136-05 | Client brand-kit method: Review, no method accepted, no build authority |
| AGENTS.md, Stage One direction | "Test and obtain client acceptance of a practical voice guide before choosing the first writing lesson"; brand guide and accepted voice are prerequisites for polished writing materials |
| Search for "trusted folder" across the project | No project file used the term before today |

## 3. Provider pages read on 10 November 2026

"Full" means the whole page was read. "Extract" means a search-result extract of the official page was read, not the whole page. Updated dates are as the page showed them today.

| Code | Page | Read | Page date |
|---|---|---|---|
| P1 | [Claude Cowork and chat are one Claude](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude) | Full | Updated over a week ago |
| P2 | [Get started with Claude Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork) | Full | Updated over a week ago |
| P3 | [Use Claude Cowork on web, desktop, and mobile](https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile) | Extract | Not shown |
| P4 | [Use Claude Cowork safely](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely) | Extract | Not shown |
| P5 | [Enterprise configuration for Claude Desktop](https://support.claude.com/en/articles/12622667-enterprise-configuration-for-claude-desktop) | Extract | Not shown |
| P6 | [Use connectors to extend Claude's capabilities](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities) | Extract | Not shown |
| P7 | [Get started with custom connectors using remote MCP](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) | Extract | Not shown |
| P8 | [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Extract | Not shown |
| P9 | [Provision and manage skills for your organization](https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization) | Extract | Not shown |
| P10 | [Set up your design system in Claude Design](https://support.claude.com/en/articles/14604397-set-up-your-design-system-in-claude-design) | Extract | Not shown |
| P11 | [Claude Design admin guide for Team and Enterprise plans](https://support.claude.com/en/articles/14604406-claude-design-admin-guide-for-team-and-enterprise-plans) | Extract | Not shown |
| P12 | [How do I change my model improvement privacy settings?](https://privacy.claude.com/id/articles/12109829) (Indonesian copy of the English page) and [Who can view my conversations?](https://support.claude.com/en/articles/8325621) | Extract | 3 August 2026 |
| P13 | [How Claude remembers your project (Claude Code)](https://code.claude.com/docs/en/memory) | Full (first section) | Not shown |
| O1 | [Moving to the new ChatGPT desktop app](https://help.openai.com/en/articles/20001276-moving-to-the-new-chatgpt-desktop-app) | Full | Updated 12 days ago |
| O2 | [ChatGPT Work and Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) | Full | Updated 4 days ago |
| O3 | [ChatGPT Work local security](https://learn.chatgpt.com/docs/enterprise/chatgpt-work-local-security) | Full (saved text) | Not shown |
| O4 | [Get started with ChatGPT Work](https://learn.chatgpt.com/docs/get-started-with-work) | Extract | Not shown |
| O5 | [Sandbox (Codex and Work)](https://learn.chatgpt.com/docs/sandboxing) | Extract | Not shown |
| O6 | [Custom instructions with AGENTS.md (Codex)](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | Extract | Not shown |
| O7 | [Connected apps in ChatGPT](https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt) | Extract | Not shown |
| O8 | [Admin controls, security, and compliance for plugins and apps](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-for-plugins-and-apps) | Full (saved text) | Updated 5 days ago |
| O9 | [Creating and editing documents, spreadsheets, and presentations with ChatGPT Work](https://help.openai.com/en/articles/20001278) | Extract | Updated 9 days ago |

Not a provider statement: a public GitHub issue ([anthropics/claude-code #90154](https://github.com/anthropics/claude-code/issues/90154)) reports that globally set "Trusted Cowork folders" did not carry into new sessions on Windows. Noted only as a reason to check folder access in a real account.

## 4. Product facts used

Claude
- Chat and Cowork merge into one conversation, rolling out to Pro, Max and Ultra on web, desktop and mobile; on Team (beta) and Enterprise where turned on. Folders given to Cowork are listed under "Trusted folders"; the save location is "Storage folder" in Settings. Connectors are in Customize, then Connectors. Permission setting: Auto is the default on Pro, Max, Ultra and Team; Manual on Enterprise. Scheduled tasks, skills and plugins are available. (P1)
- Cowork is on paid plans only. Local file access, browser use and computer use need Claude Desktop open. Folder instructions add context when a local folder is selected. Three modes (Manual, Auto, Skip). On Team and Enterprise, admins control whether automatic approval is offered. Sessions cannot be shared. (P2)
- Folders stay on the computer; Claude reaches only connected folders through the desktop app while it is open. Training follows the "Help improve our AI models" setting in Settings, then Privacy. Projects tied to a local folder support Cowork on desktop only. (P3)
- New Cowork tasks run on Anthropic's servers; local files Claude opens are processed there. Advice: a dedicated working folder rather than broad access. (P4)
- Enterprise can limit workspace folders to a list and mark a folder read only, in Organization settings, then Capabilities. Not confirmed for Team. (P5)
- On Team, an Owner or Primary Owner must add a connector for the organisation; each person then signs in. Only Owners can add custom connectors. (P6, P7)
- Skills on all plans; Team owners can provision a skill to everyone in Organization settings, then Plugins and skills. (P8, P9)
- Design systems (colours, fonts, components, layouts) in beta on Pro, Max, Ultra, Team and Enterprise; on by default except Enterprise. Owners share one as the organisation default. (P10, P11)
- Personal plans (Free, Pro, Max): Settings, then Privacy, "Help improve" switch; covers Claude Code sessions on those accounts. (P12)
- Claude Code reads CLAUDE.md files (organisation, user, project) and keeps its own auto memory. (P13)

ChatGPT
- The new desktop app holds Chat and Work under ChatGPT, plus Codex, on macOS and Windows. ChatGPT Classic remains. Codex history is separate from ChatGPT history. (O1)
- Work runs in the cloud on web and mobile. In the desktop app it can open a local folder when the plan and workspace allow; messages and task context may still be stored in the cloud. Admins control Work Cloud, Work Local and Codex Local separately in Workspace settings, then Permissions and roles. Scheduled and event-triggered tasks exist (not on Free or Go). (O2)
- Local work: relevant file excerpts may be sent to OpenAI; file access, computer use, browsers and connected apps have different permissions. (O3)
- Codex and local Work run inside a sandbox; the desktop app's permissions control offers Ask for approval, Approve for me and Full access. Codex reads AGENTS.md files. (O5, O6)
- Connected apps: Settings, then Plugins. In Business, apps are enabled by default; admins change availability in Admin Console, then Plugins. A plugin can include skills. (O7, O8)
- Work can follow an attached brand guide, master deck or template. No built-in brand store was found. (O9)

## 5. Coverage table with sources

Card codes: chatgpt.json v1.3 (C) and claude.json v0.4 (A). Pack: `pack.py`.

| Product | Account | Projects | Folders and files | Connected apps | Instructions | Memory | Training | Sharing | Admin | Sources |
|---|---|---|---|---|---|---|---|---|---|---|
| ChatGPT in a browser | Yes: profile page | Yes | Yes: files | No | Yes: account and project | Yes | Yes | Yes | Part: Business only; not apps, Work or Codex permissions | C features and plans; pack profile; O7, O8 |
| ChatGPT desktop app | Part: install and sign-in only | Part: follows browser | No: Work local folder | No | Part: checks instructions show | Part | Part | Part | No: Work Local and Codex Local | C desktop_app, computers (menus not compared); O1, O2 |
| Codex | No | No | No | No | No: AGENTS.md | No | No | No | No | O1, O2, O5, O6 |
| Claude in a browser | Yes | Yes | Part: files Not checked on every plan | No | Yes: account, project, Team organisation | Part: Team only | Part: Team only; personal "Help improve" switch missing | Part: Team only | Part: Team only; not connectors, skills, design systems, capabilities | A features and plans; P6, P8, P12 |
| Claude Desktop | Part | Part | No: Trusted folders | No: local connectors | Part | Part | Part | Part | No: folder controls | A desktop_app, computers; P1, P3, P5 |
| Cowork | No | No: local-folder projects | No | No | No: folder instructions | No: shared with chat | Part: follows account setting | Not used: sessions cannot be shared | No: approval mode, web search | A source A3 only; P1, P2 |
| Claude Code | No | No | No | No | No: CLAUDE.md | No: auto memory | No | No | No | P12, P13 |
| Phone apps | Part: ChatGPT only | No | Not used | No | Part: ChatGPT only | Not used: follows account | Part: ChatGPT setting applies on phone | Not used | Not used | C phone_app; A phone_app empty |

## 6. Other findings for the card recheck

- Claude card lacks the Ultra plan (P1, P2 list Pro, Max, Ultra). Form choices for `platform.plan_claude` match the card, so Ultra is also missing there.
- ChatGPT Pro now has tiers ($100, $200, $500 named in O2); the card has one Pro plan.
- ChatGPT desktop steps describe installing the app; the app now also holds Work and Codex (O1).
- Both cards' recheck date is 28 January 2027. Products changed materially within the last month, so an earlier recheck is advised before the next build.

## 7. Recommendation detail

As in ASSESSMENT.md. Design notes for the later planning session, not decisions:
- One client record already reaches every page. Joining more than one card means `card_for` returns a list, and the "at a glance" page reads a new multi-select of services and surfaces in use. Form change needs its own approval (D-FORMNEXT-20261109 covers the current form direction only).
- New topics would join `SETUP_ORDER` group 1. Each card gains `connected_apps`, `folders` and `permission_mode` entries with plan states, so "Not checked" prints "Check before setting up" until researched. The safety rule that unchecked topics never print steps stays.
- The "Business rules" page reads document references (name, version, status, where kept in the AI) from the record; it never copies the documents' contents.
- Reuse from October: folder step wording, workspace folder map, information rules (now the AI policy's sections 2 and 3), voice and visual review checks.

## 8. Checks and limits

- Every product statement in ASSESSMENT.md has a dated source above. Every "No" names where it would go (ASSESSMENT.md, after the table).
- No account, computer or app was opened. Nothing was tested in a real ChatGPT or Claude account.
- Several pages were read as search extracts, not whole pages (marked in section 3). Exact menu names, such as "Trusted folders" versus "Trusted Cowork folders", need a real account check.
- Read through once as a non-technical owner: plain words, no codes in the main text, one table each for coverage and documents. A read-through is not a participant trial.
- Em dashes in both files: 0.
