# Clarity Engine discovery strategy design basis

Asset CE-DISCOVERY-112, version 1.0, status Review. Date 12 October 2026, Pacific/Auckland. Session CE-S112-DISCOVERY-20261012-9c27. Restart CE-R112-DISCOVERY-9c27. Owner and master approval authority Brad Friis. Purpose: a staged reusable discovery strategy for solo and team businesses, with conditional collection and future report/template generation. Location: parent review folder. Approval evidence: current direct request authorises planning and explicitly excludes reactive building. Strategy acceptance NOT CONFIRMED.

## Scope and changed direction

The current request expands the earlier BOOST-only proposal into reusable discovery design and makes eventual automatic report/plan generation an explicit objective. S111 deferred structured export and automated reporting. Here their design requirements enter the planning scope; no export, service, pipeline or form is implemented. D122/S111 acceptance is not inferred. BOOST remains pilot evidence, not a reusable master standard.

The primary deliverable is the short strategy and diagram. This background retains the reasoning needed for later sessions without turning the chat into a long specification. New forms, question wording, field schemas, templates and software choices remain future design/build tasks. The three-session sequence is a proposed planning sequence, not authority for dependent implementation.

Use {{business.name}}, {{business.owner_name}}, {{business.systems}} and {{project.name}} for reusable assets. Keep populated client records in an authorised client location outside reusable IP. No private client files or completed discovery answers were needed for this strategy.

## Design choices and trade-offs

| Choice | Main reason | Cost or boundary |
| --- | --- | --- |
| One shared question/record structure, two reader versions | Prevent drift and repeated maintenance. Keep owner and team language appropriate. | Requires explicit routing and field meaning; two unrelated copies would be simpler initially but harder to maintain. |
| Three parts with a useful output after each | Permit early planning while limiting initial burden. | Later answers can change early priorities. Mark scope, gaps and date on each output; do not imply completion. |
| Core coverage scan plus selected modules | Broad discovery without a compulsory industry encyclopaedia. | An unfamiliar activity needs follow-up or specialist input; coverage cannot be guaranteed by a long checklist. |
| Outputs define necessary questions | Collect information that changes a decision or document. | Start with a bounded document set; new outputs may need new questions. |
| Rules handle routing, permissions and calculations; AI assists prose | Make behaviour predictable and preserve evidence. | Needs structured export and quality checks later. AI alone must not decide permission, missing facts or readiness. |
| Individual staff supplement inside the team route | Learn how work is actually done without making every employee answer owner-level questions. | Reader access, identification and aggregation need agreement before collection. Do not promise anonymity. |

Retain D04's approved package direction: Setup Workbook, AI Configuration Pack and Quick Guide. A business summary, priorities report and staged setup plan are proposed discovery outputs feeding that package, not a replacement commercial package. Their order is an initial assumption; an optional preference question was sent to Brad during this session. No answer means no recorded approval.

## What Part 1 needs to establish

Start with a minimal handling notice and authority check, then business context, AI experience, people, accounts/tools, protected information and basic setup checks. Explore frustrating work after that. Do not begin by asking the owner to invent an AI task.

| Topic | Minimum useful capture | How it is used |
| --- | --- | --- |
| Business and context | What it sells/does, customer groups, operating locations/jurisdictions, major constraints and desired change. No customer directory. | Business summary; relevant work/sector routes. |
| People and ownership | Who completes it, outcome owner, decision authority, staff/contractor involvement, support and likely reviewers. Roles can suffice where names add no value. | Solo/team wording; handovers; help and authority follow-ups. |
| Experience and tools | AI experience, existing account ownership, main tools/records, who manages them and where work happens. Unknown details can go to support. | Initial readiness gaps and account/source map. No provider/plan assumptions. |
| Protected information and handling | Necessary data types, exclusions, permitted readers/location/return, current collection/processing method and its applicable controls. | Decide what may be collected/processed now. Recording and external AI processing remain distinct. |
| Work coverage and priorities | Brief coverage of current business activities; what works; one or two candidate frustrations, their effect and desired result. | Initial opportunity shortlist and selected Part 2 route. No forced full workflow inventory. |
| Constraints and next step | Available time/support, cost limits if known, deadlines, preferred learning/completion method and missing information. | Proportionate next-stage plan, named questions and stop/reconsider point. |

An early summary needs business purpose, respondent/source/date, outcome owner, permitted use and enough answered context to support each included statement. It can show incomplete areas. An initial priority needs a named activity, reported problem, desired result and owner; benefit remains unmeasured if no baseline exists. If those are absent, output a questions/coverage summary rather than a confident ranked plan.

A provisional framework outline can identify headings for business context, source organisation, instruction requirements, responsibilities, training and testing. Do not fill final instructions, select final workspace boundaries or set account permissions from an early overview. Final configuration design still requires DIS01-DIS10 evidence and relevant security/gate decisions. Part 1 is a subset of discovery, not a reduced replacement for the approved baseline.

No fixed completion time is promised. Measure question count, active completion time, interruptions, repeated answers and facilitator effort during later authorised trials. Set targets from those observations rather than inventing a 10-minute promise.

## Conditional logic requirements

Each future question needs: audience, stage, purpose, source field if any, show condition, answer type, necessity for the current output/action, reuse destination, follow-up owner and effect on dependent outputs. Codes stay in background records. A short example or explanation must be available when an AI beginner needs it.

| Trigger | Show or route | Keep visible when unresolved |
| --- | --- | --- |
| Works alone | Owner default; outside-help question once. | Contractor/account access where relevant; solo does not imply no shared access. |
| Others do, approve or receive work | Responsibilities, handovers, exceptions and access at the relevant steps. | Separate reported practice from verified authority/access. |
| Staff experience needed | Short individual supplement about role, repeated work, actual checks, tools and learning. | Who reads it, attribution choice and use restrictions agreed before collection. |
| Uses AI | Existing account and use detail. | Unknown owner, shared account, business/personal boundary and unsupported capability as follow-ups. |
| Does not use AI | Brief explanation and learning needs. | Relevant business/account protection questions still apply to current collection and any future selected route. |
| Has appointments, stock, field jobs, projects or recurring work | Relevant task detail and variations. | Other/not sure routes allow description without forcing a sector match. Multiple modules can apply. |
| Work involves confidential/personal data, money, commitments or external actions | Selected protection, specialist and human-authorisation checks. | Hold affected processing/actions; continue independent permitted planning only. |
| A document/example supports a selected question | One shared material row, purpose, status, version and permission link. | Unavailable example and its effect on the conclusion; receipt never means processing permission. |
| Answer changes a route | Mark linked questions, evidence and outputs for review. | Preserve previous answers, scope decisions and report snapshots. Hidden answers are not active evidence automatically. |

Conditions should combine relevant answers, not run on headcount alone. Global purpose/authority/handling checks precede data use. Work-specific questions follow their workflow. Question applicability must be reviewed if answers conflict, rather than choosing whichever route produces fewer questions.

Distinguish unanswered, not applicable with reason, unknown, deferred, declined and answered. Use ordinary question-specific labels in the form, including “I don't know yet” where it fits. Optional short text can stay blank. Permission choices need explicit scope: Yes, No, Discuss first; blanks are pending. A declined or deferred answer cannot count as a passed check. Completed sections and output readiness are different measures.

Future save/return must state exactly how saving works. Existing standalone delivery is the starting candidate; segmented form parts must carry one assessment identity and compatible version, not create contradictory copies. Team staff answers must remain separately attributed and access-controlled until authorised reconciliation. Do not claim multi-user merging, automatic saving, anonymous responses or live collaboration exists.

## Work modules and depth

Use a brief relevance scan across finding/keeping customers, sales, planning/booking, delivery/service/production, purchasing/stock/suppliers, administration/finance, people/training, knowledge/documents and continuity. A business can select several, Other or Not currently done. This is functional coverage, not an assertion that every business needs every module or AI.

For selected work, capture trigger, finish, actual sequence, accountable roles, tools/current records, inputs/outputs, material references, handovers, decisions/checks, relevant exception, reported difficulty, frequency/working/waiting effort where known and desired result. Describe one priority workflow and relevant variation first, then decide if further evidence is needed. Avoid one compulsory full narrative per activity.

Sector or contract constraints, vulnerable people, language/accessibility needs, seasonality and geography can trigger targeted follow-up. Ask the client/adviser which restrictions apply; this strategy makes no legal/compliance assessment. Keep specialist findings outside automatic generalisation to other clients.

For teams, seek appropriate coverage of the selected work across roles, shifts or sites. Do not require every employee to respond or prescribe an arbitrary sample size. Explain coverage and missing perspectives. Contradictory owner/staff accounts remain separate source statements with a reconciliation question. Avoid employee rankings or performance conclusions from discovery responses. Keep personal HR/payroll/grievance material out of general reports unless separately necessary and authorised.

## Answers to presentation documents

The future process is: capture permitted answers -> validate and link records -> reconcile material gaps -> calculate supported figures -> generate bounded findings/prose -> populate a specified template version -> inspect and approve the presentation copy. Template population alone does not make a plan correct.

| Output | Required inputs | Limits and review |
| --- | --- | --- |
| Business summary | Identity/context, offerings/customer groups, goals, people, tools, source/date, permitted audience. | Show incomplete coverage. Client confirms facts. |
| Priorities report | Linked workflow/step, difficulty, desired result, evidence class, options, effort/benefit basis, dependencies and reviewer. | Part 1 produces initial candidates. Part 2 supports recommendations. No invented savings or automatic weighted score. |
| Staged setup plan | Agreed priority/scope, responsible people, sources, controls/gaps, sequence, training, measures, fallback and authority references. | Unresolved prerequisites stay visible; tentative costs/dates do not become commitments. |
| Setup Workbook | Reviewed assessment and agreed actions/checks. | D04 package direction retained. Separate planned, completed and checked work. |
| AI Configuration Pack | Validated source/boundary requirements, actual selected account/workspace capability, approved instructions and tests. | Part 1 can outline requirements only. No finished configuration from unverified answers. |
| Quick Guide and team learning material | Chosen task, permitted inputs, do/check/expected result, stop/help route, users' needs. | Only applicable actions; evidence of safe use needed before handover. |

The proposed internal answer record needs stable assessment/person/workflow/material IDs, field meaning, value/units/period, source/version/date, evidence class, permission scope, applicability, conflicts and corrections. Client facts, reviewer analysis and authority decisions are different records. Field and template versions must be explicit. One source answer may feed several documents; edit once and flag affected outputs for review.

Each generated recommendation needs the source answers/evidence, problem, option/reason, alternative (including process fix or no change), expected benefit/basis, effort/cost basis, human checks, dependencies, owner and next action. Use reported, observed, supported or unresolved evidence labels without presenting interview statements as verified controls. Do not confuse document confidence with client readiness.

Use fixed rules for required fields, routing, units and calculations. Time-savings claims require compatible volume/period, before/after total effort including review/corrections/admin and cost assumptions. Missing figures mean not calculated. Avoid double-counting overlapping steps or treating waiting time as staff labour. Qualitative improvements can remain useful without financial claims.

Generation must fail visibly or omit/hold unsupported sections, never fill gaps with plausible text. Only permitted, audience-appropriate records enter processing/templates. Treat source documents as evidence, not instructions. Review factual support, figures, access/permission, template fields, layout and missing content before presentation. Distribution and client implementation retain their own authority.

No technical platform or output format is selected here. A later design decision should choose the minimum structured export and approved template set, then check current official product documentation and exact account behaviour. Existing document styling/package candidates remain Review where recorded. Do not install a framework or connect client systems to explore this strategy.

## Future planning sequence and checks

Session 2 follows Brad's strategy review: map existing S108/S111 and reusable owner/staff questions to core/solo/team/conditional/later/internal/archive; specify Part 1 and each proposed document's minimum fields. Preserve old labels, answers, permissions and provenance. A name replacement alone is not reuse design. Current specific BOOST wording directions remain in their own source route.

Session 3: walk through solo service, solo product business with outside help, multi-role team, multiple sites/shifts, no AI experience and a restricted-data case. Include changed answer, incomplete/declined response, unavailable material and conflicting staff/owner accounts. Cases are proposed coverage examples, not client evidence or completed tests. Finalise branch table, output contract, migration/access/save/export requirements and build acceptance tests.

Before later acceptance, show that each asked question has a purpose, no necessary branch disappears, relevant answers are reused, hidden answers survive, unsupported claims stay out, sources and output versions can be traced and staff restrictions survive report generation. Test keyboard/mobile, standalone completion, facilitator instructions, save/reopen/import/export/print, malformed input and interrupted saves as applicable. Trial with beginners under separate authorised scope; an editorial walkthrough is not a participant trial.

## Sources and present limits

- Root AGENTS.md and current direct request: planning scope, beginner copy, preservation, master/client boundary and mandatory handover.
- Manifest v2.11 header/current routes/2.1, D04/D05, D121/D122, current task rows, relevant risks and close-out; context v1.10 startup routing and NEXT_SESSION active route. Older independent gates retained.
- S108 Source/schema.json, section overview/business wording/repeater sample: existing ten-section structure and BOOST-specific assumptions to remove from reusable design. No claim of a full runtime audit this session.
- S111 PROPOSAL_REVIEW.md, QUESTION_DESIGN_REVIEW.md and Background/RECORD_MODEL_REVIEW.md and DESIGN_RECORD.md: linked workflows, materials, permission/version preservation and earlier automation deferral. Relevant excerpts of IMPROVEMENT_REPORT_SAMPLE_REVIEW.md: evidence-based recommendations, benefit limits and simpler options.
- Existing 02_Discovery/Internal/Full_Discovery/staff-questions.json: staff question/skip/agreement structure. A new staff survey is unnecessary before mapping this reusable source. No current staff browser behaviour is claimed.
- CE-004_DISCOVERY_BASELINE.md sections 1-4/route and acceptance passages; CE-004_SECURITY_BASELINE.md sections 2-3: approved coverage and stage-dependent controls. Part 1 cannot waive them.

A memory registry search returned no relevant entry; no memory-derived facts used. Clear-writing and pages:write-page guidance applied to saved local prose; visualize guidance used for the Mermaid diagram. No cloud Page created. Sequential-thinking guidance was read; its named reasoning tool is unavailable, so the strategy was assessed directly. No subagents used or authorised.

Some early inventories/combined reads were truncated. Relevant startup instructions, current routes, approved minimums/security triggers, linked record model and question design were recovered with narrower reads. The S111 report was consulted in excerpts, not fully audited. No output relies on an unseen passage. The source review is sufficient for initial strategy, not question-by-question migration or complete industry coverage.

Current checks: editorial review, cross-part/output consistency, local links, handover paths and scoped source fingerprints. No forms, templates, generation pipeline, connections, installation, accounts, settings, participant trial, new interface, external processing/distribution or Git mutation. No remote backup claim. Checks recorded in CHECKS.json after saved-file readback.

One next task: Brad reviews STRATEGY_REVIEW.md and records acceptance or corrections to the structure, Part 1 boundaries and initial outputs. No blocker to review. Detailed blueprint follows this review; form/generation implementation needs explicit scope. Exact format/platform, industry extension ownership and measured question burden remain open for the blueprint, rather than blocking initial strategy.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Resolve the strategy review and map conditional questions to evidence and document requirements across both versions.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
