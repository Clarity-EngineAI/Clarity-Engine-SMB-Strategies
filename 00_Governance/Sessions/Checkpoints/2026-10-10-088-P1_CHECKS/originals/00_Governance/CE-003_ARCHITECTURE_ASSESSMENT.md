# CE-003 | Architecture dependencies and tradeoffs

**Document ID:** CE-003-ARCH-001  
**Version/status:** 0.2 Approved within D20 scope  
**Date:** 8 October 2026, Pacific/Auckland  
**Owner/approval authority:** Brad Friis  
**Purpose/location:** Assess the fixed core, adaptable modules and dependency rules for the reusable method. Saved in `00_Governance/CE-003_ARCHITECTURE_ASSESSMENT.md`.  
**Source of truth:** The manifest establishes decisions. Preserved sources establish draft content. This assessment proposes architecture; it does not establish product capability or client readiness.  
**Inputs/dependencies:** CE-001; CE-002 accepted with retained limits on 8 October 2026, D16; D03 fixed-core direction; D04 three-part package; D07 acceptance testing; D08 assurance requirement.  
**Authorisation evidence:** D16-D18 authorised assessment/refinement/review. On 8 October 2026 Brad explicitly approved A1-A5 and instructed: “Approve CE-003 v0.2 A1-A5 within those limits; apply the dependency amendments and begin CE-004 drafting.” Manifest D20 records adoption of A1-A4 and subsequent drafting authority under A5. D05 detail, client actions and release remain separate approvals. No parallel work authorised.

**Decision annotation, CE-S011:** The v0.2 design content below is retained as reviewed. “Proposed”, “recommendation” and pending-approval language in the body describe its drafting context; D20 now adopts only the section 7.1 bounded package. The ten section 4.1 amendments are applied to manifest v1.7. No wholesale adoption of source methods or vendor procedures follows. Pre-annotation SHA-256: `b52c2c4300e445f7026747706c3be8cfb2befbb89d4314982b54e8ad68c35811`.

## 1. Recommendation and boundaries

Use a fixed set of required outcomes, with modules selected for the client's work, evidence and risk. Retain the 17-stage draft as a content source, rather than make its numbering the compulsory client journey. Keep the retired 12-stage sources as history under D13.

This follows confirmed direction D03. The detailed core and adaptation rules below are proposals for Brad to review, not an approval of D05 or a final discovery/security policy.

Keep three distinct levels:

| Level | Job | What it must not imply |
|---|---|---|
| Master build, CE-001 to CE-018 | Develop and approve reusable assets | Each build task is a client workshop or ChatGPT Project |
| Client delivery | Apply approved assets to verified client needs | Every client needs all 17 stages, finance access or brand redesign |
| Product procedures | Explain a verified action in a specific environment | A universal menu path, entitlement, permission or confidentiality boundary |

Use the current Markdown library and saved records first. It is sufficient for reviewing and maintaining this method. A portal or executable wizard would add access, deployment and support work before the process has passed a pilot. Revisit tooling only after a measured failure of the file-based method. No framework or settings change is proposed for this task.

## 2. Required outcomes and adaptable depth

The core should specify what must be established before a particular use, rather than require the same amount of work from every client.

| Proposed core outcome | Evidence required for the selected workflow | Adaptable depth | Review basis |
|---|---|---|---|
| Scope, owner and purpose | Named outcome, responsible people, permitted data/actions, current method, success measures and acceptable review effort/cost; compare AI with a process fix or existing tool | Number of roles and breadth of discovery; the decision may be to stop AI setup | F11-F12, F16; D03 |
| Safe handling and authority | Verified prerequisites for the intended data and action; unresolved controls and stop conditions | More investigation where sensitivity, access or consequence warrants it | F02-F04, F06-F09; AGENTS.md controls |
| Authoritative evidence | Source owner, version/date, accessible scope, conflicts and known gaps | One approved reference may suffice; operational visibility needs adequate status records | F01, F05, F10, F17-F18 |
| Minimum configuration | Traceable instructions and justified workspaces, with proposed, approved and installed states distinguished | No connection or memory change is required merely to complete setup | F07, F14-F16 |
| Demonstrated performance | Expected results, actual outcomes, human checking, failure cases and relevant retest | Tests follow selected modules and risk; repeat counts and thresholds remain to be approved | F19; D07 |
| Independent use and continuity | Practised checks, usable handover, manual fallback, maintenance and recovery owners | Training and support match the route; no fixed retainer or calendar schedule assumed | F09, F13, F21-F22; D04/D08 |

Consequential sending, spending, commitments, irreversible deletion and external client-record changes retain explicit human authorisation under existing rules. Instructions should support those controls; actual access and action controls must also be checked. Read-only access still requires appropriate data handling and output checks.

CE-004 must turn the proposed safe-handling outcome into an approved assessment: baseline scope, risk triggers, evidence, owners and stop conditions. This assessment deliberately sets no universal sample size, plan choice, compliance claim or pass threshold.

## 3. Adapt the 17-stage content without losing controls

All 17 source stages are accounted for. Stage numbers below identify source content, not a newly approved delivery order.

| Source stage | Proposed treatment | Prerequisite or trigger |
|---|---|---|
| 1 Security | Required outcome; depth depends on scope and risk | Before intended sensitive processing or connection; sanitised planning may continue only within permitted scope |
| 2 Business discovery | Core, merge overlapping questions with stage 3 | Evidence about actual work before configuration |
| 3 Questionnaire | Input to one profile, rather than a separate compulsory interview | Record facts, user statements, contradictions and unknowns once |
| 4 Memory audit | Core placement decision; audit/change conditional | If existing AI knowledge will be relied on or changed, review permitted material and preservation first |
| 5 Account instructions | Minimum justified rules; finalisation follows evidence | No unapproved business or commercial facts; later rule changes identify affected versions |
| 6 Project architecture | Required selection decision; implementation justified by need | Workflow, source and access requirements before choosing workspaces |
| 7 Project configuration | Conditional on approved Project design | Source/access requirements met; observed settings checked before readiness claims |
| 8 Connections and workflows | Connections optional; a bounded useful workflow is core | Discovery, adequate records, permissions, coverage, fallback and relevant tests |
| 9 Brand | Apply approved existing rules where needed; creation/redesign optional | Communication or branded output triggers brand input; a new standard requires approval |
| 10 Templates | Selected by the chosen output; broad library optional | Approved required fields, sources, calculations and layout before external use |
| 11 Finance | Optional specialist route | Defined question, approved sources and basis, sufficient data, reconciliation, access and human review |
| 12 Prompting | Practise early and alongside each workflow | Before unaided use of the relevant workflow |
| 13 Context | Record decisions and restart state from the start | Durable links and verified resume; no reliance on recall as approval evidence |
| 14 Operating rules | Introduce before data use; reinforce during practice | Approved authority and handling rules, then workflow-specific checks |
| 15 Testing | Define expectations before configuration; test before reliance | Selected modules, independent evidence, failure cases and correction/retest |
| 16 Adoption | Progress by demonstrated use and benefit | Expand only when existing workflow passes and additional need is established |
| 17 Package | Prepare shells early, fill progressively, finalise after checks | D04 deliverables; approved/installed/tested records and exclusions reconciled |

For example, a synthetic service-business drafting route could use one approved reference, justified instructions and a checked draft, with no live connection or finance module. A team using operational briefings would need verified role/access boundaries and adequate status records, plus coverage, failure and recovery checks. These are architecture examples, not client configuration decisions or executed demonstrations.

## 4. Dependency rules and the current build plan

Distinguish three relationships:

- **Blocking prerequisite:** the dependent action cannot safely or correctly proceed without the evidence or approval. Unknown access permissions block connection; missing required facts block external use of a document.
- **Conditional prerequisite:** needed only when that module is selected. Finance and connection checks do not block a drafting route that excludes them.
- **Revision dependency:** drafting may proceed provisionally, but a later decision changes affected versions and requires appropriate rechecking before reliance. Brand wording is a common example.

A proposed dependency-aware client route is: agree safe scope; verify work and sources; select one outcome; configure the minimum; test and practise; finalise handover and maintenance. Safety, training, records and testing recur throughout. This is a review outline, not six mandatory workshops.

The manifest's build order remains authoritative. The following changes are recommendations only; no task has been bypassed, reordered or started in parallel.

| Relationship | Assessment | Proposed treatment and tradeoff |
|---|---|---|
| CE-002 -> CE-003 | Entry gate is now passed by D16 | Use accepted review inputs while preserving limits and unapproved remedies |
| CE-003 -> CE-004 -> CE-005 -> CE-006 | Sound prerequisite chain | Keep it. Generic architecture comes first; detailed baseline and discovery evidence must precede instruction generation |
| CE-007 -> CE-008 | Instructions precede final Project selection; scope could be circular | Capture workflow and tentative boundary requirements in CE-005. CE-007 designs generators; CE-008 validates selection and feeds approved changes back. Final client Project instructions follow approved boundaries |
| CE-010 -> CE-011 | Current dependency makes every sample workflow wait for integration work | Propose CE-007/CE-008 as base inputs and CE-010 as conditional for connected samples. Some AI assistance can use approved references without a live connection. Extra routing care buys a simpler first route |
| CE-009 depends on CE-003 to CE-008 | Sufficient for drafting an overview, insufficient to verify all operational modules | Keep the initial programme scoped to approved modules. Connection/finance procedures draw on CE-010; tested workflows on CE-011. Label unfinished modules provisional rather than claim a complete programme |
| CE-012 -> CE-013 | Visual standards appropriately precede finished layouts | Keep it. Content fields can be identified earlier; final visual assets wait for references and approval. Brand creation is not a compulsory client module |
| CE-014 depends on CE-009/CE-013 | Adequate for shells, insufficient for completed client content | Retain the shell task; require relevant CE-010/CE-011 and selected-module evidence before completed handover. Prepare simple interim records during delivery, then transfer them without duplicating facts |
| CE-014 -> CE-015 | Final acceptance testing should follow assembled outputs, but expectations arrive too late if first defined here | Specify proposed gate evidence at CE-003 and detail it in the relevant tasks. CE-015 owns approved release rules and integrated testing. Later validation can require corrections to earlier assets without a dependency cycle |
| CE-017 follows CE-014 | Appropriate for final guide authoring; unsafe as the first training point | Put early practice and checking into delivery modules. CE-017 consolidates and assesses independent use, drawing on CE-011/CE-015 evidence. Some iteration is necessary |
| CE-015 -> CE-016 -> CE-018 | A future 30-/90-day event cannot be evidence for an immediate first release | Require an approved assurance plan, ownership and initial regression/fallback readiness before release. Actual later assurance occurs when due. Cadence and commercial terms remain separate decisions |

Approval of the architecture recommendations permits the accepted manifest amendments. Queued task execution needs its own authorisation, requested explicitly for CE-004 drafting in A5 below. One main task remains active.

### 4.1 Exact proposed amendments

This table is the proposed replacement for the affected manifest dependency/gate wording. It is not applied while CE-003 is in REVIEW. Dependencies below govern reusable asset development. Client installation and operational use also need the relevant gates in section 6.1.

| Task | Proposed build dependency | Scope and approval gate |
|---|---|---|
| CE-007 | CE-006 | Develop reusable instruction generators from approved evidence. Validate neutral examples and mark boundary-dependent outputs provisional. Final client instructions wait for approved CE-008 boundaries; changes return to the generator as revision/retest work |
| CE-008 | CE-007, using workflow/role requirements from CE-005 and placement rules from CE-006 | Validate the smallest justified Project design. Distinguish source context, workspace membership and connected-account access. Approval covers the selection method, not installation or client settings |
| CE-009 | CE-003 through CE-008 for a programme covering those approved assets | Approve the bounded programme and declare exclusions. CE-010 and CE-011 are additional prerequisites before their procedures are represented as ready. Add their later evidence by a versioned revision, without pretending the initial programme covers them |
| CE-010 | CE-004 / CE-006, unchanged for intake/procedure design | Approve minimum-access, action-authority, revocation and recovery procedures. Actual client configuration also needs approved boundaries and observed product/account capabilities. No connection is required solely to complete an unconnected route |
| CE-011 | CE-007 / CE-008; CE-010 additionally for connected samples | Approve the prompting model and bounded workflows against independent expected results. Unconnected samples can proceed without CE-010. Finance samples additionally need the specialist evidence/review in section 6.2, whether connected or supplied as files |
| CE-014 | CE-009 / CE-013 for shells, unchanged | Approve reusable package shells. Filling and finalising a particular package requires CE-011 evidence and CE-010 where connected, plus the selected-module approvals. A shell is not a completed client handover |
| CE-015 | CE-014 / CE-011; CE-010 additionally for connected tests | Approve the acceptance procedure and demonstrate integrated checks on the declared scope. Test expectations are drafted in earlier modules. This task's procedure approval is not final release; independent-use evidence from CE-017 is required at CE-018 |
| CE-016 | CE-015, unchanged | Approve an assurance plan, responsible people, change triggers, fallback and an initial regression demonstration before CE-018. Future assurance events occur when due after release. The task title is not approval of a 30-/90-day cadence or retainer |
| CE-017 | CE-014 / CE-011 / CE-015; CE-010 additionally for connected training | Approve the guide and assess independent use of the selected workflows using the acceptance procedure. Earlier modules include practice. Revise affected materials and retest if the user cannot complete or recover the task |
| CE-018 | CE-001 through CE-009 and CE-011 through CE-017 for the declared unconnected release; CE-010 additionally if connected capability is included | Brad approves the exact release scope after relevant checks, final package reconciliation and CE-017 evidence. Deferred capability is absent from the release, with reason/owner recorded; its master task remains BACKLOG, not APPROVED |

CE-004 -> CE-005 -> CE-006 and CE-012 -> CE-013 stay unchanged. A connection-free CE-011 can be selected before CE-010 once its own prerequisites pass. This changes eligible order, not the one-active-task rule. Each task still needs its own approval.

**Cycle check:** CE-007 produces a generator, CE-008 approves selection boundaries, then affected generated outputs are revised. That feedback is not a new blocking edge CE-008 -> CE-007. CE-015 produces the acceptance procedure, CE-017 uses it, and CE-018 reconciles the final results. CE-015 does not wait for CE-017. CE-016 produces a plan and initial evidence, not future visits. No proposed dependency requires a downstream task to finish before its own predecessor can be developed.

## 5. Main tradeoffs

| Choice | Benefit | Cost or risk | Recommended position |
|---|---|---|---|
| Fixed 17-stage programme | Familiar sequence and easy administration | Optional capabilities become obligations; late training/testing; industry bias | Use as content inventory, with required outcomes and explicit routing |
| Flexible modules without a core | Tailored scope and less work | Facilitators can omit essential controls | Reject unrestricted tailoring; core outcomes and blocking gates remain |
| One bounded workflow first | Measurable useful result and less initial access | Does not solve every business process; sample may miss exceptions | Start here after safe scope and discovery; disclose limits and test before expansion |
| Connections as the default | Convenient retrieval and possible scale | Adds authority, coverage, retention and recovery dependencies | Connect only when a justified outcome needs it and the route passes its gate |
| More Projects for every category | More visible separation of topics | Duplication, stale rules and navigation burden; confidentiality still needs verification | Smallest useful design, supported by actual access and cross-area workflow evidence |
| Configure everything, then test | Less interruption during setup | Defects found late; owner may rely on unverified outputs | Define expectations early and test incrementally, then perform final acceptance |
| One record schema for every client | Comparable evidence and easier maintenance | Can become an administrative burden | Keep required fields small; add module-specific evidence only when relevant |
| Saved files versus a custom execution system | Inspectable, editable, low maintenance | Manual discipline and version checks required | Saved files for the first controlled pilot; consider tools only from measured need |

## 6. Records, gates and change effects

Keep records within the approved three-part package. Reuse a shared record ID and links rather than copy approval facts between documents.

| Record | Minimum proposed contents | Primary home |
|---|---|---|
| Scope and route | Outcome, owner/roles, inputs, permitted actions, selected/excluded modules, rationale, approver/date | Workbook |
| Module/gate record | ID, asset version/status, prerequisites, evidence, expected result, actual result, blocker, decision, owner/date/scope, next action | Workbook, linking to Configuration Pack and test results |
| Configuration record | Source/rule IDs and versions, proposed text/settings, content approval, action authorisation, observed installed state/date, test reference, fallback/recovery owner | Configuration Pack |
| Use and recovery step | Do this -> Check this -> Expected result; source checks, stop condition, fallback, help owner | Quick Guide |

Use manifest task states for master tasks and Draft/Review/Approved/Superseded for assets. Keep client module applicability in a separate field: selected, not applicable, deferred. “Not applicable” needs an approved reason; it is not a test pass. A deferred module is excluded from the current usable scope and cannot silently become ready. A selected module with failed prerequisites remains blocked. Core outcomes cannot be skipped through an applicability label.

Record four distinct decisions when relevant: approval of content, approval to move to the next task, authorisation for a specific system action, and acceptance for operational use. The same human may make several decisions, but one vague “continue” must not imply all four.

Before selected-module use, the proposed gate should establish authorised scope, prerequisite evidence, approved versions, relevant observed configuration, expected/actual results, resolved blocking defects and fallback. Exact pass criteria and risk escalation belong to their later approval tasks. Permitted sanitised drafting can continue with assigned unknowns only where those unknowns do not invalidate that drafting.

Example change chain: an approved commercial rule changes -> identify linked instruction/template/workflow versions -> hold affected operational use where validity is uncertain -> revise and obtain required approvals -> verify installation where relevant -> rerun affected tests -> update the guide and handover record. This is a proposed maintenance pattern, not a claim that a tracker or automation exists.

### 6.1 Gate contracts

These are architecture contracts for later assets to implement. They specify the decision, evidence category and owner; they do not supply the CE-004 checklist, risk thresholds or client security clearance. Brad approves master rules. The client names people with authority over their data, systems and operational use; the facilitator records evidence rather than replacing that authority.

These are decision points, not seven meetings or separate forms. One record can cover several applicable gates where each decision's evidence and scope are explicit. Reuse existing evidence; add detail only where the selected route needs it.

| Gate | Before this action | Required evidence and decision | Detail owner / effect of unresolved evidence |
|---|---|---|---|
| G0 Scope and handling | Collect or process the intended client data | Purpose, authorised roles, permitted data/actions and verified handling prerequisites for that scope | CE-004; client data/system owner authorises use. If unknown, stop affected processing. Synthetic planning may continue in a separately authorised scope |
| G1 Outcome selection | Design the first configuration | Observed work and exceptions, current method, justified outcome, review effort/cost and AI versus simpler options | CE-005; client outcome owner decides whether to proceed, narrow scope or use a non-AI method |
| G2 Sources and boundaries | Finalise client instructions or workspace configuration | Approved source/placement rules, conflicts/gaps, selected boundaries, justified roles and traceable instruction versions | CE-006/CE-007/CE-008; affected outputs remain provisional until resolved. No installation is implied |
| G3 Access or system change | Connect, install, change settings or alter retained knowledge | Specific action authority, intended versus actual account/access, required observed controls, preservation/recovery and revocation path where relevant | CE-004/CE-006/CE-010 as applicable. Unknown or unjustified authority blocks the action. A non-connected copy still needs approved handling |
| G4 Workflow reliance | Rely on the selected workflow | Pre-agreed expected results, independent source comparison, relevant normal/failure cases, actual results, blocking defects resolved and usable fallback | CE-011/CE-015; authorised operational owner accepts the bounded use. Read-only output can still fail this gate |
| G5 Handover and release | Declare the setup complete for its approved scope | Approved/installed/tested versions reconciled in the package, independent use/recovery evidence, exclusions, owners and assurance plan/initial evidence | CE-014/CE-015/CE-016/CE-017 feed CE-018. Missing evidence blocks the affected scope; a future visit is not a prerequisite |
| G6 Change and re-entry | Continue affected use after a material change | Impact on linked versions, sources/access and guide steps; required new approvals, observation and targeted retest | CE-006/CE-015/CE-016; suspend affected reliance while validity is unknown. Unaffected authorised work may continue |

Gate records use the fields in section 6. An unresolved core outcome cannot be waived as “not applicable”. A scope reduction needs a recorded reason and authorised decision; it cannot conceal a failed control. Public vendor guidance informs design but does not satisfy a client's observed-control field. Relevant later tasks set exact expected results and severity rules before testing, rather than allowing an assistant to invent a pass after seeing its answer.

### 6.2 Specialist modules and the first route

**Recommended first candidate route:** one unconnected, non-financial drafting workflow using approved references. Discovery still determines whether it is useful and whether a process fix is better. This reduces initial access and reconciliation dependencies, but it cannot validate connected operational visibility or finance. Those capabilities remain excluded until separately developed and tested. This is a sequencing recommendation, not a client selection or completed pilot.

Allocate specialist requirements to existing tasks rather than add a finance task or make connection the trigger for financial controls:

- CE-004 defines sensitivity/consequence triggers and stop/escalation rules; CE-005 records the financial question, intended decision and responsible owner/adviser.
- CE-006 establishes authoritative sources, definitions and known gaps. CE-011 owns the selected finance workflow's basis, input reconciliation, reproducible calculations, limitations and appropriately qualified human review.
- CE-010 additionally owns access/action controls if a finance connection is selected. File-based finance does not bypass G0, G2 or G4.
- CE-015 defines and tests the finance acceptance cases against independently checked evidence. CE-016 owns relevant change/retest requirements. No finance route is claimed ready when those requirements are undeveloped or unresolved.

Brand rules and document templates follow CE-012/CE-013. Existing approved client branding may be used within its scope; brand redesign is optional. New commercial terms, tax/accounting interpretation, sector rules, spending or external actions require their own authorised owners and evidence. Architecture approval cannot settle them.

### 6.3 Current public-document checks

Opened on 8 October 2026, without an authenticated client account:

| Primary source | Narrow observation | Architecture implication, an inference |
|---|---|---|
| [OpenAI business data privacy](https://openai.com/business-data/) | OpenAI describes different business product controls and limits some retention options to qualifying organisations | Record the actual product, entitlement and observed client controls. Do not turn a vendor-wide statement into a universal client setting or compliance claim |
| [OpenAI safety in building agents](https://developers.openai.com/api/docs/guides/agent-builder-safety) | Guidance identifies untrusted-content and disclosure risks, combines bounded data flow, approvals and evaluation, and warns that mitigations remain imperfect | Access, output checking and failure/recovery evidence belong at the workflow gate. A prompt restriction alone is insufficient evidence. API/Agent Builder guidance does not establish identical ChatGPT controls |

These checks support the proposed separation of evidence and authority. They do not specify a plan, settings, permissions or product procedure. No Agent Builder adoption is proposed. The exact model recommendation uses the supplied host catalogue, not a model recommendation from that product guide.

## 7. Checks, limitations and decision needed

**Checks completed:** all 17 candidate source stages retained; affected dependencies stated exactly and checked for cycles; finance ownership covers connected and file-based routes; non-AI choice included; G0-G6 assigned to existing tasks; D03/D04/D07/D08 retained; D05 not silently approved; content approval separated from installation/action authority and operational acceptance; optional modules and deferral distinguished from passes; client information excluded from examples; no new system of record, framework or application required. These are document/graph checks, not demonstrations of working client controls.

**Evidence basis:** [manifest](PROJECT_MANIFEST.md), decisions D03-D08/D13/D16 and task table; [source reconciliation](Source_Review/CE-002_SOURCE_RECONCILIATION.md), current decision and retained limits; [adversarial review](Source_Review/CE-002_ADVERSARIAL_METHOD_REVIEW.md), F01-F22, section 6 proposals and section 8 test briefs; [candidate prompt](<../Archive/full 17-stage execution prompt.md>), core principles and stages 4-8/12-17; [guided setup Draft](../11_Training_and_Adoption/CE-017_GUIDED_SETUP_STRUCTURE.md), structure and development path. The guided setup source remains Draft, not adopted.

**Limits:** this is a document-based architecture assessment with the narrow public checks in section 6.3. No client environment, actual configuration, execution, usability trial, workflow benefit or release threshold was verified. CE-002 retained limits remain. Git status failed normally and after escalation; backup remains unverified. Product-specific procedures must be checked when authored; no historical product claims are promoted here. A proposed gate schema is not evidence that the gate works.

### 7.1 Bounded approval package

| Item | Proposed decision | Boundary retained |
|---|---|---|
| A1 | Adopt required outcomes with selected modules and the 17-stage content mapping, sections 2-3 | No fixed 17-workshop journey or automatic client configuration |
| A2 | Apply the exact manifest dependency/gate amendments in section 4.1 | One task at a time; each later task retains its own review gate |
| A3 | Adopt the record relationships and gate contracts in sections 6-6.1 | Detailed D05 scope/triggers, test thresholds and client evidence still require later approval |
| A4 | Use the first-route recommendation and allocate specialist ownership as in section 6.2 | Discovery can reject AI; finance/connected capability remains outside a release until its gates pass |
| A5 | After A1-A4 are accepted and recorded, authorise CE-004 drafting in 02_Discovery / 03_Security | D05 remains PROPOSED until Brad approves the resulting baseline; no client data processing, connection, settings change or release is authorised |

**Recorded decision / next single task:** Brad explicitly approved A1-A5 on 8 October 2026 using the bounded wording above; D20 is the authority. Apply the ten amendments, then draft CE-004. Review the resulting baseline before CE-005 or client use.

**Approval gate:** CE-003 APPROVED within D20 scope. CE-004 drafting authorised under A5. D05 detail, client actions and release remain gated.
