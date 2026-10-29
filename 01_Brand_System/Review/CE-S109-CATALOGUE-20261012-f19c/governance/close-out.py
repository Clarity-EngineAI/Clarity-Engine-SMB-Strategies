from pathlib import Path
import os,json,re,hashlib,datetime
root=Path.cwd();rel='01_Brand_System/Review/CE-S109-CATALOGUE-20261012-f19c';A=root/rel;tid='CE-S109-CATALOGUE-20261012-f19c';rid='CE-R109-CATALOGUE-f19c'
paths=[root/'00_Governance/PROJECT_MANIFEST.md',root/'00_Governance/NEXT_SESSION.md',root/'00_Governance/NEXT_SESSION_MANIFEST.md',root/'04_Memory_and_Knowledge/PROJECT_CONTEXT.md'];lock=root/'00_Governance/.WRITE_LOCK';token=tid+'-'+str(os.getpid());now=datetime.datetime.now(datetime.timezone.utc)
data={'owner':token,'createdUTC':now.isoformat(),'expiresUTC':(now+datetime.timedelta(seconds=120)).isoformat(),'scope':[str(p.relative_to(root)) for p in paths]}
fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
with os.fdopen(fd,'w') as f:json.dump(data,f)
log={'lock':data,'writes':[]}
try:
 protected=json.loads((A/'checks/PROTECTED_BEFORE.json').read_text());assert all(hashlib.sha256(Path(p).read_bytes()).hexdigest()==h for p,h in protected.items())
 before={p:p.read_bytes() for p in paths};texts={p:b.decode() for p,b in before.items()};snap=A/'governance/pre-write';snap.mkdir()
 for p,b in before.items():(snap/p.name).write_bytes(b)
 m=texts[paths[0]];assert tid not in m;old=re.search(r'\*\*Version:\*\* ([0-9.]+)',m)[1];major,minor=old.split('.');version=f'{major}.{int(minor)+1}';decision='D'+str(max(map(int,re.findall(r'\| D(\d+) \|',m)))+1)
 model='Recommended next-session model: gpt-6.1-sol.\nReasoning level: medium.\nReason: Review three focused layout corrections and their evidence before deciding acceptance.'
 cp='00_Governance/Sessions/Checkpoints/2026-10-12-109-f19c_CATALOGUE_LAYOUT.md';pr='00_Governance/Sessions/Prompts/2026-10-12-109-f19c_CE-R109-CATALOGUE.md'
 summary=f'''**Completed, {tid} / {decision}:** Isolated CE-DOC-109 v1.0.2 catalogue correction complete, Review. Page 10 has clearer levels and spacing; connector labels are smaller than node text. Page 11 has an explicit three-stage figure. Page 13 has screenshot padding and centred numbers in a reserved gutter.

**Current/next for this chat:** Brad reviews `{rel}/pdf/component-catalogue-REVIEW.pdf`, especially pages 10/11/13, and records acceptance or specific corrections. No blocker to review. Master adoption, source integration, publication and client distribution remain separate gates. The BOOST chat retains its own completed outputs and next review.

**Checks/limits:** All 16 PDF pages checked for layout; 13 unchanged pages pixel-identical at 85 dpi. Changed pages inspected individually in colour and together in greyscale/no-background variants; page 13 mobile inspected. Four screen widths pass; no script errors. All 898 protected hashes match. No participant, physical-print, other-browser or full accessibility trial. Portable typography retained; purchased-font release unchanged.

**Preserved work:** CE-S106 document package, its S107 correction, and CE-S108 BOOST package unchanged. No agents, account/settings/connections/automation/spending/publication/client distribution/Git action. Shared governance changes use an exclusive bounded lock, compare-before-write and readback; this is collision detection, not an absolute concurrency guarantee.

Review notes: `{rel}/REVIEW.md`. Checks: `{rel}/checks/FINAL.json`. Checkpoint: `{cp}`. Full prompt: `{pr}`.

{model}
'''
 m=m.replace(f'**Version:** {old} REVIEW',f'**Version:** {version} REVIEW',1);m=re.sub(r'^\*\*Status:\*\*.*$','**Status:** REVIEW - isolated catalogue pages 10/11/13 corrected; Brad review next; BOOST and earlier independent gates preserved',m,count=1,flags=re.M)
 route=f'Current catalogue layout route: header/2.1/{decision}/CE-DOC-109/7.1; `{rel}/REVIEW.md`. This supersedes only the earlier catalogue layout candidate for the requested pages; the original complete system and BOOST review routes remain independent.\n\n'
 m=m.replace('## Read for current task\n\n','## Read for current task\n\n'+route,1);m=m.replace('### 2.1 Current task and approval briefing\n\n','### 2.1 Current task and approval briefing\n\n'+summary+'\n### Preserved independent BOOST briefing\n\n',1)
 marker=m.index('## 4. Ordered build tasks');m=m[:marker]+f'| {decision} | Correct catalogue pages 10, 11 and 13 without conflict with the other session | AUTHORISED local corrections by Brad, 2026-10-12; output REVIEW | Current user request authorises local layout fixes and continuation from NEXT_SESSION. No master adoption, distribution or wider integration. Evidence: `{rel}/REVIEW.md`. |\n\n'+m[marker:]
 marker=m.index('| CE-DOC-106 |');m=m[:marker]+f'| CE-DOC-109 | Isolated catalogue layout correction; `{rel}/REVIEW.md` | 01_Brand_System/Review | {decision}; current three-page correction request | REVIEW | Brad reviews corrected catalogue; adoption/integration/publication separate. Originals and BOOST unchanged. |\n'+m[marker:]
 mat=re.search(r'^### 7\.1 Latest close-out \| (.*)$',m,re.M);assert mat;m=m[:mat.start()]+f'### 7.1 Latest close-out | {tid} / {rid}\n\nManifest v{version} Review. Date: 12 October 2026, Pacific/Auckland.\n\n'+summary+'\nChanged files: isolated CE-S109 area; new checkpoint/prompt; manifest/context/pointer/index. Governance evidence: `'+rel+'/governance/LOCK_AND_READBACK.json`.\n\n### Preserved prior latest close-out | '+mat[1]+m[mat.end():]
 texts[paths[0]]=m
 pointer=f'# Next session\n\nUpdated: 12 October 2026, Pacific/Auckland. {tid} / {rid}. Manifest v{version}.\n\n'+summary+'\nResume Clarity Engine from 00_Governance/NEXT_SESSION.md.\n\n## Preserved independent session pointers\n\nEarlier routes retain their own decisions; this chat does not continue their dependent work.\n\n'
 texts[paths[1]]=pointer+texts[paths[1]]
 texts[paths[2]]+=f'\n\n## {tid} | 12 October 2026 | Catalogue pages 10/11/13\n\nStatus: REVIEW. Next: Brad reviews corrected catalogue. Checkpoint: `{cp}`. Prompt: `{pr}`.\n\nResume Clarity Engine from 00_Governance/NEXT_SESSION.md.\n\n{model}\n'
 texts[paths[3]]=texts[paths[3]].replace('### Read for the current task\n\n','### Read for the current task\n\n'+route+f'Checkpoint: `{cp}`. Full prompt: `{pr}`. Other session routes remain independent.\n\n',1)
 prompt=f'''# Resume Clarity Engine catalogue review

Manifest version: {version} Review.
Task ID/status: {tid} / CE-DOC-109, REVIEW.
Objective: Brad reviews corrected catalogue pages 10, 11 and 13 and records acceptance or specific corrections.
Sources: AGENTS.md; NEXT_SESSION.md; manifest header/2.1/{decision}/CE-DOC-109/7.1; PROJECT_CONTEXT startup route; `{rel}/REVIEW.md`; `{rel}/checks/BROWSER.json`; `{rel}/checks/FINAL.json`; previous complete CE-S106 system; two user-supplied screenshots described in review notes.
Approvals: current user authorised bounded local corrections. Output acceptance NOT CONFIRMED. Earlier typography selection retained; font redistribution evidence still unconfirmed.
Questions/blockers: no blocker to review. Await Brad's response. No new scope inferred.
Constraints: preserve other-session files and decisions; use bounded governance lock and fresh comparisons before writes. No agents without new recorded authority. No master adoption, shared integration, external action or Git changes.
Output/location: `{rel}/pdf/component-catalogue-REVIEW.pdf`; editable catalogue and build source in the same isolated area. Four companion PDFs are unchanged copies for local links.
Checks: 16-page layout passes; only 10/11/13 changed; 13 pixel-identical; 898 protected files match; four widths pass; changed PDF pages inspected in colour, greyscale/no-background overview; page 13 mobile inspected. No participant, physical-print, other-browser or full accessibility trial.
Next action: review the corrected catalogue and record Brad's acceptance or specific corrections. Do not begin dependent integration.
Approval gate: Brad accepts this correction separately from master adoption/publication/integration.
{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
 assert not (root/cp).exists() and not (root/pr).exists();(root/cp).write_text(f'# Catalogue correction checkpoint\n\nManifest v{version} Review.\n\n'+summary);(root/pr).write_text(prompt)
 for p in paths:
  assert p.read_bytes()==before[p],f'Concurrent change: {p}'
  encoded=texts[p].encode();tmp=p.with_name(p.name+'.'+tid+'.tmp');tmp.write_bytes(encoded);os.replace(tmp,p);assert p.read_bytes()==encoded
  log['writes'].append({'path':str(p.relative_to(root)),'beforeSHA256':hashlib.sha256(before[p]).hexdigest(),'afterSHA256':hashlib.sha256(encoded).hexdigest(),'readback':True})
 for p in [cp,pr,rel+'/pdf/component-catalogue-REVIEW.pdf',rel+'/REVIEW.md']:assert (root/p).is_file()
 assert cp in paths[0].read_text() and pr in paths[1].read_text() and pr in paths[2].read_text()
 log['status']='COMPLETE';log['manifestVersion']=version;log['decision']=decision;log['pathsVerified']=True
 print(json.dumps({'status':log['status'],'manifest':version,'decision':decision,'pathsVerified':True}))
finally:
 (A/'governance/LOCK_AND_READBACK.json').write_text(json.dumps(log,indent=2))
 if lock.exists() and json.loads(lock.read_text()).get('owner')==token:lock.unlink()
