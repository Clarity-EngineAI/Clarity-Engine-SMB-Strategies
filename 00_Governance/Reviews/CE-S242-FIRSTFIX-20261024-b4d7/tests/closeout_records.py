from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parents[1];R=P.parents[2];review=str(P.relative_to(R));task=P.name
prompt='00_Governance/Sessions/Prompts/2026-10-24-242-b4d7_RESOLVE_REMAINING_FORM_ISSUES.md';checkpoint='00_Governance/Sessions/Checkpoints/2026-10-24-242-b4d7_FIRST_CORRECTIONS.md';first='Clarity Engine remaining form issues: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.'
model='Recommended next-session model: gpt-6.1-sol.\nReasoning level: high.\nReason: Resolve linked-data and validation issues while preserving answers, current permissions and the tested save behaviour.\n'
common=f'''## Current first three local corrections complete; all-issue prompt ready

Updated 24 October 2026, Pacific/Auckland. Manifest v3.60 REVIEW; context v2.57. {task}: F01/F02/F03 local source corrections and neutral verification COMPLETE, CE-FIRSTFIX-242 v0.1 Review. Full prompt for resolving all findings in later bounded stages COMPLETE. D-FORMFIX-242-b4d7 records Brad's explicit “make just those three” authority; no repeated build approval. Result acceptance not inferred.

F01 retains edits made after save starts, marking them unsaved at the confirmed version; second save persists them. F02 applies one unresolved-limit check through current report/sharing/download/instruction gates while preserving private recovery/history and existing no-extra-limits use. F03 uses permitted active sources for new assigned context, rejects unavailable selections, and read-filters stored snapshots without rewriting them or silently adding newer values.

One next task: use `{prompt}` to prepare the exact next correctness group F04/F05/F10/F11 for Brad's decision, then continue through all remaining issues as authorised. The prompt covers all fourteen findings and every remaining group/test/preservation boundary. The other eleven findings remain open; the current instruction does not authorise their implementation or a wholesale rebuild. Do not repeat settled approvals.

Checks: 110 Python executions PASS including four new permission/source tests; 14 production save-handler checks PASS and fail as expected against preserved S241 save handler; eight existing question-retention checks PASS. All eleven question predicates/77 active and special-state combinations plus whole-business tested. Real neutral browser delayed save preserved later typing, then saved/reopened exact; owner/staff save/reopen PASS; unknown-limit report held with zero panels; inactive context creation rejected with no new assignment. Patch clean-applies to the exact baseline. All unrelated source and accepted templates unchanged.

Evidence: `{review}/RESULT.md`, APPROVAL_RECORD.md, CHECKS.json, PRESERVATION.json, BACKGROUND.md and REMAINING_ISSUES.md. Source-only revision package `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/{task}/`. Raw neutral routes/database/delay/logs/screenshots/history stay protected local-only. Audit-owned service stopped and three tabs closed. Original Brad record/tab/services, saved answers/earlier versions/private recovery untouched. Do not reload/restart existing work blindly; its loaded code was not checked/updated. S239 human retry/wider walkthrough remains deferred/incomplete, not accepted.

No new full audit, participant/screen-reader/physical-phone/live-account/private recovery certification. Known F07 hidden phone status persists and is explicitly deferred. No installation, account/installed-copy update, client use, access/settings expansion, agents/skills/monitoring, merge or publication.

Checkpoint `{checkpoint}`; matching full prompt `{prompt}`. Practical save/output guidance and current-priority/menu updated. Existing CE-136 opportunity 03 gains the verified real-delay/source-gate acceptance pattern; no new skill.

Routine D-SAVE-130-3f82: sole owned-lock writer/saver; isolated codex/first-form-corrections-20261024-b4d7 from verified S241 final 405c1a3f7e00551663e3acfbeb2f5bc211ebde4f. Reviewed source-only patch/new tests/identity and neutral results/full prompt, bounded shared/guide additions only. Exact outcome in SAVE_RECEIPT.md/REMOTE_VERIFICATION.json. Full baseline/runtime, raw entries/access/test binaries/screenshots/logs, private recovery, full mixed historical records and unrelated/private/client/website/licensed/uncertain-rights material remain local. Scoped saving is not full backup.

Copy: {first}

{model}
Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

'''
updates=[]
for path in ['00_Governance/PROJECT_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md','00_Governance/NEXT_SESSION.md']:
 f=R/path;before=(P/'local-evidence/before'/path).read_bytes();assert f.read_bytes()==before,path
 old=before.decode();prefix=old.split('\n',1)[0]+'\n\n'+common+'## Preserved earlier records\n\n';f.write_text(prefix+old);updates.append({'path':path,'kind':'prepend','text':prefix})
(R/checkpoint).write_text(f'''# Clarity Engine | First correction checkpoint

24 October 2026. {task}. Manifest v3.60 Review; context v2.57. CE-FIRSTFIX-242 v0.1 Review. D-FORMFIX-242-b4d7 confirms only F01/F02/F03 local source corrections/testing; exact user evidence in APPROVAL_RECORD.md. Current task COMPLETE; result acceptance separate. Full all-issue new-session prompt COMPLETE. Remaining eleven findings not implemented.

Outcome/checks: {review}/RESULT.md, CHECKS.json and BACKGROUND.md. Three source files corrected, two test files added. 110 Python executions plus 14 save-handler/eight existing retention checks PASS. Real delayed neutral save retains newer typing as unsaved; second save/reopen exact. Owner/staff saves, unknown limit hold, inactive assignment rejection, earlier history, template hashes, unrelated source and clean patch all checked. Audit-only browser service/tabs closed; Brad's original record/services/private recovery untouched. Existing open copies may still have earlier loaded code. No installed-copy or account change, wider rebuild, dependency/access expansion, merge, client release or new standard approval.

All findings remain traceable in REMAINING_ISSUES.md. Proposed next group F04/F05/F10/F11: linked export names, truthful blank status and located reference/long-answer correction. Recommendation: correctness before layout; trade-off: usability/accessibility polish stays later. Authority for this next group NOT CONFIRMED. The next assistant prepares its exact scope before Brad's decision, then implements only when authorised. Do not repeat F01–F03 or settled general build approval.

Changed paths and inclusion/exclusions: INCLUSION.json. Source-only patch/identity/new tests at `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/{task}/`; exact baseline needed, not full/private recovery. Shared current routes and practical guide/menu updated. Strongest workflow opportunity: existing CE-136-03 now has real delayed-save evidence plus the same restriction/conditional source across all preparation/sharing paths; existing checklist/tests suffice.

Routine saving: D-SAVE-130-3f82, owned sole-writer lock, isolated named branch from S241 final. Explicit reviewed eligible source-only and neutral handover group, bounded shared/guide changes only; content then one receipt commit, private draft PR/no merge. Actual remote restore/receipt proof at SAVE_RECEIPT.md and REMOTE_VERIFICATION.json. Raw access/database/screenshots/exports/logs, full source/runtime/private recovery, mixed histories and unrelated material stay local. Scoped saving is not complete backup.

Full next prompt: `{prompt}`. Matching checkpoint: `{checkpoint}`.
Copy: {first}

{model}
Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
''')
path='00_Governance/NEXT_SESSION_MANIFEST.md';f=R/path;assert f.read_bytes()==(P/'local-evidence/before'/path).read_bytes();add=f'\n\n| CE-R242-b4d7 | 2026-10-24 | {task}; F01–F03 corrected/tested, full all-issue prompt ready, remaining group scope pending | `{prompt}` | `{checkpoint}` | {first} |\n';f.write_text(f.read_text()+add);updates.append({'path':path,'kind':'append','text':add})
path='00_Governance/SAVING_STATUS.md';f=R/path;assert f.read_bytes()==(P/'local-evidence/before'/path).read_bytes();add=f'''# Clarity Engine first corrections saving | 24 October 2026

{task}. D-SAVE-130-3f82. Sole owned-lock saver/shared writer; isolated codex/first-form-corrections-20261024-b4d7 from verified S241 final 405c1a3f7e00551663e3acfbeb2f5bc211ebde4f. Explicit source-only patch/identity/new tests, neutral result/authority/checks/full prompt and matched handover, bounded current shared/guide changes only. Actual outcome in `{review}/SAVE_RECEIPT.md` and REMOTE_VERIFICATION.json. Content plus one receipt-record commit; private draft PR/no merge.

Dated remainder: complete baseline/runtime, raw neutral database/access/delay/logs/screenshots/exports and before/restore/final evidence, original/private recovery, full mixed historical shared records, private/client/website/licensed/uncertain-rights/unrelated material remain local. Local source corrected under exact authority; original user records/services untouched. Weekly active-session register checked; scoped saving is not complete backup. No remote success presumed until verified.

## Preserved earlier saving records

''';f.write_text(add+f.read_text());updates.append({'path':path,'kind':'prepend','text':add})
path='00_Governance/CE-136_WORKFLOW_SKILL_OPPORTUNITIES.md';f=R/path;assert f.read_bytes()==(P/'local-evidence/before'/path).read_bytes();add=f'''\n\n**24 October S242 verified extension for CE-OPP-136-03:** [First correction result](Reviews/{task}/RESULT.md) confirms the S241 diagnostic faults with corrected acceptance checks: immutable save snapshot/edit counter, one restriction-state gate, and a current permitted-source projection. A real four-second neutral save retained later typing as unsaved and persisted it separately. Add this late-response check to the existing acceptance pattern alongside all restriction states and active/inactive context across channels; keep original snapshot and current projection distinct. Benefit: catch answer loss and source-use drift before a client trial, unmeasured. Maintenance: a small handler harness and scoped API/browser tests, not a new framework or skill. No delegation, monitoring or skill build.\n''';f.write_text(f.read_text()+add);updates.append({'path':path,'kind':'append','text':add})
def replace(path,before,after):
 f=R/path;s=f.read_text();assert s.count(before)==1,(path,before);f.write_text(s.replace(before,after,1));updates.append({'path':path,'kind':'replace','before':before,'after':after})
path='11_Training_and_Adoption/User_Guide/service-and-onboarding.md';f=R/path;assert f.read_bytes()==(P/'local-evidence/before'/path).read_bytes();s=f.read_text();start=s.index('The assistant has completed the available whole-form review');end=s.index('\nThe earlier neutral walkthrough',start);replace(path,s[start:end],f'''The first three agreed local corrections are complete and tested: keep newer typing during a save, hold unresolved information limits, and keep inactive answers out of new assigned views. [Read the result](../../{review}/RESULT.md). Your existing open form was not refreshed; preserve open work before deliberately reopening a checked serving copy.

- **Do this:** Start the next session with the [full remaining-issues prompt](../../{prompt}). It covers all fourteen findings, their current state and the safe order for the remaining work.
- **Check this:** The assistant prepares the next exact correction group and does its own neutral tests. Brad reviews scope and results, not a click-through test plan.
- **Expected result:** Each remaining issue reaches a clear checked outcome. Only the first three corrections have current implementation authority; broader changes stay behind their exact scope decisions.
''')
needle='- **Expected result:** Leave the section and return after saving. The same words and status should still be there.';replace(path,needle,needle+'\n\n**If you keep typing during a save:** The earlier words can finish saving while your newer words stay marked **Unsaved changes**. Select **Save answers** again after the first save finishes, then check the saved version and reopen result. This describes the corrected local source; an older open copy may still need a careful saved reopening.')
path='11_Training_and_Adoption/User_Guide/discovery-form.md';f=R/path;assert f.read_bytes()==(P/'local-evidence/before'/path).read_bytes();needle='**If saving fails:**';replace(path,needle,'**If you type while a save is running:** The corrected local form keeps those newer words and marks them **Unsaved changes**. Select **Save answers** again once the earlier save finishes. Check that the same words return after reopening. Do not refresh an older open copy with unsaved work.\n\n'+needle)
s=f.read_text();start=s.index('**If a download is held by a limit:**');end=s.find('\n\n',start);old=s[start:end] if end!=-1 else s[start:];new=f'''**If preparation is held by a limit:** An unresolved information limit can stop reports, diagrams, instruction preparation or sharing before preparation begins. Ask the person with authority to clarify the permitted use. Do not clear a limit just to obtain an output. Permission to receive source diagrams is separate from permission to share a recipient's own answers. Private saved answers, managed recovery and history remain available. [Current local result](../../{review}/RESULT.md).

**If a selected background answer is inactive:** Review the fields selected for that assigned view. The form will not create the view with an inactive or unavailable answer. Earlier wording stays saved privately. Selecting a field does not make an old answer current.''';replace(path,old,new)
path='USER_GUIDE.md';f=R/path;assert f.read_bytes()==(P/'local-evidence/before'/path).read_bytes();old='The whole-form investigation is complete within its recorded checks. Brad now reviews the [three proposed first corrections](00_Governance/Reviews/CE-S241-FORMAUDIT-20261023-e6b2/FIRST_IMPROVEMENT_GROUP.md). [Short findings](00_Governance/Reviews/CE-S241-FORMAUDIT-20261023-e6b2/REVIEW.md).';new=f'The first three agreed local form corrections are complete and tested. [Result]({review}/RESULT.md). Continue with the [full prompt for the remaining issues]({prompt}); wider changes remain for their exact scope decisions. The [save guidance](11_Training_and_Adoption/User_Guide/discovery-form.md#answer-save-and-return) and [output-limit guidance](11_Training_and_Adoption/User_Guide/discovery-form.md#check-reports-and-diagrams) cover the corrected local behaviour.';replace(path,old,new)
(P/'local-evidence/SHARED_ADDITIONS.json').write_text(json.dumps(updates,indent=2))
(P/'START_NEXT_SESSION.txt').write_text(first+'\n\nRead the full prompt: '+prompt+'\n\n'+model+'\nResume Clarity Engine from 00_Governance/NEXT_SESSION.md.\n')
(P/'FINDING_STATUS.json').write_text(json.dumps({'date':'2026-10-24','source_findings':'CE-FORMAUDIT-241 v0.1, preserved','items':{f'F{i:02}':{'state':'Locally corrected and tested; Review, acceptance separate' if i<=3 else 'Open; no implementation authority inferred','evidence':'CHECKS.json' if i<=3 else 'S241 FINDINGS.md / COVERAGE.md'} for i in range(1,15)},'next_group_proposal':['F04','F05','F10','F11']},indent=2)+'\n')
print('Shared routes, checkpoint, issue status and practical guidance saved; full prompt already written.')
