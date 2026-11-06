# Owner and staff discovery forms

Version 0.3 | Review | 10 October 2026, Pacific/Auckland.

Current pack: owner v0.4, staff v0.2, full v0.3. D80 / CE-R072 authorises local finalisation. Read [OWNER_FORM_REVISION.md](OWNER_FORM_REVISION.md) and the [handling record](../../../03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md) for current permissions, release blockers and CE-S074 checks. Prior version/check statements below are historical coverage evidence, not current release authority.

## Purpose and authority

- CE-005-DIS-007: short first-meeting form for a business owner and/or IT manager. Priority is Brad's Sunday meeting with a solo business owner, 11 October 2026. No business facts have been supplied or prefilled.
- CE-005-DIS-008: separate, shorter form for individual staff input. It gathers their experience, work and support needs. It does not ask them to approve business spending, settings or data handling.
- CE-005-DIS-006 v0.2: retained full follow-up form. Its 137 source questions and 14 setup checks are unchanged; its intro now allows individual completion.
- Owner/master approver: Brad Friis. Authority: D54/CE-S047 for the separate audience forms; D55/CE-S048 for owner wording, conditional controls and discovery-first planning. All revised/new content remains Review, not an approved master standard. Client discovery permission is separate from master approval and must be established for the actual meeting method.
- Inputs: shared question record v0.7 (question bodies unchanged from v0.6), background v0.5, guide v0.6, CE-004 discovery/security assessment specification v0.2 and existing local interactive form behaviour. No competency bank used.

## Files and maintenance

Client forms: `../../Client-facing/Owner_Discovery/START_HERE.html` and `../../Client-facing/Staff_Discovery/START_HERE.html`, each with short opening instructions. Sources: `owner-questions.json` and `staff-questions.json`. Generated `owner-map.json` / `staff-map.json` record question sources. Shared build: `build.mjs owner`, `build.mjs staff` or `build.mjs` for the full form. Use the same existing Node/OpenSSL configuration described in README. No new packages.

The owner v0.4 source contains 97 possible questions/follow-ups across four sections, with five permission fields and conditional questions shown only when relevant. Staff v0.2 retains 18 questions in three sections, plus six note fields. Owner account repeats add an account’s relevant fields, rather than duplicating staff/business details. Owner No hides current-use questions and preserves answers; prior sharing is still asked. Completion time remains unmeasured.

Read [OWNER_FORM_REVISION.md](OWNER_FORM_REVISION.md) for the full feedback mapping, one adaptive owner-form recommendation, field/branch choices, saved-draft compatibility and Ask/Check/Write/Next actions. The owner uses radios, checkboxes, shorter fields and a task list with a linked task choice. Staff/full questionnaire wording and behaviour are preserved; shared privacy/storage presentation is updated.

One account entry represents one AI tool/account, including another separate account with the same provider. Who controls an account is separate from who uses it. Business control does not imply several staff. Ask about access, then list roles and sign-in method only if relevant. The owner’s team-guidance/awareness questions are hidden for Just me. Do not infer protections from account/plan labels. Shared privacy/storage text is embedded; actual controls and release approval remain separate. No provider-setting instructions are supplied.

Owner task changes preserve a separate set of details per task. Account/task removal has session Undo. Saving/reopening retains answers; opening a different draft ends Undo history. Imported v0.1 original answers and wording are retained, including removed budget/scope/next-action questions. Old text that does not match new choices remains visible for review. Inactive answered fields are labelled earlier answers in review copies.
Changes to source wording require rebuilding the matching form. Preserve previous versions first. Existing full-form v0.6 drafts remain readable by the v0.7-source full form; owner/staff drafts use different kinds and cannot replace each other's answers. Saved client records belong outside this master repository. Test files contain fictional data only.

## Run the Sunday meeting

### Before collecting answers

- **Ask:** who agrees to the review, what may be discussed, whether written notes are allowed, who may read answers, where they may be kept and for how long. Record each answer under “Before you start”. The actual respondent, Brad and any other permitted recipient must be covered by that agreement.
- **Check:** the person can authorise the agreed scope. Check the device, note destination, permitted readers, preservation and help route for this human-only method using the approved baseline. A typed answer alone is not a verified protection. An AI service unused in this meeting does not need an account inspection just to list it.
- **Write down:** date, person/role, scope, permitted handling, actual observation/reference and any restriction in the agreed client record. Names/sign-in details are not needed for the provider inventory beyond necessary responsibility information.
- **If missing:** discuss only an expressly agreed general scope, without private examples. Hold affected collection or saving until permission and controls are clear. Ask the owner or their nominated support/adviser. No notes permission means no saved answer record. Do not upload answers, record audio, collect documents or change tools without separate authority.

### Ask and reuse

- **Ask:** start with the business, then AI accounts. Ask one question at a time. A solo owner can answer “Me” or “Just me”; reuse that role when recording ownership. Do not ask for staff responses where there are no staff.
- **Check:** every current AI product/account is listed. “No current AI use” does not answer whether information was shared previously. Still ask the later information-sharing question. Never request passwords, sign-in codes, account screenshots or private contents to identify a product/plan.
- **Write down:** owner statements as statements, estimates as estimates and unknowns as unknowns. Account labels are not verified configuration. List a follow-up owner and next check for missing details.
- **If missing:** leave the field unknown. Ask the account holder or existing technology support later. No support arranged is a gap, not a reason to buy or connect something during discovery.

### Choose one issue

- **Ask:** what work takes time, one task to explore, how it is done now, sources, exceptions, checking and manual fallback. Explore learning preferences after the business and current setup.
- **Check:** a process fix or existing tool may be enough. This short form gathers starting information; it does not decide that AI is suitable or promise savings. Confirm source permissions, risk and human decisions before proposing a route.
- **Write down:** one proposed next step, exclusions and missing evidence. Reuse the owner as task owner where that is stated; confirm ownership for a multi-person business. Prepare costs, time, exclusions and scope after assessing suitable options; do not ask the owner to choose these before a plan exists.
- **If missing:** use relevant full-form follow-ups. Do not make the owner complete all 151 fields by default. Do not start configuration, connections or a skills test to finish this form.

### Close the meeting

- **Ask:** whether the recorded answers need correcting. Explain that Clarity Engine will review them and prepare suitable options; agree a follow-up separately.
- **Check:** “Check answers” creates a correction copy, not an approval to change tools or start work. Keep the editable draft as well; a review copy cannot resume questionnaire editing. Confirm the actual saved file opens on the intended device.
- **Write down:** agreed next action, authority/date/scope, unresolved items and affected restrictions in the client background record. Keep it in the agreed location outside this library. Do not automatically send it.
- **If missing:** keep next work proposed. Ask the responsible owner; refer privacy/security uncertainty to the owner's suitable adviser. Suspected disclosure follows the already agreed incident/help route without copying the private payload into AI.

## Staff use

Confirm business authority for the staff review and explain who will read their answers before collecting them. Each person answers individually; “I don't know” is acceptable. Use the owner's existing note arrangements only if they apply to this respondent and recipient scope. Reuse the owner record for business approvals, plans and controls. Staff answers provide their view of work, not permission for system changes or proof of business policy. Do not administer the parked competency test or grade the respondent.

## Assessment coverage and remaining checks

This is staged discovery, not a replacement for the approved CE-004 assessment specification. Account inventory and initial owner answers reduce repeated questions; missing or unverified evidence stays open. Use background sections 2, 3, 5, 6 and 7 for the linked control/evidence/decision record.

| Coverage | Initial capture | Required follow-up before dependent work |
|---|---|---|
| DIS01-DIS03: work, ownership and exceptions | Owner business/role, chosen task, current steps, problems | Confirm outcome/task owner; permitted walkthrough/example and material exceptions |
| DIS04: authoritative sources | Current records and task information source | Owner, date/version, accessibility, conflicts and suitable evidence |
| DIS05: data/actions | Privacy types, prior sharing, decision limits, exclusions | Exact permitted data, recipients, capabilities/actions and risk triggers |
| DIS06: value/effort | Frequency, estimated duration, useful outcome, time/budget | Separate investigation, review and upkeep effort; measurement/stop point and owner |
| DIS07: alternatives | Simpler process/existing tools | Compare suitable options against the same outcome; no unsupported savings |
| DIS08-DIS10: human control, route and continuity | Checker, reserved decisions, manual fallback, support and next step | Exact route/modules, exclusions, recovery/substitute contacts and dated scoped decisions |
| S01-S03: purpose, people and handling | Note agreement, role, private information types | Authority plus actual storage/access/recipient/retention observations for the current method |
| S04-S05: access and provider controls | Account inventory, plan, manager/users, help | Applicable device/authentication/recovery checks for this method; provider retention, training, memory, sharing and access observations before AI processing |
| S06-S08: sources, access and consequence | Records, source, checker and reserved decisions | Verify authoritative sources and exact read/write scope; independent output checks and specialist review where needed |
| S09-S10: preservation and decisions | Manual fallback and proposed next action | Originals/backups, recovery/incident/substitute contact, stop/help route, exact dated authority and recheck trigger |
| R01-R08: all conditional triggers | Privacy, account sharing, work description and exclusions | Review every trigger in background section 7. Apply relevant finance, sending, sharing, connection, coverage, preservation and change checks before dependent work |

The 14 setup checks are preserved in the full form/background. Apply controls needed for the actual interview/notes before collection. Later AI account/workflow checks wait for their permitted scope, never for convenience where already applicable. Unknowns are not passes. Selected-task safety and independent-use evidence remain required before reliance/handover. First candidate remains one unconnected, non-financial drafting workflow using approved references, unless a separately recorded decision changes it.

## Checks and limits

CE-S047 records browser results for both variants and the retained full form. Fictional tests cover multiple providers/account types, skip preservation, expanding answers, navigation, save/reopen/import, incompatible-form rejection, review corrections, original answers, acknowledgement reset, inert markup, mobile overflow and printing. Desktop/mobile screenshots inspected. No participant or assistive-technology trial, measured meeting time, actual account inspection, live security verification or complete baseline decision. The HTML is editable source, not a tamper-proof signed record. Preserve originals separately. No client data, account changes, installation, spending, external sending, production hosting, commit/push or verified remote backup.
