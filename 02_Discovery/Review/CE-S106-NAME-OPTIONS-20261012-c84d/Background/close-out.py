from pathlib import Path
import os,json,hashlib,re,datetime
root=Path.cwd();rel=Path('02_Discovery/Review/CE-S106-NAME-OPTIONS-20261012-c84d');out=root/rel
identity='CE-S106-NAME-OPTIONS-20261012-c84d'
cp=Path('00_Governance/Sessions/Checkpoints/2026-10-12-106-c84d_DISCOVERY_NAME_OPTIONS.md')
pr=Path('00_Governance/Sessions/Prompts/2026-10-12-106-c84d_CE-R106-NAME-OPTIONS.md')
paths=[Path('00_Governance/PROJECT_MANIFEST.md'),Path('00_Governance/NEXT_SESSION.md'),Path('00_Governance/NEXT_SESSION_MANIFEST.md')]
before={p:(root/p).read_bytes() for p in paths}
manifest=before[paths[0]].decode();match=re.search(r'^\*\*Version:\*\* (\d+)\.(\d+)',manifest,re.M);assert match
version=f'{match[1]}.{int(match[2])+1}'
assert identity not in manifest
common=f'''Completed: narrow independent side-conversation correction. Three standalone Review forms saved in `{rel}/Forms/`: standard owner, BOOST and staff. Removed unknown shortcuts only for self-identification, the named agreeing person, reviewer name and BOOST workflow title. Full discovery checked with no matching identity change. Account ownership/authority/support/technical uncertainty retained. Answer IDs, data shapes and original saved values retained.

Checks: Chrome 155.0.8059.39 focused import/download/fresh-browser/reopen tests pass for standard and BOOST; desktop/390px/320px layout checks for all three forms; selected screenshots visually inspected; BOOST reviewer-to-corrections keyboard check; source candidate syntax check; all four source-form fingerprints unchanged. Detailed results: `{rel}/Checks/RESULTS.json`. Final fingerprints: `{rel}/Background/FINAL_VERIFICATION.json`.

Limits: Safari/Firefox, physical devices and participant trial unverified. This correction does not repeat the complete CE-S104 regression or change document/PDF/font assets. The builder patch is saved but unapplied. Shared form/master integration is pending; current main-thread forms and earlier review outputs are preserved. No Git mutation, publication or distribution.

Next single task for this correction: Brad reviews `{rel}/REVIEW.md` and the corrected forms. Review acceptance and shared integration remain separate. Earlier main-thread routes and approvals stay unchanged.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: low.
Reason: Review a small wording and control correction before any shared integration.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
checkpoint=f'# Discovery name-field correction checkpoint\n\nID: {identity}. Date: 12 October 2026, Pacific/Auckland. Manifest v{version} Review.\nStatus: Complete for Review; all revised assets Review.\nAuthority: Brad directly requested this separate correction in the side conversation. No master approval inferred.\nFull prompt: `{pr}`.\n\n'+common
prompt=f'''# Resume the independent discovery name-field correction

Manifest version: {version} Review. Task: {identity}; completed for Review.
Objective: Brad reviews the narrow corrected standard and BOOST forms, plus the matching staff correction.
Sources: current AGENTS.md; manifest and source routes; original CE-S104 Review form candidates preserved under `{rel}/Background/originals`; `{rel}/REVIEW.md`; scope/question audit/fingerprints/tests in that folder.
Approvals: direct side-conversation authority for this local correction only. Assets remain Review. No permission to publish, distribute or replace approved standards.
Questions/blockers: no blocker to review. Shared integration is pending and requires rereading current sources and preserving concurrent changes. Earlier font and other project gates stay separate.
Constraints: do not continue the parent task from inherited history; no subagents; preserve originals, all old answers and original permission meaning; no unrelated changes.
Output/location: `{rel}`. Standard: Forms/Standard/START_HERE.html. BOOST: Forms/BOOST/Owner_Discovery.html. Staff: Forms/Staff/START_HERE.html. Source patch is unapplied.
Checks: Chrome import/download/restart/reopen; narrow layouts, screenshots, keyboard transition, source syntax and fingerprints. See Checks/RESULTS.json. No full participant or additional-browser trial.
Next action: Brad reviews the corrected outputs.
Approval gate: assets remain Review; acceptance is not inferred. Main-thread current/next routes are separate and preserved.
Checkpoint: `{cp}`.

'''+common
for p,text in [(cp,checkpoint),(pr,prompt)]:
 with (root/p).open('x') as f:f.write(text)
 assert (root/p).read_text()==text
archive=out/'Background/shared-before';archive.mkdir(exist_ok=False)
for p,data in before.items():(archive/p.name).write_bytes(data)
route=f'Independent side-conversation correction route: `{rel}/REVIEW.md` ({identity}). Standard/BOOST name-field corrections and matching staff correction complete for Review; Brad review next for this correction only. Shared forms/builders and main-thread task remain unchanged.\n\n'
manifest=re.sub(r'(^\*\*Version:\*\* )\d+\.\d+',lambda m:m[1]+version,manifest,count=1,flags=re.M)
manifest=manifest.replace('## Read for current task\n\n','## Read for current task\n\n'+route,1)
summary=f'''\n### Independent side-conversation correction | {identity}

12 October 2026. Completed for Review. Unknown shortcuts removed from own-name/role/business-name/agreeing-person/reviewer fields and BOOST workflow title; original saved answers and meaningful uncertainty retained. Three isolated assets at `{rel}`; shared form/builders and prior review outputs unchanged. Chrome focused persistence and layout checks pass; selected visual/keyboard checks pass. No full regression, participant, Safari/Firefox or physical-device trial. Source patch unapplied; shared integration pending. One next task for this correction: Brad reviews the corrected outputs. Checkpoint: `{cp}`. Full prompt: `{pr}`. All earlier task routes/decisions preserved.\n\n'''
assert manifest.count('\n## 8. Required update protocol')==1
manifest=manifest.replace('\n## 8. Required update protocol',summary+'## 8. Required update protocol',1)
pointer=f'''\n\n## Independent side-conversation correction | {identity}

12 October 2026, Pacific/Auckland. Manifest v{version} Review. This route records a separate correction and does not replace the main-thread current/next task above.

Completed: corrected standard/BOOST name-field shortcuts and matching staff self-identification fields, with old answers retained. Outputs remain Review. One next task for this correction: Brad reviews `{rel}/REVIEW.md`. Shared forms, builders and earlier review outputs are unchanged; source integration pending. Chrome focused persistence/layout checks and selected visual/keyboard checks pass; other browsers/participant trial unverified.

Checkpoint: `{cp}`. Full prompt: `{pr}`.
Recommended next-session model: gpt-6.1-sol.
Reasoning level: low.
Reason: Review a small wording and control correction before any shared integration.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
index=f'''\n\n## {identity} / CE-R106-NAME-OPTIONS-c84d | 12 October 2026 | Independent discovery name-field correction

- Manifest v{version} Review. Complete for Review; shared integration pending.
- Review: `{rel}/REVIEW.md`.
- Checkpoint: `{cp}`.
- Full prompt: `{pr}`.
- Next single task for this correction: Brad reviews the corrected standard/BOOST/staff forms. Main-thread next task preserved separately.
- Snippet: Resume Clarity Engine from 00_Governance/NEXT_SESSION.md. Review the independent name-field correction; keep original answers and pending shared integration separate.
- Recommended next-session model: gpt-6.1-sol. Reasoning level: low. Reason: review a small wording and control correction before any shared integration.
'''
after={paths[0]:manifest.encode(),paths[1]:before[paths[1]]+pointer.encode(),paths[2]:before[paths[2]]+index.encode()}
lock=root/'00_Governance/.WRITE_LOCK';now=datetime.datetime.now(datetime.timezone.utc);lockdata=json.dumps({'owner':identity,'purpose':'Bounded append of independent side-conversation review route; preserve main-thread pointers','created_at':now.isoformat(),'expires_at':(now+datetime.timedelta(seconds=120)).isoformat(),'files':[str(p) for p in paths]},indent=2).encode()
fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
with os.fdopen(fd,'wb') as f:f.write(lockdata)
log={'owner':identity,'startingManifestVersion':match[0],'manifestVersion':version,'lockBoundsSeconds':120,'status':'STARTED','files':{}}
try:
 for p in paths:assert (root/p).read_bytes()==before[p],f'Concurrent change in {p}; no overwrite permitted'
 for p in paths:
  assert (root/p).read_bytes()==before[p],f'Concurrent change before write: {p}'
  temp=(root/p).with_name(p.name+'.'+identity+'.tmp');temp.write_bytes(after[p]);os.replace(temp,root/p)
  assert (root/p).read_bytes()==after[p],f'Readback failed: {p}'
  log['files'][str(p)]={'before':hashlib.sha256(before[p]).hexdigest(),'after':hashlib.sha256(after[p]).hexdigest(),'readback':'PASS'}
 log['status']='PASS';log['mainThreadPointerPrefixPreserved']=(root/paths[1]).read_bytes().startswith(before[paths[1]])
 assert log['mainThreadPointerPrefixPreserved']
 for p in [cp,pr]:assert (root/p).exists()
finally:
 if lock.exists() and lock.read_bytes()==lockdata:lock.unlink();log['ownLockReleased']=True
 else:log['ownLockReleased']=False
 (out/'Background/LOCK_AND_READBACK.json').write_text(json.dumps(log,indent=2)+'\n')
print('PASS: independent close-out recorded; main-thread pointer preserved; own bounded lock released.')
