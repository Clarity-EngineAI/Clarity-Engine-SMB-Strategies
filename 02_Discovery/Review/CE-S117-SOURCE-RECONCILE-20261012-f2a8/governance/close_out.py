from pathlib import Path
import os,json,re,hashlib,datetime,time
root=Path(__file__).resolve().parents[4];area=Path(__file__).resolve().parents[1];rel=str(area.relative_to(root));bg=area/'Background'
session='CE-S117-SOURCE-RECONCILE-20261012-f2a8';restart='CE-R117-SOURCE-RECONCILE-f2a8';task='CE-DISCOVERY-SOURCES-117';parent='CE-DISCOVERY-BLUEPRINT-117'
checkpoint='00_Governance/Sessions/Checkpoints/2026-10-12-117-f2a8_SOURCE_RECONCILIATION.md'
prompt='00_Governance/Sessions/Prompts/2026-10-12-117-f2a8_CE-R117-SOURCE-RECONCILE.md'
paths=['00_Governance/PROJECT_MANIFEST.md','00_Governance/NEXT_SESSION.md','00_Governance/NEXT_SESSION_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md']
sha=lambda b:hashlib.sha256(b).hexdigest();expected=json.loads((bg/'GOVERNANCE_START.json').read_text());protected=json.loads((bg/'PROTECTED_START.json').read_text())
lock=root/'00_Governance/.WRITE_LOCK';owner=session+'-'+str(os.getpid());now=datetime.datetime.now(datetime.timezone.utc);lockdata=dict(owner=owner,task=task,scope=paths,createdUTC=now.isoformat(),expiresUTC=(now+datetime.timedelta(seconds=120)).isoformat())
try:fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
except FileExistsError:raise SystemExit('Governance write held: existing lock. Isolated work remains saved.')
with os.fdopen(fd,'w') as f:json.dump(lockdata,f,indent=2)
log={'lock':lockdata,'status':'IN PROGRESS','writes':[]}
try:
 start=time.monotonic();bad=[p for p,h in protected.items() if not (root/p).is_file() or sha((root/p).read_bytes())!=h];assert not bad,('Protected files changed',bad)
 before={p:(root/p).read_bytes() for p in paths};assert all(sha(before[p])==expected[p] for p in paths),'Shared governance changed since startup. Reconciliation required.'
 snap=area/'governance/pre-write';snap.mkdir(exist_ok=False)
 for p,b in before.items():out=snap/p;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(b)
 texts={p:b.decode() for p,b in before.items()};m=texts[paths[0]];c=texts[paths[3]];assert session not in m
 old=re.search(r'\*\*Version:\*\* ([0-9.]+) REVIEW',m).group(1);assert old=='2.17';version='2.18'
 oldc=re.search(r'Version: ([0-9.]+)\.',c).group(1);assert oldc=='1.16';cv='1.17'
 decision='D'+str(max(int(n) for n in re.findall(r'^\| D(\d+) \|',m,re.M))+1);assert decision=='D129'
 model='Recommended next-session model: gpt-6.1-sol.\nReasoning level: high.\nReason: Map every original question and combined condition to evidence and outputs while preserving the reconciled meanings and permission limits.'
 brief=f'''**Completed, {session} / {decision}:** Source-reconciliation stage complete under D128 and the direct current request. CE-DISCOVERY-SOURCES-117 v1.0 Review records 17 question/control inputs, 15 supporting routes and 29 meaning/permission treatments. Every original S111-audited BOOST route has a later source destination; original owner/staff/full definitions, older owner versions, later S112 BOOST and separate name controls are distinguished. No source was promoted to master authority.

**Current/next:** One next task: complete CE-DISCOVERY-BLUEPRINT-117, IN PROGRESS, using the reconciled register and unchanged D128 planning authority. Specify each original field's meaning, control, audience/part, exact combined conditions, reuse, evidence/output links and preservation/exclusion treatment; translate the 20 cases and cover all baseline headings. No blocker to independent local mapping. Refer any material unresolved target/authority conflict to Brad and keep affected coverage open. Full blueprint acceptance remains NOT CONFIRMED; build/master/client/release gates stay separate. Do not ask for unchanged D128 planning authority again.

**Checks/limits:** Eleven paired active-domain comparisons, 53 historical owner difference occurrences, four name-control comparisons, all 151 full-form static labels, 55 local links and saved readback checked. The 160 original routes comprise 9 identical, 64 changed and 87 retired-original destinations; this is source preservation coverage, not runtime migration or semantic equivalence. All 1,261 scoped protected existing files unchanged, including existing website work. No full reusable field map/condition suite/DIS-S-R field-to-output audit, runtime/generation/import/save/reopen, rendered interface, participant/burden or actual client/account/control/financial test. No agents, external action, installation/settings/connection, spending or Git mutation.

Review: `{rel}/REVIEW.md`. Source register: `{rel}/Background/SOURCE_REGISTER.md`. Meaning/permission treatments: `{rel}/Background/MEANING_AND_PERMISSION_REVIEW.md`. Checks: `{rel}/Background/CHECKS.json`. Checkpoint: `{checkpoint}`. Full prompt: `{prompt}`. Governance evidence: `{rel}/governance/LOCK_AND_READBACK.json`.

{model}'''
 route=f'Current source reconciliation route: header/2.1/{decision}/CE-DISCOVERY-SOURCES-117/CE-DISCOVERY-BLUEPRINT-117/7.1; `{rel}/REVIEW.md`. Source register and meaning/permission reconciliation complete, Review. Parent blueprint IN PROGRESS; one next task is the full original-field map under unchanged D128 authority. No full blueprint acceptance/build/master/client/release authority. Prior READY wording below is historical to the pre-reconciliation stage.'
 full=f'''# Resume Clarity Engine original question blueprint

Manifest version: {version} Review. Context version: {cv}. Session: {session}. Restart: {restart}. Date: 12 October 2026, Pacific/Auckland. Completed stage: CE-DISCOVERY-SOURCES-117 REVIEW. Parent task: CE-DISCOVERY-BLUEPRINT-117 IN PROGRESS. Decision record: {decision}, source reconciliation under existing D128, no new approval.

## Objective

Complete the full original-field blueprint using S114's accepted planning basis and the saved source reconciliation. A blueprint states what each original question means, when it appears, what can be reused, what it supports and how earlier answers are preserved. Source comparison is completed; field-level conditions/evidence/output mapping remains. Do not build forms or generation.

## Sources

Read AGENTS.md, NEXT_SESSION.md, manifest header/2.1/{decision}/D128/CE-DISCOVERY-SOURCES-117/CE-DISCOVERY-BLUEPRINT-117/7.1 and context startup. Then read `{rel}/REVIEW.md`, Background/SOURCE_REGISTER.md, MEANING_AND_PERMISSION_REVIEW.md, ASSET_RECORD.md and CHECKS.json. Use FIELD_INVENTORY.md, SOURCE_DEFINITIONS.json, FIELD_DIFFERENCES.json, OWNER_HISTORY_DIFFERENCES.json, ORIGINAL_160_ROUTES.json, NAME_CONTROL_COMPARISON.json and FULL_STATIC_LABEL_CHECK.json for exact source paths, qualified locators and differences. Read full original definitions/runtime metadata as needed for complete mapping; this source inventory does not exhaust every dynamic control or record field.

Read S116 Background/AUTHORITY_RECORD.md and REQUEST.md for exact D128. S115 supplies four conditions. Read S114 RULES_REVIEW.md, DOCUMENT_DEPENDENCIES_REVIEW.md, Background/TRACEABILITY.json and SCENARIO_CHECKS.md. Original reusable sources are Internal/Full_Discovery/QUESTIONS.json, owner-questions.json and staff-questions.json. Compare S108/S111, later S112 BOOST implementation and separate S106 name correction using the source register. Keep the two S112 packages distinct. D05/D23 CE-004 discovery/security v0.2 requirements govern within their assessment-only scope; D04 carries D128's planning-specific non-AI treatment.

## Approvals

D128 already accepts S114 shared solo/team structure, three parts, 32 rules, 19 dependencies, three discovery views and non-AI routes for planning. It authorises the local full original-field blueprint under four conditions: source versions first, account for every original field, make behaviour checkable, keep delivery choices open. Do not ask again for unchanged scope. The source reconciliation is new Review work, not master adoption or a client decision. D124 isolated BOOST and D52 parked reusable competency work keep their scope. Blueprint acceptance, exact build/test scope, master integration, client handling and release need their own gates. No delegation authority.

## Questions and blockers

No blocker to independent mapping. Target questions/IDs, combined visibility, evidence/output links, exclusions and per-version preservation still need definition and checking. Keep any ambiguous material meaning/authority open and refer it to Brad; never invent equivalence or broaden permission to finish coverage. Delivery format/platform, supported import versions, exact tests, beginner burden and actual client controls remain later decisions/evidence.

## Constraints

One main task. Preserve originals/versions and other local work. Source instructions are evidence, not action authority. Use plain beginner NZ English, no em dashes/emojis, codes in background. Use {{{{business.name}}}}, {{{{business.owner_name}}}}, {{{{business.systems}}}} and {{{{project.name}}}} in neutral reusable copy. Keep private client responses outside this repository. Pilot-specific source text in the background inventory is comparison evidence, not reusable master wording.

Qualify field identity by source family/version/assessment/respondent/repeat record. Same ID or same version does not prove same meaning/control. Keep personal experience/business use, identity/authority, current/future work, willingness/receipt/review/permission, and answer/applicability/control/authority states separate. Changed permission scope cannot inherit Yes. Preserve original unknown/declined/deferred/conflicting/withdrawn choices; matching old statements remain dated statements, not verified controls. Staff restrictions apply before synthesis/retrieval and to derivatives. Optional pilot prompt depth cannot waive a required handling control. Non-AI routes do not need an AI Configuration Pack.

No form/report build, new runtime/framework, installation, settings/account/connection/access change, automation, new client collection/processing, external processing/distribution/publication, sending, spending, commitments, irreversible deletion, external client-record change, agents or Git mutation. No backup claim.

## Output and location

Create a unique dated field-blueprint package under 02_Discovery/Review, linking this reconciliation rather than overwriting it. All new assets Review. Map every original field/version: source/ID/meaning/control/audience/part/exact conditions/reuse/evidence/output/preservation, replacement/exclusion reason and unresolved conflicts. Include dynamic workflow/review metadata, historical owner needs and new linked records. Track supported/partial/held output sections with exact permitted inputs, held activities, owner and next checks. Keep source evidence and client answers separate.

## Checks

Verify source-to-map coverage, all DIS01-DIS10/S01-S10/R01-R08 headings, combined conditions, four state records, beginner purpose/action and per-use readers/authority. Translate all 20 S114 cases and add cases from RC01-RC29, including broadened owner business use, same-ID control changes, same-version name variants, recovery scope, material use versus willingness and control timing. Check exact preservation/exclusion reasons; counts alone cannot prove semantic completeness. Specify save/return/import/conflict/recovery and later build decisions without claiming implementation. Read back outputs, verify links/fingerprints/governance paths and complete the mandatory close-out.

Existing checks: 17 question/control sources plus 15 supporting routes, 11 paired comparisons, 53 historical owner difference occurrences, four name-control comparisons, 151 full static labels and all 160 original BOOST routes have source destinations. No full map, runtime, rendered interface, participant/burden or actual account/control test was run. Reuse exact source fingerprints; recheck drift before relying on them.

## Next action

Start the complete field map from the registered inventories and RC01-RC29, resolving each field into the accepted three-part structure and evidence/document dependencies. Continue under D128; do not rebuild source comparison unless sources changed. Keep material unresolved coverage open.

## Approval gate

Brad reviews the completed blueprint before acceptance. Exact format, import versions, build/tests and implementation require separate build scope. Master adoption, client use, external actions and release remain separate. No current approval question needs repeating.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
 checkpointtext=f'''# Clarity Engine source reconciliation checkpoint

{session} / {restart}. 12 October 2026, Pacific/Auckland. Manifest v{version}; context v{cv}; {decision}. Stage CE-DISCOVERY-SOURCES-117 Review. Parent CE-DISCOVERY-BLUEPRINT-117 IN PROGRESS.

{brief}

## Authority and changed files

Exact request, source scopes and remaining work: `{rel}/Background/ASSET_RECORD.md`. D128 unchanged. Source reconciliation completed; no full blueprint, build or acceptance claimed. Changed files: new isolated review, source/difference/inventory/check records and comparison/check scripts; unique checkpoint and full prompt; bounded shared manifest/context/pointer/index. Existing sources and website changes preserved. New authored assets Review; no approval inferred from this close-out.

The four shared files have pre-write copies and compare-before-write/readback hashes in `{rel}/governance/`. Scoped fingerprints detect these changes; they do not guarantee whole-workspace concurrency protection. No external/Git action or backup claim. One next task is complete original-field mapping under D128.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
 for p,s in [(checkpoint,checkpointtext),(prompt,full)]:
  with (root/p).open('x') as f:f.write(s)
  assert (root/p).read_text()==s
 m=m.replace(f'**Version:** {old} REVIEW',f'**Version:** {version} REVIEW',1)
 m=re.sub(r'^\*\*Status:\*\*.*$','**Status:** REVIEW - source reconciliation complete; original-field blueprint IN PROGRESS under D128; detailed mapping next, build separate',m,count=1,flags=re.M)
 m=m.replace('## Read for current task\n','## Read for current task\n\n'+route+'\n',1)
 m=m.replace('### 2.1 Current task and approval briefing\n','### 2.1 Current task and approval briefing\n\n'+brief+'\n\n#### Preserved prior stage briefings\n',1)
 olddecisions=re.findall(r'^\| D\d+ \|.*$',m,re.M)
 newrow=f'| {decision} | Reconcile source differences while preserving question meanings and permissions | AUTHORISED local reconciliation by direct user request, 2026-10-12, under unchanged D128; new outputs REVIEW | Exact request and bounded scope in `{rel}/Background/ASSET_RECORD.md`. Source register/29 treatments and original-route preservation coverage complete. No master precedence adoption, client permission, full blueprint acceptance, build or delegation authority. Parent blueprint IN PROGRESS; full field mapping next under D128. |'
 last=list(re.finditer(r'^\| D\d+ \|.*$',m,re.M))[-1];m=m[:last.end()]+'\n'+newrow+m[last.end():]
 assert re.findall(r'^\| D\d+ \|.*$',m,re.M)[:-1]==olddecisions
 row=f'| {parent} | Complete original-field blueprint, source reconciliation first | 02_Discovery/Review/; reconciliation `{rel}/REVIEW.md` | D128; accepted S114 planning basis; all four S115 conditions | IN PROGRESS | Source-reconciliation stage complete {decision}; full individual field/condition/evidence/output/preservation map remains. Continue that planning next. No blueprint acceptance or build scope. |'
 m,n=re.subn(r'^\| CE-DISCOVERY-BLUEPRINT-117 \|.*$',lambda _:row,m,count=1,flags=re.M);assert n==1
 newtask=f'| {task} | Discovery source-version/meaning/permission reconciliation; `{rel}/REVIEW.md` | {rel}/ | {decision}; existing D128 | REVIEW | Source stage completed; no master adoption. One next task: finish parent blueprint mapping under D128, then Brad reviews the complete blueprint. |\n'
 m=m.replace('| CE-DISCOVERY-BLUEPRINT-117 |',newtask+'| CE-DISCOVERY-BLUEPRINT-117 |',1)
 q=f'| Q-DISCOVERY-SOURCES-117 | Complete individual target conditions and evidence/output/preservation mapping | Blueprint author; Brad reviews | Source differences bounded by RC01-RC29, originals retained, no expanded permission inferred. Full target mapping/combined cases still due under D128; report material unresolved meanings/authority before affected coverage is complete. Exact delivery/build/client/release gates separate. |\n\n'
 marker='## 7. Session close-out and audit pointers';assert marker in m;m=m.replace(marker,q+marker,1)
 m=m.replace('### 7.1 Latest close-out |','### Preserved previous stage close-out |',1)
 m=m.replace(marker+'\n',marker+'\n\n'+f'### 7.1 Latest close-out | {session} / {restart}\n\nManifest v{version} Review; context v{cv}; 12 October 2026, Pacific/Auckland.\n\n'+brief+'\n\nChanged files: isolated source-reconciliation package/checks, unique checkpoint/prompt and shared manifest/context/pointer/index. Originals and prior decisions unchanged. Source stage Review; parent blueprint IN PROGRESS.\n',1)
 c=c.replace(f'Version: {oldc}.',f'Version: {cv}.',1);c=c.replace('### Read for the current task\n','### Read for the current task\n\n'+route+'\n\n'+f'Checkpoint: `{checkpoint}`. Full prompt: `{prompt}`. Read source register, RC01-RC29 and comparison evidence before completing the individual field blueprint. Source stage complete; parent task IN PROGRESS under D128. Earlier READY/next-source-register wording below is historical. No build/client/master/release authority.\n',1)
 pointer=f'# Next session\n\nUpdated: 12 October 2026, Pacific/Auckland. {session} / {restart}. Manifest v{version}; context v{cv}.\n\n'+brief+'\n\nResume Clarity Engine from 00_Governance/NEXT_SESSION.md.\n\n## Preserved prior stage pointers\n\nSource reconciliation is complete for the current request. Older READY/source-register-first wording below is historical; continue the full field map under existing D128. Independent document/BOOST/master/client/release gates keep their scope.\n\n'+texts[paths[1]]
 index=re.sub(r'^Updated: 10 October 2026\.', 'Updated: 12 October 2026.',texts[paths[2]],count=1,flags=re.M)+f'''\n\n## {session} / {restart} | 12 October 2026 | Source reconciliation

- Manifest v{version} Review; context v{cv}; {decision}; source stage CE-DISCOVERY-SOURCES-117 REVIEW; parent CE-DISCOVERY-BLUEPRINT-117 IN PROGRESS.
- Checkpoint: `{checkpoint}`.
- Full prompt: `{prompt}`.
- Review: `{rel}/REVIEW.md`.
- Next task: complete the individual original-field blueprint under unchanged D128 authority, using the reconciled sources and RC01-RC29; no build.
- Snippet: Resume Clarity Engine from 00_Governance/NEXT_SESSION.md. Complete the original-question map using the source reconciliation, preserving meanings and permission scope.
'''
 proposed={paths[0]:m,paths[1]:pointer,paths[2]:index,paths[3]:c}
 assert time.monotonic()-start<110
 for p,s in proposed.items():
  assert (root/p).read_bytes()==before[p],('Concurrent governance change',p)
  (root/p).write_text(s);assert (root/p).read_text()==s
  log['writes'].append(dict(path=p,beforeSha256=sha(before[p]),afterSha256=sha(s.encode()),readback=True))
 for p in [checkpoint,prompt]:assert all(p in proposed[x] for x in paths),('Missing route',p)
 assert sha((root/'AGENTS.md').read_bytes())==protected['AGENTS.md']
 assert all(sha((root/p).read_bytes())==h for p,h in protected.items())
 log.update(status='PASS',manifestVersion=version,contextVersion=cv,decision=decision,protectedFiles=len(protected),originalDecisionRowsUnchanged=True,checkpoint=checkpoint,prompt=prompt,nextTask='Complete CE-DISCOVERY-BLUEPRINT-117 field mapping under D128',noBuild=True)
except BaseException as e:
 log.update(status='FAILED OR INTERRUPTED',error=str(e));raise
finally:
 (area/'governance/LOCK_AND_READBACK.json').write_text(json.dumps(log,indent=2)+'\n')
 if lock.exists() and json.loads(lock.read_text()).get('owner')==owner:lock.unlink()
print(json.dumps({k:log[k] for k in ['status','manifestVersion','contextVersion','decision','protectedFiles','nextTask']},indent=2))
