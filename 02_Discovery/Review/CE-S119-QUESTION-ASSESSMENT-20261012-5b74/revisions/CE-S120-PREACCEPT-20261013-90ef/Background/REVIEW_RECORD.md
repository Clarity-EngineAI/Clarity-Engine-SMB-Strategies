# Clarity Engine review evidence and authority

Asset: CE-DISCOVERY-PREACCEPT-120 v1.0 Review. Date: 13 October 2026, Pacific/Auckland.
Session: CE-S120-PREACCEPT-20261013-90ef. Restart: CE-R120-PREACCEPT-90ef. Owner and master approval authority: Brad Friis.
Purpose: assess proposed question corrections and permission implications before blueprint acceptance.
Location: 02_Discovery/Review/CE-S119-QUESTION-ASSESSMENT-20261012-5b74/revisions/CE-S120-PREACCEPT-20261013-90ef/. Inputs: S119 wording/findings/structured records and checks, S118 combined conditions, S116 D128 scope, current governance and project instructions.

## Exact request and interpretation

> Review the question corrections and permission implications before blueprint acceptance.
> Resume Clarity Engine from 00_Governance/NEXT_SESSION.md

This authorises local review and concrete proposals. It does not accept the wording, accept the blueprint or authorise dependent implementation. D128 planning authority remains valid for its existing scope and is not reopened. No new permission, consent, product capability or real client fact is asserted.

## Scope and source fidelity

All fifteen S119 findings and the example rules were reviewed, with targeted exact comparisons for the records below. All 722 structured records were loaded to select those comparisons and check coverage. This is not a fresh semantic assessment of every variant or a rerun of the forty source-model cases or fifteen editorial cases. No original generator/verifier was executed, because those scripts write into the preserved S119 package.

The targeted comparisons use the exact original definitions/contexts, S119 questions/help and S118 handling rules. [CORRECTION_TRACE.json](CORRECTION_TRACE.json) preserves the selected source records and proposed changes. The 32 registered source/supporting fingerprints and saved S119 output fingerprints are rechecked in [CHECKS.json](CHECKS.json). Hashes establish identity, not truth, complete semantic equivalence or operating effectiveness.

Some initial broad tool outputs were truncated. The operative S119 findings, example rules, asset record, targeted structured records and S118 combined-condition passages were retrieved through narrower reads. No conclusion relies on an unseen clipped passage. Unrelated historical handovers were not fully loaded. No source required for the targeted findings is inaccessible. Full legacy 0.6 import equivalence remains unconfirmed.

## Findings disposition

These are review recommendations, not recorded Brad acceptance.

| Finding | Review outcome | Condition |
| --- | --- | --- |
| F01 | Revise C01; meaning decision pending | Do not accept a geographical replacement without Brad's decision. |
| F02 | Retain with C02/C05 | Carry the readable parent item; preserve support purpose and checking method. |
| F03 | Retain | 39 specific activity prompts are optional relevant detail, not a compulsory module. |
| F04 | Retain with C06 | Behaviour reports do not populate technical mechanism fields. |
| F05 | Revise C01/C03/C04/C05 | Split answers without losing original subject or meaning. |
| F06 | Retain with C03 | No pilot performer, owner or system default becomes a reusable fact. |
| F07 | Retain with C08 | Concrete summary and fresh matching decisions for changed uses. |
| F08 | Retain | Blank or redacted material still requires actual content and restriction checks. |
| F09 | Retain with C02/C05/C07/C08 | Reported practice, actual observation and authority stay separate. |
| F10 | Retain with C03/C04/C06 | Reuse only matching permitted records; no merger by label. |
| F11 | Retain | Actual supplied plan name only; no current product or feature claim. |
| F12 | Retain as later acceptance/build work | Selected participant path and burden remain unresolved; counts are inventory. |
| F13 | Retain exclusion | Thirty competency variants stay out; no administration or restart. |
| F14 | Retain | Keep units, period and basis; unknown is not zero and waiting is not labour saved. |
| F15 | Revise C07; retain separation rule | No model observation in reviewer limits; later runtime checks remain due. |

## Exact correction evidence

### C01 Where is the business based?

The wording still combines business base and service area in one heading and example. The original meaning remains unresolved.

- `Q-c7c3ec2c9bf4` / `CE-Q01-03`: original "Where do you work?"; proposed S119 "Where is the business based? Which areas does it serve?".

Proposed treatment: Where is the business based? Which areas does it serve?

Geographical interpretation requires Brad's decision. Ask the second question only when service coverage matters. Work setting or employer needs its own treatment if selected. Preserve old raw answers; no conversion.

Permission effect: Location does not establish account, data or action authority.

### C02 Who checks your backups or can help confirm how files would be recovered?

A backup and recovery helper question became a sign-in help question. The support needs differ.

- `Q-24314bd1cce6` / `CE-BACKUP-CHECK`: original "Who checks backups, or can confirm how recovery works?"; proposed S119 "Who could help if you could not sign in?".

Proposed treatment: Who checks your backups or can help confirm how files would be recovered?

A role or provider is enough. I don't know yet is valid. Keep sign-in help separate if needed.

Permission effect: Naming a helper grants neither access nor permission to run a recovery test.

### C03 Who does this work?

Who performs the task was changed to who is responsible. A manager may be responsible while another person performs it.

- `Q-0b9af8c81adf` / `owner`: original "Who does this work?"; proposed S119 "Who is responsible for this task?".

Proposed treatment: Who does this work?

Use existing person or role records. Ask who is responsible separately only if needed. This source variant is retired history, not automatically a live question.

Permission effect: Performer, accountable role, checker and authorised decision maker stay separate; no owner default.

### C04 Is this a personal account, a business account, or used for both?

The personal-or-business classification disappeared when the question became who controls the account. Shared use can also exist.

- `Q-3f22ad453b58` / `owner`: original "Personal or business, and who manages it?"; proposed S119 "Who controls this account? Who looks after its settings?".

Proposed treatment: Is this a personal account, a business account, or used for both? Who looks after its settings?

Separate answers; include I don't know yet. Confirm who controls it only if that fact is missing. New Both/unknown routes are planning proposals, not source-value conversions.

Permission effect: Personal, business or shared use does not establish rights to process its information or change settings.

### C05 How do you check the result of this step?

How the work is checked became what is checked, losing the checking method.

- `Q-e29759a53c0e` / `CE-Q10-12`: original "How is the result checked?"; proposed S119 "What is checked before this step is finished?".

- `Q-35cc59281750` / `CE-STAFF-12`: original "How is this work checked?"; proposed S119 "What is checked before this step is finished?".

Proposed treatment: How do you check the result of this step?

Show the selected task or step. Ask What do you check? only if missing. A description of current practice remains a report, not an observed successful check.

Permission effect: A reported checking process supplies neither verified control evidence nor approval to act.

### C06 Does AI use connected tools or services for this work?

Plain behaviour questions cover more than the original named technical mechanisms. A connected tool or automatic step does not identify how it was built.

- `Q-013f77014c84` / `aiMcp`: original "Do you use MCP connections?"; proposed S119 "Does AI use any connected tools or services for this work?".

- `Q-b92ca5cef888` / `aiHooks`: original "Do you use hooks?"; proposed S119 "Does anything run automatically when you use an AI tool?".

- `Q-a94daeecd008` / `aiApi`: original "Do you use API connections?"; proposed S119 "Do any apps send information to AI automatically or ask it to do work?".

Proposed treatment: Does AI use connected tools or services for this work? Does anything run automatically when you use an AI tool? Do any apps send information to AI or ask it to do work automatically?

Keep these as behaviour reports. Technical mechanism remains unknown until relevant support evidence identifies it. Do not map their Yes or No into the original MCP, hooks or API fields. Use only the missing relevant prompt.

Permission effect: Reports or interest cannot authorise installation, connections, access expansion or automatic actions.

### C07 What was not checked or could not be seen?

An actual review-limit field includes the model observation Only the template fields were reviewed; no completed job was checked. The old verifier omits limits from its actual-result field list.

- `Q-1dccf7f66495` / `limits`: original "What was not checked?"; proposed S119 "What was not checked or could not be seen?".

Proposed treatment: What was not checked or could not be seen?

Remove the example. Help only: Record what you could not check and how that limits the result. Leave the actual response empty. Add limits to the later evidence-field check.

Permission effect: No invented review event, result or coverage. The existing PASS is structural evidence with an identified gap, not proof of complete semantic quality.

### C08 May Clarity Engine keep written notes and your saved answers for the review described above?

Short consent wording depends on a concrete handling summary. The owner notes rewrite changes take written notes for business AI setup into keep notes and saved answers for an agreed review, so it is not a meaning-neutral replacement.

- `Q-1aced507f464` / `CE-PERM-NOTES`: original "May Clarity Engine take written notes to plan your business AI setup?"; proposed S119 "May Clarity Engine keep written notes and saved answers for the agreed review?".

- `Q-2df9de66f166` / `notesPermission`: original "May written notes and saved answers be kept for this agreed work?"; proposed S119 "May Clarity Engine keep written notes and saved answers for this agreed review?".

- `Q-813b8db30607` / `notesPermission`: original "May written notes and saved answers be kept for this agreed work?"; proposed S119 "May Clarity Engine keep written notes and saved answers for this agreed review?".

- `Q-706cb62ebb30` / `CE-PERM-RECORD`: original "May Clarity Engine record this session to help prepare your business AI setup?"; proposed S119 "May Clarity Engine record this conversation using the agreed method?".

- `Q-435e98e73e94` / `recordPermission`: original "May this conversation be recorded?"; proposed S119 "May Clarity Engine record this conversation using the agreed method?".

- `Q-ca2f264ee327` / `CE-MAT-01-USE`: original "Document templates: may Clarity Engine use it for the agreed setup?"; proposed S119 "May Clarity Engine use the named copy for this exact agreed purpose and method?".

- `Q-d90300f5b7f7` / `permission`: original "Exact permission for the item and method"; proposed S119 "Which decision permits this exact item and handling method?".

Proposed treatment: May Clarity Engine keep written notes and your saved answers for the review described above? May Clarity Engine record this conversation using the method described above?

Show exact information/copy/version, purpose, method/service/account, people/readers, storage, keeping period, actions, exclusions and stop/help first. Request a fresh scoped decision for changed use. Notes, recording, AI processing and sharing keep distinct decisions; no imported Yes or default date.

Permission effect: The consent control is effective only with an explicit decision from a person authorised for that scope and all relevant conditions met. No permission is granted by these proposals.

## Permission implications

- Match each decision to the exact information/copy/version, purpose, method/service/account, people/readers, storage/retention, actions, conditions and exclusions. Confirm who can decide. Keep stop/help available. A role alone is not evidence of authority.
- Notes and saved answers, recording, AI preparation/transcription and distribution are distinct uses. If one explicit agreement describes more than one use, each included use still needs an explicit matching choice. A general Yes supplies none by implication.
- C08 proposes changed scope. The older CE-PERM-NOTES Yes must not become permission for all saved answers, a non-AI review, additional readers or AI processing. Preserve the original text/value/scope; request the changed-use decision before relying on it.
- Apply staff-reader and attribution restrictions before manual synthesis, retrieval or AI context. Check indirect identification. Do not obtain restricted detail merely to find out whether it can be used.
- Withdrawal or a narrowed decision holds affected future uses. Preserve permitted history under its retention rules. Do not promise automatic erasure, undo of prior disclosures or deletion without authority and a feasible agreed process.
- Relevance, answer completeness, observed controls and authority remain separate. All relevant requirements combine. Unknown, pending, disputed or withdrawn authority cannot satisfy a required matching explicit permission. A failed or unverified required protection holds its dependent use.
- Permission for a narrower independent route can allow that route only after independence is established. Declining recording can leave permitted notes available; notes do not allow AI processing. No collection before its required handling agreement.

## Review desk cases

These are written expectations checked against the design, not runtime results or participant evidence.

| Case | Expected treatment | Review conclusion |
| --- | --- | --- |
| Manager oversees work; administrator performs it | C03 keeps performer separate from responsibility and action authority | Wording correction needed |
| Backup helper differs from sign-in helper | C02 retains backup/recovery support | Wording correction needed |
| A personal account is used for business too | C04 records Both without granting business control or access | Additional classification proposal needs acceptance |
| Automatic behaviour is reported but mechanism is unknown | C06 records behaviour, leaves named technical mechanism unresolved | No conversion from behaviour answers |
| Reviewer leaves actual limits empty | C07 shows instructions but no sample observation | Remove existing example; later test persistence separately |
| Old notes Yes is imported under changed wording | Preserve historical Yes only; require current matching decision for changed use | No inherited permission |
| Staff answer is limited to the facilitator | Exclude before owner-facing preparation or AI retrieval; assess indirect identification | Filtering finished report is insufficient |
| Notes allowed; recording declined | Continue only permitted notes with current controls; no recording or AI use inferred | Independent route conditional on its own scope |
| Required current protection unverified; future account check passes | Hold the current dependent use; future evidence cannot fill it | Preserve all required conditions |
| Brad accepts proposed wording | Name version/scope; record content acceptance only | Blueprint/build/action/release remain separate |

## Acceptance and one next task

Brad reviews C01-C08, answers the pending location question and records acceptance or specific corrections to this proposal. This is the single next task. Do not repeat unchanged D128 planning approval. The location answer alone resolves a meaning choice; it is not acceptance of all wording or the blueprint.

Before final question-design acceptance, approved corrections must be reflected consistently in the current wording/source mappings, preserving S119 v1.0 and historical answers. Current work saves proposals only. Before final blueprint acceptance, Brad should identify exactly which blueprint version plus addendum is accepted and any exclusions. Do not mark the original S118 source blueprint corrected or accepted from this review.

No blocker to reviewing the result. Location interpretation and copy/design acceptance remain open. Build scope must later select delivery, final respondent paths, supported imports, tests and limits. Master adoption, new client collection/processing, actual controls, external actions and release remain separate. Existing D05/D23 assessment-only, D52 parked competency, D124 isolated BOOST and independent brand/document/site gates are preserved.

## Changes and verification limits

New review note, proposed questions, source trace, review/authority evidence and checks in this nested revision; unique checkpoint/prompt; four shared governance files. Existing S119 package files, S118 blueprint, sources and forms are preserved. [PROTECTED_START.json](PROTECTED_START.json) lists the scoped starting files. It is a fingerprint inventory, not a backup. Concurrent changes are checked before shared writes and read back; this does not prevent every possible clash.

No rendered form, browser, accessibility, participant/comprehension/burden, live account/control/recovery/financial, save/reopen/import/migration, actual client or operational test was performed. No installation, settings, connection, access change, automation, subagent, external processing/publication, sending, spending, commitments, deletion, client-record change or Git mutation. No backup claim.

Skills: writing-clearly-and-concisely and pages:write-page for local prose only. A memory registry search had no relevant hit; no project fact is memory-derived. Current model recommendation uses available host metadata, not a claim of a model switch. No product-specific procedure is recommended, so external research was not needed.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Resolve the remaining meaning and permission choices before accepting the question design or blueprint.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

## Checked source routes

- [REVIEW.md](../../../REVIEW.md).
- [QUESTION_WORDING.md](../../../QUESTION_WORDING.md).
- [EXAMPLE_RULES.md](../../../EXAMPLE_RULES.md).
- [FINDINGS_AND_AUTHORITY.md](../../../Background/FINDINGS_AND_AUTHORITY.md).
- [ASSET_RECORD.md](../../../Background/ASSET_RECORD.md).
- [QUESTION_ASSESSMENT.json](../../../Background/QUESTION_ASSESSMENT.json).
- [verify_assessment.py](../../../Background/verify_assessment.py).
- [CHECKS.json](../../../Background/CHECKS.json).
- [CASE_ASSESSMENT.md](../../../Background/CASE_ASSESSMENT.md).
- [CONDITIONS_REVIEW.md](../../../../CE-S118-FIELD-BLUEPRINT-20261012-d4e7/CONDITIONS_REVIEW.md).
- [AUTHORITY_RECORD.md](../../../../CE-S116-PLANNING-AUTHORITY-20261012-b7c9/Background/AUTHORITY_RECORD.md).
