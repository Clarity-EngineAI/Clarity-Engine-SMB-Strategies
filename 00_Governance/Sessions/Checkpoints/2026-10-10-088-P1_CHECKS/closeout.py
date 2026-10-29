from pathlib import Path
import re,json,hashlib,shutil
root=Path.cwd()
out=Path('00_Governance/Sessions/Checkpoints/2026-10-10-088-P1_CHECKS')
main='04_Memory_and_Knowledge/Review/CE-005-PACK-PROC/CE-PACK_SOURCE_AND_PLACEMENT.md'
evidence='04_Memory_and_Knowledge/Review/CE-005-PACK-PROC/CE-PACK_EVIDENCE_RECORD.md'
checkpoint='00_Governance/Sessions/Checkpoints/2026-10-10-088_P1_SOURCE_AND_PLACEMENT.md'
prompt='00_Governance/Sessions/Prompts/2026-10-10-088_CE-R088-P1.md'
shared=['00_Governance/PROJECT_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md','00_Governance/NEXT_SESSION_MANIFEST.md','00_Governance/NEXT_SESSION.md']
before={f:Path(f).read_bytes() for f in shared}
for f in shared:
 p=out/'pre-closeout'/f;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(before[f])
m=before[shared[0]].decode();c=before[shared[1]].decode();old_pointer=before[shared[3]].decode()
old_version=re.search(r'\*\*Version:\*\* (\d+)\.(\d+) REVIEW',m)
assert old_version
version=f'{old_version[1]}.{int(old_version[2])+1}'
cv=re.search(r'Version: (\d+)\.(\d+)\.',c); assert cv
context_version=f'{cv[1]}.{int(cv[2])+1}'
prior_header=re.search(r'^### 7\.1 Latest close-out \| (.+)$',m,re.M);assert prior_header
prior=prior_header[1]
a=m.index(prior_header[0]); tail=m[a:]; end=tail.find('\n### ',1)
prior_close=tail[:end] if end!=-1 else tail
prior_paths=re.findall(r'`([^`]+(?:\.md|\.json))`',prior_close)
prior_paths=[p[3:] if p.startswith('../') else '00_Governance/'+p if p.startswith('Sessions/') else p for p in prior_paths]
prior_paths=[p for p in prior_paths if Path(p).exists()]
model='Recommended next-session model: gpt-6.1-sol.\nReasoning level: medium.\nReason: Review the bounded P1 wording and its evidence gaps before account-procedure drafting.\nExact name/level supported by current tool metadata; recommendation only, no model switch.'
summary=f'''**Completed, CE-S088-P1:** Drafted source/placement rules and a linked capability evidence record under D95. Assets CE-PACK-SOURCE-001 and CE-PACK-EVIDENCE-001 v0.1 Review: `../{main}` and `../{evidence}`. Separate business reports, official product expectations, authority and actual observations; originals/copies, conflicts, memory limits, source destinations, case references and all ten workbook steps covered. Reader-facing status/provenance labels moved to background in line with Brad's newer copy direction in the separate chat.

**Current/next:** CE-005-PACK-PROC-001 / P1 is REVIEW. One next task: Brad reviews/amends both v0.1 assets. New wording approval STATUS: NOT CONFIRMED; P2-P7 do not start automatically. C01-C08 accepted under D95; no repeat specification approval. General CE-006+ remain Backlog with unchanged dependencies.

**Blockers/limits:** Garden account unverified; library provider/account unselected. Actual controls remain Waiting/not verified; no account observation, product placement, settings/memory action, participant/recovery/security-control/API trial, real client handling or master release. Automatic API/form route remains separately BLOCKED. No P1 pack/generator/website edits, agents, installation, publication, Git mutation or backup claim.

**Checks/concurrency:** Direct source/prose review; 25 business references checked for presence, three official pages opened, beginner read-through and eight review criteria recorded. Garden input date 9 October distinguished from pack date 10 October. Links, paths, versions and preservation verified in `Sessions/Checkpoints/2026-10-10-088-P1_CHECKS/CLOSEOUT_VERIFICATION.json`. Separate chat performed its own wording clean-up, including prior packs/tool; its changes are recorded separately, not attributed to P1. Shared close-out merged from the latest files with byte guards and pre-closeout snapshots.

**Separate chat preserved:** {prior}. Its latest record and decision remain under the preserved concurrent close-out below. No scope/brand/live approval is inferred by P1. Prior pointer preserved in `Sessions/Checkpoints/2026-10-10-088-P1_CHECKS/pre-closeout/00_Governance/NEXT_SESSION.md`; its specific next action belongs to that chat.

'''
a=m.index('### 2.1 Current task and approval briefing');b=m.index('### 2.2',a)
m=m[:a]+'### 2.1 Current task and approval briefing\n\n'+summary+m[b:]
m=m.replace(old_version[0],f'**Version:** {version} REVIEW',1)
m=re.sub(r'^\*\*Status:\*\*.*$', '**Status:** REVIEW - P1 source/placement and capability evidence candidate complete; Brad wording review next. Actual controls unverified; API BLOCKED; concurrent copy/website records preserved',m,count=1,flags=re.M)
a=m.index('Read the header, this routing section');b=m.index('## 1. Purpose',a)
m=m[:a]+f'''Read header/2.1, D89-D95, CE-005-PACK-PROC-001, Q17 and 7.1, then the two P1 files: `../{main}` and `../{evidence}`. One next task: Brad reviews/amends P1 v0.1. C01-C08 remain accepted; P2-P7 wait. General CE-006+ and their dependencies are unchanged. Use the preserved concurrent close-out for the separate chat's newest copy/website decision and next action. Recheck relevant approvals before action. `NEXT_SESSION.md` and `../04_Memory_and_Knowledge/PROJECT_CONTEXT.md` route to detail; earlier prompts do not override current decisions.

'''+m[b:]
lines=m.splitlines()
for i,line in enumerate(lines):
 if line.startswith('| CE-005-PACK-PROC-001 |'):
  lines[i]=f'| CE-005-PACK-PROC-001 | P1 source/placement `../{main}` and linked evidence record; both v0.1 Review | REVIEW | D95 bounded drafting complete, CE-S088-P1. One next task: Brad reviews/amends exact P1 wording. No repeat C01-C08 approval. P2 waits; general CE-006+ remain Backlog. Actual controls not verified; no master/client-use approval. |'
 if line.startswith('| CE-005-PACK-001 |'):
  lines[i]='| CE-005-PACK-001 | Local tool `08_Workflows_and_Prompts/Discovery_Pack_Tool/`; bounded P1 source/placement candidate v0.1 Review | BLOCKED | Automatic API/form stage separately gated. D95 C01-C08 accepted; P1 drafting complete, wording review next under its own row. Separate copy clean-up has its own evidence. No real use/master adoption or API authority inferred. |'
 if line.startswith('| Q17 |'):
  lines[i]='| Q17 | Discovery-pack setup content and separate automatic-generation route | Brad | CE-S088-P1: source/placement and capability evidence files v0.1 Review; Brad reviews/amends wording next. D95/C01-C08 accepted. P2-P7 wait; general CE-006+ dependencies unchanged. Garden unverified/library unselected. API connection/model/spend and named processing confirmation remain separate gates. No real use/master adoption. |'
m='\n'.join(lines)+'\n'
m=m.replace(prior_header[0], '### Preserved concurrent close-out | '+prior,1)
close=f'''### 7.1 Latest close-out | CE-S088-P1 / CE-R088-P1

**Date/outcome:** 10 October 2026. P1 drafting/check complete; source rules and linked evidence record v0.1 Review.
**Completed/current/blocked/next:** P1 REVIEW; one next task Brad wording review. P2 waits. Account observations not verified; automatic API stage BLOCKED; master chain unchanged.
**Changed files/statuses:** `../{main}` and `../{evidence}` v0.1 Review (status in background); task checks/snapshots; checkpoint/prompt; manifest v{version}/context v{context_version}; index/pointer. Prior packs/tool wording changes belong to the concurrent chat, not P1.
**Checks:** 25 source references; three current official source pages; ten-step map; eight content criteria; beginner read-through; saved readback, local links, routes, versions, unchanged master task/dependency rows and pre-closeout preservation.
**Limits:** No actual account/product/participant/restore/security-control/API/visual/print trial. Oversized initial reads clipped; required sections recovered by narrower reads. No inaccessible required source remains. No agents, external action or Git mutation.
**Checkpoint:** `Sessions/Checkpoints/2026-10-10-088_P1_SOURCE_AND_PLACEMENT.md`.
**Full prompt:** `Sessions/Prompts/2026-10-10-088_CE-R088-P1.md`.
**Verification:** `Sessions/Checkpoints/2026-10-10-088-P1_CHECKS/CLOSEOUT_VERIFICATION.json`.
{model}

'''
m=m.replace('## 7. Session close-out and audit pointers\n\n','## 7. Session close-out and audit pointers\n\n'+close,1)
c=c.replace(cv[0],f'Version: {context_version}.',1)
a=c.index('### Read for the current task');b=c.index('### Historical files',a)
c=c[:a]+f'''### Read for the current task

CE-S088-P1: source and placement candidate complete under D95, two assets v0.1 Review. Read manifest header/2.1/D89-D95/CE-005-PACK-PROC-001/Q17/7.1; `{main}` and `{evidence}`. The guide holds reader actions; background holds status, authority, source references, product expectations and Waiting actual-control records. One next task: Brad reviews/amends both files. P2-P7 do not start automatically. C01-C08 accepted; no repeat specification approval. General CE-006+ remain Backlog with unchanged dependencies.

Garden account unverified; library provider/account unselected. No actual observation, applied setting, placement, participant/recovery/security-control/API trial or real-use approval. Automatic API/form stage remains BLOCKED separately. P6 waits for reviewed procedure/pack content. Final templates retain document-style/module gates.

Scope/dependencies: `02_Discovery/Internal/CE-005_PACK_SETUP_SCOPE_AND_DEPENDENCIES.md`. Original accepted specification: `02_Discovery/Internal/CE-005_PACK_SETUP_CONTENT_REVIEW.md`; historical pending agreement superseded by D95. Full prompt `{prompt}`; checkpoint `{checkpoint}`; verification `{out}/CLOSEOUT_VERIFICATION.json`.

Separate chat's latest close-out preserved: {prior}. See the manifest's preserved concurrent close-out and `{out}/pre-closeout/00_Governance/NEXT_SESSION.md` for exact latest paths and its next action. Reader-facing label clean-up does not change factual provenance, approvals or actual observations, which stay in background. Satoshi/Instrument choices remain settled; P1 does not decide or implement website scope. No automatic continuation between chats.

'''+c[b:]
index=before[shared[2]].decode()+f'\n| CE-R088-P1 / CE-S088-P1 | 2026-10-10 | P1 source/placement and capability evidence candidate complete; Brad wording review next. Four evidence records separate; P2 waits; concurrent copy/website records preserved | `{prompt}` | `{checkpoint}` | Resume Clarity Engine from 00_Governance/NEXT_SESSION.md. |\n'
prior_links='\n'.join('- `'+p+'`' for p in prior_paths)
next_session=f'''# Next session

Updated: 10 October 2026, Pacific/Auckland. Latest: CE-R088-P1 / CE-S088-P1. Manifest v{version}; context v{context_version}.

**Completed:** P1 source/placement guide and linked capability evidence record v0.1 Review. Business evidence, product procedures, authority and actual controls kept separate. Original/copy rules, minimum inputs, conflicts, memory limits, destinations and ten-step evidence map included. Tracking/provenance sits in background, following Brad's newer copy direction.
**One next task:** Brad reviews/amends both P1 files. New wording approval NOT CONFIRMED. P2-P7 wait; no repeat C01-C08 approval. General CE-006+ remain Backlog with unchanged dependencies.
- Guide: {main}.
- Background/status/evidence: {evidence}.
- Full prompt: {prompt}.
- Checkpoint: {checkpoint}.
- Verification: {out}/CLOSEOUT_VERIFICATION.json.

**Read:** AGENTS; manifest header/2.1/D89-D95/CE-005-PACK-PROC-001/Q17/7.1; context startup; the two P1 files. Use source/dependency plan and accepted specification for detailed scope.

**Limits:** Garden account unverified; library provider/account unselected. Actual observations Waiting/not verified. No account placement/settings, real client action, operational/participant/recovery/security-control/API trial or master release. API/form route remains BLOCKED separately. Final templates, generator revision and other master gates retained. No agents, installation, publication, Git mutation or backup claim.

**Separate chat preserved:** {prior}. Its latest specific next action and evidence remain in the preserved concurrent manifest close-out and prior pointer snapshot `{out}/pre-closeout/00_Governance/NEXT_SESSION.md`. Do not reopen settled font choices or infer scope/brand/live approval from wording clean-up. Latest related paths:
{prior_links}

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
cp=f'''# Clarity Engine P1 source and placement checkpoint

CE-S088-P1 / CE-R088-P1 | 10 October 2026, Pacific/Auckland
Manifest v{version}; context v{context_version}. Task CE-005-PACK-PROC-001 REVIEW.

## Outcome and authority

P1 complete under D95. Saved `{main}` and `{evidence}` as v0.1 Review candidates. The current request resumes P1 and explicitly separates business evidence, product procedures, authority and observed controls; exact request saved in `{out}/REQUEST.txt`. No new approval is inferred. One next task: Brad reviews/amends these two files. P2 waits; C01-C08 remain accepted; no master dependency changed.

## Content and evidence

Guide begins with business/people/tools/protected information, reuses answers, then covers source choice, originals/copies, minimum permitted inputs, destinations, conflicts, memory limits and facilitator ask/check/write/follow-up actions. Background keeps four evidence registers, exact capability fields, six business entries, three official sources, four authority entries, four Waiting observation entries and all ten workbook steps. No account control is prefilled as checked.

Read approved architecture sections 4-6, security S01-S10/stop/capability rules, accepted C01-C08/ten-step content specification, scope/dependencies/P1 plan, exact fictional selected input references and pack summaries, current generator contract. Official HTML sources for custom instructions, projects and memories opened on 10 October. They support narrow placement expectations only. Existing generator still accepts four entry kinds and discovery source IDs; it cannot enforce the proposed four-record distinction. No P1 generator change.

## Checks and limits

25 cited business references present in the saved inputs. Garden interview date is 9 October; library 10 October; packs produced 10 October. All selected information is fictional input, never actual client fact or permission. Content review checked clarity, reuse, maintenance, evidence, privacy, human control, minimum access and intended use. Beginner read-through is not a participant trial. Source/link/path/version/master-row and preservation results: `{out}/CLOSEOUT_VERIFICATION.json`; detailed checks beside it.

No account inspected or changed, provider selected, product step executed, practice extract assembled, pack/generator/website edited by P1, visual/print/participant/restore/security-control/API trial, agents, framework/installations, external action, publication, Git mutation or backup claim. Broad initial reads were clipped; required sections recovered by narrower reads. Required local sources accessible.

## Concurrent work and copy direction

Separate chat `Review bounded scope` was active and then undertook Brad's wider reader-facing label clean-up. Exact human direction was checked read-only: remove test/fictional/not-approved labels from material, keeping necessary tracking in filenames or background. P1 applied this to its new guide; background retains factual provenance, asset status and gates. No messages sent to the other chat. Its prior pack/tool edits are separately authorised work, not P1 implementation or P6. Baseline changes and pre-closeout snapshots retain the distinction. Latest separate record {prior} preserved. Guarded shared updates use latest bytes, not startup versions. Earlier website/scope/copy decisions and routes retained without promoting approval.

## Continuation

Review exact P1 wording and evidence gaps. Garden actual capability/controls remain unverified; library provider/account unselected. These permit honest fictional drafting, not live placement/use. P2-P7 wait for their review/dependencies; general CE-006+ remain Backlog. Automatic API generation is separately BLOCKED. Master adoption and release retain module/acceptance gates.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
pr=f'''# Clarity Engine P1 review resume prompt

CE-R088-P1 / CE-S088-P1 | 10 October 2026, Pacific/Auckland

## Manifest version and task status

Manifest v{version} Review; context v{context_version}. CE-005-PACK-PROC-001 / P1 REVIEW. Two new assets v0.1 Review; new wording approval STATUS: NOT CONFIRMED. D95/C01-C08 accepted, no repeat approval. General CE-006+ Backlog with unchanged dependencies; API/form route BLOCKED separately.

## Objective

Review or amend exact P1 source/placement wording and linked evidence record. Keep business evidence, product procedures, authority and observations separate. Do not automatically start P2.

## Sources

Read AGENTS; NEXT_SESSION; manifest header/2.1/D89-D95/CE-005-PACK-PROC-001/Q17/7.1; context startup. Read `{main}` and `{evidence}` in full. Scope `{ '02_Discovery/Internal/CE-005_PACK_SETUP_SCOPE_AND_DEPENDENCIES.md' }`; accepted specification `02_Discovery/Internal/CE-005_PACK_SETUP_CONTENT_REVIEW.md`. Use linked CE-003/CE-004 sections, exact case inputs and official references only as needed. Checkpoint `{checkpoint}`; checks `{out}/CLOSEOUT_VERIFICATION.json`. Separate chat's {prior} routes preserved in manifest and pre-closeout pointer snapshot.

## Approvals

D95 authorises bounded drafting; current request resumes P1 and confirms evidence separation. No approval of new wording, general master modules, real client processing, account placement/change, provider selection, API connection/model/spend or release. Brad's newer copy direction removes status/example labels from reader-facing material; maintain accurate provenance/authority/observations in background. Read current records before asking for any decision already settled.

## Questions and blockers

P1 wording decision pending. Garden account/control observations unverified; library provider/account unselected. No live-account facts can be inferred from these fictional records or public documentation. Applicable style/module and operational gates remain; D87/BOOST and D52 competency limits preserved. Separate website/copy next action stays with its own chat.

## Constraints

One main task: P1 review. Preserve originals and prior versions. No real client/BOOST confidential data, account/settings/memory/membership changes, connections, spending, external communication/action, installation/frameworks/agents/automations, publication or Git mutation. No API key needed for prose review. No P1 pack/tool/website implementation. Recheck active chat/shared files and merge from latest content; do not message another chat without human authority. Keep codes/status/source tracing in background, NZ English and beginner wording.

## Output and location

Review decision or bounded amendment to the two P1 assets above; retain versions and exact approval scope. Keep linked evidence background distinct from reader guide. Save next checkpoint/prompt under unique IDs and update shared handover safely.

## Checks

Review source precedence, input reuse, source/copy permissions, protected information, audiences, conflicts, memory limits, exact product/account distinctions, ownership and stop/help. Check four evidence records cannot substitute for each other; observed fields remain Waiting unless genuine authorised evidence exists. Confirm all ten workbook steps map to P1 or a later waiting stage. Recheck official docs only for changed/current product claims. Saved-file/link/path/version/preservation check; no participant or control trial claim from prose review.

## Next action and approval gate

Brad reviews/amends P1 v0.1 wording and background evidence fields. Record exact version, scope, evidence and date before dependent drafting. P2 is the next drafting stage after required review and prerequisites; it does not start automatically. General master adoption and live changes remain separately gated. P6 waits for reviewed procedures/packs; automatic API route remains separately blocked.

{model}

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
'''
# Preserve current protected files and check exact shared bytes immediately before mutation.
protected={p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in json.loads((out/'BASELINE.json').read_text()) if p not in shared}
(out/'PRE_CLOSEOUT_PROTECTED.json').write_text(json.dumps(protected,indent=2)+'\n')
for f in shared: assert Path(f).read_bytes()==before[f], 'Concurrent edit detected; retry fresh: '+f
for f,s in [(shared[0],m),(shared[1],c),(shared[2],index),(shared[3],next_session),(checkpoint,cp),(prompt,pr)]:
 Path(f).parent.mkdir(parents=True,exist_ok=True);Path(f).write_text(s)
(out/'CLOSEOUT_METADATA.json').write_text(json.dumps({'manifest_version':version,'context_version':context_version,'prior_concurrent_closeout':prior,'prior_paths':prior_paths,'main':main,'evidence':evidence,'checkpoint':checkpoint,'prompt':prompt},indent=2)+'\n')
print(json.dumps({'saved':True,'manifest':version,'context':context_version,'preserved_separate':prior}))
