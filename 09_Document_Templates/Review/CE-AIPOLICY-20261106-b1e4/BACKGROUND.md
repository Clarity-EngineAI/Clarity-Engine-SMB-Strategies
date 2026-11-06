# AI policy (staff agreement): background

6 November 2026, 11:58 PM NZDT. Task B1 (`12_Business/Marketing/WEBSITE_STRATEGY_V2.md` section 12). ID CE-AIPOLICY-20261106-b1e4. Version 0.1. Status: Approved as a master standard, 7 November 2026 (D-AIPOLICY-B1-20261107, section 8). Files keep their `_Review` names until a rename is agreed, so links stay valid.

In plain words: why the policy says what it says, where each point came from, and what was and was not checked. The client never sees this page.

Files:
- Template and filling guide: [AI_POLICY_TEMPLATE_v0.1_Review.md](AI_POLICY_TEMPLATE_v0.1_Review.md)
- Filled example (building company from the website): [example/AI_POLICY_EXAMPLE_BUILDER_v0.1_Review.html](example/AI_POLICY_EXAMPLE_BUILDER_v0.1_Review.html)
- Check evidence: `shots/` (A4 print as PDF and pages, desktop 1280 and phone 375 screenshots)

## 1. Purpose

The website promises every client "an AI policy (staff agreement): what goes in, what stays out, and who checks. Your team reads it and agrees to it" (`01_Brand_System/Website_Mockup_v12/index.html` line 297; Tailored setup row line 173). Strategy v2 places it in stage 2: "draft the AI policy (staff agreement). Your part: ... agree the policy with your team" (`WEBSITE_STRATEGY_V2.md` line 98). It did not exist (`12_Business/Operations/README.md`).

## 2. Requirements and acceptance checks

| # | Requirement | Source | Result |
|---|---|---|---|
| R1 | Covers what goes in, what stays out and who checks, using those words | Website line 297 | Pass. Sections 2, 3 and 4 use those headings. |
| R2 | Team reads it and signs it | Website line 297; strategy line 98 | Pass. Agreement section with staff and owner fields. |
| R3 | One to two printed pages; an owner can read it alone | B1 prompt; AGENTS.md client-facing copy | Pass. Example prints on two A4 pages (`shots/example-a4.pdf`). |
| R4 | Plain NZ English; no codes, jargon, em dashes or draft labels in the reader's copy | AGENTS.md style rules | Pass by read-through and search: 0 em dashes; no codes in Part B or the example. |
| R5 | Reusable: client facts are fields, not baked in | AGENTS.md master and client boundary | Pass. Ten fields, each with Ask this, Write down this and If it's missing. |
| R6 | Matches the website's builder walkthrough (who checks each step, what stays private, what is kept human) | Website lines 240 to 270 | Pass. Checker table, "address stays in the job system", "margins never go in", kept-human list all carried over. |
| R7 | People keep consequential decisions; AI never sends, pays, signs or agrees | AGENTS.md core controls; CE-004 R04 | Pass. Section 4. |
| R8 | Work only in the business accounts that were set up and checked | CE-004 S03, S05; tool research below | Pass. Section 1, and Part A check 3. |
| R9 | Clear, blame-free path when something goes wrong, without improvising | CE-004 section 4 steps 1 to 4 | Pass. Section 6: stop, tell, write down; owner decides. |
| R10 | Brand: Clarity Engine named; client is the subject; approved document style | AGENTS.md; `GUIDE_AND_DOCUMENT_STYLE.md` | Pass with two noted departures (section 5). |
| R11 | Accessible: labelled form fields, readable contrast, works on a phone | Design and quality rules | Pass. All 5 fields labelled (browser accessibility tree); lowest text contrast 5.8 to 1 (link on yellow); no sideways scroll at 375 px; brand fonts load. |
| R12 | No legal advice; Privacy Act only as plain pointers to the Privacy Commissioner | B1 prompt approvals | Pass. One pointer (serious-harm breach reporting) and a link to privacy.org.nz. |

## 3. Sources checked (6 November 2026)

NZ guidance:

| Source | What it says | How it is used |
|---|---|---|
| [OPC, AI and the Information Privacy Principles](https://www.privacy.org.nz/resources-and-learning/a-z-topics/ai/) (September 2023, still current) | Privacy Act applies to AI use. Keep prompts secure (IPP5). "If in doubt, we recommend you do not use AI tools to handle personal information." | "Use only what the task needs" and "Not sure? Leave it out". |
| [OPC guidance PDF](https://www.privacy.org.nz/assets/New-order/Resources-/Publications/Guidance-resources/AI-Guidance-Resources-/AI-and-the-Information-Privacy-Principles.pdf) | Expectations include senior leadership approval, transparency about how AI is used, human review before acting on outputs, and not letting the tool retain or disclose personal information. | Owner signs first; "Be honest about it"; "Who checks"; business accounts only. |
| [OPC, Privacy Act principles](https://www.privacy.org.nz/privacy-principles/) | IPP3A (telling people when you collect their information from someone else) in force from 1 May 2026. | Not in the staff policy. Noted for the owner-side setup work; see open question 3. |
| [OPC, privacy breaches](https://www.privacy.org.nz/responsibilities/privacy-breaches/) | A breach that has caused or is likely to cause serious harm must be notified to the Commissioner and affected people as soon as practicable. | Section 6 "Good to know" line. |

The five "works with" tools (business plans versus personal plans):

| Tool | Business plan | Personal plan | Source (official unless marked) |
|---|---|---|---|
| ChatGPT | Business, Enterprise, Edu: not used for training by default | Free, Plus, Pro: "Improve the model for everyone" is on by default; can be turned off; feedback can still be used | [openai.com/business-data](https://openai.com/business-data/); [Data controls in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) |
| Claude | Team, Enterprise, API: not used for training by default; feedback ratings can be used | Free, Pro, Max: user chooses; on means up to 5-year retention | [Anthropic privacy centre](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training); [consumer terms update](https://www.anthropic.com/news/updates-to-our-consumer-terms) |
| Gemini | Workspace with Gemini: not used for training or human review outside the organisation without permission | Personal: with Keep Activity on, chats can train models and be read by human reviewers | [Workspace privacy hub](https://knowledge.workspace.google.com/admin/generative-ai/generative-ai-in-google-workspace-privacy-hub); [Gemini Apps privacy hub](https://support.google.com/gemini/answer/13594961?hl=en) |
| Copilot | Work or school (Entra) account: enterprise data protection, not used to train foundation models | Personal: older app had a training opt-out; new app (18 August 2026) is stated not to train on prompts. Secondary source for the new-app statement | [Microsoft Learn, enterprise data protection](https://learn.microsoft.com/en-us/microsoft-365/copilot/enterprise-data-protection); [Copilot privacy controls](https://support.microsoft.com/en-us/microsoft-copilot/microsoft-copilot-privacy-controls); Nonimo guide (secondary) |
| Grok | Business, Enterprise: business data not used for training; deleted within 30 days | Personal: "Improve the model" setting; training is the normal case until switched off. Secondary source for settings detail | [xAI enterprise FAQ](https://x.ai/legal/faq-enterprise); aitermstracker.com (secondary) |

What this supports: the one rule every tool shares is that business plans are not trained on by default, while personal plans vary and often are. So the policy says "work accounts only" rather than listing settings per tool. Public pages describe products; they do not prove a client's settings. Those are checked at setup (CE-004 S03, S05).

## 4. Links to existing material

- `03_Security/CE-004_SECURITY_BASELINE.md` (Approved, assessment method): S02 minimisation, S03 account identity, S05 handling, S08 checking, R04 consequential actions, section 4 stop and escalate. The policy is the staff-facing short form of these; it does not replace the assessment.
- `03_Security/CE-005_CLIENT_PRIVACY_DRAFT.md` covers Clarity Engine's own handling of client files. Separate document; not duplicated.
- No existing AI policy or staff agreement was found in `03_Security/`, `09_Document_Templates/` or `12_Business/`.

## 5. Design notes

- Built to `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`: numbered topic boxes, yellow heading rule, Do this (mint), Good to know (yellow), Write down this (lilac), Who must agree (grey), PP Frama and PP Neue Montreal, logo lockup from master files.
- Departure 1: "What stays out" uses a deep red outline (the colour record's "problem" colour) instead of a fill, so the "never" list stands apart. Text stays dark red on white.
- Departure 2: no "What we found" page or Print button. A policy has no findings to gather; the browser's own print gives two A4 pages. The footer is hidden in print because the logo and the privacy link already appear on the page.
- Print packs short lists into two columns to fit two pages. On screen they are one column.
- Fonts load from `01_Brand_System/Current/fonts/web/`, which is kept out of git under the font licence. A copy saved elsewhere will fall back to a plain sans-serif.

## 6. Open questions for Brad

1. Should an employment or privacy adviser read the agreement wording before the first paying client uses it? Recommended: yes, once, before first client use. It asks staff to agree to rules at work, and how that sits with employment agreements is outside our scope.
2. Contractors: the policy applies to "everyone who does work for" the business. Keep that, or staff only?
3. IPP3A and customer notices (telling customers the business uses AI) are owner-side, not staff rules. Recommended: cover in the setup plan, not this policy.

Brad's answers, 7 November 2026:
1. Adviser read: "No, I will do my own assessment and confirm it's good to go. For now approve it and will circle back on this later." Recorded: no adviser read required by the project. Brad's own assessment is still to come; until he confirms it, the policy is not cleared for the first paying client.
2. Contractors: "Staff and contractors." Wording kept as is.
3. Telling customers: "approved." Covered in the setup plan, not in this policy.

## 7. Limits

- No reader test was run. Nobody outside the project has read the policy or filled in the template.
- No legal review. The policy is not legal advice.
- Tool facts are from public pages on 6 November 2026 and will change. Recheck before each client setup.
- The template is Markdown; there is no builder that fills it into the styled HTML yet. The example was made by hand.
- Print checked in Chrome only (A4, two pages). Not printed on paper. Safari and Firefox not checked.

## 8. Approval record

- ID: D-AIPOLICY-B1-20261107. Date: 7 November 2026. Approver: Brad Friis, in chat.
- Words: "for now approove it and will circle back on this later" (answer 1), with answers 2 and 3 above.
- Scope: the template (v0.1) and the filled builder example as the master AI policy standard. No changes were requested.
- Not covered: use with a real client before Brad's own assessment is confirmed; legal advice; prices; any client data.
- Still open: Brad's own assessment; reader test; Safari and Firefox print; a builder that fills the template into the styled page; renaming files from `_Review`.
