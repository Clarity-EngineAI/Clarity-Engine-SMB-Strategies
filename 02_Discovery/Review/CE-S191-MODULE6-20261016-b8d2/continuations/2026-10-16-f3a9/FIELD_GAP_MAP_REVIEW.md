# Clarity Engine Module 6 map of missing fields

Use this map with the [correction addendum](CORRECTION_ADDENDUM_REVIEW.md). Find the existing record first, reuse its answers, then add only the missing detail when the relevant authoring or implementation scope is agreed. This map itself changes no form or software.

A field is a place to record one detail. “Missing” below means the checked record has no dedicated place for that detail, or the manual omits the required link. It does not mean an actual client answer is missing. Some details already exist and only need linking or clearer wording. [Background and source routes](authoring/2026-10-16-c7e2/BACKGROUND_REVIEW.md) explain the checked extent.

## How to use the map

1. Find the matching discovery answer, workflow, recommendation or decision. Use its identity and version rather than copying the facts.
2. Check the gap type: **Reuse** means the field exists; **Add detail** means a linked background entry is needed; **Wording** means reconcile the instruction; **Hold** means no field or action should be introduced yet.
3. Ask only the missing, relevant question. Allow I don't know yet, record who will check it and hold the dependent action.
4. Keep technical evidence and approvals in background notes. A required approval is not an obtained approval.

## Background: existing records and exact fields

These paths describe checked record definitions, not proposed new software fields. The `[]` mark means each entry in a list. Answer identifiers sit under `answers`; each answer keeps its value and state.

| Record to reuse | Existing place | Limit or linked detail needed |
| --- | --- | --- |
| Business, AI, people and tools | `answers.business.*`, `answers.ai.*`, `answers.people.*`, `answers.tools.overview`; `people[]`, `tools[]` | Reuse names, roles and account facts. Actual decision authority needs evidence, not inference from a role. |
| Information choices and setup | `answers.consent.notes/recording/ai/sharing`, `answers.consent.restrictions`, `answers.consent.terms_version`, `answers.protection.information/backup_help/signin_help/setup` | Link agreed terms, current assignment restrictions and handling evidence. These fields do not prove legal applicability, successful recovery or a permitted outreach basis. |
| Complete workflows | `workflows[].id/name/purpose/start/finish/performer_mode/review`, `workflows[].tasks[]`, `workflows[].connections[]`; managed `revision` | Link all case measurements to workflow/task identity and revision. Do not substitute the manual's case form for the workflow. |
| Contributions, materials and handovers | Task `contributions[]`, `material_links[]`, `handovers[]`; shared `people[]`, `tools[]`, `materials[]` | Preserve local purpose, version, several recipients and who continues. |
| Checks and required approvals | Task `checks.who/other/what/when/wrong/methods`; `approval.who/action/wait/evidence`; task `finished` | Retain separate responsibilities. No dedicated structured pre-start pilot charter exists in these task fields. |
| Recommendations and plan | `improvements[].workflow/task/type/dependency/effort/complexity/value/uncertainty/risk/exposure/access/incorrect/external/cost/failure/safeguards/human_checks/fallback/approvals/included/excluded/state` | `state` remains proposed. Narrative value/cost/risk fields do not provide a complete benefits ledger, source-rights register or actual permission record. |
| Review and limitations | `answers.summary.review/limits/next`; `review.corrections/limits/next` | Link corrections back to answers and refresh affected outputs. Do not treat a note as proof an output was repaired. |
| Authority, source and project state | Project manifest decision register; existing approval records; S191 conflict register and S192 scope | Record date, exact scope/version and evidence. No adopted master standard can be inferred from a proposal. |
| Methods, recovery and output evidence | Existing S189 methods/reconciliation; S188 results; guided/recovery/custody records named in background | Reuse existing limits and agreements. New field descriptions are not new test results. |

## Background: treatment-by-treatment gaps

R means Module 6 research v1.0; O means Module 6 operating manual v1.0. Appendix letters A-L refer to the original manual forms. Full titles and unchanged hashes are in the linked background. M6 identifiers preserve the existing comparison treatments. Each row gives the affected source, existing record, minimum missing detail and a check for later affected reuse.

| ID and affected form or passage | Existing record and gap type | Minimum field or correction | Acceptance check |
| --- | --- | --- | --- |
| M6-01: R 2/18; O 5/23/L | Authority register; Add detail | Rule/source title and version; actual decision, approver, date, scope and evidence link; distinguish proposed from approved. | Every operative rule points to actual scoped authority; D remains unadopted. |
| M6-02: R lineage; O orientation/23 | S190 source comparison; Add detail | Separate M5 v1, NZ v2 and S190 links; origin of each sector example; selected use and its decision state. | Both different sector lists preserved as hypotheses; no silent supersession. |
| M6-03: R 4/16; O 2/21/A | Business answers and existing proposal record; Hold | If later authorised: buyer evidence, available competence, proposed market/experiment, cost and separate permission. | No approved target market, recruitment or launch inferred from the two lists. |
| M6-04: R 11; O 5/5.1 | S191 meaning map and decision register; Reuse + Add detail | Full source title/version/stage/tool name; evidence decision, prerequisites, gate owner, decision/evidence/date. | Combined meetings retain all checks; bare numbers cannot identify a gate. |
| M6-05: R 8/01; O 6.1/14.1/A/G | Business-to-work opening, consent answers; Reuse + Wording | Link current terms and purpose/readers/use/storage/keeping period/help/alternatives; individual or interview route. | Uses initially unselected; blank/Discuss first holds; business and setup precede work selection. |
| M6-06: R 03; O 8/C | Complete managed workflow; Reuse + Add detail | Case ID linked to workflow/task/revision; observed date/period, volume, timing, exception, source and sampling limit. | All nine workflow requirements below survive; case measurements never replace them. |
| M6-07: R 13; O 10/14/G | Consent/assignment restrictions and permission correction evidence; Reuse + Add detail | Per-route list: current terms/choice/assignment scope, change event, expected hold, actual result and evidence. | Data, views, returns, history, metadata, downloads/background, exports and AI inputs all covered; private recovery distinguished. |
| M6-08: Lifecycle outputs | Recommendation/report contract and S188 result records; Reuse + Add detail | Source revision, selected permitted workflows/panels, written/diagram/background artefact, freshness/failure, enabled download decision. | Discovery then findings then plan then scope/risk; matched versions; S188 failures remain open. |
| M6-09: O 9.1/D; R 08 | Improvement risk/control fields; Add detail + Hold ratings | Scenario, affected people/assets, consequence before/after controls, tested/untested safeguard, uncertainty, decision owner and hold. | No combined score/probability/automatic override. Optional ordinal method stays undecided. |
| M6-10: R 6 S1; O 9.1/10/D | Improvement type/included/excluded/cost; Add detail | No-change option; credible alternatives; equal scope/horizon, evidence and reason an option is absent/rejected. | No quota or invented comparator; existing-tool/process options considered. |
| M6-11: R 6 S2/9; O 9.2/13.2/22/A/E/K | Improvement value/cost and actual authority; Add detail + Wording | Benefit ID/type/objective/evidence/period; cash mechanism or non-financial justification; affordability/budget/approver; consistent stop/closure reason. | Capacity never labelled cash; authorised affordable non-financial route allowed; safety/access/authority/dependency stops retained. |
| M6-12: R 9; O 9/10.1/E | Cost narrative and same benefit record; Add detail + Wording | Agreed horizon, currency/GST basis, consistent real/nominal basis, incremental cost category/timing/source, replacement/exit, allocation and duplicate check. | Supplier request uses agreed period, not fixed three years; each cost counted once. |
| M6-13: R stage 5/08; O 11/F | Task approval and existing decision register; Add detail | Pre-start approver/authority/date; scope/version; permitted data/environment/actions; cost/time ceilings; stop conditions/owner; rollback owner/method; prerequisites. Separate result, investment and deployment entries. | Pre-start evidence predates activity; final signature cannot authorise past work. |
| M6-14: R 7/13; O 6/14/G | Protection/consent answers and handling terms; Add detail | Activity/data/source/collecting agency; indirect-collection basis/applicability; notification content/timing/evidence or reasoned exception; owner/date/recheck trigger; overseas arrangement separately. | Notification, use permission and overseas handling distinct; missing applicability check holds activity. |
| M6-15: R 7; O 19/A | Existing contact/engagement notes; Add detail | Actual recipient/message/channel; commercial-message assessment; consent basis/evidence; sender identity; unsubscribe route and handling; separate sending authority. | No outreach from scraped/public address alone; opt-out handling checked before authorised sending. |
| M6-16: R 2/17; O 16/20/E/K/L | Source/decision register and review limits; Add detail | Claim type/text; source/version/date; rights/reuse limits; checker/method/date/result; test scope/result; actual approval separate; unresolved owner/action. | Source claim, verification, performance and permission cannot substitute for each other; unknown stays held. |
| M6-17: R 01-10; O A-L/20 | Existing workflow IDs plus S191 tool map; Reuse + Add detail | Record purpose, source/form identity, existing field, linked detail location, affected output and change owner. | One fact recorded once; ten tool numbers not treated as common across M5/R. |
| M6-18: O A-L; specialist R prose | Existing owner/staff questions and helper route; Wording | For later agreed forms: purpose/action, short question, answer space, useful example, unknown choice, assigned audience; helper Ask/Check/Write/Next/help. | Individual completion possible; no code knowledge assumed; written check distinguished from participant trial. |
| M6-19: R 12/13/16; O 4/12/13/18/H/J/K/L | People/support/setup answers and scoped recovery records; Add detail | Actual role/person/competence/conflict/independence; support scope/cost/hours/absence cover; recovery owner/loss/time target/restore evidence; missing-help fallback. | No imaginary team/service/certification; affected deployment holds without actual cover and evidence. |
| M6-20: O 14/16/G/J | Current handling/custody/retention and assignment records; Reuse + Hold | Link current decision, location/access, keeping period, backup/exit and review trigger; any change requires exact migration/disposal/configuration authority. | Existing scoped terms retained; no secret/private locator in reusable files; renamed data not assumed anonymous. |
| M6-21: R 14; O 17/E | Existing client value record plus separate consultancy cost illustration; Wording + Add detail | Model purpose; hours/fees actually collected; included overhead/remuneration/specialists/allowance; definition of cost, contribution, margin and net profit. | Annual capacity and project pricing remain separate; no twice-counted overhead or fee/demand claim. |
| M6-22: R 16; O 8/13/21/C/F/K | Case sampling/pilot/benefits entries; Add detail + Hold fixed thresholds | Rationale, workload/seasonality, observed period, agreed review dates, participants/permissions and cost. | 30-50 cases and 5/30/90-day examples confer no mandatory schedule/statistical/usability pass. |
| M6-23: R/O release; L | Approval/review/check records and manifest; Reuse + Add detail | Exact asset/version/checker/date/method/result/limits; independent/field/legal/accessibility work still required; actual approver and scoped decision. | Current written checks only; no inherited legal/capability/recovery/release pass. |
| M6-24: R 16; O 11-16/18/F-L | Existing M7 handoff and this background inventory; Reuse + Add detail | M7/M8 exact file/hash/title/version, presence check, content-assessment state, overlap/remaining gap, later evidence and actual adoption decision. | Availability recorded; no detailed procedures or gap clearance until separately checked and decided. |

## Background: nine approved workflow requirements

These are retained existing fields, not nine proposed additions. Link them before using R Tool 03 or O Form C.

| Requirement | Existing field to retain | Acceptance check |
| --- | --- | --- |
| 1. Software-only work | Workflow `performer_mode`; task `contributions[].kind/tool/work`; task checks/approval separate | Software only and unknown software name can coexist; checking does not imply performance. |
| 2. Tasks and subtasks | Task `parent/completion_rule/combination/finished` | One level; all/any/combination/unknown; retain all subtasks; Task finished separate from rule/check/approval/onward work. |
| 3. Reuse | Workflow `id`; record `revision`; workflow `review` | Reopen existing answers; ask only missing relevant details. |
| 4. Contributors | Task `contributions[].person/tool/kind/work/continues` | Several people/teams/software contributions; continuation explicitly recorded. |
| 5. Shared materials | Shared `tools[]/materials[]`; task `material_links[].material/action/purpose/version` | Uses/creates/updates and local purpose/version retained; blank and completed documents distinct. |
| 6. Connections | Workflow `connections[].from/to/workflow/kind/condition/required`; task `join_rule/join_required` | Next/parallel/conditional/related/return/finished/unknown and joins; no inferred link from order/name. |
| 7. Handovers | Task `handovers[].recipient/receives/next` | Several recipients supported; skip unnecessary handover questions when same person continues. |
| 8. Responsibilities | Task `checks.*`; `approval.who/action/wait/evidence`; contributions | Performer/checker/approver distinct; required permission distinguished from evidence obtained. |
| 9. Client review | Workflow `review`; `answers.summary.review`; `review.corrections` | Ask what is missing/wrong; correct answers and refresh dependent outputs. |

## Background: coverage of all twelve forms

Reuse by purpose, not by form count. A qualification links business/authority/contact; B scope links included/excluded work and changes; C cases link workflows; D causes/options links recommendations; E benefits links value/cost evidence; F pilot links pre-start authority and later results; G privacy/risk links permissions and route checks; H specialists links competence/conflicts/support; I changes/incidents links approved changes/stop/rollback; J handover links acceptance/support/recovery; K benefits links agreed periods and stop/closure; L release links actual checks and scoped approval. E and K cannot prove every claim or permission. No full A-L rewrite or separate new database is needed for this map.

The next review is of these exact two files. Any later adoption decision must name the accepted version and scope. Source rewriting, new forms, software changes, trials and deployment retain their own gates.
