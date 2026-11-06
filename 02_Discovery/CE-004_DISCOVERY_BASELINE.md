# CE-004 | Discovery baseline

**Document ID:** CE-004-DIS-001  
**Version/status:** 0.2 Approved for the assessment specification only  
**Date:** 8 October 2026, Pacific/Auckland  
**Owner/approval authority:** Brad Friis for the master; the client names its scope, data and system owners.  
**Purpose/location:** Define the minimum discovery record and when deeper work is needed. `02_Discovery/CE-004_DISCOVERY_BASELINE.md`.  
**Source of truth:** Master decisions in `00_Governance/PROJECT_MANIFEST.md`; client facts and permissions come from authorised client records outside this master library.  
**Inputs/dependencies:** CE-003 v0.2 A1-A4 approved under D20; CE-002 accepted under D16 with retained limits; companion security baseline CE-004-SEC-001.  
**Approval evidence:** D05 accepted by Brad Friis on 8 October 2026 under D23. Exact acceptance: “I accept D05 for both v0.2 documents within that scope and those limits. Record the exact D05 decision and preserve its limits before considering separate CE-005 drafting authority.” Adopted wording: CE-S012 §7, interpreted in CE-S013 §§1-4 and recorded in CE-S014 §1. Approval covers the assessment specification only. Unrun-control/workflow/usability and unmeasured-burden limits remain; no client readiness certification, client handling, system action, release threshold or CE-005 drafting authority follows.

## 1. Proposed minimum and boundary

Use one assessment record for {{business.name}} and {{project.name}}. Establish the permitted discovery scope before collecting examples. Record the business need, who decides, what evidence exists, where AI could help and what would make it unsuitable.

The baseline applies to every proposed route, including an unconnected drafting route. Extra questions follow the risk triggers in the security companion. It does not require connections, finance analysis, new Projects, a memory clean-up or brand redesign.

CE-004 defines what the assessment must establish. CE-005 develops the business profile and detailed evidence worksheets after approval. CE-006 owns final source placement; CE-007/CE-008 own instruction generators and Project selection. Do not build those assets or finalise client settings here.

## 2. Start safely

1. Establish who may authorise discovery using the smallest administrative record: named contact, role/authority reference, purpose and proposed handling method. Do not request customer files, credentials or confidential examples to establish initial scope. This contact exchange is not approval for wider discovery.
2. Before collecting workflow details or examples, record the permitted participants, data categories, collection method, recipients, storage and exclusions. G0 applies to the actual method, including interviews and manual notes. A human-only interview does not require an unused AI account to be verified; its own handling must still be authorised.
3. Before any client material enters an AI service, verify that service's applicable G0 controls under CE-004-SEC-001. Interview permission is not upload permission. If authorisation is absent, discuss only general or synthetic scenarios within an expressly permitted scope.
4. Prepare any sanitised derivative within authorised handling, preferably without sending the original to AI. Check remaining identifying/contextual details, metadata and intended recipients. Removing a name alone does not establish safe use. If processing the original through AI is proposed, G0 must already permit that original input.
5. Record G0's decision and excluded data/actions. If prerequisites are unknown, stop affected collection or processing. Continue synthetic planning only within a separately authorised scope. Agree the basic stop rule and responsible contact with participants before collecting examples.

Do this -> Check the owner and handling evidence -> Expected result: a dated, bounded discovery decision, rather than a general statement that the business is secure.

## 3. Minimum discovery questions and evidence

Ask once and reuse the answer. Mark each entry as verified fact, user statement, proposal, assumption, conflict or unresolved question. A confident interview answer is a user statement until supported by suitable evidence.

| ID | Ask | Minimum useful evidence | If missing |
|---|---|---|---|
| DIS01 | What work should improve, and who owns the result? | A named task/outcome, responsible owner, intended users and who may approve scope | Stop configuration design until ownership and purpose are clear |
| DIS02 | How is the work done now? | A permitted example or walkthrough, systems used, hand-offs, inputs, output and current checking steps | Keep the workflow description provisional; plan permitted evidence collection |
| DIS03 | What goes wrong or changes the usual path? | Normal and relevant exception cases, unresolved identities, stale/missing sources and cross-role work where applicable | Do not claim representative coverage; expand the evidence or narrow the proposed route |
| DIS04 | Which records establish the answer? | Source owner, location, version/date, accessible scope, current system of record, known gaps and conflicts | Hold conclusions that depend on those facts; do not use memory to fill the gap |
| DIS05 | What data and actions would this route involve? | Data categories, intended recipients, selected systems from {{business.systems}}, proposed reads/writes, consequences and authority references | Run the relevant security triggers; no collection or action outside G0/G3 scope |
| DIS06 | What would make the work worthwhile? | Current effort, corrections and failure costs where known; proposed benefit, acceptable review/maintenance effort and running-cost limit with units and period | Record unknowns and a measurement plan; no invented savings or ROI |
| DIS07 | Could a simpler change solve it? | Compare current method, process fix, existing tool and bounded AI assistance against the same outcome | Keep selection open; recommend a process fix or no change if it fits better |
| DIS08 | What must remain under human control? | Named reviewer, decisions reserved for people, output checks and exact actions requiring authorisation | Stop consequential output reliance or actions until a responsible owner is assigned |
| DIS09 | What could the first route include and exclude? | One candidate workflow, selected/deferred modules, data/action limits, exception handling and tentative role/boundary requirements | Keep candidate provisional; an exclusion cannot waive an applicable core control |
| DIS10 | What happens if it fails or the owner leaves? | Manual fallback, authoritative records, recovery/access contacts, source-update owner and required help | Do not claim operational readiness; assign the gap and affected use restriction |

No universal interview count or sample size is proposed. Explain why the evidence covers the intended variation and consequence. If exceptions are important but inaccessible, narrow the claim or obtain permitted evidence. Historical 10-case and 100-300-thread suggestions are not mandatory minima.

### 3.1 What counts as enough evidence?

Match evidence to the claim and consequence. A dated decision from a person whose authority is established can support permission for its stated scope. A walkthrough can describe work as observed or reported. Neither proves that an account setting, access boundary or recovery process works.

For each required control, record the expected condition before checking, the method used, who checked it, the observation/date and the limit of the conclusion. Use an authorised record or owner/admin observation for existing controls; use a relevant demonstration where the claim concerns behaviour. Do not ask for passwords, recovery codes or screenshots containing unnecessary private information. A short observation note with a source reference may be enough; retain a copy only when necessary and permitted.

Keep `verified`, `not verified` and `failed` tied to the exact control/scope. A plan to test later is not verification. Record inaccessible sources and conflicting statements; narrow or hold any conclusion that depends on them. Flexible sample size still needs a coverage reason naming material normal and exception cases, missing cases and the resulting restriction.

## 4. One shared assessment record

This field set is a proposed contract for CE-005 and later package shells, not a separate client workbook. Keep populated records in the client-controlled location. Link evidence rather than copy private records into the master repository.

| Field group | Required contents |
|---|---|
| Identity | Assessment ID; {{business.name}}; {{project.name}}; record version/status; date; facilitator; responsible client owners |
| Scope | Intended discovery and candidate use; roles; permitted data, recipients, systems and actions; exclusions; decision reference |
| Evidence | Evidence ID; claim/control it supports; source owner/location; version/date and checked date; accessible scope; evidence type; expected condition; check method/person; observation and conclusion limit; conflict/gap; linked approved source if available |
| Work and value | Current method; observed examples/exceptions; outcome; comparison options; proposed measurements and limits; uncertain estimates labelled |
| Risk and controls | Trigger IDs R01-R08 from the security companion; applicable controls; actual observations; blockers; restricted actions; escalation owner and due/review point |
| Gate decisions | Gate ID; asset versions; expected/actual evidence; prerequisite result; explicit decision type and scope; approver/authority evidence; date; conditions; next action |
| Change and continuity | Affected versions; fallback/recovery owner; review trigger; evidence needed before resuming affected use |

Control evidence and the gate decision are separate fields. Use `verified`, `not verified` or `failed` for control evidence. For conditional applicability use `selected`, `not applicable` or `deferred`, with a recorded reason and authorised scope. Do not treat a deferred check as a pass.

Master task states remain those in the manifest; master assets use Draft, Review, Approved or Superseded. For a client gate record, use explicit decisions such as authorised for the stated discovery scope, restricted to synthetic planning, or blocked for the named action. None means complete client deployment.

### 4.1 Keep the record proportionate

DIS01-DIS10, S01-S10 and R01-R08 are coverage headings, not 28 separate interviews or forms. Reuse one owner, scope, source and evidence entry wherever it supports several IDs. One meeting may cover several gates; each decision still needs its own scope. One person may hold several roles if their authority and ability are established.

Start with one candidate workflow and its selected data path. Check only the products and capabilities involved. Record conditional exclusions with reasons. Add evidence when a material gap, trigger or change requires it; do not reproduce the full record on every use. Before the next gated action, confirm that its linked evidence still applies. Keep earlier failures and decisions in history and add the revision.

Before proceeding through G1, agree acceptable assessment, review and maintenance effort and a point to stop and reconsider value. If the evidence cannot be obtained within that scope, choose a narrower route, a separately authorised investigation, a process fix or no AI route. Effort limits do not waive controls. DIS06 measurements include owner/facilitator administration, checking, corrections, running cost and maintenance, not just drafting time.

No completion-time or savings promise is supported yet. CE-005 should measure record completion, owner interruptions, repeated questions and whether another facilitator can locate a blocker and next action. Later workflow/adoption tasks should measure ongoing effort and independent safe use before expansion. These are proposed checks, not completed trials or extra approval authority.

## 5. Route selection and hand-off

G1 is owned in detail by CE-005. This baseline proposes its required inputs: DIS01-DIS10, security trigger review, comparison with simpler options and an owner-agreed measurement plan. Missing evidence blocks only the work that relies on it; record the boundary.

The approved architecture's first candidate is an unconnected, non-financial drafting workflow using approved references. Discovery may reject it. A candidate route is not approval of instructions, installation, system access or operational use.

Before proposing configuration, the client outcome owner must be able to explain:

- The task and evidence, including material exceptions and gaps.
- Why the selected option fits better than the alternatives.
- The permitted data and actions, selected modules, boundaries and accountable reviewers.
- How benefit, error, review effort and failure recovery will be checked.

Pass source/boundary requirements to CE-006 and tentative role/workspace requirements to CE-008 through CE-005. Keep boundary-dependent instructions provisional until G2. Pass connection requirements to CE-010 only when selected; supplied files still require authorised handling. Preserve G4-G6 for testing, release and change checks.

## 6. Synthetic document-review example

Example only; no client or workflow has been assessed. A fictional service business wants help drafting an internal job handover from its approved operating notes. The candidate has no live connection, finance module or automatic sending. The team owner would need to establish permitted input/recipient scope and observed handling before any real records are used.

Discovery finds that job status is missing from the notes. The proposed decision is to improve the existing job record first, or restrict the draft to facts actually supplied. AI cannot establish missing job status from the owner's recollection. G1 remains unresolved until the owner chooses the bounded outcome and checking effort. Unconnected access does not make a file harmless.

## 7. Sources, tradeoffs and review gate

- Manifest D03/D04/D05/D16/D20; CE-003 v0.2 §§2-4 and 6-6.2 establish the approved architecture and drafting limit.
- `00_Governance/Source_Review/CE-002_ADVERSARIAL_METHOD_REVIEW.md` F02-F06, F10-F13, F16-F19 and F21-F22 inform this candidate. Acceptance as input does not adopt every remedy or test brief.
- One shared record reduces duplication. It still needs clear owners and scoped decisions; fewer fields cannot erase unresolved handling or authority.
- Flexible evidence depth avoids arbitrary sample counts. The facilitator must justify coverage, which takes more judgement than ticking a fixed questionnaire.

Review with CE-004-SEC-001 v0.2 as one D05 decision package. Brad must approve/correct the minimum fields, mandatory versus conditional checks, triggers, stop/escalation rules and task boundary before CE-005. Approval of this master alone would not authorise any client action.

**Checks/limits:** CE-S012 reviews v0.1 gaps and the v0.2 amendments; v0.1 is preserved in its audit snapshot. CE-S011 holds the initial consistency and decision review. Document review is not evidence of operational behaviour. No client discovery, setting, security verification, workflow run, usability trial or release test occurred. Detailed master QA and proposed decision wording are in the matching checkpoint. No numerical benefit or compliance claim is made.

## 8. Recorded D05 acceptance | CE-S014

> Adopt D05 for CE-004-DIS-001 and CE-004-SEC-001 v0.2 as the master discovery/security assessment specification, including minimum coverage, conditional triggers, evidence sufficiency, proportionate recording and stop/escalation/re-entry rules. Retain the unrun-control/workflow/usability and unmeasured-burden limits. This does not certify client readiness, authorise client data handling or system actions, set release thresholds, or authorise CE-005 drafting.

Brad accepted both v0.2 documents together on 8 October 2026, Pacific/Auckland. Manifest D05/D23 and CE-S014 §1 record the exact statement, versions, scope and limits. The v0.2 assessment text in §§1-7 is unchanged. Its proposal/review wording records how it was prepared and identifies later design work; this acceptance settles the CE-004 assessment specification only. Later task content and operational gates retain their own decisions.

No live control, workflow or usability testing or assessment-burden measurement is established by this approval. CE-002 retained limits remain. CE-005 stays BACKLOG until separate subsequent drafting authority is explicitly recorded. Applicable client G0-G6 evidence and decisions remain required.
