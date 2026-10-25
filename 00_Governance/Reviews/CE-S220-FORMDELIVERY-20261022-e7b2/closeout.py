"""Write S220 neutral review handover after checking unchanged shared sources."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parent;ROOT=R.parents[2]
baseline=json.loads((R/'SOURCE_HASHES.json').read_text())
shared=['00_Governance/PROJECT_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md','00_Governance/NEXT_SESSION.md','00_Governance/NEXT_SESSION_MANIFEST.md','00_Governance/CE-136_WORKFLOW_SKILL_OPPORTUNITIES.md','00_Governance/SAVING_STATUS.md']
for p in shared:
 if hashlib.sha256((ROOT/p).read_bytes()).hexdigest()!=baseline[p]:raise RuntimeError('Shared file changed; reconcile first: '+p)
review='00_Governance/Reviews/CE-S220-FORMDELIVERY-20261022-e7b2'
checkpoint='00_Governance/Sessions/Checkpoints/2026-10-22-220-e7b2_FORM_DELIVERY_REVIEW.md'
prompt='00_Governance/Sessions/Prompts/2026-10-22-220-e7b2_DOWNLOAD_PERMISSION_DECISION.md'
title='Clarity Engine download-permission correction review: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.'
model='Recommended next-session model: gpt-6.1-sol.\nReasoning level: high.\nReason: Review the reproduced recipient-permission failure and bounded correction without weakening source scope, separate consent purposes or private recovery.'
body=f'''## Current form-to-delivery assessment and correction decision

Updated 22 October 2026, Pacific/Auckland. Manifest v3.38 REVIEW; context v2.35. CE-S220-FORMDELIVERY-20261022-e7b2: authorised functional review COMPLETE; proposed correction scope REVIEW, implementation HELD. Asset CE-FORMDELIVERY-220-e7b2 v1.0 Review. This request makes the broader examination active; S219 exact example acceptance remains pending and separate, website paused.

Done: traced current local form/questions/save/schema/permissions/report routes; checked setup, all-workflow discovery, learning/handover/monthly-support requirements; ran neutral isolated tests. Main assessment `{review}/ASSESSMENT.md`. Inventory, outcome-to-question coverage, delivery requirements, source-linked neutral case, tests and official product sources are linked there. Runtime source unchanged. Present discovery/save/shared editing is distinct from manually prepared or unbuilt later packages; Harbour Garden Care is not software-generation proof.

Fresh evidence: existing suite 84 passing executions, 64 distinct tests; 19 listed collaboration-browser checks passed. Focused probes 10/13 passed: P09/P10 recipient answer/assignment-term restrictions still allow all five enabled diagram formats, while source restrictions block; P12 source teaching after-note omitted. Walkthrough 7/8 passed, same omission B04; saved reload, conditional retention, repeated account, narrow layouts/basic keyboard passed. Managed unsaved edits remain in memory until Save/Continue; accepted leave warning loses them. No current-service use, private data/account action, installation, paid API call or repair. All owned test services closed.

One next action: Brad reviews `{review}/CORRECTION_SCOPE.md` and approves/amends the bounded recipient-download correction/checks. Exact question: do you approve this local correction and its focused checks, or should the scope change? Recommend approval because recorded recipient limits are bypassed. Trade-off: restricted copies wait for human review and the wider setup/learning/support work remains unfinished. User's review authority explicitly excludes repairs, so separate correction authority is required. No build or acceptance inferred. If approved, correct only named current local source/minimum tests; keep source permissions, receiving versus return-sharing purposes, private recovery and earlier files intact. Real-client release and other targets stay gated.

Remaining: reliable separate-business opening/import/export/recovery procedure and independent recovery; relevant question selection and repeated links; accepted current package contract; product/account procedure and actual change record; teaching/brand/task/voice and learner evidence; monthly support/change/exit terms. Full coverage and proposed priority/type list in GAPS_AND_STAGING.md. No prices/dates/benefits/commitments invented. S202/S203 and D-PROTOTYPE-219 approvals retained within scope; no S219 acceptance/rejection, website change or wider implementation.

Limitations: no intended-reader trial, real account/settings/client record, replacement-Mac/app/account recovery, physical device/print, full accessibility/cross-browser or fresh full-PDF visual pass. Historical recovery and separate S196 exporter evidence remain identified as historical. Practical guide/menu unchanged because no operating feature/procedure changed. CE-136-02 gains this fresh recipient-output gate evidence; existing checklist improvement, no skill build/agents/monitoring.

Checkpoint `{checkpoint}`. Full prompt `{prompt}`. Copy: {title}

Routine saving D-SAVE-130-3f82: new original neutral review/case/test summaries/harnesses/handovers and current shared additions only. Scope/results `{review}/INCLUSION.json`, SAVE_RECEIPT.md, REMOTE_VERIFICATION.json. Local-only: raw databases/keys/access configs, screenshots/font-bearing payloads/partial runs/before/restore evidence, full mixed historical shared bodies, runtime/website/assets/private/client/uncertain-rights/unrelated backlog. Scoped save is not full backup; independent private recovery unresolved.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
prepends={
 '00_Governance/PROJECT_MANIFEST.md':'# CLARITY ENGINE - MASTER BUILD MANIFEST\n\n'+body+'\n## Preserved earlier records\n\n',
 '04_Memory_and_Knowledge/PROJECT_CONTEXT.md':'# Project context and source map\n\n'+body+'\n## Preserved earlier records\n\n',
 '00_Governance/NEXT_SESSION.md':'# Next session\n\n'+body+'\n## Preserved earlier records\n\n',
 '00_Governance/SAVING_STATUS.md':f'''# Clarity Engine form-to-delivery review saving | 22 October 2026

CE-S220-FORMDELIVERY-20261022-e7b2. Neutral review complete; correction scope awaits Brad, no repair/release authority. D-SAVE-130-3f82 eligible review/case/test summaries/handover/current additions only. Sole root saver/shared writer, exclusive owner lock; isolated codex/form-to-delivery-review-20261022-e7b2 from verified S219 final cd5fe6da7675b5fcbf352248b01907da7918fc83. One content plus one receipt-record commit, private draft PR/no merge. Exact inclusion/outcome: `{review}/INCLUSION.json`, SAVE_RECEIPT.md, REMOTE_VERIFICATION.json.

Dated remainder: all raw databases/keys/access config, screenshots/font-bearing outputs/partial runs/before/restore evidence, full mixed historical shared bodies, runtime/website/assets/private/client/uncertain-rights/unrelated files remain local. Scoped save is not full backup. Independent private recovery unresolved. Named neutral group gets a fresh network restore/readback; same-day historical recovery exercise is not repeated. Full external connections unverified; no expansion. Do not convert an attempted save into success without the receipt.

## Preserved earlier records

'''}
append_index=f'''\n\n## S220 | 22 October 2026 | Form-to-delivery functional review

Task CE-S220-FORMDELIVERY-20261022-e7b2. Review complete; correction decision pending, no repair. Manifest v3.38; context v2.35.
Checkpoint: `{checkpoint}`.
Full prompt: `{prompt}`.
Snippet: {title}
Next: Brad reviews exact recipient-download correction scope; implementation only after authority. S219 example decision preserved, website paused.
{model}
'''
opp=f'''\n\n**22 October S220 refinement for CE-OPP-136-02, supported by 03:** [Fresh form-to-delivery evidence](Reviews/CE-S220-FORMDELIVERY-20261022-e7b2/TESTS_AND_IMPLEMENTATION.md) passed the existing suite but reproduced recipient answer/assignment-term restriction bypass in all five enabled diagram formats. Source restrictions still block; current agreement alone is insufficient. Extend the existing route checklist to test both source and recipient limits after re-agreement, every format and preserved private recovery. A separate confirmed omission loses teaching after-notes when converting full questions to runtime fields. Compare decision-support guidance as well as question counts. Benefit: avoid false readiness from old passing tests, unmeasured. Maintenance: update route/format/question-context inventory on changes. Smallest improvement is existing checklist plus targeted tests; no skill, agents, monitoring or automatic learning authorised. Brad reviews the bounded correction scope first.\n'''
newfiles={checkpoint:f'''# Clarity Engine | Form-to-delivery review checkpoint

22 October 2026, Pacific/Auckland. CE-S220-FORMDELIVERY-20261022-e7b2. Manifest v3.38; context v2.35. Asset v1.0 Review.

{body}

## Authority and original preservation

Current pasted request permits examination/evidence/safe neutral local testing and explicitly excludes operational repairs. Local verbatim request retained under `{review}/local-evidence/REQUEST.txt`. S202 document journey accepted by S203; narrow S219 manual prototype authority retained; exact example decision pending. No participant/client permission or new implementation approval inferred. Shared-file fingerprints checked before additions; prior bodies preserved. Runtime fingerprints unchanged. No global memory update or subagent use.
''',prompt:f'''{title}

## Metadata

Manifest v3.38 REVIEW. Context v2.35. Source task CE-S220-FORMDELIVERY-20261022-e7b2: review complete. Next task: bounded correction scope review, awaiting Brad. Asset CE-FORMDELIVERY-220-e7b2 v1.0 Review.

## Objective and next action

Brad reviews the exact scope in `{review}/CORRECTION_SCOPE.md`. Explain the restriction failure plainly and ask: do you approve this local correction and its focused checks, or should the scope change? Do not infer approval from resuming. Recommendation: approve this small correction before increasing reliance. Reason: recorded recipient limits are bypassed. Trade-off: restricted copies wait for review; wider service remains unfinished.

## Sources

Read AGENTS.md and current startup routes; top manifest/context/pointer; CE-136 relevant entries; routine saving policy/status. Read `{review}/ASSESSMENT.md`, CORRECTION_SCOPE.md, TESTS_AND_IMPLEMENTATION.md, PROBE_RESULTS.json, INVENTORY.md and SOURCE_HASHES.json. Use COVERAGE.md, DELIVERY_REQUIREMENTS.md, GAPS_AND_STAGING.md and CASE_TRACE.md as needed. S202/S203 and S219 authority remain linked and valid within scope.

## Evidence and questions

84 existing test executions/64 distinct passed; 19 listed shared-browser checks passed. P09/P10 show current recipient answer/assignment-term restrictions allow all five enabled diagram formats; source restrictions block. P12/B04 confirm missing source teaching after-note; no fix made. No participant, real account/client, independent recovery or full accessibility evidence. Question pending is exact correction authority; S219 content acceptance remains separate.

## Constraints and approval gate

Before authority, review only. Current request explicitly excludes repairs. If Brad gives exact authority, preserve originals and correct only named current local source/minimum tests under the agreed scope. Do not conflate receiving source diagrams with consent to share returned answers. Preserve private recovery, source scope and neutral test isolation. No schema/question/policy expansion, new exporter rollout, installs, account changes, real information, API spend, integrations, sending, schedules or publication. Website stays paused. Brand/teaching/task/voice/release and separate recovery gates remain.

## Output and checks

Record Brad's exact decision/date/version/scope in a uniquely identified continuation under `{review}/`; update manifest/context/checkpoint/prompt/index/pointer and routine save eligible records. If approved, preserve before hashes, reproduce negative controls, fix minimally, run targeted allowed/held/recovery checks and relevant regression/browser paths, record precise target/version and limitations. If scope changes, prepare the concrete revised scope for review. Do not implement dependencies through template acceptance.

## Model recommendation

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''}
for p,s in newfiles.items():
 d=ROOT/p
 if d.exists():raise RuntimeError('Unique handover exists: '+p)
 d.write_text(s)
for p,s in prepends.items():(ROOT/p).write_text(s+(ROOT/p).read_text())
for p,s in [('00_Governance/NEXT_SESSION_MANIFEST.md',append_index),('00_Governance/CE-136_WORKFLOW_SKILL_OPPORTUNITIES.md',opp)]:
 with (ROOT/p).open('a') as f:f.write(s)
record={'task':'CE-S220-FORMDELIVERY-20261022-e7b2','manifest_version':'3.38','context_version':'2.35','checkpoint':checkpoint,'prompt':prompt,'title_first_prompt':title,'shared_prepends':prepends,'shared_appends':{'00_Governance/NEXT_SESSION_MANIFEST.md':append_index,'00_Governance/CE-136_WORKFLOW_SKILL_OPPORTUNITIES.md':opp},'current_scope':'Review complete; repair pending explicit approval; S219 pending/website paused','model':'gpt-6.1-sol','reasoning':'high'}
(R/'CURRENT_SESSION_RECORD.json').write_text(json.dumps(record,ensure_ascii=False,indent=2))
print('Handovers written after six unchanged-source checks')
