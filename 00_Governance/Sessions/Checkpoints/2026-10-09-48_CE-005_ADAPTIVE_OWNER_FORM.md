# CE-S048: adaptive owner discovery form

Date: 9 October 2026, Pacific/Auckland. Task: CE-005 REVIEW. Manifest: v1.44 REVIEW. Checkpoint status: saved working evidence, not master-content approval.

## 1. Request, authority and scope

Brad resumed from NEXT_SESSION.md and supplied detailed corrections to owner v0.1, ending: “Consider all of this and provide a successful solution.” Specific excerpts: Q6 should ask “what is the main AI tool you use for your business”; “Question 6, 7 and 8 could be much smaller”; Q10 must define active management; “there should be better instructions for this and also an undo function”; “not make the person fill out the entire first section again for each person”; “Think it through ... high end UI and UX design”. Brad suggested choices, contextual examples, clearer privacy/support/task wording, several repeated tasks, and removal of premature or context-free learning costs/scope/next-step decisions. He asked whether separate owner-operator/team forms would simplify logic.

Interpretation: authorised bounded local redesign/build of the owner form and fictional verification, with a complete question-by-question response. D55 records this scope. This supersedes the immediate passive owner-review task from D54. It is not revised-content approval, approval of a two-form owner architecture, permission for real client handling, or authority to open later tasks.

Recommendation implemented for Review: one adaptive owner form plus the existing separate individual staff form. Business control of an AI account does not prove several users; discover users separately. Clarity Engine assesses discovery before proposing possible approaches, learning support, costs, exclusions and scope for agreement. Consequential actions still need actual business authority. D05/D23 assessment requirements and D52 competency deferral remain unchanged.

## 2. Completed output and interaction decisions

Owner CE-005-DIS-007 v0.2 Review in `02_Discovery/Client-facing/Owner_Discovery/START_HERE.html`. All original numbered feedback is mapped in `02_Discovery/Internal/Full_Discovery/OWNER_FORM_REVISION.md`.

- Smaller names/plan fields; compact radio controls for one choice and checkboxes for several; persistent examples beneath text fields; text areas grow as answers get longer.
- Extra users listed within the relevant account; account control, plan, management, access and sign-in method separate. Only additional tools/separate accounts repeat account fields. Remove/Undo works beside the affected area, within the open session.
- Just me hides team guidance/awareness questions. Other-user access to a business account does not automatically classify the business as a team. Team policy/guidance is separate from actual awareness/checking of sharing.
- Storage choices allow several places, with an Other field. Backup places/management asked separately, without treating them as tested protection.
- Prior sharing remains even without current use; privacy asks for information types with examples, never private contents. Concerns use yes/no/unsure with detail only for Yes.
- Several repeated tasks collected as separate entries. Choice list comes from those entries, with Choose together at the meeting and Another task. Task details appear after a task is chosen. Switching tasks restores that task’s separate answers, rather than assigning another task’s answers to it.
- Desired improvement differs from an optional idea for making it happen. Roles/checker and human approvals remain. The repeated current-process/fallback question is removed from intake; later baseline manual-fallback checking remains required.
- Initial budget/time, exclusions and broad next-action choices removed; Clarity Engine prepares an informed proposal first. Owner learning methods allow several preferences.
- v0.1 import preserves original wording/answers, including the removed fields. Old non-matching free-text choice answers stay visible/editable. Hidden answered fields appear as earlier answers in review copies. Earlier task details and source answers remain in review reference sections.

Source contains 49 possible main/follow-up questions plus six folded note-handling fields. This includes conditional follow-ups and is not a required-answer count. Visible question numbering adapts. There is no measured completion-time claim.

The full and staff question maps are byte-identical to their preserved originals: 137 full source questions plus 14 setup checks; staff 18. Their HTML was regenerated because the shared review generator gained owner-only branches; full/staff regressions passed. Their wording/version states are unchanged.

## 3. Changed/new files

- Owner HTML and READ_ME_FIRST.md.
- `02_Discovery/Internal/Full_Discovery/owner-questions.json`, `owner-map.json`, new `owner-ui.mjs`, shared `build.mjs`.
- New `OWNER_FORM_REVISION.md`; revised `AUDIENCE_FORMS.md` v0.2 and README.md.
- New `owner-browser-48.mjs`, `staff-regression-48.mjs`, `full-regression-48.mjs`.
- Regenerated full/staff HTML; regenerated full/staff maps checked byte-identical.
- `00_Governance/PROJECT_MANIFEST.md` v1.44, `04_Memory_and_Knowledge/PROJECT_CONTEXT.md` v0.45, NEXT_SESSION.md, NEXT_SESSION_MANIFEST.md, this checkpoint and CE-R048 prompt.
- Fifteen original files preserved under `00_Governance/Sessions/Checkpoints/2026-10-09-48_ORIGINALS/` with their repository-relative paths. Existing uncommitted/untracked work was present before edits and was preserved; no Git reset, commit or push.

## 4. Checks and evidence

Evidence: `00_Governance/Sessions/Checkpoints/2026-10-09-48_CHECKS/`.

- `RESULTS.json`: owner conditional solo/team/account/privacy/task routing, multi-choice/unknown exclusivity, no-AI answer preservation, paid/manager/access follow-ups, account/task Remove/Undo, distinct task details, download/reopen, original v0.1 import/history, malformed import rejection, escaped/inert markup, correction save and acknowledgement reset, keyboard radios, mobile overflow and conditional printing. PASS; no browser errors or external requests.
- `staff/RESULTS.json`: existing staff account repeats/skip/save/reopen/import/corrections/keyboard/mobile/print regression. PASS; no browser errors or external requests.
- `full/RESULTS.json`: full 151 questions, six sections, repeats/skip/save/import/corrections/markup/mobile/print. PASS. Full v0.6 import was not repeated this session; prior CE-S047 evidence remains in `2026-10-09-47_CHECKS/LEGACY_RESULT.json` and the full import validator is unchanged.
- Fictional saved drafts, review/correction copies and PDFs are labelled fictional. No real client material used.
- Full and staff source maps compared byte-for-byte with originals and unchanged.
- Desktop full-page account/information/task captures, mobile capture and later desktop/mobile account viewports visually inspected. Fields/choices/examples are readable, aligned and fit the mobile viewport. No screen-reader or participant trial; these inspections do not establish independent completion or usability outcomes.
- Clarity read-through checked purposes, everyday wording, examples, choices, scope and permission boundaries. No unsupported provider settings/protection claims introduced. Privacy classifications and actual client permission remain follow-up evidence.
- Initial combined startup output was truncated. Relevant manifest header/current briefing/decisions/risk rows, audience sources, owner JSON and builder were then read in targeted sections. No inaccessible file was required for this change. No need to load confidential pilot material or old chat exports.
- Local temporary preview returned HTTP 200 at `http://127.0.0.1:8767/Owner_Discovery/START_HERE.html`. Codex browser-open returned queued; visible display is unconfirmed. The saved HTML itself was rendered and tested in Chrome.
- Outputs and handover paths saved/read back; manifest/pointer/index correspondence verified at close-out. Check scripts are reproducible using the existing Node/OpenSSL configuration and already installed Chrome/Playwright; nothing installed.

## 5. Current, limits and one next task

Current: CE-005 REVIEW. No build blocker. Revised content adoption: NOT CONFIRMED.

One next task: Brad reviews owner v0.2’s wording and solo-owner interactions before Sunday 11 October. Pending approval means the next action is review, not client deployment, automatic plan generation or CE-006.

Limits: no participant or screen-reader trial, measured completion time, actual business privacy/settings verification, real private data, client permission, account change, audio processing, installation, external sending, production hosting, commit/push or verified backup. Competency/CE-006+ remain BACKLOG. Undo history lasts only within an open session; downloaded drafts are manual files, not automatic backups. Costs, exact scope, exclusions, authoritative sources and manual recovery checks remain later assessment/plan work.

## 6. Model recommendation and continuation

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: Review beginner wording and the conditional solo-owner interactions before the Sunday meeting.

Exact name and medium support checked in current app tool metadata and [official OpenAI documentation](https://developers.openai.com/api/docs/models/gpt-6.1-sol) on 9 October 2026. This is a task-based recommendation, not a model switch or account-settings change.

Prompt: `00_Governance/Sessions/Prompts/2026-10-09-48_CE-R048.md`.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
