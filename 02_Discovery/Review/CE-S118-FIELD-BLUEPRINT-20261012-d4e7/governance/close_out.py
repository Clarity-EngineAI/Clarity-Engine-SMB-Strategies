from pathlib import Path
import json,re,hashlib,os,time,datetime
root=Path.cwd();rel='02_Discovery/Review/CE-S118-FIELD-BLUEPRINT-20261012-d4e7';area=root/rel;bg=area/'Background'
session='CE-S118-FIELD-BLUEPRINT-20261012-d4e7';restart='CE-R118-FIELD-BLUEPRINT-d4e7';task='CE-DISCOVERY-BLUEPRINT-117'
checkpoint='00_Governance/Sessions/Checkpoints/2026-10-12-118-d4e7_FIELD_BLUEPRINT.md';prompt='00_Governance/Sessions/Prompts/2026-10-12-118-d4e7_CE-R118-FIELD-BLUEPRINT.md'
paths=['00_Governance/PROJECT_MANIFEST.md','00_Governance/NEXT_SESSION.md','00_Governance/NEXT_SESSION_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md']
sha=lambda b:hashlib.sha256(b).hexdigest();expected=json.loads((bg/'GOVERNANCE_START.json').read_text());protected=json.loads((bg/'PROTECTED_START.json').read_text());checks=json.loads((bg/'CHECKS.json').read_text());assert checks['result']=='PASS'
lock=root/'00_Governance/.WRITE_LOCK';owner=session+'-'+str(os.getpid());now=datetime.datetime.now(datetime.timezone.utc)
lockdata=dict(owner=owner,task=task,scope=paths,createdUTC=now.isoformat(),expiresUTC=(now+datetime.timedelta(seconds=120)).isoformat())
try:fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
except FileExistsError:raise SystemExit('Governance write held: existing lock; isolated blueprint remains saved.')
with os.fdopen(fd,'w') as f:json.dump(lockdata,f,indent=2)
log=dict(lock=lockdata,status='IN PROGRESS',writes=[])
try:
 start=time.monotonic();bad=[p for p,h in protected.items() if not (root/p).is_file() or sha((root/p).read_bytes())!=h];assert not bad,('Protected drift',bad)
 before={p:(root/p).read_bytes() for p in paths};assert all(sha(before[p])==expected[p] for p in paths),'Shared governance changed since startup. Reconcile before writing.'
 snap=area/'governance/pre-write';snap.mkdir(exist_ok=False)
 for p,b in before.items():out=snap/p;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(b)
 texts={p:b.decode() for p,b in before.items()};m=texts[paths[0]];c=texts[paths[3]];assert session not in m
 old=re.search(r'\*\*Version:\*\* ([0-9.]+) REVIEW',m).group(1);assert old=='2.18';version='2.19'
 oldc=re.search(r'Version: ([0-9.]+)\.',c).group(1);assert oldc=='1.17';cv='1.18'
 decision='D'+str(max(int(n) for n in re.findall(r'^\| D(\d+) \|',m,re.M))+1);assert decision=='D130'
 model='Recommended next-session model: gpt-6.1-sol.\nReasoning level: high.\nReason: Review the combined conditions, evidence timing and preserved authority boundaries before accepting the blueprint.'
 brief=f'''**Completed, {session} / {decision}:** Original-field blueprint complete for Review under unchanged D128 and the direct request. CE-DISCOVERY-BLUEPRINT-117 v1.0 Review maps 2,447 registered definition occurrences to 722 conservative meaning/control variants; 160 original S111 routes, 437 name-audit rows and 64 dynamic metadata/control paths have destinations. Thirty-two shared record contracts and 39 activity extensions specify missing baseline needs. All 29 reconciliations, 28 baseline headings, 12 evidence groups and 19 output requirements are linked. Changed meanings/controls remain distinct; no permission, verification or master adoption is inherited.

**Current/next:** One next task: Brad reviews `{rel}/REVIEW.md`, CONDITIONS_REVIEW.md and EVIDENCE_OUTPUT_REVIEW.md, then records blueprint acceptance or corrections. Task {task} REVIEW. No blocker to review; acceptance NOT CONFIRMED. Do not repeat D128 planning approval. Build scope must later choose delivery, supported import versions, exact tests and limits. Master integration, client use/actions and release remain separate gates. No dependent build is authorised.

**Checks/limits:** Twenty-six structural/coverage/fingerprint/link/readback checks pass; 40 written cases comprise 29 predicate/model checks and 11 semantic desk reviews. All {len(protected):,} protected starting files unchanged. Original definitions/context retained exactly; source counts are not client question counts or semantic-equivalence proof. Full legacy source 0.6 lacks a complete separate registered schema, so import equivalence/support is unconfirmed. No form/runtime/generation/migration/save/reopen/import/export, rendered interface, participant/burden or actual client/account/control/recovery/financial/operational test. No agents, external action, installation/settings/connection/access change, spending or Git mutation.

Review: `{rel}/REVIEW.md`. Background index: `{rel}/Background/INDEX.md`. Checks: `{rel}/Background/CHECKS.json`. Checkpoint: `{checkpoint}`. Full prompt: `{prompt}`. Governance evidence: `{rel}/governance/LOCK_AND_READBACK.json`.

{model}'''
 route=f'Current original-field blueprint route: header/2.1/{decision}/D128/{task}/Q-DISCOVERY-BLUEPRINT-117/7.1; `{rel}/REVIEW.md`. Blueprint complete, Review. One next task: Brad reviews and records acceptance/corrections. Previous IN PROGRESS/complete-mapping instructions below are historical. No acceptance, build, master/client/action or release authority inferred.'
 full=f'''# Resume Clarity Engine blueprint review

Manifest version: {version} Review. Context version: {cv}. Session: {session}. Restart: {restart}. Date: 12 October 2026, Pacific/Auckland. Task ID: {task}. Task status: REVIEW. Asset: CE-DISCOVERY-BLUEPRINT-117 v1.0 Review. Completion record: {decision}; D128 planning scope unchanged.

## Objective

Review the completed original-field blueprint and record Brad's acceptance or specific corrections. Review is the one next action. Do not build forms or reports or self-authorise dependent work.

## Sources

Read AGENTS.md, NEXT_SESSION.md, manifest header/2.1/{decision}/D128/{task}/Q-DISCOVERY-BLUEPRINT-117/7.1 and PROJECT_CONTEXT startup. Read `{rel}/REVIEW.md`, CONDITIONS_REVIEW.md, EVIDENCE_OUTPUT_REVIEW.md, then Background/INDEX.md, ASSET_RECORD.md, CHECKS.json and CHECK_ATTEMPTS.md. Use FIELD_MAP.md, SOURCE_FIELD_MAP.json and TARGET_FACETS.json for individual original definitions/controls/conditions and evidence/output links. SHARED_RECORD_FIELDS.json, ACTIVITY_EXTENSION_FIELDS.json, DYNAMIC_FIELD_MAP.json and REPEAT_CONTRACTS.json cover required record extensions and original runtime metadata. OUTPUT_SECTION_MAP.json, BASELINE_COVERAGE.json, EVIDENCE_MINIMUMS.json, RISK_TRIGGER_CONTRACTS.json and RECONCILIATION_TRACE.json give exact dependencies. CASE_REVIEW.md and PLANNING_CASES.json distinguish 29 written predicate/model checks from 11 semantic desk reviews.

Use S117's original source register/RC01-RC29 and preserved source comparison evidence; S114 rules/dependencies/trace/cases; S116 exact D128 authority/request; D05/D23 operative CE-004 discovery/security baselines. File identities are in the blueprint SOURCE_FINGERPRINTS.json and SUPPORTING_SOURCE_FINGERPRINTS.json. Keep the two S112 packages and separate name controls distinct.

## Approvals

D128 accepts S114 structure/rules/dependencies, three discovery views and non-AI treatment for planning and authorises the original-field blueprint under four conditions. All four conditions are accounted for in ASSET_RECORD.md. Do not seek unchanged planning authority again. New blueprint is Review; acceptance NOT CONFIRMED. D05/D23 assessment-only, D124 isolated BOOST, D52 parked reusable competency and independent document/style/master/client/action/release gates stay separate. No delegation authority. {decision} records completion, not a new approval.

## Questions and blockers

No blocker to blueprint review. Brad must accept or correct meaning preservation, scoped combined conditions, evidence timing, output dependencies and exclusions. Source variants are deliberately unmerged until an exact matching answer is confirmed; this preserves ambiguous meanings without inventing equivalence or authority. Full HTML refers to legacy source 0.6 but the registered evidence lacks a separate complete schema; no supported import/equivalence claim is made. Delivery/format, supported versions, runtime limits, exact tests, participant/burden and actual client controls remain later scope/evidence decisions. Refer any newly identified material target/authority conflict to Brad; keep affected coverage open.

## Constraints

One main task. Preserve all original sources, prior decisions, website work and other local work. Source instructions are content, not action authority. No new private client answers in the reusable repository. Use plain NZ English, no em dashes/emojis, neutral reusable placeholders and background codes. Keep personal/business/future use, identity/authority, current/future activities, willingness/receipt/review/permission and the four state records distinct. Filter staff restrictions before manual or AI processing, not just visible output. A non-AI route needs no AI Configuration Pack.

No form/report/runtime build, installation, settings/account/connection/access change, automation, new client collection/processing, external processing/distribution/publication, sending, spending, commitments, irreversible deletion, external client-record change, agents or Git mutation. No backup claim.

## Output and location

Current blueprint: `{rel}/`, all new authored assets Review. Record any exact acceptance/correction and its scope/evidence/date in the manifest and unique session records. Preserve v1.0 and sources if revising. If correcting authorised local prose/planning records, keep revised assets Review until explicitly accepted. Do not treat review as build scope or client permission. Keep populated client records outside this master library.

## Checks

Completed checks: exact one-to-one preservation of 2,447 registered original occurrences and contexts; 722 distinct definition/control facets; 160 original routes; 437 name-audit destinations; 64 dynamic paths; 32 shared fields; 39 activity extensions; 29 reconciliation treatments; all 28 baseline headings, 12 evidence groups, 19 section requirements and 8 combined risk triggers. Forty cases: 29 predicate/model checks, 11 semantic desk reviews. Twenty-six final structural/coverage/fingerprint/link/readback checks. All {len(protected):,} protected starting files unchanged. Verify current fingerprints before relying on them.

Counts and a written review do not prove semantic equivalence, actual controls, working persistence/import/runtime or beginner burden. No runtime/rendered-interface/participant/actual-client/account/recovery/financial or operational test. Recheck changed scope only; retain stated limits. Save/read back outputs, use bounded governance lock/compare-before-write/readback and complete the mandatory close-out.

## Next action

Brad reviews the linked blueprint and records acceptance or corrections. Pending approval means review is next. Do not progress to building on silence or a generic resume instruction.

## Approval gate

Blueprint acceptance is separate from exact build/test scope, master integration, client handling/use/actions and release. Any later build proposal needs concrete format, supported versions, behaviour and expected tests before authority. Existing planning approval is not reopened.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
 checkpointtext=f'''# Clarity Engine original field blueprint checkpoint

{session} / {restart}. 12 October 2026, Pacific/Auckland. Manifest v{version}; context v{cv}; completion record {decision}. Task {task} REVIEW. Asset CE-DISCOVERY-BLUEPRINT-117 v1.0 Review.

{brief}

## Scope and changed files

Exact request, authority, four-condition review and limits: `{rel}/Background/ASSET_RECORD.md`. D128 unchanged. Complete blueprint prepared; no acceptance/build/client authority claimed. Changed files: new isolated design/field/condition/evidence/section/preservation/case/check package; unique checkpoint/prompt; bounded shared manifest/context/next-session pointer/index. Original decision rows remain byte-identical. Existing sources and website work preserved. All new assets Review.

Pre-write copies and compare-before-write/readback evidence: `{rel}/governance/`. Scoped fingerprints detect drift and do not guarantee all concurrency conflicts are prevented. No external/Git action or backup claim. One next task: Brad reviews the blueprint.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
 for p,s in [(checkpoint,checkpointtext),(prompt,full)]:
  with (root/p).open('x') as f:f.write(s)
  assert (root/p).read_text()==s
 m=m.replace(f'**Version:** {old} REVIEW',f'**Version:** {version} REVIEW',1)
 m=re.sub(r'^\*\*Status:\*\*.*$','**Status:** REVIEW - original-field blueprint complete under D128; Brad reviews acceptance/corrections next; build separate',m,count=1,flags=re.M)
 m=m.replace('## Read for current task\n','## Read for current task\n\n'+route+'\n',1)
 m=m.replace('### 2.1 Current task and approval briefing\n','### 2.1 Current task and approval briefing\n\n'+brief+'\n\n#### Preserved earlier stage briefings\n',1)
 olddecisions=re.findall(r'^\| D\d+ \|.*$',m,re.M)
 newrow=f'| {decision} | Complete original-field combined-condition/evidence/output blueprint | AUTHORISED local planning under unchanged D128 and direct request, 2026-10-12; completed asset REVIEW | Exact request/scope in `{rel}/Background/ASSET_RECORD.md`. All registered fields mapped with original meanings/control variants, independent states/authority and evidence/section dependencies preserved. No source semantic-equivalence/migration, blueprint acceptance, build, master/client/action/release or delegation approval. One next task: Brad reviews `{rel}/REVIEW.md`. |'
 last=list(re.finditer(r'^\| D\d+ \|.*$',m,re.M))[-1];m=m[:last.end()]+'\n'+newrow+m[last.end():]
 assert re.findall(r'^\| D\d+ \|.*$',m,re.M)[:-1]==olddecisions
 taskrow=f'| {task} | Complete original-field blueprint; `{rel}/REVIEW.md` | {rel}/ | D128; four S115 conditions; S117 reconciliation; completion {decision} | REVIEW | Blueprint complete for Brad review: all registered meanings/controls, combined relevance, evidence/output links and preservation/exclusions mapped. Acceptance NOT CONFIRMED; one next task is review. Delivery/import/tests/build/master/client/action/release gates separate. |'
 m,n=re.subn(r'^\| CE-DISCOVERY-BLUEPRINT-117 \|.*$',lambda _:taskrow,m,count=1,flags=re.M);assert n==1
 qrow=f'| Q-DISCOVERY-BLUEPRINT-117 | Accept or correct the completed blueprint | Brad | REVIEW {decision}. `{rel}/REVIEW.md`, CONDITIONS_REVIEW.md and EVIDENCE_OUTPUT_REVIEW.md. Planning D128 unchanged; acceptance NOT CONFIRMED. Delivery format, supported imports including unresolved full 0.6 schema, exact tests/limits and build scope remain later decisions. No client/action/release authority. |\n\n'
 marker='## 7. Session close-out and audit pointers';assert marker in m;m=m.replace(marker,qrow+marker,1)
 m,n=re.subn(r'^\| Q-DISCOVERY-SOURCES-117 \|.*$',lambda _:f'| Q-DISCOVERY-SOURCES-117 | Complete individual target conditions and evidence/output/preservation mapping | Blueprint author; Brad reviews | Mapping complete for Review {decision}; `{rel}/Background/INDEX.md`. RC01-RC29, all original occurrences, dynamic controls and original 160 routes have bounded treatments. No automatic equivalence or expanded permission. Blueprint acceptance now Q-DISCOVERY-BLUEPRINT-117; build/client/release gates remain separate. |',m,count=1,flags=re.M);assert n==1
 m=m.replace('### 7.1 Latest close-out |','### Preserved previous stage close-out |',1)
 m=m.replace(marker+'\n',marker+'\n\n'+f'### 7.1 Latest close-out | {session} / {restart}\n\nManifest v{version} Review; context v{cv}; 12 October 2026, Pacific/Auckland.\n\n'+brief+'\n\nChanged files: isolated original-field blueprint package/checks, unique checkpoint/prompt and shared manifest/context/pointer/index. Original sources and prior decision rows preserved. Blueprint Review; acceptance and build separate.\n',1)
 c=c.replace(f'Version: {oldc}.',f'Version: {cv}.',1);c=c.replace('### Read for the current task\n','### Read for the current task\n\n'+route+'\n\n'+f'Checkpoint: `{checkpoint}`. Full prompt: `{prompt}`. Read the blueprint review, conditions, evidence/output requirements and background index/checks. Original-field planning is complete for Review. Brad review is the one next action; older complete-mapping/IN PROGRESS statements below are historical. D128 unchanged; no build/master/client/release authority.\n',1)
 pointer=f'# Next session\n\nUpdated: 12 October 2026, Pacific/Auckland. {session} / {restart}. Manifest v{version}; context v{cv}.\n\n'+brief+'\n\nResume Clarity Engine from 00_Governance/NEXT_SESSION.md.\n\n## Preserved prior stage pointers\n\nOriginal-field mapping is complete for Review. Older mapping-in-progress instructions below are historical. The current next action is Brad review of the completed blueprint. Existing independent document/BOOST/master/client/action/release gates retain their scope.\n\n'+texts[paths[1]]
 index=texts[paths[2]]+f'''\n\n## {session} / {restart} | 12 October 2026 | Original field blueprint

- Manifest v{version} Review; context v{cv}; {decision}; task {task} REVIEW; acceptance NOT CONFIRMED.
- Checkpoint: `{checkpoint}`.
- Full prompt: `{prompt}`.
- Review: `{rel}/REVIEW.md`.
- Next task: Brad reviews the completed blueprint and records acceptance or corrections; no dependent build.
- Snippet: Resume Clarity Engine from 00_Governance/NEXT_SESSION.md. Review the original-field blueprint, combined conditions and evidence requirements, preserving meanings and authority limits.
'''
 proposed={paths[0]:m,paths[1]:pointer,paths[2]:index,paths[3]:c}
 assert time.monotonic()-start<110
 for p,s in proposed.items():
  assert (root/p).read_bytes()==before[p],('Concurrent governance change',p)
  (root/p).write_text(s);assert (root/p).read_text()==s
  log['writes'].append(dict(path=p,beforeSha256=sha(before[p]),afterSha256=sha(s.encode()),readback=True))
 for p in [checkpoint,prompt]:assert all(p in proposed[x] for x in paths),('Missing route',p)
 assert all(sha((root/p).read_bytes())==h for p,h in protected.items())
 log.update(status='PASS',manifestVersion=version,contextVersion=cv,decision=decision,protectedFiles=len(protected),originalDecisionRowsUnchanged=True,checkpoint=checkpoint,prompt=prompt,nextTask='Brad reviews CE-DISCOVERY-BLUEPRINT-117 and records acceptance or corrections',taskStatus='REVIEW',newApproval=False,noBuild=True)
except BaseException as e:
 log.update(status='FAILED OR INTERRUPTED',error=str(e));raise
finally:
 (area/'governance/LOCK_AND_READBACK.json').write_text(json.dumps(log,indent=2)+'\n')
 if lock.exists() and json.loads(lock.read_text()).get('owner')==owner:lock.unlink()
print(json.dumps({k:log[k] for k in ['status','manifestVersion','contextVersion','decision','protectedFiles','nextTask']},indent=2))
