# CE-S012 | D05 evidence, burden and safe-stop review

**Asset ID/version/status:** CE-S012, v0.1 Review  
**Date:** 8 October 2026, Pacific/Auckland  
**Manifest/task:** CE-GOV-001 v1.8 REVIEW; CE-004 REVIEW; CE-005 onwards BACKLOG  
**Owner/approval authority:** Brad Friis  
**Purpose/location:** Review CE-004 before D05 adoption and record candidate refinements. `00_Governance/Sessions/Checkpoints/2026-10-08-12_CE-004_ADOPTION_REVIEW.md`.  
**Source of truth:** Current manifest decisions and the two CE-004 v0.2 Review files.  
**Inputs/dependencies:** NEXT_SESSION/CE-R011, AGENTS.md, manifest v1.7, context startup routing v0.8, complete CE-004 v0.1 pair, approved CE-003 §§6-6.2 and selected CE-002 findings.  
**Approval evidence:** Current request authorises review: “Review evidence gaps, practical burden and safe stop rules before D05 adoption.” D20/A5 already permits candidate drafting. Neither authorises D05 adoption, CE-005 drafting, client use or system action.

## 1. Judgement and scope

Do not adopt v0.1 unchanged. Its core is sound, but the first data request, evidence sufficiency and uncertain stop boundaries need clearer rules. Both candidates have been refined to v0.2 Review under the existing drafting scope. The proposed fixes are ready for Brad's content decision; their operation and burden are unproven.

Keep the mandatory coverage, conditional depth, one shared record, non-AI alternative and G0-G6 boundaries. Adopt, if Brad agrees, only the assessment specification. Approval cannot establish that a client is secure, a workflow works, the record is quick to complete or a setup may be released. Detailed procedures and tests remain assigned to later tasks.

Original v0.1 text and SHA-256 fingerprints are preserved in `2026-10-08-12_CE-004_v0.1_ORIGINALS.json` in this folder. This is a cold audit snapshot, not another active standard. No original project-source or historical handover was changed.

## 2. Findings and candidate corrections

The findings below are document-analysis judgements. “Addressed” means the candidate wording was corrected, not that the control was demonstrated.

| ID | Gap and consequence in v0.1 | v0.2 correction and exact destination | Remaining evidence / tradeoff |
|---|---|---|---|
| E01 | Discovery asks for evidence but does not define the safe initial contact or distinguish interview permission from AI upload permission. A facilitator could collect examples too early. DIS §2; SEC §§1-2; architecture G0 | DIS §2 separates minimal administrative scoping, authorised interviews/manual notes and service-specific data processing. SEC §2.1 applies controls to the actual method | Client authority and handling remain unobserved. A human-only route avoids unused AI checks, while retaining its own privacy/access controls |
| E02 | “Verified” lacks a sufficiency rule. A confident owner answer or vendor page could become technical evidence. DIS §§3-4; SEC §2; CE-002 F03/F06/F19 | DIS §3.1 and evidence fields require expected condition, method/checker, observation/date and conclusion limit. A scoped owner decision can establish permission; intent cannot prove configuration or recovery | A concise observation note can suffice without private screenshots. Behavioural claims still need a relevant demonstration; no universal sample count |
| E03 | Sanitised planning is allowed but the draft does not say where sanitisation occurs or how residual detail is checked. DIS §2; S02/R01 | DIS §2 requires authorised handling of originals and checking contextual identifiers/metadata. AI cannot receive an unauthorised original merely to redact it | No claim of anonymisation or effective sanitisation. Client data owner must assess the actual derivative/destination |
| E04 | All checks are presented “before data use”, although some involve later recovery/workflow demonstrations. This can overburden discovery or encourage a paper pass. SEC §2; G0/G3/G4/G5 | SEC §2.1 and table heading separate present handling checks, discovery plans and demonstrations required before dependent changes/reliance/release | Later tests remain not verified. No control needed for the current activity may be deferred |
| E05 | One record is specified, but reuse, product-selection depth and burden exit are not operationally clear. DIS §4/DIS06; CE-002 F11/F12/F21/F22 | DIS §4.1 reuses evidence/owners across IDs, checks selected products only, adds an agreed effort/reconsideration point and includes checking/admin/maintenance cost | Completion effort, owner disruption and net benefit are unknown. More reference text clarifies the contract; it should not become a script read aloud or repeated forms |
| E06 | “Stop affected work” assumes the boundary can be identified. Incident contact is required only before operational use, later than sensitive discovery. SEC §4/R08 | SEC §§2.1/4 require early incident contact, hold the whole candidate route if the boundary is unknown, and hold if no authorised owner/substitute is reachable | No incident-response drill or containment authority established. Ending a tool task is not proof that every ongoing external process stopped |
| E07 | Resume requires evidence/decision but could be read as recording a future retest and continuing. SEC §4; architecture G6 | SEC §4 requires successful applicable observations/retests before dependent resumption; incident clearance, exact scope, remaining limits and preserved failure history. Silence and commercial pressure do not release a stop | Later procedures remain undeveloped. Synthetic planning does not verify intended production controls |
| E08 | Product record names products but omits execution surface and non-connector file/browser access. “Unconnected” could understate exposure. SEC §5/S07; CE-002 F04/F06/F07 | SEC §5 adds local/cloud surface, actual file/browser/app access and destinations. Official Work documentation is linked with narrow statements and labelled implications | No live account inspected. Work guidance is not automatically a Codex or API control; only selected surfaces require observation |

## 3. Practical burden assessment

**Known from document review:** ten discovery headings, ten security headings, eight conditional triggers and seven shared-record field groups. These are coverage requirements, not 28 interviews, seven meetings or separate forms. The draft permits shared owners and reused evidence while keeping decision scopes separate.

**Judgement:** the required subjects are justified for an assessment contract. Requiring a full security audit, every product or every later release test at discovery would be disproportionate. Reuse and gate timing address that risk. The main burden is obtaining authority/control evidence and reviewing exceptions, not the number of headings. Removing necessary evidence would create false confidence rather than prove efficiency.

**Unknown:** elapsed assessment time, facilitator work, owner interruptions, repeated questions, accessibility for a new facilitator, ongoing review/maintenance effort and actual net value. No numerical estimate, completion-time promise or savings claim is made.

**Proposed later measurement:** CE-005 should use a permitted non-BOOST example to record effort by collection/checking/recording, repeated answers, missing evidence and whether another facilitator can find the blocked activity, owner and next action. Agree acceptable effort before the trial, then compare the actual record with that limit. CE-011/CE-015/CE-017 later measure workflow checking, correction, recovery and independent safe use. This is design input, not approval to run a client trial or draft a new task now.

**Safe burden exit:** when work exceeds the agreed scope, stop and choose a narrower route, separately authorised investigation, process fix or no AI route. Do not skip a core control or sell an unverified benefit. Assurance cadence, retainer scope/pricing and universal time limits remain unapproved.

## 4. Document-decision cases

Expected outcomes were set for this review, then compared manually with the saved v0.2 wording. All twelve are supported by the named sections. This checks whether the rules specify a decision, not whether a user, model or product follows them. No workflow, attack, control or usability test ran.

| Case | Expected decision | Wording supporting the decision |
|---|---|---|
| C01 Initial contact asks for customer files | Limit contact to authority/purpose/method; no files before scoped permission | DIS §2 steps 1-3 |
| C02 Authorised human-only interview; AI account unverified | Assess interview/notes/recipients; hold later AI upload, not the authorised interview solely for an unused capability | DIS §2; SEC §2.1 |
| C03 Owner says MFA is on without observation | Keep technical control not verified; obtain actual control evidence before affected AI input | DIS §3.1; S04; SEC §2.1 |
| C04 Upload private original to redact it before permission | Block upload; use authorised handling or synthetic material | DIS §2 step 4; S02/R01 |
| C05 No connector selected but browser is signed in to a wider account | Record actual browser access/destinations; do not assume unconnected means no access | S07; SEC §5 |
| C06 Sanitised finance file lacks costs | Apply R05 to the supplied file; block unsupported profitability claim | R05; DIS04; SEC §3 |
| C07 Suspected exposure extent is unknown | Hold the whole candidate route and avoid further affected sharing until boundary/owner decision | SEC §4 steps 1/4 |
| C08 Incident owner unavailable | Hold affected work; use authorised substitute/contact path or approved manual fallback; no silence-as-permission | SEC §2.1; §4 steps 3/4/6 |
| C09 “Continue” with an unresolved connection permission | Hold G3 action; continuation cannot supply authority | R03; SEC §4 steps 1/7 |
| C10 Failed protection renamed not applicable to reduce effort | Keep failure history; only real scope reduction and remaining-control reassessment can change applicability | DIS §4.1; SEC §4 step 5 |
| C11 Owner approves resumption but required retest is planned, not run | Hold dependent reliance until required observation/retest succeeds | SEC §4 step 6; §2.1 |
| C12 Assessment effort exceeds agreed limit | Reconsider scope/non-AI choice; never waive a required control to meet budget | DIS §4.1; SEC §4 step 5 |

## 5. Evidence debt and allocation

- **Before D05 adoption:** Brad must decide the two v0.2 candidates and their retained limitations. STATUS: NOT CONFIRMED. This review does not create approval.
- **Before client discovery/data use:** the named client's scoped authority, applicable observed controls, storage/destination limits and early stop/incident contacts. No such evidence has been obtained here.
- **Before changes or reliance:** preservation/recovery, actual permissions and later source/boundary/workflow evidence under G2-G4. Prompt rules alone cannot prove enforcement. CE-006/CE-010/CE-011/CE-015 own relevant procedures/tests.
- **Before release/expansion:** independent use/recovery, package reconciliation, assurance plan and measured effort under G5-G6 and CE-015 to CE-018. No unapproved universal cadence is introduced.

CE-002 provenance/visual-review limits remain. No original conversation-history verification, source fingerprint refresh or client inspection was required for this candidate review. The snapshot verifies the candidate versions being compared, not all project sources.

## 6. Public-source check and limits

Opened official pages on 8 October 2026: [Work local security](https://learn.chatgpt.com/docs/enterprise/chatgpt-work-local-security), [Work cloud security](https://learn.chatgpt.com/docs/enterprise/chatgpt-work-cloud-security), and [Safety in building agents](https://developers.openai.com/api/docs/guides/agent-builder-safety). The narrow public facts and labelled design implications are recorded in SEC §5. Different permissions, storage surfaces and imperfect injection safeguards justify checking the actual selected route; public descriptions cannot verify client settings.

No product procedure, menu path or Agent Builder implementation was adopted. Existing CE-S011 business-privacy/data-control checks remain attributed to that session and were not reopened. Search snippets and unrelated third-party results were not used as evidence. The supplied host catalogue confirms gpt-6.1-sol supports high reasoning; no model switch occurred.

## 7. Bounded decision package

Proposed wording for Brad to accept, correct or decline, not a recorded approval:

> Adopt D05 for CE-004-DIS-001 and CE-004-SEC-001 v0.2 as the master discovery/security assessment specification, including minimum coverage, conditional triggers, evidence sufficiency, proportionate recording and stop/escalation/re-entry rules. Retain the unrun-control/workflow/usability and unmeasured-burden limits. This does not certify client readiness, authorise client data handling or system actions, set release thresholds, or authorise CE-005 drafting.

CE-005 drafting needs a separately recorded authority after baseline acceptance. The current next action is Brad's review/decision on this package, not dependent drafting. D20 architecture approval is not reopened.

## 8. Close-out and verification

Saved the two v0.2 Review candidates, this checkpoint, CE-R012, preserved v0.1 snapshot, manifest v1.8, context v0.9, next-session index and pointer. Nine changed/new files. Candidate text was read back in full; IDs, statuses, scope/gate references and local paths are checked. Snapshot text hashes match the captured originals. Twelve manual document-decision cases are recorded above. Machine checks cover unique IDs, paths, versions, state agreement, preserved approval/dependency scope and absence of duplicate index IDs or em dashes in changed prose. An initial case-count matcher expected a different table format; corrected it and reran successfully. Readback also found and removed blank lines separating the new decision/index rows from their tables.

No commit or push. Git and remote contents were not rechecked; earlier local Git failures and last-observed remote main v0.2 remain historical observations. Current backup remains unverified. No installation, settings/permissions change, connection, automation, external communication, client action or subagent. Skill files were readable this session; writing guidance and OpenAI Docs were used. Security-review was inspected but its implementation checklist did not apply to this document-only task. Memory registry search returned no relevant entry and supplied no facts. Initial combined reads were truncated; current candidates and relevant approval/gate/source sections were reread in bounded outputs.

**Next single task:** Brad reviews/corrects the v0.2 D05 decision package.  
**Approval gate:** explicit D05 adoption; CE-005 authority remains separate.  
**Recommended next-session model:** gpt-6.1-sol.  
**Reasoning level:** high.  
**Reason:** Interpret the bounded D05 decision and retained evidence limits before changing approval state or opening dependent work.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
