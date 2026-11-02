from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parents[1];R=P.parents[2];task=P.name
prompt='00_Governance/Sessions/Prompts/2026-10-23-241-e6b2_FIRST_CORRECTIONS_REVIEW.md';checkpoint='00_Governance/Sessions/Checkpoints/2026-10-23-241-e6b2_WHOLE_FORM_REVIEW.md';review=str(P.relative_to(R))
first='Clarity Engine first corrections review: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.'
model='Recommended next-session model: gpt-6.1-sol.\nReasoning level: high.\nReason: Review three reproduced answer and permission faults, then make only the exact corrections Brad authorises.\n'
common=f'''## Current whole-form review complete; first corrections await review

Updated 23 October 2026, Pacific/Auckland. Manifest v3.59 REVIEW; context v2.56. {task}: assistant-led investigation COMPLETE within documented available checks. CE-FORMAUDIT-241 v0.1 Review. Fourteen prioritised findings; three P1 correctness/permission faults reproduced. Application code and accepted wording unchanged; implementation approval for the new group NOT CONFIRMED.

One next task: Brad reviews `{review}/FIRST_IMPROVEMENT_GROUP.md` and decides whether to authorise only F01/F02/F03 locally: preserve typing after save starts, hold unresolved information limits consistently, and exclude inactive answers from new assigned context. Do not repeat settled build approval. Review acceptance alone does not authorise changes. Other findings, reuse/redesign, client use, installed copies, actual accounts, dependencies, wider access, merge and publication remain outside the proposed group.

Evidence: `{review}/REVIEW.md`, FINDINGS.md, COVERAGE.md, REUSE_AND_CONDITIONS.md, CHECKS.json, SOURCE_IDENTITY.json and PRESERVATION.json. Existing suite 106 executions PASS with bundled runtime; 201-field inventory, 1,422 validation cases, 1,164 exact six-state API comparisons and 83 question-condition cases. Browser inspected all 13 managed, 12 owner and five staff sections; shared-owner edit/save/reopen; two instruction downloads exact. Desktop/390/320 px layouts inspected. New production-handler save-race probe confirms lost later typing; not a live delayed-browser test.

No participant/screen-reader/physical-phone/live-account/private recovery certification. Not every export page or combinatorial branch visually tested. See coverage for all gaps and corrected harness errors. Original Brad neutral record/tab, all earlier answers/versions/private recovery and scoped approvals untouched. S239 human retry/reuse walkthrough remains DEFERRED, INCOMPLETE, not accepted. Separate synthetic test service/tabs closed at close-out; local evidence protected and excluded from Git.

Checkpoint `{checkpoint}`. Full next prompt `{prompt}`. Practical guide's current-priority route now points to findings review; no new client procedure or master standard. CE-136 opportunity 03 updated with material evidence of a test-suite pass missing a save-completion race and conditional-context gap; no skill build or monitoring.

D-SAVE-130-3f82: sole owned-lock writer/saver; isolated codex/whole-form-review-20261023-e6b2 from verified S240 final d55d4f7c2bf5c760fdb26eb4868650e23327d672. Explicit neutral reports/checks/new diagnostics and matched handovers, bounded current shared/guide additions only. Actual outcome is in SAVE_RECEIPT.md/REMOTE_VERIFICATION.json. Raw records/database/access/screenshots/exports, full source/runtime/private recovery, complete mixed historical records and unrelated/private/client/website/licensed/uncertain-rights material stay local. Scoped saving is not complete backup.

Copy: {first}

{model}
Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

'''
updates=[]
for path in ['00_Governance/PROJECT_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md','00_Governance/NEXT_SESSION.md']:
 f=R/path;before=(P/'local-evidence/before'/path).read_bytes();assert f.read_bytes()==before, 'Shared file changed: '+path
 original=before.decode();title=original.split('\n',1)[0];prefix=title+'\n\n'+common+'## Preserved earlier records\n\n';f.write_text(prefix+original);updates.append({'path':path,'kind':'prepend','text':prefix,'before_sha256':hashlib.sha256(before).hexdigest()})
checkpoint_text=f'''# Clarity Engine | Whole-form review checkpoint

23 October 2026. {task}. Manifest v3.59 Review; context v2.56. Review asset CE-FORMAUDIT-241 v0.1 Review. Current user request/full S240 prompt authorises investigation and separate neutral testing. No new correction authority inferred.

Completed: whole available form/role/output inventory and investigation; fourteen prioritised findings; detailed coverage and every-field reuse/conditional disposition; three-fault first correction group. Existing 106 executions, eight handler checks, 1,422 schema state/option cases, 1,164 exact API comparisons and 83 conditional cases. All existing tests pass with correct bundled dependencies; new probes expose F01/F02/F03/F04/F05 and recovery-message issues. Browser checks and residual limits in `{review}/CHECKS.json` and COVERAGE.md.

Preservation: source unchanged by fingerprint; no active Brad/private/client/installed-copy/account work. All earlier source/answer/approval versions retained. S239 human retry/walkthrough incomplete. Temporary synthetic tests and their service/tab lifecycle recorded in local evidence. No agent, skill, setting, installation, wider access, sending or publication.

One next task: Brad reviews `{review}/FIRST_IMPROVEMENT_GROUP.md`. Exact question: make just the three local corrections F01/F02/F03? Acceptance of the review alone is not that authority. Other fixes and redesign wait. If authorised, preserve exact baseline and record/state history, test on separate neutral records and present the bounded result. Never reopen settled build authority or apply changes to clients/accounts/installed copies.

Outputs and changed paths: INCLUSION.json. Exact current pointer/manifest/context and appended next-session index refer to `{prompt}` and this checkpoint `{checkpoint}`. Practical guide priority/menu updated; operating form steps unchanged. Strongest workflow opportunity: extend the existing acceptance checklist with edits during save completion and the same inactive source through output and assignment channels; no new skill needed.

Routine save: D-SAVE-130-3f82, owned exclusive lock, named isolated branch from S240 final. Eligible neutral outputs plus bounded shared/guide additions only, finite content and receipt-record sequence, private draft PR/no merge. Actual remote/restore evidence in SAVE_RECEIPT.md and REMOTE_VERIFICATION.json. Raw access/data/screenshots/exports/full source/private recovery and mixed/private/client/website/licensed/uncertain/unrelated remainder excluded and preserved locally. Scoped saving is not full backup.

Full next prompt: `{prompt}`.
Copy: {first}

{model}
Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
(R/checkpoint).write_text(checkpoint_text)
prompt_text=f'''{first}

Manifest v3.59 REVIEW; context v2.56. Previous task {task}: review complete within documented available checks. Current task CE-FORM-CORRECTIONS-REVIEW-242: PENDING BRAD REVIEW. No implementation authority for the new three-fault group is recorded yet.

Objective

Help Brad review the three reproduced high-priority faults and decide the exact first local correction scope. Read the current handover and `{review}/REVIEW.md`, FIRST_IMPROVEMENT_GROUP.md, F01/F02/F03 in FINDINGS.md and relevant coverage/evidence. Do not ask Brad to repeat the test plan. The assistant already performed the available neutral investigation.

Sources

AGENTS.md; current NEXT_SESSION.md/manifest/context; this full prompt; `{checkpoint}`; `{review}/BACKGROUND.md`, SOURCE_IDENTITY.json, PRESERVATION.json, CHECKS.json, COVERAGE.md, SAVE_RACE.json, AUDIT_CHECKS.json and REUSE_AND_CONDITIONS.md. Main local form remains `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`. Exact source identity must be rechecked before any authorised code edit. Raw local-evidence access/database/screenshots are not reusable assets or a reason to open Brad's active record.

Approvals and questions

The whole-form audit and neutral tests were authorised. Prior scoped build/wording/save approvals remain valid. The new bounded first group is proposed, not yet approved: F01 retain newer typing when save resolves; F02 consistently hold unresolved information limits before output/sharing; F03 use permitted current answers for assigned context, excluding inactive historical values. Ask only: should the assistant make these three local corrections? Do not repeat settled general build approval. Review acceptance alone permits no dependent implementation. If Brad has already answered in the new session, use that exact authority and do not ask again.

Constraints

Preserve all existing answers/drafts/earlier versions, exact accepted wording, original/private recovery and earlier approvals. S239 human retry/wider walkthrough remains deferred and incomplete. No actual client use/data, installed-copy/account changes, installation/dependencies, settings or access expansion, broader rebuild, other findings implementation, merge, publication, agents/delegation, skill build, schedule or monitoring. Use only permitted tools; no refusal bypass. Never infer authority or consent from a completed answer. No silent data migrations or erasure of old recipient copies.

Output/location and checks

Until the exact new decision, review only. Record Brad's answer with date/evidence/scope in a unique continuation under `{review}` or a clearly linked new revision, following the existing project pattern. If authorised, implement only the stated first group in the existing local source, preserve baseline/source package and use fresh neutral records. Run FIRST_IMPROVEMENT_GROUP acceptance checks and affected existing suites with the bundled runtime; no new dependencies. Read back outputs and identify unverified cases. The current diagnostic probes assert existing failures and must be adapted into acceptance checks after correction, not called passing fixes unchanged.

Next action and gate

Brad reviews the linked three-correction scope. Recommend it because it protects answers and information-use boundaries before layout changes; trade-off: small save-state complexity and correctly held outputs. Scope must be exact. Broader reuse/conditional restructuring, visual/export improvements and remaining findings wait for later gates. A participant/screen-reader/live-account/private recovery trial is still unperformed.

Communication and close-out

Start substantive updates with Done / Next / Decision needed. Keep Brad's explanation short and plain; detail in files. Match current task/prompt/checkpoint/index/pointer, update changed evidence/status and preserve history. Apply routine D-SAVE-130-3f82 saving to explicit reviewed eligible paths only with sole owned lock, isolated index/worktree and two-commit finite sequence. Exclude raw access/data/exports/screenshots/full source/private recovery/mixed histories and unrelated material. Scoped Git saving is not complete backup. Update practical operating guidance only when actual usage changes. No new skill is needed; CE-136 opportunity 03 already holds the material checklist lesson.

{model}
Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
(R/prompt).write_text(prompt_text)
idx='00_Governance/NEXT_SESSION_MANIFEST.md';f=R/idx;assert f.read_bytes()==(P/'local-evidence/before'/idx).read_bytes();addition=f'\n\n| CE-R241-e6b2 | 2026-10-23 | {task}; whole-form review complete within documented checks, first three local corrections await review | `{prompt}` | `{checkpoint}` | {first} |\n';f.write_text(f.read_text()+addition);updates.append({'path':idx,'kind':'append','text':addition})
save='00_Governance/SAVING_STATUS.md';f=R/save;assert f.read_bytes()==(P/'local-evidence/before'/save).read_bytes();addition=f'''# Clarity Engine whole-form review saving | 23 October 2026

{task}. D-SAVE-130-3f82. Sole owned-lock writer/saver; isolated codex/whole-form-review-20261023-e6b2 from verified S240 final d55d4f7c2bf5c760fdb26eb4868650e23327d672. Reviewed neutral reports/coverage/reuse/checks/new diagnostics and matched handover; bounded shared/guide updates only. Exact outcome is recorded in `{review}/SAVE_RECEIPT.md` and REMOTE_VERIFICATION.json. Content plus one receipt-record commit; private draft PR/no merge.

Dated remainder: neutral raw records, database/access, screenshots/downloads/logs and temporary test evidence; full source/runtime, original/private recovery, full mixed historical shared records, private/client/website/licensed/uncertain-rights/unrelated files remain local. No application code or active Brad record changed. Review complete within documented checks; first correction group awaits exact review. Weekly active-session saving register checked. Scoped saving is not complete backup. No success is presumed before actual verification.

## Preserved earlier saving records

''';f.write_text(addition+f.read_text());updates.append({'path':save,'kind':'prepend','text':addition})
opp='00_Governance/CE-136_WORKFLOW_SKILL_OPPORTUNITIES.md';f=R/opp;assert f.read_bytes()==(P/'local-evidence/before'/opp).read_bytes();addition=f'''\n\n**23 October S241 material evidence for CE-OPP-136-03:** [Whole-form review](Reviews/{task}/REVIEW.md) found three P1 faults despite 106 existing tests passing: save-completion replaces newer typing, ambiguous information limits allow reports, and inactive answers enter assigned context. Extend the existing checklist with one edit after a save request starts and the same active/inactive source through every output and sharing channel. Keep schema/API retention, visible feedback, native accessibility and participant acceptance separate. Benefit: catch cross-path data/permission drift, unmeasured. Maintenance: keep one state/role/output coverage matrix and a few representative diagnostic/acceptance tests aligned with the source. Existing tests/checklist are enough; no new skill, delegation or monitoring.\n''';f.write_text(f.read_text()+addition);updates.append({'path':opp,'kind':'append','text':addition})
g='11_Training_and_Adoption/User_Guide/service-and-onboarding.md';f=R/g;old=f.read_text();start=old.index('The next task is a whole-form review');end=old.index('\nThe earlier neutral walkthrough',start);before=old[start:end];after=f'''The assistant has completed the available whole-form review using separate neutral records. It found 14 issues and recommends three corrections first: keep newer typing during a save, hold unresolved information limits, and keep inactive answers out of assigned views. [Read the short review](../../{review}/REVIEW.md).

- **Do this:** Read the [three proposed first corrections](../../{review}/FIRST_IMPROVEMENT_GROUP.md). Brad decides whether the assistant should make just those local corrections.
- **Check this:** The scope addresses the right concerns and leaves wider rebuilding for later. The assistant has recorded testing and unverified checks; Brad does not need to repeat the test plan.
- **Expected result:** One clear decision about the first correction group. Reviewing findings alone does not permit implementation, client use, installed-copy or account changes, wider access or publication.
''';(P/'local-evidence/before'/g).parent.mkdir(parents=True,exist_ok=True);(P/'local-evidence/before'/g).write_text(old);f.write_text(old[:start]+after+old[end:]);updates.append({'path':g,'kind':'replace','before':before,'after':after})
g='USER_GUIDE.md';f=R/g;old=f.read_text();needle='Practical instructions for Brad.';addition=f'The whole-form investigation is complete within its recorded checks. Brad now reviews the [three proposed first corrections]({review}/FIRST_IMPROVEMENT_GROUP.md). [Short findings]({review}/REVIEW.md).\n\n';assert needle in old;(P/'local-evidence/before'/g).write_text(old);f.write_text(old.replace(needle,addition+needle,1));updates.append({'path':g,'kind':'replace','before':needle,'after':addition+needle})
(P/'local-evidence/SHARED_ADDITIONS.json').write_text(json.dumps(updates,indent=2))
(P/'START_NEXT_SESSION.txt').write_text(first+'\n\n'+model+'\nResume Clarity Engine from 00_Governance/NEXT_SESSION.md.\n')
print('Matched close-out records, current routes and bounded guide/CE-136 updates saved.')
