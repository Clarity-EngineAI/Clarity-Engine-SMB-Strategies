from pathlib import Path
import json,hashlib,re
AREA=Path(__file__).resolve().parents[1]
ROOT=AREA.parents[2]
SOURCE=ROOT/'02_Discovery/Review/CE-S118-FIELD-BLUEPRINT-20261012-d4e7/Background'
shared=['00_Governance/PROJECT_MANIFEST.md','00_Governance/NEXT_SESSION.md','00_Governance/NEXT_SESSION_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md']
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda p:json.loads(p.read_text())
checks=[]
def check(name,condition,detail):
    checks.append(dict(check=name,pass_=bool(condition),detail=detail))
    assert condition,(name,detail)
records=load(AREA/'Background/QUESTION_ASSESSMENT.json')
facets=load(SOURCE/'TARGET_FACETS.json');fi={x['id']:x for x in facets}
sources=load(SOURCE/'SOURCE_FIELD_MAP.json')
check('722 exact facet IDs',len(records)==722 and {r['id'] for r in records}==set(fi),'No unassessed or extra original variant.')
check('2447 source occurrences',sum(len(r['sourceKeys']) for r in records)==2447 and {k for r in records for k in r['sourceKeys']}=={s['sourceKey'] for s in sources},'Every registered original occurrence has an assessment.')
check('Original definitions and conditions retained',all(r['originalDefinition']==fi[r['id']]['sourceDefinition'] and r['existingRelevance']==fi[r['id']]['relevance'] and r['originalControlPolicy']==fi[r['id']]['controlPolicy'] and r['meaningLimits']==fi[r['id']]['meaningLimits'] and r['sourceDisposition']==fi[r['id']]['disposition'] for r in records),'Editorial guidance does not replace controls, literal values or exclusion treatment.')
check('Explicit purpose and example decision for every facet',all(r['question'] and r['purpose'] and r['exampleDecision'] and r['treatmentId'] for r in records),'No unmatched-question fallback. Full explicit editorial treatment source is retained.')
for name,n,source_name in [('SHARED_RECORD_ASSESSMENT.json',32,'SHARED_RECORD_FIELDS.json'),('ACTIVITY_EXTENSION_ASSESSMENT.json',39,'ACTIVITY_EXTENSION_FIELDS.json'),('DYNAMIC_RECORD_ASSESSMENT.json',64,'DYNAMIC_FIELD_MAP.json')]:
    rs=load(AREA/'Background'/name); ss=load(SOURCE/source_name); si={r['id']:r for r in ss}
    check(name+' coverage and exact contracts',len(rs)==n and {r['id'] for r in rs}==set(si) and all(r['sourceContract']==si[r['id']] for r in rs),'All original contract contents/conditions retained with individual treatment.')
extensions=load(AREA/'Background/ACTIVITY_EXTENSION_ASSESSMENT.json')
check('39 specific extension questions',len({r['question'] for r in extensions})==39,'Six repeated umbrella prompts replaced by 39 meaning-specific proposals, conditional and reuse-aware.')
wording=(AREA/'QUESTION_WORDING.md').read_text()
check('Parked competency stays excluded',sum(not r['eligibleForQuestionCopy'] for r in records)==30 and all(r['existingRelevance']=={'literal':False} for r in records if not r['eligibleForQuestionCopy']) and 'How much help would you need to write a clear request to AI?' not in wording and 'practice enquiry shown here' not in wording,'All 30 preservation-only variants assessed in background, no administration or restart.')
check('No model answers for decisions or practice',all(r['example'] is None for r in records if r['sourceId'] in ['notesPermission','recordPermission','permissionPerson','permissionDate','practicePrompt','practiceCheck','practicePrivacy','CE-PERM-NOTES','CE-PERM-RECORD','CE-MAT-01-USE','CE-MAT-02-USE','CE-MAT-03-USE','CE-MAT-04-USE','CE-MAT-05-USE','CE-MAT-06-USE']), 'Permission, event dates, identity and practice responses remain empty.')
check('No model observation in actual-result fields',all(r['example'] is None for r in records if any(c['namespace'] in ['linked.checks','linked.versions'] for c in r['originalContexts']) and r['sourceId'] in ['when','setting','observations','received','reviewDate','reviewer','permission','reviewAuthority']), 'No sample passed control, review result or receipt.')
cases=load(AREA/'Background/CASE_ASSESSMENT.json')
check('40 source cases and 15 editorial cases',len(cases)==55 and len({r['id'] for r in cases})==55 and sum('sourceCase' in r for r in cases)==40,'Desk judgements; no runtime/model rerun or participant results claimed.')
fp=load(AREA/'Background/SOURCE_READBACK.json')
check('32 current registered identities',len(fp)==32 and all(r['match'] and sha((ROOT/r['path']).read_bytes())==r['expected'] for r in fp),'Hash identity against blueprint; not independent truth or control effectiveness.')
protected=load(AREA/'Background/PROTECTED_START.json')
drift=[p for p,h in protected.items() if p not in shared and (not (ROOT/p).is_file() or sha((ROOT/p).read_bytes())!=h)]
check('Existing scoped files preserved',not drift,dict(protectedStartingFiles=len(protected),intentionalGovernanceExceptions=shared,unexpectedChanges=drift))
broken=[];links=0
for p in AREA.rglob('*.md'):
    if 'pre-write' in p.parts:continue
    for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)',p.read_text()):
        if '://' in target or target.startswith('#'):continue
        target=target.split('#',1)[0]
        if not target:continue
        links+=1
        if not (p.parent/target).resolve().exists():broken.append(dict(file=str(p.relative_to(ROOT)),target=target))
check('Saved local links',not broken,dict(linksChecked=links,broken=broken))
check('NZ copy and no em dashes',all('\u2014' not in r['question']+r['purpose']+(r['example'] or '') for r in records),'Original exact evidence may retain source punctuation; proposed reader copy follows project style.')
output_paths=[p for p in AREA.rglob('*') if p.is_file() and 'pre-write' not in p.parts and p.name not in ['CHECKS.json','PROTECTED_START.json'] and '__pycache__' not in p.parts and p.name!='LOCK_AND_READBACK.json']
readback={str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in output_paths}
out=dict(result='PASS',date='2026-10-12 Pacific/Auckland',checks=checks,checkCount=len(checks),outputReadback=readback,
    limits=['Editorial judgement and structural coverage only; no participant/comprehension/burden trial.','No rendered interface or live form/runtime/save/reopen/import/export/migration test.','No actual client/account/control/recovery/financial/operational evidence.','Source hashes and scoped preservation do not prove semantic equivalence, all-workspace coverage or backup.','Existing source model results are historical; current fifty-five case entries are desk assessments.'])
(AREA/'Background/CHECKS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(result=out['result'],checks=len(checks),readbackFiles=len(readback),localLinks=links,protectedStartingFiles=len(protected),unexpectedChanges=len(drift)),indent=2))
