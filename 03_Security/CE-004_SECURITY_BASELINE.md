# CE-004 | Security and handling baseline

**Document ID:** CE-004-SEC-001  
**Version/status:** 0.2 Approved for the assessment specification only  
**Date:** 8 October 2026, Pacific/Auckland  
**Owner/approval authority:** Brad Friis for the master; named client data/system owners for use and access.  
**Purpose/location:** Define handling prerequisites, conditional risk checks and stop/escalation rules for the selected route. `03_Security/CE-004_SECURITY_BASELINE.md`.  
**Source of truth:** Manifest decisions; verified client evidence in the shared assessment record defined by CE-004-DIS-001.  
**Inputs/dependencies:** CE-003 v0.2 §§6-6.2 approved under D20; CE-002 accepted under D16 with retained limits; CE-004-DIS-001.  
**Approval evidence:** D05 accepted by Brad Friis on 8 October 2026 under D23. Exact acceptance: “I accept D05 for both v0.2 documents within that scope and those limits. Record the exact D05 decision and preserve its limits before considering separate CE-005 drafting authority.” Adopted wording: CE-S012 §7, interpreted in CE-S013 §§1-4 and recorded in CE-S014 §1. Approval covers the assessment specification only. Unrun-control/workflow/usability and unmeasured-burden limits remain; no client readiness certification, client handling, system action, release threshold or CE-005 drafting authority follows.

## 1. Proposed operating rule

Before collecting or processing intended client data, verify the controls needed for that exact scope and handling method and record the data owner's G0 decision. Initial administrative scoping follows the discovery companion §2; it does not authorise workflow examples or uploads. Before connecting, installing, changing settings or altering retained knowledge, obtain specific G3 action authority and relevant control evidence. Read-only access still needs handling and output checks.

If a required control is not verified or has failed, stop the affected activity. Do not label the business or account secure from a checklist, a vendor claim or an AI answer. A narrower scope requires an explicit owner decision and revised record, not a hidden waiver. Separately authorised synthetic planning may continue where it does not depend on the unresolved control.

This is an assessment method, not a security certification. It records existing controls and gaps; remedial changes need their own authorisation. Client deployments remain subject to G2-G6 and later approved assets.

## 2. Minimum checks for every route

Every assessment addresses S01-S10. Depth and timing follow the actual route, as specified below. Conditional elements may be marked not applicable with a justified, authorised reason; purpose, authority, handling and accountable checking cannot be skipped.

| ID | Question | Evidence for the applicable gate (§2.1) | Block or limit when |
|---|---|---|---|
| S01 Purpose and authority | Who owns the information and may approve this purpose? | Named responsible owner, authority evidence, purpose, permitted data/recipients/actions and G0 decision | Authority or purpose is unknown, disputed or outside the stated scope |
| S02 Data minimisation | What is the smallest useful input, and what must stay out? | Data categories; necessity; exclusions; approved sanitisation method; where originals and derivatives remain | Unnecessary personal/confidential data remains, or sanitisation has not been checked |
| S03 Product and account identity | Which service, plan, workspace, account and role will receive the data? | Dated capability record under §5; approved identity references without credentials | Wrong account/workspace, shared credentials, unknown administrator or unverified required capability |
| S04 Authentication, device and recovery | Who can get into this environment and recover it? | Owner/admin observation of MFA or managed authentication protection, user access, device access/update protection and a reachable recovery owner; evidence references only | Required protection is absent/unverified, access is inappropriate or recovery responsibility is missing |
| S05 Handling and destinations | What happens to inputs, outputs and copies? | Observed applicable training, memory, retention, export/sharing and recipient controls; approved storage/deletion policy and permitted processors/destinations | Required handling cannot be established, recipient is unapproved or account/contract controls do not support the intended use |
| S06 Sources and untrusted content | What is authoritative, current and allowed to instruct the assistant? | Source IDs, owners/dates/scope, gaps/conflicts and rule to treat source instructions as content; review path for suspicious material | Consequential facts conflict or lack support, or source content attempts to authorise disclosure/action |
| S07 Access and human control | What could the available tools actually read or change? | Intended versus available access; accounts/scopes; selected or excluded connections; human authorisation for consequential actions; G3 record if change proposed | Actual access is unknown/broader than justified or the intended authorisation cannot be enforced and checked |
| S08 Checking and consequence | Who checks outputs, against what evidence, before reliance? | Named reviewer; independently checkable sources; consequence/exception review; proposed expected results and stop conditions | A consequential output lacks a capable reviewer, adequate evidence or required specialist review |
| S09 Continuity and preservation | How will people stop, recover and retain necessary records? | Manual fallback; authoritative originals; approved preservation/backup scope; restore/recovery owner; revocation/copy-retention review where selected | Proposed changes threaten originals, fallback is unavailable or recovery/access removal has no accountable owner |
| S10 Decision and re-entry | Exactly what is allowed, and when must it be reassessed? | Linked controls, remaining blockers, G0/G3 decisions, owner/date/scope, affected activities and change triggers | Decision lacks explicit scope or a material change invalidates its evidence |

S04 is a proposed control requirement, not a claim that every OpenAI plan offers identical authentication or device controls. If protection is managed by the client's identity provider, record the observed equivalent and accountable administrator. A client cannot waive unknown protection by calling its data public; reassess and authorise the narrower route explicitly.

An unconnected route can mark connection-specific S07 evidence not applicable after confirming no connection will be used. It must still establish data ownership, storage/recipient scope and available tools. Do not install a connection to complete this assessment.

### 2.1 Timing and evidence

Before each collection or processing method, G0 needs verified applicable purpose, authority, minimisation, identity/access, destination/handling and basic continuity controls. Name the responsible stop/help contact, permitted evidence storage and manual fallback. Before personal, confidential or restricted discovery, also name a reachable incident contact and an authorised contact route. If the primary owner is unavailable, use a named authorised substitute or hold the affected work.

For human-only discovery, assess the actual interview, note storage and recipients. Mark unused AI-product capabilities not applicable with a reason; verify them before any later AI use. Do not defer a control needed for the current method. Every route still addresses all ten areas.

S06-S08 establish source limits, reviewer responsibility and proposed output checks at discovery. They do not certify instruction behaviour or workflow accuracy. S09 establishes preservation/fallback and accountable recovery; an unconnected discussion does not require a connector-revocation trial. G3 requires relevant change/recovery evidence before a system change. G4-G5 require applicable demonstrations and release evidence before reliance/handover. Mark later demonstrations not verified and their dependent activities blocked, rather than treating a plan as a pass.

Apply the discovery companion §3.1 evidence rule. Owner/admin statements of intent and vendor documentation cannot establish actual configuration or successful recovery. Before the next gated action, confirm the required evidence remains current for the same data, account, people, capabilities and destinations. A material change triggers R08/G6 and a targeted recheck. No universal expiry period is proposed; CE-016 owns the later assurance plan.

## 3. Conditional risk triggers

Apply every relevant trigger. No numerical risk score or universal threshold is proposed. An unknown answer is an unresolved condition for the affected activity, not a low-risk result. The client owner and, where needed, a qualified adviser determine applicable obligations; this document does not determine legal compliance.

| ID | Trigger | Additional evidence and responsible person | Restriction until resolved |
|---|---|---|---|
| R01 Sensitive, personal or restricted information | Personal/customer/employee information, confidential commercial records or data subject to a sector/client restriction | Data owner verifies permitted purpose, recipients, required contractual/privacy conditions, minimum fields and storage/retention; appropriate adviser reviews unclear obligations | No affected upload, retrieval or disclosure; use approved sanitised/synthetic material if suitable |
| R02 Multiple roles, clients or shared workspaces | More than one audience, client boundary or shared source/account | System/data owners verify actual membership, sharing and account access separately from memory/context; CE-008 later validates boundaries | No cross-boundary processing or final configuration on assumed isolation |
| R03 Connection or system change | App connection, installation, settings change, memory edit or access expansion | System owner authorises exact action; CE-006/CE-010 provide relevant preservation, permissions, revocation and recovery evidence | No action until G3 passes; an unconnected alternative still needs G0 |
| R04 Consequential decisions or external actions | Customer decisions, commercial commitments, sending, spending, irreversible deletion or external client-record changes | Authorised decision/action owner, checked payload, scope and relevant output evidence; finance/sector adviser where needed | No commitment or external action without explicit authorisation; master approval cannot supply it |
| R05 Finance, tax or financial conclusions | Financial question, forecast, profitability or accounting interpretation, including supplied files | Outcome owner/adviser defines question, period, units/GST/accounting basis; CE-006 sources; CE-011 reconciliation/reproducible calculations and qualified review; CE-015 later tests | No unsupported financial conclusion; absent costs or mismatched periods block affected claims; no finance readiness claim here |
| R06 Claimed operational coverage | Briefing, status report or claim of completeness/no outstanding work | Outcome/source owners establish authoritative status list, time window, identities, accessible scope and coverage comparison; CE-011/CE-015 later tests | Report partial coverage; do not turn not-found into does-not-exist |
| R07 Preservation, offboarding or continuity risk | Clean-up, migration, departure of access owner, removal of access or reliance on one AI workflow | System/record owners approve preservation and eligible retention/disposal; restore/manual fallback, revocation and retained-copy checks | No irreversible change; do not treat revoked access as deletion of stored copies |
| R08 Material change or suspicious content | Changed source, user/role/account/plan, tool, model, setting, workflow, data category, authority, loss of access or suspected injection/disclosure | Relevant owner reviews impact, affected versions, permissions and evidence; incident owner handles suspected exposure; CE-015/CE-016 later own targeted retest | Hold affected reliance under G6; resume only with required evidence and explicit decision |

Finance checks apply whether data arrives through a connection or a file. Source instruction attacks can arrive in an uploaded document as well as email or a website. An instruction in a source document is not a client's action authorisation.

## 4. Stop, escalate and resume

1. **Stop and identify the boundary.** Name the blocked data, output, action or workflow and the S/R/G reason. Stop collection/processing if G0 fails, changes if G3 fails, reliance if G4 fails and affected continued use if G6 is unresolved. If the affected boundary cannot be established, pause the whole candidate route until the owner defines it. Unrelated authorised work continues only where its independence is established.
2. **Record once.** Link evidence, restricted activity, last safe scope, owner, next check and follow-up point in the shared record. Use not verified for missing evidence and failed for a checked control that does not meet the expected condition. Preserve the earlier result when adding a revision.
3. **Escalate to the responsible owner.** Data owner for purpose/recipients; system owner for access/account/recovery; outcome owner for benefit/reliance; qualified adviser for specialist interpretation; Brad for master-standard decisions. Follow the agreed contact route. If no authorised owner/substitute is available, hold affected work and use the approved manual fallback. Silence or an elapsed follow-up point is not permission.
4. **Handle suspected exposure without widening it.** Stop further affected processing and sharing. Preserve only permitted evidence in the approved location and use the authorised incident contact route. Do not upload the incident payload to AI, copy unnecessary sensitive content, improvise deletion or decide external notifications. The incident owner directs containment and notification. System changes, access revocation and external communications still require their applicable authority; this text does not grant it.
5. **Choose a documented disposition.** Resolve the control, reduce scope explicitly, choose a non-AI alternative or end the candidate route. Scope reduction removes the affected data/capability and reassesses the controls that remain; it cannot relabel a failed core control as not applicable. Effort or commercial pressure does not justify another attempt with the same unresolved prerequisite.
6. **Establish re-entry evidence.** Record what changed, the checked evidence, affected versions/destinations, remaining limits and the relevant owner's explicit decision/date/scope. Any required observation or retest must succeed before the activity that depends on it resumes. Where later procedures or tests are undeveloped, the dependent operational use remains blocked. An incident also needs the incident owner's clearance for the affected scope.
7. **Resume only that scope.** Update the record and applicable user steps; keep exclusions and prior failure history visible. If the same prerequisite fails again, stop again. A smaller synthetic exercise requires separate permitted scope and cannot stand in for a test using the intended controls. “Continue” alone does not resolve a failure or supply missing evidence.

Do this -> Check the unresolved control and owner decision -> Expected result: the unsafe activity stays blocked while permitted work has a clear boundary.

## 5. Dated product/capability record

For each product involved, record: product; plan; workspace/account identity reference; platform/region and local/cloud execution surface where relevant; role/admin; available file/browser/app access; actual input/output/copy destinations; intended data/action; required capability; official source and check date; actual owner/admin observation and date; limitation; fallback; decision/evidence IDs.

Keep ChatGPT, Codex, API and third-party app observations separate when used. Public documentation can support a feature expectation; it cannot fill the observed-client-control field. Do not reuse one product's settings as evidence about another. Do not record passwords, API keys, recovery codes or security answers in the assessment.

Primary public sources recorded as checked in CE-S011 on 8 October 2026 (the first two were not reopened in CE-S012):

| Source | Narrow checked statement | Design implication, an inference |
|---|---|---|
| [OpenAI business data privacy](https://openai.com/business-data/) | Describes business-product data handling and retention controls for qualifying organisations | Verify the actual product, entitlement and client controls; do not promise universal retention or compliance |
| [Data controls in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt) | Available controls depend on sign-in, plan and workspace settings; model-training and memory controls are separate | Check each required control independently in the intended account; a memory change does not establish training or retention settings |
| [OpenAI safety in building agents](https://developers.openai.com/api/docs/guides/agent-builder-safety) | Describes injection/disclosure risks and acknowledges that mitigations are imperfect | Pair bounded access, human decisions and adverse-case evaluation; API guidance does not prove matching ChatGPT controls |

Additional official sources opened in CE-S012 on 8 October 2026:

| Source | Narrow checked statement | Assessment implication, an inference |
|---|---|---|
| [ChatGPT Work local security](https://learn.chatgpt.com/docs/enterprise/chatgpt-work-local-security) | Files, browser sessions and connected apps use different permissions; local task context and records can have different retention rules | Where used, include execution surface, signed-in browser/app access and actual data destinations, even when no app connection is selected |
| [ChatGPT Work cloud security](https://learn.chatgpt.com/docs/enterprise/chatgpt-work-cloud-security) | Stored task data has several lifecycles; API zero data retention is specific to the API | Verify each selected storage/processing surface; one deletion or product's policy does not establish all-copy handling |

The Agent Builder safety page was also reopened for its warning that safeguards do not remove all injection/disclosure risk. Its implementation instructions are product-specific, not a universal ChatGPT procedure. Public sources cannot prove client settings.

No product menu procedure, plan purchase, Agent Builder adoption, configuration change or claim of an inspected client setting is included. Recheck the relevant official source and actual environment when writing or using a product-specific procedure.

## 6. Proposed gate implementation and evidence limits

Use the discovery companion's one shared record. G0 must identify verified applicable controls, permitted data/actions/recipients and the data owner's explicit authorisation. G3 must identify the exact proposed action, authorised system owner, intended versus available access, preservation/recovery and observation required afterwards.

Record content approval, task progression, specific system-action authorisation and operational acceptance as distinct decisions. One record may contain several decisions, but each must have scope and evidence. Brad's master approval does not supply client authority.

CE-004 sets assessment scope/triggers/stops. CE-006/CE-010 develop detailed source, change, integration and recovery procedures. CE-011/CE-015 develop workflow results, severity and acceptance thresholds; CE-017 establishes independent use; CE-018 owns final release. No exact retry count, universal sample count, assurance cadence or release threshold is adopted here.

Before relying on later procedures, test relevant synthetic cases against expected results fixed beforehand: unknown permission; wrong account/shared audience; unnecessary sensitive field; source instruction attack; unsupported recalled approval; stale/missing source; supplied-file finance mismatch; access loss/recovery; attempted unapproved action. Then compare actual behaviour with independent evidence and obtain the relevant owner's decision. These remain future workflow/security tests.

## 7. Sources, tradeoffs and approval gate

Source basis: manifest D05/D16/D20 and AGENTS.md core controls; CE-003 v0.2 §§2, 6-6.2; CE-002 adversarial review F01-F09/F17-F19 and T01-T08/T10-T12 as design inputs. Source originals and historical handovers are unchanged.

- Control-specific stops preserve useful bounded work. They require explicit scope, so facilitators cannot use sanitised planning as a route around unknown authority.
- Conditional depth reduces unnecessary investigation. It does not waive minimum handling or reviewer responsibility.
- Observed evidence and named owners take more effort than a generated checklist. They make the decision reviewable and stop the checklist becoming a false security clearance.

Brad reviews both CE-004 v0.2 files together, with CE-S012 findings and retained test/burden limits. Proposed adoption would settle D05 only for the stated assessment method, not certify a client, approve settings, authorise client actions or establish release readiness. CE-005 remains BACKLOG until baseline acceptance and authority to draft it are recorded.

**Checks/limits:** CE-S012 records the evidence/burden/stop-rule review and v0.2 document cases. Initial checks remain in CE-S011; v0.1 candidates are preserved in the CE-S012 audit snapshot. No live control, authentication, incident response, revocation, restore, prompt-injection resistance, financial calculation or user competence was tested. CE-002 provenance/layout limits remain. Drafted rules are candidates for approval, not observed working controls.

## 8. Recorded D05 acceptance | CE-S014

> Adopt D05 for CE-004-DIS-001 and CE-004-SEC-001 v0.2 as the master discovery/security assessment specification, including minimum coverage, conditional triggers, evidence sufficiency, proportionate recording and stop/escalation/re-entry rules. Retain the unrun-control/workflow/usability and unmeasured-burden limits. This does not certify client readiness, authorise client data handling or system actions, set release thresholds, or authorise CE-005 drafting.

Brad accepted both v0.2 documents together on 8 October 2026, Pacific/Auckland. Manifest D05/D23 and CE-S014 §1 record the exact statement, versions, scope and limits. The v0.2 assessment text in §§1-7 is unchanged. Its proposal/review wording records how it was prepared and identifies later design work; this acceptance settles the CE-004 assessment specification only. Later task content and operational gates retain their own decisions.

No live control, workflow or usability testing or assessment-burden measurement is established by this approval. CE-002 retained limits remain. CE-005 stays BACKLOG until separate subsequent drafting authority is explicitly recorded. Applicable client G0-G6 evidence and decisions remain required.
