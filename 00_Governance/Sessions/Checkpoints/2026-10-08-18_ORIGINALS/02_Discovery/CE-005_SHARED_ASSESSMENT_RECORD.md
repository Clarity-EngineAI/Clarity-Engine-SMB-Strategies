# CE-005 | Business profile and shared assessment record

**Asset ID:** CE-005-DIS-001  
**Version/status:** 0.1 Review  
**Date:** 8 October 2026, Pacific/Auckland  
**Master owner/approval authority:** Brad Friis. Client owners decide their own scope and use.  
**Purpose/location:** Record one business outcome, its current workflow, evidence and discovery decisions. `02_Discovery/CE-005_SHARED_ASSESSMENT_RECORD.md`.  
**Source of truth:** Manifest D26 authorises drafting only. CE-004-DIS-001 and CE-004-SEC-001 v0.2 define the approved assessment specification. Populated client records stay in an authorised client-controlled location outside this master library.  
**Inputs/dependencies:** Approved CE-004 pair; CE-003 v0.2 §§6-6.2; CE-S015 §§2-3; CE-S016 §2 accepted under D26.  
**Approval evidence:** Brad explicitly accepted CE-S016 §2 on 8 October 2026, recorded exactly in CE-S017 §1. Content approval: STATUS: NOT CONFIRMED. No client authority or readiness follows.

## How to use this record

Start with one candidate workflow. Fill in an answer once, then link it by ID wherever it is needed. Sections 1-4 hold the profile and workflow. Sections 5-6 hold shared evidence and coverage. Sections 7-9 hold decisions, stops and later requirements. Section 10 proposes future effort checks.

Use this sequence only within authorised handling:

1. Establish the smallest administrative scope in §1. Check the named owner and authority reference. Expected result: a clear next decision, without requesting workflow files or credentials.
2. Record the relevant G0 decision and evidence in §§5-7 before gathering workflow details or examples. Check the actual collection method, storage and recipients. Expected result: a bounded permission record, or a hold on the affected collection.
3. Map the current work and compare options in §§2-4. Check normal cases, material exceptions and missing sources. Expected result: an honest candidate outcome, with gaps visible.
4. Review all coverage headings in §6 and record the outcome owner's G1 decision in §7. Check the acceptable effort and alternatives. Expected result: a scoped choice, a narrower investigation, a process fix or no change.

This record captures existing work and proposed requirements. Instructions, source placement, Project design, connections, settings, workflow tests and release procedures belong to later tasks. Keep their outputs provisional until their own gates pass.

**Record rules**

- Use `not recorded` for an empty answer. A blank field supplies no permission or pass.
- Claim labels: `verified fact`, `user statement`, `proposal`, `assumption`, `conflict`, `unresolved question`. A reported answer remains a user statement until suitable evidence supports verification.
- Control evidence: `verified`, `not verified`, `failed`, for an exact scope. Keep applicability in a separate field.
- Module or conditional applicability: `selected`, `not applicable`, `deferred`, with a reason and authorised scope. An unknown trigger stays unresolved and holds affected work. Deferral is an exclusion from current use.
- Master asset states: Draft, Review, Approved, Superseded. Master task states come from the manifest. Neither is a client gate result.
- Keep prior failures and decisions. Add dated revisions and links; do not overwrite history.
- Link evidence rather than copy private material. Never record passwords, keys, recovery codes or unnecessary personal details.

## 1. Identity, people and handling scope

| Field | Entry |
|---|---|
| Assessment ID / record version / asset state | [ID / version / Draft, Review, Approved or Superseded] |
| Business / accountable business owner | {{business.name}} / {{business.owner_name}} |
| Project / systems being considered | {{project.name}} / {{business.systems}} |
| Date / facilitator / authorised record location | [local date / person / client-controlled location reference] |
| Business purpose / candidate workflow ID | [specific outcome / WF01] |
| Administrative contact and authority reference | [person, role, scope of authority, evidence ID] |
| Discovery stage and method | [administrative scoping, interview, walkthrough, supplied file or AI processing] |
| Permitted participants / data categories / exclusions | [exact proposed or authorised scope; distinguish which] |
| Collection and processing path | [method; each service/account or human-only step; input, output and copy destinations] |
| Permitted storage, recipients and retention/disposal reference | [locations and people; authorised policy reference; unresolved parts] |
| Permitted reads, writes and actions / excluded actions | [exact scope; decision IDs; consequential actions reserved for people] |
| Sanitisation, if selected | [necessary fields; where originals remain; permitted preparation method; checker and residual-context/metadata evidence] |
| Handling prerequisites and G0 decision reference | [control/evidence IDs; DEC01; affected holds] |
| Stop/help and incident contact route | [authorised contact, substitute if available, follow-up point; incident route before personal/confidential/restricted discovery] |

Use the table below as the single people register. A person may hold several roles if authority and ability are established. Give unknown ownership a gap ID; do not invent a name or authority.

| Person ID / name or approved reference | Role and exact responsibility | Authority/ability evidence | Substitute and authorised contact route |
|---|---|---|---|
| P01 / [reference] | [outcome, data, system, source, reviewer, recovery or incident responsibility] | [E IDs; scope and limits] | [reference or gap ID] |

Initial contact permission covers its stated administrative purpose only. Human-only discovery needs its own handling permission. Before later AI use, establish the intended service's applicable controls and a new or continuing G0 decision for that method.

## 2. Business profile and outcome

Keep this profile focused on the work being assessed.

| Field | Entry and evidence links |
|---|---|
| What the business does for this assessment | [one useful description; claim label; E ID] |
| Work to improve and intended users | [task, users, output and outcome; P IDs; E IDs] |
| Outcome owner / reviewer | [P IDs; authority and relevant ability evidence] |
| What goes wrong today | [specific error, delay, repeated work or uncertainty; reported versus observed] |
| What a useful result would look like | [checkable outcome; limits and current unknowns] |
| Human decisions and checks | [decisions reserved for people; check sources; exact actions needing separate authority] |
| Candidate scope and exclusions | [one WF ID; permitted data/output/recipient boundary; no assumed access] |
| Current fallback and continuity | [manual method, authoritative records, help/recovery owner; unresolved limits] |

**Authoritative source index**

| Source ID | System of record / location reference | Owner / version or date / accessible scope | Claim limits, gaps or conflicts / linked evidence |
|---|---|---|---|
| SRC01 | [record and authorised reference] | [P ID / version/date / exact scope] | [E IDs; GAP IDs; authority reason] |

Record both the operational system of record and any reference used to explain the work. An AI conversation or remembered fact cannot substitute for a missing source. Final placement and conflict-resolution rules are a CE-006 hand-off.

## 3. Current-state workflow map

**WF01:** [workflow name, trigger, start/end, people and time window].  
**Observation scope:** [permitted walkthrough/example; E IDs; whether observed or reported].

| Step | Input and authoritative source | Person / system / hand-off | Output and recipient | Current check / evidence / gap |
|---|---|---|---|---|
| W01 | [input; SRC ID; required identity/date] | [P ID; system; next person] | [output; recipient; storage] | [check; E ID; claim label; GAP ID] |

**Exceptions and coverage**

| Case ID / normal or exception | What changes and why it matters | Evidence / inaccessible or missing cases | Existing response, fallback and claim restriction |
|---|---|---|---|
| CASE01 / [type] | [missing/stale source, ambiguous identity, cross-role step or other material variation] | [E IDs; accessible scope; GAP ID] | [person/check; restricted conclusion] |

Coverage reason: [explain why the evidence supports this limited description; name material cases still missing and the resulting restriction]. There is no fixed interview or example count. Use the consequence and variation to justify evidence depth.

Candidate AI boundary: [if useful, name the proposed input, transformation, draft output, reviewer and permitted recipient]. Mark it `proposal`. Available access is evidence to establish, even when no connection is proposed. Copying a file still needs permitted handling.

## 4. Alternatives, value and acceptable effort

Compare each option against the same outcome in §2. Keep estimates labelled and selection open until the outcome owner decides.

| Option | How it would address the outcome | Supporting evidence / gaps | Review, error, running-cost and maintenance implications | Recommendation and reason |
|---|---|---|---|---|
| Current method | [current approach] | [E/GAP IDs] | [observed, reported or unknown] | [retain/change; proposal] |
| Process fix | [simpler change to the work] | [E/GAP IDs] | [effort and restrictions] | [proposal] |
| Existing tool | [capability already available; verify if needed] | [E/GAP IDs] | [effort and restrictions] | [proposal] |
| Bounded AI assistance | [one candidate; no assumed connection or action authority] | [E/GAP IDs] | [checking, correction and ongoing obligations] | [proposal] |

**Measurement and effort agreement, before progressing through G1**

| Field | Entry |
|---|---|
| Current baseline and evidence | [task volume/period; owner/facilitator administration, doing work, review, corrections and failures; observed/reported/unknown] |
| Proposed measures and units | [minutes per assessment/task; counts per period; NZD per agreed period where relevant; basis, including GST treatment if costs are used] |
| Proposed benefit and uncertainty | [hypothesis; source; unknowns; no invented savings or ROI] |
| Acceptable assessment, review, correction and maintenance effort | [owner-agreed limits; units/period; E/DEC reference; unknown until agreed] |
| Running-cost limit and basis, where relevant | [owner-agreed amount/period/basis or unresolved; no purchase authority] |
| Stop and reconsider point | [event/effort limit; responsible P ID; narrower route/process fix/no-change options] |
| Measurement owner and proposed method | [P ID; independent baseline/comparison evidence; separate trial authority needed] |
| G1 effort agreement and selection decision | [DEC ID; unresolved prerequisites and restricted next action] |

An effort limit cannot waive a required control. If evidence cannot be obtained within the agreed scope, record a narrower route, a separately authorised investigation, a process fix or no AI route. Planned measures are not actual results.

## 5. Evidence, control and capability worksheets

Repeat these blocks only when a new claim, control or involved product needs an entry. Link IDs across the profile, map, coverage and decisions.

### 5.1 Evidence entry

| Field | Entry |
|---|---|
| Evidence ID / supports | [E01 / DIS, S, R, WF, CASE or decision references] |
| Claim / claim label | [exact statement / one of the six labels above] |
| Source and responsible owner | [SRC/P IDs; authorised location reference; version/source date] |
| Accessible and permitted scope | [records/time window/data/recipients; G0 reference where collection required] |
| Expected condition, fixed before checking | [what suitable evidence should show; no retrospective pass rule] |
| Method / checker / checked date | [observation, record review or demonstration; person; date, or not checked] |
| Actual observation | [what was seen; retain reported words as user statement; not observed if absent] |
| Conclusion and limit | [supported claim for exact scope; unavailable cases; vendor statement versus actual configuration] |
| Conflict, gap or linked approved source | [GAP ID; conflicting evidence; approved reference if available] |
| Permitted evidence retention | [reference only, or necessary authorised copy; location and policy reference] |

### 5.2 Control evidence entry

| Control ID / coverage IDs / exact scope | Applicability, reason and authority | Expected condition / evidence IDs | Actual result and conclusion limit | Restricted activity / gap / decision |
|---|---|---|---|---|
| CTRL01 / [S/R IDs; handling method] | [selected/not applicable/deferred; reason; DEC ID] | [condition; E IDs; check method/person/date in evidence entry] | [verified/not verified/failed for applicable scope; no pass for excluded elements] | [activity; GAP/DEC IDs; next required evidence] |

A checked condition that fails is `failed`. Missing evidence is `not verified`. A planned test, owner intention or public product statement cannot establish actual protection. Not applicable elements get a scoped reason, not a verification result. Controls required for the current handling method cannot be deferred. Later demonstrations remain not verified and their dependent use stays blocked.

### 5.3 Dated capability entry, for each involved product

| Field | Entry |
|---|---|
| Capability ID / product and plan | [CAP01 / exact product/plan; keep different products separate] |
| Workspace/account identity and role/admin | [safe reference; P ID; no credentials] |
| Platform/region and execution surface | [local/cloud/browser/app/API where relevant; unknowns] |
| Intended data/action and required capability | [scope and prerequisite] |
| Available file/browser/app access versus intended access | [actual scoped observation; unnecessary access/gap] |
| Input/output/copy destinations and handling controls | [observed training, memory, retention, export/sharing and recipient controls where applicable; E IDs] |
| Official source / check date | [source for expectation; date; does not establish the observed client state] |
| Owner/admin observation / date / result limit | [E/CTRL IDs; exact observation or not verified] |
| Fallback and decision references | [manual route; P ID; DEC/GAP IDs] |

For a human-only stage, record the actual note storage and recipients. Mark unused AI-product capabilities not applicable with a scoped reason. Verify them and obtain handling authority before any later use. This worksheet supplies no product-specific menu procedure.

## 6. Coverage and conditional requirements

These are routing rows, not separate forms. Each row links an answer and evidence already recorded above, plus any gap, restriction and next owner action. Review every row. Linked evidence can support several rows if its scope fits.

### 6.1 Discovery coverage

| ID | Check the answer in | Evidence, gaps and next action |
|---|---|---|
| DIS01 Outcome and owner | §§1-2 | [E/DEC/GAP IDs] |
| DIS02 Current work | §3 | [E/CASE/GAP IDs] |
| DIS03 Exceptions and coverage | §3 | [E/CASE/GAP IDs; missing cases/restriction] |
| DIS04 Authoritative records | §§2, 5.1 | [SRC/E/GAP IDs] |
| DIS05 Data and actions | §§1, 3, 5.3 | [E/CTRL/DEC/GAP IDs] |
| DIS06 Value and effort | §4 | [E/DEC/GAP IDs; units/period and unknown measures] |
| DIS07 Simpler alternatives | §4 | [E/DEC/GAP IDs] |
| DIS08 Human control | §§1-2, 7 | [P/E/DEC/GAP IDs] |
| DIS09 Candidate boundaries | §§2-3, 6.3, 9 | [scope/module/DEC/GAP IDs] |
| DIS10 Fallback and continuity | §§1-2, 8 | [P/E/CTRL/GAP IDs] |

### 6.2 Security coverage

| ID | Check the answer in | Evidence, applicable control scope and restriction |
|---|---|---|
| S01 Purpose and authority | §§1, 7 | [E/CTRL/DEC/GAP IDs] |
| S02 Minimum data and sanitisation | §§1, 5.1 | [E/CTRL/GAP IDs; originals/derivatives] |
| S03 Product and account identity | §5.3, or §1 for human-only handling | [CAP/E/CTRL/GAP IDs; justified exclusions] |
| S04 Authentication, device and recovery | §§1, 5.2-5.3 | [owner/admin observations of MFA or managed equivalent, user access, device access/update protection and reachable recovery owner; E/CTRL/GAP IDs] |
| S05 Destinations and copies | §§1, 5.3 | [E/CTRL/GAP IDs; actual storage/recipient scope] |
| S06 Sources and untrusted content | §§2, 5.1 | [SRC/E/CTRL/GAP IDs; source instructions treated as content] |
| S07 Access and human control | §§1, 5.3, 7 | [intended/actual access; E/CTRL/DEC/GAP IDs] |
| S08 Output checking and consequence | §§2-3, 6.3 | [reviewer ability; E/CTRL/GAP IDs; specialist need] |
| S09 Preservation and fallback | §§1-2, 8 | [E/CTRL/GAP IDs; preserved originals, approved backup scope, recovery owner; restore/revocation/retained-copy evidence when relevant] |
| S10 Decision and re-entry | §§7-8 | [DEC/E/CTRL/GAP IDs; change triggers] |

### 6.3 Trigger review

Answer `yes`, `no` or `unknown` for each trigger. Separately record selected/not applicable/deferred applicability, its reason, authorising decision, required evidence and affected restriction. Unknown is unresolved; it cannot justify not applicable. Link shared details instead of repeating them.

| ID | Trigger to review | Answer / applicability and reason / authority | Evidence, gap, owner and restriction |
|---|---|---|---|
| R01 | Personal, sensitive, confidential or restricted information | [answer; exact categories/destinations; scoped applicability] | [data owner; permitted purpose, minimum fields, contractual/privacy/retention references; adviser if unclear] |
| R02 | Multiple roles, clients or shared workspaces | [answer; audiences and boundaries] | [data/system owners; actual membership/sharing/account evidence; CE-008 requirement; no assumed isolation] |
| R03 | Connection, installation, settings/memory edit or access expansion | [answer; exact proposed change or exclusion] | [system owner; G3 authority and preservation/recovery; CE-006/CE-010 requirement] |
| R04 | Consequential decisions or external actions | [answer; consequence and reserved actions] | [action/decision owner; checked payload/evidence and explicit authority; no sending/spending/deletion/commitment assumed] |
| R05 | Finance, tax or financial conclusions, including supplied files | [answer; question, intended decision, period, units, GST/accounting basis if relevant] | [outcome owner and qualified adviser; unresolved basis; CE-006/CE-011/CE-015 requirements; no financial conclusion here] |
| R06 | Completeness, status or operational-coverage claim | [answer; exact proposed claim and time window] | [source/outcome owners; authoritative status list, identities and accessible coverage; restrict partial claims; CE-011/CE-015 requirement] |
| R07 | Preservation, offboarding, access loss or reliance on one AI workflow | [answer; proposed change/dependency] | [system/record owners; preservation, fallback, restore/revocation/copy-retention requirements; no irreversible action] |
| R08 | Material change, suspicious content or possible disclosure | [answer; known event; future change points even if no current event] | [relevant/incident owner; hold scope; impact, evidence and explicit re-entry; CE-015/CE-016 requirement] |

Core controls still apply to every route. Review the approved security baseline §3 for additional evidence and restriction details when a trigger applies. The client owner and appropriate adviser establish obligations; this record makes no legal-compliance determination.

## 7. Scoped decisions, with G0 and G1 kept separate

Use one block for each decision. An approval reference must identify a person whose authority is established. Requested, recommended and approved are different facts.

| Field | Entry |
|---|---|
| Decision ID / gate / decision type | [DEC01 / G0 or G1 / handling permission or outcome selection; keep content, progression, system action and operational acceptance separate] |
| Affected record/asset versions | [IDs and versions; exact collection method/candidate] |
| Prerequisites and expected evidence | [E/CTRL/GAP IDs; expected conditions fixed before checking] |
| Actual evidence and prerequisite result | [observations; verified/not verified/failed for linked controls; unresolved parts] |
| Approver / authority evidence / date | [P ID; E ID establishing authority; exact dated decision reference] |
| Explicit decision and exact scope | [authorised stated discovery scope, restricted synthetic planning, blocked named activity, process fix, no change or bounded candidate selection] |
| Conditions, exclusions and remaining holds | [data/people/systems/actions; GAP IDs; no hidden waivers] |
| Next action / owner / follow-up point | [bounded action; P ID; event/date; no elapsed-time approval] |

**G0 check:** Does the decision cover this exact collection/processing method, data, people, destinations and applicable verified controls? An interview decision is not an AI-upload decision. If unclear, hold affected work.

**G1 check:** Has the outcome owner chosen against the same outcome after reviewing current work, material exceptions, alternatives, scope, review/maintenance effort, cost basis and the measurement plan? Record the owner's reason. Missing prerequisites keep configuration design on hold. Choosing a process fix or no AI route is a valid outcome.

Record later G2-G6 references only when an actual decision exists. Otherwise write `not decided` and name the dependent restriction. G1 selection supplies no source-placement approval, final instructions, installation authority, workflow reliance or release.

## 8. Gaps, stop rules, changes and re-entry

| Gap/stop ID / linked E, CTRL, R, G or source | Affected activity / last safe scope | Owner, substitute/contact and follow-up point | Required evidence / fallback / next action | Re-entry decision and history |
|---|---|---|---|---|
| GAP01 / [IDs] | [blocked collection, configuration, action or reliance; independent permitted work] | [P ID; authorised route; event/date] | [specific missing or failed prerequisite; manual fallback] | [not authorised, or DEC ID with exact checked scope; prior version/result preserved] |

Change record: [change ID/date; what changed; affected record/source/asset versions, data, accounts, people, tools, settings or destinations; R08/G6 impact; held scope; new evidence and decision references]. No universal expiry period is assumed.

If the affected boundary is unknown, hold the whole candidate route. A narrower route needs an explicit owner decision and reassessed controls. Retain unresolved failures even when an alternative is chosen. Suspected exposure follows the authorised incident route; do not copy the payload into AI, improvise deletion or decide external notifications. Required observations/retests and the relevant owner's explicit decision precede resumption; an incident also needs the incident owner's clearance.

## 9. Selected requirements and later hand-offs

Keep one row per relevant requirement. Applicability decisions need a reason and authorised scope. A deferred requirement remains excluded from current use. The task named below receives requirements; this record does not develop that task's deliverable.

| Requirement ID / linked evidence | Applicability / reason / decision | Receiving task and responsibility | Gap, restriction and next owner action |
|---|---|---|---|
| REQ01 / [IDs] | [selected/not applicable/deferred; DEC ID] | [task; responsible P ID or unassigned gap] | [specific prerequisite; bounded next action] |

| Requirement type | Later task |
|---|---|
| Source authority, conflicts, placement, preservation or knowledge/memory change | CE-006 |
| Instruction requirements; boundary-dependent text stays provisional | CE-007 |
| Roles and smallest justified Project/workspace boundaries | CE-008 |
| Selected connection, permissions, revocation and recovery needs | CE-010 |
| Workflow output requirements, independent expected results and specialist/finance review | CE-011 and CE-015 |
| Assurance and targeted change checks | CE-016 |
| Independent use, guide and recovery needs | CE-017 |
| Package reconciliation and release | CE-014 and CE-018, with their prerequisites |

No receiving task is opened by filling a row. Master progression still follows the manifest. Operational G0-G6 decisions remain client-owned.

## 10. Proposed completion-effort and facilitator checks

**Plan only. No trial, time target, savings or usability result is established.** Obtain separate authority for any trial and its participants/data/handling. Agree expected observations and acceptable effort before running it. A synthetic document review cannot establish behaviour in a real account or independent use.

| Proposed check | Do this, if separately authorised | Check this | Expected result to agree before the trial |
|---|---|---|---|
| Record completion | Time active work by phase: scoping, mapping, evidence review, decision recording and administration. Track waiting separately | Minutes; interruptions by owner/role; repeated questions and cause; corrections and repeated entries; missing evidence | One answer/owner/source reused by ID; unresolved evidence remains visible; actual effort compared with the owner-agreed limit |
| Another facilitator can follow the record | Give an authorised second facilitator the record and permitted references; ask them to locate the blocked activity, last safe scope, responsible owner, missing evidence and next action | Accuracy against those recorded fields; assistance needed; time to locate them; ambiguity/corrections | The same scoped hold and next action can be found without inventing permission; acceptable effort agreed beforehand |
| G0 and G1 remain distinct | Ask the facilitator to identify the collection permission and the outcome decision separately | Exact method/data/recipient scope and evidence; what remains blocked | Neither decision is inferred from the other; undecided later gates remain visible |
| Outcome and effort remain honest | Review alternatives and the proposed measurement method with the outcome owner | Baseline source, units/period, administration, checking, corrections, running cost and maintenance; uncertainty | No invented benefit or readiness claim; owner can explain the choice and the stop/reconsider point |

Trial result block, left empty until authorised and run: [authority/scope; record versions; participant roles; expected conditions; actual minutes/counts/cost basis; observation method/date/checker; assistance; corrections; limit/decision; retained evidence reference]. Report `not run` while empty. Workflow/adoption trials belong to later tasks.

## Source trace and review gate

| Draft section | Approved basis |
|---|---|
| §§1-3 | Discovery §§2-4, DIS01-DIS05/DIS08-DIS10; security §§1-2.1, S01-S09 |
| §4 | Discovery DIS06-DIS07, §§4.1-5; CE-003 §6.1 G1 |
| §§5-6 | Discovery §§3.1, 4-4.1; security §§2-3, 5-6 |
| §§7-8 | Discovery §§2, 4-5; security §§4, 6; CE-003 §§6-6.1 |
| §§9-10 | Discovery §§4.1-5; security §6; CE-003 §6.2; CE-S015 §§2-3 |

Review this file with `CE-005_FICTIONAL_WORKED_EXAMPLE.md`. The example illustrates how gaps and decisions link; it proves no client control, workflow, usability, burden or readiness. The form is deliberately complete enough to trace coverage, which adds reading effort. Reusing IDs and completing only relevant repeatable blocks reduces duplication; actual burden remains to be measured.

Brad's next decision is content review of the two CE-005 v0.1 assets. D26 authorises preparation only. CE-006 remains BACKLOG until separate subsequent drafting authority is recorded. Preserve the approved baselines and D16's provenance, visual-review and product/client-setting limits.
