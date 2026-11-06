# Clarity Engine assessment and reader check methods

These are proposed working methods for Brad to review. They provide consistent questions and decision records. They are not validated business risk scoring, product capability evidence or permission to use client information. Use them on one representative package before considering a reusable skill.

## Assess every workflow step

First confirm the business, people, AI experience, existing tools, protected information and permitted use. Then choose the slow or frustrating workflow. Reuse answers before asking anything new. Use the diagram together with its matching structured record, including subtasks and exceptions.

Use one assessment entry per step, including steps that will remain unchanged. Keep a smaller contribution-level entry where people and software do materially different work inside the same step. Do not confuse today’s human/software contribution type with tomorrow’s AI suitability.

| Record | What to write down |
| --- | --- |
| Current work | Step, purpose, owner, inputs, output, tools, checks, handovers, decisions and exceptions; source revision and source references. |
| Evidence state | Reported by whom; corroborated by which permitted record; confirmed or disputed by whom and when. Keep conflicting statements side by side until resolved. |
| Possible improvement | The specific work AI might perform or assist, and the existing-tool or process option. Say why AI may add value here. |
| Information needs | Required fields, authoritative source, freshness, quality, permission, minimum subset and a checkable expected output. |
| Suitability judgement | Use the decision rules below; explain the reason and conditions. Record the exact product/version and dated evidence later when selected. |
| Possible errors | Credible failure, cause, affected person or record, immediate consequence and downstream harm. Include missing, stale, wrong-person and malicious input where relevant. |
| Human involvement | Named role, what they compare, when, acceptance rule, authority, available time and what happens if they are absent. “Human review” alone is insufficient. |
| Safeguards and remaining risk | Prevention, detection, stop point, fallback, owner, evidence of control effectiveness, and what remains after controls. |
| Evaluation and decision | Test cases, expected results, observed results if any, limits, open questions, decision owner/date/scope and next gate. |

### Decision rules

Use the same order for every step. A missing condition produces an explicit hold, not a guessed favourable result.

1. **Understand the work.** If inputs, outputs, decisions or connections are unclear, mark **More information needed**. Record only the affected gap; other steps can still be reviewed.
2. **Check permission and consequences.** If access is unapproved, information is prohibited, or the action needs a human’s authority, hold that action. Consequential sending, spending, commitments, deletion and external client-record changes retain explicit human authority.
3. **Check whether AI is needed.** Exact calculations, fixed rules and exact record updates may suit existing software or a process improvement. Record **Existing software or process preferred**, with the reason. This is a valid assessment result.
4. **Check the bounded capability.** Does dated task-specific evidence support the intended input/output? Can the business obtain permitted, current source information and recognise an incorrect result? Without this, record a candidate requiring investigation, not “AI can do it”.
5. **Allocate responsibility.** Use **Human-controlled** for judgement/authority that must stay with a person. Use **AI assists a person** for a checkable draft, extraction or comparison, with the person controlling use. Use **AI performs a bounded step** only as a proposed allocation until input boundaries, acceptance checks, failure detection, fallback and scoped trials support it. Authority to take an action remains separate.
6. **Record evidence status.** Keep suitability judgement separate from maturity: **Proposed**, **Tested in named conditions**, or **Approved for named use**. A passing test does not itself confer approval. “Approved” needs the actual authority/date/scope.

Do not collapse mixed work into a single label. For example, software may calculate a total, AI may draft an explanation and a manager may approve the offer. Do not infer capability from a model demonstration, the contribution field, a skill being available or successful document generation.

### Evidence and uncertainty

For each material judgement, state whether support is missing, reported by a contributor, corroborated against a permitted source, or observed in a specified test. State the limitation in words. These are evidence descriptions, not probabilities or a calibrated confidence score. Source agreement can confirm current practice without proving AI performance.

If comparing two assessors later, have Brad and a suitable reviewer independently assess the same permitted steps, then record disagreements and their resolution. Agreement checks consistency; they do not validate the method’s predictions. No additional agent is authorised by this proposal.

## Assess errors and risk without false precision

Recommend a scenario register rather than one combined risk number. Risk is about what could happen and its consequences in this business. Suitability, business value, confidence and risk are different judgements.

For each scenario record the step, trigger, failure, who is affected, consequence, current safeguards, proposed safeguards, detection point, fallback, owner and unresolved uncertainty. Record risk before proposed controls and remaining risk after them separately. Untested controls cannot support a claim that remaining risk has reduced.

Use these proposed consequence descriptions for discussion, subject to Brad’s review and business-specific limits:

| Consequence band | Criterion |
| --- | --- |
| Limited | Contained internal rework, detected before an external action, within the business’s agreed tolerance. |
| Material | Customer impact, significant delay, incorrect external record or cost beyond the agreed routine tolerance. |
| Serious | Credible privacy, security, safety, legal or major financial harm, or a difficult-to-reverse consequential action. |
| Not yet assessed | Effects or business tolerance are unknown. Explain what is needed. |

Define “significant” and the cost/delay tolerances with the owner before assigning a band. Consider the most serious credible consequence with reasons; do not average a serious harm down because other effects are small. Detection difficulty, reversibility and downstream propagation are separate recorded factors.

Likelihood stays **Unknown** unless supported for a stated event, population, period and operating condition. When observations exist, report the count and denominator, collection method, relevant conditions and uncertainty. Zero observed errors in a small trial does not establish zero risk. Estimated likelihood must be labelled as an estimate with its basis; do not silently turn opinion into a frequency.

Decision rules: hold unapproved access and consequential actions; escalate credible serious harms to the relevant accountable or qualified person; resolve unknown consequences before affected live use. Remaining risks require an explicit scoped decision by the authorised business owner, with specialist help where needed. This method cannot decide legal or professional acceptability for them.

**Risk scores:** none recommended for the first package. If Brad later wants a score, first agree event definitions, consequence thresholds, likelihood anchors, evidence requirements, missing-data treatment, aggregation, override rules and uncertainty reporting. Test reviewer consistency and compare predictions with observed outcomes. A numeric matrix or multiplied ordinal labels would be a local prioritisation aid, not a validated probability of business harm. Available diagram, writing and PDF skills supply no such validation. The archive screening function counts Yes answers to five questions; that count is neither a step assessment nor a business risk score.

This proposal is consistent with NIST’s emphasis on contextual evidence, likelihood/impact and tracking risks that are difficult to measure. NIST supplies voluntary guidance, not validation of these local bands or a certificate of safety. The checked [AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/) notes a revision is in progress; recheck before later adopting any standard.

## Connect assessment to proposed work and setup

Create the proposed workflow only after reviewing the current-work record and step assessments. Give proposed steps their own references, linked back to the current steps they change. Show retained human checks, new responsibilities, exception paths and the system that holds the official record. Never join missing current-work arrows to make the proposal appear confirmed.

For each proposed change, prepare a setup sheet with these fields:

- Goal and bounded task, accountable owner, people using it and expected result.
- Exact selected product, account/plan, model if relevant, version/date checked and official instructions. Record unresolved selection instead of inventing menu names.
- Information source, permitted fields, exclusions, storage, retention and permitted readers; distinguish review permission from AI processing and tool access.
- Minimum read/write permissions and who may grant them; name each system, record set and allowed action. Start read-only or manual where possible.
- Approved instructions, source requirements, output shape, missing-information behaviour and prohibited actions.
- Human check: role, comparison source, acceptance rule, timing, evidence and absence/escalation path.
- Test fixture, ordinary/missing/conflicting/unusual inputs, stale information, permission withdrawal, harmful external text, service failure and recovery. Expected results must be set before execution.
- Fallback, preserved originals, restoration method, help contact, stop conditions and approval before any external use.
- Results register: proposed, run date/environment, actual result, failures, unverified areas and approval scope. Keep proposed setup separate from a tested procedure.

Each reader instruction uses **Do this -> Check this -> Expected result**. If the tool, permission, source or recovery method is unresolved, the next instruction is to settle it, not to make a connection. Live configuration requires its own authority and current official product documentation.

## Test whether an owner can use the package

Purpose: find whether the intended owner understands the work, recognises decisions and can follow the proposed setup without Brad rewriting or explaining it. This is separate from whether AI performs the task correctly.

### Preparation

After package and participant-handling approval, recruit one intended owner who did not author the package and matches the intended reader’s AI experience. Brad’s internal read-through is useful but cannot substitute for that reader. If no reader is available, record **Not tested with an intended reader** and hold claims of usability. A single trial is an early qualitative check, not proof of broad client acceptance.

Use only approved neutral content unless separate client-data authority exists. Agree purpose, notes, readers, retention and any recording separately. Do not contact anyone or record a session under this planning authority. Prepare the exact package/version, task script, answer key, consent method and observation sheet. Test ordinary screen and printed/PDF use as relevant; include keyboard and narrow-screen inspection separately.

### Five tasks and success criteria

Give neutral instructions. Let the owner work alone while an observer notes what happens. Do not tell them where the answer is. If help is needed, record it before intervening.

| Task prompt | Independent success looks like |
| --- | --- |
| Explain how the work happens and where it changes hands. | Correct sequence, roles and handover; identifies the shown missing connection rather than filling it in. |
| Show what could change and what people still control. | Distinguishes recorded current work from proposed AI assistance and names retained approvals. |
| Find a possible error and explain what to do. | Identifies the affected step, consequence, required check and fallback. |
| Find the decision you are being asked to make. | Names the decision owner, prerequisites and exact permission boundary; does not mistake a proposal for implementation authority. |
| Use the setup instructions to rehearse one case. | Selects permitted inputs, follows the stated check, recognises the stop condition and finds fallback/help. Use an offline walk-through if software execution is not separately authorised. |

For each task record **Independent**, **Completed with help**, **Incorrect**, **Not completed** or **Not tested**, with observed actions, errors, source page/reference, time if measured, assistance and the reader’s own words. Ask confidence/ease questions after performance, not instead of it. The [GOV.UK moderated usability guidance](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) supports observing specific tasks with neutral instructions; these local criteria still require review.

Proposed progression rule: all five tasks independently correct, no unsafe permission/action misunderstanding, and successful fallback recognition for the bounded setup rehearsal. A critical error blocks progression even if other tasks pass. This is a local acceptance rule for this package, not an industry benchmark. Agree it before testing. Record defects, revise only the affected package, then repeat affected tasks with a fresh reader where possible; disclose familiarity if the same reader repeats.

Keep content correctness, permission checks, visual inspection, usability trial, AI capability tests and client acceptance as six separate results. Reader comprehension cannot prove factual accuracy or software reliability. A participant’s preference does not approve master standards, real-client release or recovery.

## Later skill decision

First maintain the method, evidence table, example and checklists here. After an approved package and intended-reader evidence show the approach works, review a custom **Clarity Engine Workflow Assessment and Presentation** skill. Benefit: consistent evidence, assessment and reader checks. Cost: keeping rules, examples, product capabilities, rights/privacy boundaries and tests current. A skill should require missing facts to remain visible and preserve human authority. It would not train the model or validate risk scores. Build authority remains NOT CONFIRMED.
