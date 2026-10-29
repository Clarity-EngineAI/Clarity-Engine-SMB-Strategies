# Assessment background and check record

Version 0.1 | Review | 8 October 2026

This is the detailed part of the same assessment. The owner uses the [form](CE-005_SHARED_ASSESSMENT_RECORD.md); the facilitator uses this record when a check, source or decision needs detail. The [guide](CE-005_FACILITATOR_GUIDE.md) explains how to do that. Do not give the owner a second questionnaire.

Here, “scope” means the exact limits of the agreed work, such as which information, people and actions are included. A “trial” means a small test with agreed participants and information.

Write an answer once, then refer to its section or record name. Add detail only when it is needed for the agreed work. Unknowns must stay visible. Keep filled-in client records in an agreed client location outside this master library.

## 1. About these documents

Brad Friis approves the reusable master content. The business's authorised people decide what may happen with their information, accounts and work. Those are separate decisions.

| Asset | Version and state | Purpose and location |
|---|---|---|
| CE-005-DIS-001 | 0.2 Review | Beginner assessment form; `02_Discovery/CE-005_SHARED_ASSESSMENT_RECORD.md` |
| CE-005-DIS-002 | 0.2 Review | One fictional example; `02_Discovery/CE-005_FICTIONAL_WORKED_EXAMPLE.md` |
| CE-005-DIS-003 | 0.1 Review | Guidance for this assessment only; `02_Discovery/CE-005_FACILITATOR_GUIDE.md` |
| CE-005-DIS-004 | 0.1 Review | Detailed part of the shared record; this file |

All four: date 8 October 2026; master owner Brad Friis; content approval **STATUS: NOT CONFIRMED**. Their inputs are the approved discovery/security specifications, approved architecture decision points, earlier CE-005 drafts and the current rewrite request. They do not authorise client work or certify a business as ready or secure.

The manifest is the source of truth for task state and master approvals. Authorised client records are the source of truth for client facts and permissions. The form and background together are one record; the guide and example help people use it.

### Sources and earlier versions

- [Build manifest](../00_Governance/PROJECT_MANIFEST.md): D05/D23 approve the assessment specification; D26 permits bounded drafting; D27 records this rewrite and the ongoing writing rule. CE-005 remains REVIEW.
- [Approved discovery specification](CE-004_DISCOVERY_BASELINE.md): v0.2, sections 2-5, including collection permission, shared answers, evidence and task selection.
- [Approved security specification](../03_Security/CE-004_SECURITY_BASELINE.md): v0.2, sections 1-6, including protection checks, conditional checks, stop rules and product records.
- [Approved architecture](../00_Governance/CE-003_ARCHITECTURE_ASSESSMENT.md): v0.2, sections 6-6.2, including separate handling, choice, change, use and release decisions.
- [Earlier drafting record](../00_Governance/Sessions/Checkpoints/2026-10-08-17_CE-005_DRAFT_REVIEW.md): scope and document checks for the v0.1 drafts.
- [Rewrite checkpoint](../00_Governance/Sessions/Checkpoints/2026-10-08-18_CE-005_BEGINNER_REWRITE.md): current request, changes, checks and limitations.
- Preserved [form v0.1](../00_Governance/Sessions/Checkpoints/2026-10-08-18_ORIGINALS/02_Discovery/CE-005_SHARED_ASSESSMENT_RECORD.md) and [example v0.1](../00_Governance/Sessions/Checkpoints/2026-10-08-18_ORIGINALS/02_Discovery/CE-005_FICTIONAL_WORKED_EXAMPLE.md). Facilitator guidance previously sat inside the form. The earlier [AGENTS.md](../00_Governance/Sessions/Checkpoints/2026-10-08-18_ORIGINALS/AGENTS.md) is also preserved.

Approved source documents and historical session records remain unchanged. This package explains their requirements in a new order; it does not amend their approved scope. CE-006 and later build tasks remain BACKLOG. The assessment guide is not the later full facilitator programme.

## 2. One record, with reusable answers

Assessment name/ID: ____________________  Version/state: ____________________  
Business: {{business.name}}  Owner: {{business.owner_name}}  
Review name: {{project.name}}  Tools: {{business.systems}}  
Date/facilitator: ____________________  Agreed client record location: ____________________

Use names or simple references such as “owner”, “job book” and “account check”. Detailed codes below are for traceability, not words the owner needs to learn.

### People

Reuse form section 3. Add only missing detail.

| Person or role | What they are responsible for | How their authority and ability were established | Agreed contact, substitute and limits |
|---|---|---|---|
| ____________________ | Information, account, task result, checking, recovery or incident help | ____________________ | ____________________ |

One person can hold several responsibilities if they have the authority and ability. If a role is unassigned, write that and the activity that must wait.

### Sources and what they establish

Reuse form sections 4 and 7. Keep official business records separate from AI answers. An AI conversation or remembered answer is not a replacement for a missing record.

| Source name/reference | Owner and agreed location | Version/date and part we may access | What it establishes; missing, old or conflicting parts |
|---|---|---|---|
| ____________________ | ____________________ | ____________________ | ____________________ |

### What kind of statement is it?

Use these labels beside entries that matter. An interview answer remains “what someone told us” until suitable evidence supports it.

| Plain label | Detailed record label | Meaning |
|---|---|---|
| Checked fact | verified fact | Evidence supports this exact statement within the recorded limits. |
| What someone told us | user statement | Reported, not independently established. |
| Suggestion | proposal | An idea to consider, not an agreement. |
| Unchecked guess | assumption | Not a fact. Do not rely on it. |
| Different answers | conflict | Sources disagree. Name both and hold the affected conclusion. |
| Still to find out | unresolved question | Information is missing. Missing information alone is not a conflict. |

## 3. Checking the setup

Reuse form sections 3-6. Before each collection or processing method, check its required protections and record the authorised person's decision. A human-only conversation needs checks for its notes and readers; unused AI-account checks can be excluded with a reason. Check them before any later AI use.

For each needed check, record:

- **Check name and scope:** ____________________
- **Why it is needed, or why it does not apply:** ____________________
- **What we expect to find, before checking:** ____________________
- **Where the evidence comes from, its owner, version/date and permitted access:** ____________________
- **How we will check, who checks and the check date:** ____________________
- **What we actually saw:** ____________________
- **Result and exact limits:** ____________________
- **Related permission, missing information, activity on hold and next step:** ____________________
- **What evidence may be kept, where, for whom and for how long:** ____________________

Use **checked** only when the expected protection was found for the stated scope. Its detailed label is `verified`. Use **not checked** (`not verified`) when evidence is absent or insufficient. Use **check failed** (`failed`) when a check showed the requirement was not met. Preserve the earlier result when adding a new check.

Record applicability separately: **needed now** (`selected`), **does not apply to this agreed scope** (`not applicable`), or **left for later and excluded from use now** (`deferred`). Give the reason and authorised scope. An unknown is unresolved. It cannot be marked “does not apply”. A protection needed for the current method cannot be left for later.

The record must cover:

- Who owns the information and can permit its use.
- The smallest useful information and what stays out. If details are removed, who checks the remaining text and file details; where originals and cleaned copies stay.
- The actual tool/account, who manages it and who has access.
- Sign-in protection, device access/updates and a reachable recovery contact.
- Where inputs, results and copies go; readers, sharing, storage duration, deletion rules and any permitted outside services. For AI, also check applicable use for improving the service and information kept for later conversations. These are different checks.
- Which original records establish facts; their owners, dates and gaps.
- What available tools could read or change, compared with what is intended. An unused connection is excluded; available access still needs checking.
- Who can check results against independent records, including unusual cases and specialist needs.
- Preserved originals, agreed backups, the manual method, recovery and any later access-removal or retained-copy checks.
- Exact permissions, remaining holds and changes that would require another check.

A plan, confident answer or supplier's description does not prove an account protection works. Behaviour claims need the relevant permitted demonstration. Later workflow, recovery and independent-use demonstrations remain not checked until they happen. This package supplies no live product procedure.

### For each tool actually involved

Record once and reuse:

| Detail | Entry |
|---|---|
| Tool/product and exact plan, if known | ____________________ |
| Safe account/workspace reference; user role and manager | ____________________ |
| Where it runs, such as browser, app, local computer or outside service; region if relevant | ____________________ |
| Intended information/action and feature needed | ____________________ |
| Actual file, browser and app access compared with intended access | ____________________ |
| Input, result and copy locations; observed handling and sharing protections | ____________________ |
| Current official source/check date; actual owner-led observation/date and limit | ____________________ |
| Existing manual method, help person, gaps and permission references | ____________________ |

Do not store sign-in details, passwords, keys, recovery codes or security answers. Keep different products' observations separate. Recheck official instructions before giving steps for a specific product; then check the actual permitted account. Public product information alone cannot fill the actual-observation field.

## 4. Describing one task and comparing options

Reuse form sections 7-8. Do not ask the same questions again. Add a walkthrough or real example only when permission and the relevant handling checks are established.

Task name: ____________________  Start/end and period covered: ____________________

| Step | Input and original record | Person/tool and next person | Result, recipient and location | Current check and evidence, or gap |
|---|---|---|---|---|
| ____________________ | ____________________ | ____________________ | ____________________ | ____________________ |

Record normal and important unusual cases. State what the examples cover, what is inaccessible or missing and what conclusion must be limited. There is no fixed number of interviews or examples. The evidence must fit the task's variation and consequences.

If AI is an option, name the proposed input, draft result, checker and recipient. Mark it a suggestion. Reuse the four-option comparison in form section 8, including checking, corrections, ongoing cost and upkeep.

Record the current frequency/effort and whether reported, guessed or measured. Include owner and facilitator administration as well as doing the task. Reuse agreed limits for assessment, review, corrections, maintenance and cost. If cost matters, record NZ dollars, the period, and goods and services tax (GST) or accounting basis where relevant. Unknown amounts or mismatched periods cannot support financial conclusions.

Record what would be measured, who would measure it, how and when to reconsider. Proposed measures are not results. Any practical trial needs its own authority. An effort limit cannot waive a required protection. If checks cannot be completed within the agreed scope, choose a narrower investigation, simpler method or no change with the responsible owner's agreement.

## 5. What was agreed?

Make a separate entry for each decision. Reuse people and checks already recorded. A request, suggestion and agreement are different things.

- **Decision name/type and affected record versions:** ____________________
- **Expected requirements and linked evidence:** ____________________
- **Actual findings and whether requirements were met:** ____________________
- **Person deciding, their authority evidence and date:** ____________________
- **Exact decision and permitted information, method, people, tools, recipients and actions:** ____________________
- **Conditions, exclusions, unresolved checks and activities that must wait:** ____________________
- **Next action, responsible person and review date or event:** ____________________

| Decision point | What must be established before proceeding |
|---|---|
| Permission to collect or use information (G0) | Exact purpose, participants, information, method, accounts, storage/readers, required checked protections, help/fallback and authorised owner's explicit decision. Interview permission is separate from AI-upload permission. |
| Choice of task and approach (G1) | Current work and important exceptions; reliable records; compared options; chosen result and limits; reviewer/human decisions; agreed effort/cost, measurement and stop point; responsible owner's reason and decision. Missing requirements hold AI setup design. |
| Agree sources and who may see what (G2) | Approved records, unresolved differences, placement and audience rules, versioned instructions. Not permission to install anything. |
| Permission for an exact change (G3) | Authorised account/system owner, specific action, intended/actual access, relevant protections, preserved originals and recovery evidence. Required before connecting, installing, changing settings, editing retained AI information or widening access. |
| Permission to rely on the result (G4) | Expected results agreed before testing; actual normal/failure-case results checked against independent records; blocking problems resolved; working fallback; owner's acceptance for that use. |
| Agree the setup is ready to hand over (G5) | Agreed versions match what was installed and tested; people can use and recover it independently; owners, exclusions and follow-up checks are established. |
| Permission to resume after change (G6) | Impact reviewed; required new checks, tests and permissions completed; exact resumed use agreed by the responsible owner. |

The form's task choice supplies no change, sending, spending, commitment, irreversible deletion or external client-record permission. Important customer, financial, commercial and security decisions stay with authorised people. Brad's master-content approval cannot supply client permission. Later procedures and tests still need development and approval.

If there is no decision, write **not agreed** and identify what must wait. If needed, an owner can choose a separately permitted smaller investigation or a non-AI method. A vague “continue” supplies no missing evidence or wider authority.

## 6. Missing information, stops and changes

Use one entry per issue; link it elsewhere instead of repeating it.

| Missing check or failed requirement | Activity that must wait; last permitted step | Responsible person, substitute/contact and review point | Evidence/help needed; permitted fallback | Later check and explicit decision to resume |
|---|---|---|---|---|
| ____________________ | ____________________ | ____________________ | ____________________ | Not agreed / ____________________ |

If you cannot identify the affected activity, hold the whole proposed route. A smaller scope needs an explicit decision and fresh review of remaining protections. It cannot hide an earlier failure.

For any material change, record the date, what changed, affected versions/people/information/accounts/recipients, the activity paused, required checks and the owner decision. Keep old findings and decisions. There is no automatic expiry or elapsed-time permission. Resume only the checked, agreed scope.

If information may have been exposed, stop further affected processing/sharing. Use the agreed incident contact. Keep only permitted evidence. Do not upload the incident contents to AI, improvise deletion or decide outside notifications. The incident owner directs the response, and their clearance is also needed before resuming. Changes and external messages still require the relevant authority.

## 7. Extra checks when the situation needs them

Review all eight questions below. Use **yes**, **no** or **I don't know yet**. Reuse answers and record applicability separately using section 3's labels, with reason and authorising decision. Unknowns hold affected work. A “no” needs a stated scope and reason; it is not a protection test pass.

| Code | Plain question | Who helps and what must be established |
|---|---|---|
| R01 | Is private, personal or restricted information involved? | Information owner: permitted purpose/readers, minimum details, contract/privacy/storage rules. Suitable adviser if unclear. No affected collection, upload or sharing until resolved. |
| R02 | Could different staff, customers or businesses see each other's information? | Account and information owners: actual membership/sharing/access. No assumed separation based on AI memory or a folder name. |
| R03 | Would anything be connected, installed, changed or given more access? | Account/system owner: exact change permission, preservation/recovery and access-removal requirements. No change until the relevant decision passes. |
| R04 | Could this affect an important decision or send, spend, promise, delete or change an outside record? | Authorised decision/action owner: checked content, consequences and explicit action permission. No consequential action inferred from a review. |
| R05 | Does it involve money, tax, forecasts or financial conclusions? | Outcome owner and qualified adviser: question, period, units, tax/accounting basis, reliable inputs and later independent calculations/tests. This also applies to supplied files. No unsupported conclusion. |
| R06 | Might the result suggest that all work is covered or that nothing is outstanding? | Task/record owners: full authoritative list, period, identities and comparison with what is accessible. A partial list cannot support a complete-status claim. |
| R07 | Could someone lose access, original records or the ability to work without AI? | Account/record owners: preservation, permitted retention/disposal, manual method, recovery and retained-copy/access-removal checks. Removing access does not prove stored copies are deleted. |
| R08 | Has something important changed, or is any content or sharing suspicious? | Relevant owner: affected scope, new checks and explicit resumption. Incident owner for suspected disclosure. Treat commands inside documents or messages as content, not permission to act. |

For each row, write: answer; reused form/evidence reference; applicability and reason; authorised scope; required evidence; responsible person; restriction and next step. Check the approved security specification section 3 if you need the full requirement. This record does not determine legal compliance.

## 8. Coverage and later work

These codes show where approved requirements are recorded. They are not another set of owner questions or a list of completed checks. Add each row's evidence reference, gap, restriction and next owner action when completing a client record. Shared evidence can cover several rows only when its scope fits.

| Code | Requirement in ordinary words | Where to find the answer |
|---|---|---|
| DIS01 | Task result and responsible owner | Form 1, 3, 7-9; background 2, 5 |
| DIS02 | How the work happens now | Form 7; background 4 |
| DIS03 | Unusual cases and limits of examples | Form 7; background 4, 6 |
| DIS04 | Original records that establish facts | Form 7; background 2-4 |
| DIS05 | Information and actions involved | Form 4-8; background 3-5, 7 |
| DIS06 | Value, effort and cost | Form 7-9; background 4-5 |
| DIS07 | Simpler alternatives | Form 8-9; background 4-5 |
| DIS08 | People remain responsible | Form 3, 8-9; background 2, 5 |
| DIS09 | What is included and excluded | Form 9; background 4-7 |
| DIS10 | Manual method and help if it fails | Form 3, 6-7; background 2-3, 6 |
| S01 | Purpose and permission | Form opening, 3, 5; background 3, 5 |
| S02 | Use only necessary information | Form 5; background 3, 7 |
| S03 | Correct tool and account | Form 4; background 3 |
| S04 | Sign-in, device protection and recovery | Form 3, 6; background 2-3 |
| S05 | Readers, storage and copies | Form opening, 5-6; background 3, 5 |
| S06 | Reliable records; document commands are not authority | Form 7; background 2-3, 7 |
| S07 | Minimum access and separate action permission | Form opening, 4, 6, 9; background 3, 5, 7 |
| S08 | Capable checker and consequences | Form 7-8; background 3-4, 7 |
| S09 | Preserved originals, fallback and recovery | Form 3, 6-7; background 2-3, 6-7 |
| S10 | Exact decision and when to recheck | Form 9; background 5-7 |

R01-R08 are recorded in section 7. All ten discovery and ten security areas must be addressed; checks for unused capabilities may be excluded only with a justified, authorised reason. Required current protections cannot be postponed.

For a later requirement, record it once with evidence, whether selected/excluded/left for later, reason, authorised decision, responsible person, gap and next action. These destinations receive requirements, not authority to begin:

| Later work | Master task |
|---|---|
| Source authority, differences, placement, preservation and retained AI information | CE-006 |
| Instructions; text depending on access rules remains provisional | CE-007 |
| Smallest justified arrangement of workspaces and who may see what | CE-008 |
| Selected connections, permissions, recovery and access removal | CE-010 |
| Workflow results, independent checks, specialist review and tests | CE-011 / CE-015 |
| Ongoing checks and changes | CE-016 |
| Training, independent use and recovery | CE-017 |
| Final document package and release | CE-014 / CE-018, with their prerequisites |

## 9. Later checks of this form

**Proposed only. Not run.** Separate permission is needed for any participant trial and its information handling. Agree expected observations and reasonable effort before starting.

- **Do this:** time completion by phase, with waiting recorded separately. Count interruptions, repeated questions, corrections and duplicated answers. **Check this:** minutes and counts against the owner-agreed limit. **Expected result:** answers are reused and missing information stays visible; actual effort is reported without invented savings.
- **Do this:** ask another authorised facilitator to find the activity on hold, last permitted step, responsible person, missing check and next action. **Check this:** what they find, help needed and time taken. **Expected result:** they find the same restriction and next step without inventing permission.
- **Do this:** ask them to distinguish interview permission, possible AI use, task choice and permission for a change. **Check this:** the exact decisions and exclusions. **Expected result:** nobody treats one as the others.
- **Do this:** read the form with a beginner, if authorised. **Check this:** purpose, action and unfamiliar words in every section. **Expected result:** they can answer or choose “I don't know yet”; difficulties and corrections are recorded honestly.

Trial record: authority/scope, document versions, participants, expected observations, method/date/checker, actual minutes/counts/cost basis, assistance, corrections, limits, decision and permitted evidence reference: ____________________

Until run, write **not run**. A document read-through does not establish real usability, working controls, workflow performance, financial benefit or readiness.

## 10. Background notes for the fictional example

All entries here are invented. No real person, account, authority, observation or result is represented. Reuse the example's sections rather than copying all its answers.

| Entry | Linked answer and limit |
|---|---|
| People | Example 3: Mara owns the business in the story; Theo coordinates jobs; Sam facilitates. Account, recovery, substitute and incident responsibilities not established. |
| Sources | Example 7: job spreadsheet establishes recorded status; written instructions describe the process. Invented Job B status/date are missing; full job list is absent. No real source has been accessed. |
| What someone told us | Example 1-7: business description, experience, tools, concerns and current steps. All fictional reports, not verified client facts. |
| Document observation | Example 7's invented table illustrates a missing field. It cannot prove a real job status or representative coverage. |
| Handling choice, G0 | The story describes a limited general conversation. Retention, access and help checks are absent. No real collection or upload permission, and no verified G0 result. |
| Task choice, G1 | Example 9 favours investigating missing status and a simpler method. It is not a pass for AI configuration. Handling, source coverage, reviewer, fallback, effort/cost and measurement agreement remain incomplete. Investigation permission is still needed. |
| Later decisions | G2-G6 not agreed. No source placement, instructions, connection, installation, reliance or release is established. |
| Control findings | All real account/handling/reviewer/recovery controls: not verified. The invented missing-status check fails for Job B only within the invented table. It is not a live test. |

### Fictional extra-check answers

| Code | Answer; applicability and limit |
|---|---|
| R01 | Yes, private business/customer information could be involved. Selected for any later real route; permission and handling checks absent. No real data supplied. |
| R02 | Yes, different shifts and shared records. Selected if reconsidered; actual audiences/access not checked. |
| R03 | No change proposed in this example. Not applicable to this excluded action scope only; any future change needs its own decision. |
| R04 | No external/consequential action in the possible wording task. Not applicable to that narrow scope only; scheduling and customer messages stay with people. |
| R05 | No finance/tax conclusions in the selected shift-notes task. Not applicable to that task only; private prices would still need protection under R01. |
| R06 | Yes, shift notes could imply all jobs are covered. Selected; missing full list and status limit the claim. |
| R07 | I don't know yet. Applicability unresolved; recovery and working fallback unproved. No reliance or irreversible change. |
| R08 | Uncertain past sharing in example 5 needs follow-up; selected for any real concern. No real incident or disclosure is established. Any future source/account/audience/permission change requires review. |

These are fictional scope choices, not applicability approvals for a real client.

Missing information and holds: real collection/AI use waits for owner authority, method/storage/readers, controls and contacts; status-based design waits for permitted reliable status and coverage; reliance waits for reviewer/fallback tests; existing-tool claims wait for feature checks; value claims and AI design wait for effort/cost and measurement agreement. Responsible people and review events would need to be established in a real record. All earlier missing/failed findings are retained.

The common coverage table in section 8 also applies to this example's matching sections. No requirement has a real verified result. Later requirements concern source quality (CE-006), audience rules (CE-008), output/coverage testing (CE-011/CE-015), and training/recovery/release (CE-017/CE-014/CE-018). Connections remain excluded; none of those tasks is opened by the example. All measurements and participant checks remain not run.
