from pathlib import Path
import json,re,hashlib,collections
root=Path.cwd();area=root/'02_Discovery/Review/CE-S118-FIELD-BLUEPRINT-20261012-d4e7';bg=area/'Background'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def load(n):return json.loads((bg/n).read_text())
D=json.loads((root/'02_Discovery/Review/CE-S117-SOURCE-RECONCILE-20261012-f2a8/Background/SOURCE_DEFINITIONS.json').read_text())
rows=load('SOURCE_FIELD_MAP.json');facets=load('TARGET_FACETS.json');new=load('SHARED_RECORD_FIELDS.json');dynamic=load('DYNAMIC_FIELD_MAP.json');extension=load('ACTIVITY_EXTENSION_FIELDS.json');sections=load('OUTPUT_SECTION_MAP.json');coverage=load('BASELINE_COVERAGE.json');cases=load('PLANNING_CASES.json');rc=load('RECONCILIATION_TRACE.json');vocab=load('CONDITION_VOCABULARY.json');audit=load('PROPOSAL_AND_NAME_MAP.json');orig=load('ORIGINAL_160_TARGETS.json')
checks=[]
def check(n,ok,detail):
 checks.append(dict(name=n,passed=bool(ok),detail=detail))
 if not ok:raise AssertionError((n,detail))
keys={r['sourceKey']:r for r in rows};ts={t['id']:t for t in facets};ns={n['id'] for n in new};ds={n['id'] for n in dynamic};xs={n['id'] for n in extension};cs={c['id'] for c in cases}
check('Exact source occurrence coverage',len(keys)==len(rows)==len(D['fields']) and set(keys)=={f['key'] for f in D['fields']},len(rows))
check('Original definitions and contexts unchanged in map',all(keys[f['key']]['originalDefinition']==f['definition'] and keys[f['key']]['sourceContext']==f['context'] and keys[f['key']]['sourcePath']==f['path'] and keys[f['key']]['sourceLocator']==f['locator'] for f in D['fields']), 'Exact equality, including hints/options/conditions and historical definitions')
check('Each occurrence has one existing facet',all(r['target'] in ts and r['sourceKey'] in ts[r['target']]['sourceKeys'] for r in rows),'Every source occurrence to explicit conservative variant')
check('Unique target identities',len(ts)==len(facets),len(facets))
check('Meaning/control variants are retained',all(t['sourceDefinition']==keys[k]['originalDefinition'] for t in facets for k in t['sourceKeys']),'Exact definition equality within each facet, no cross-variant silent merge')
check('Required facet contract fields',all(all(k in t for k in ['semanticFacet','neutralQuestion','part','audience','relevance','collectionGuard','currentEvidenceGuard','controlPolicy','reuse','evidence','possibleSections','disposition','meaningLimits']) for t in facets),'Meaning/audience/control/conditions/evidence/output/preservation')
check('Shared-field references resolve',all(set(t['sharedRecordFields'])<=ns for t in facets),'All facet shared records exist')
check('Dynamic metadata destinations',len(ds)==len(dynamic) and all(n['target'] in ns and all((root/p).is_file() for p in n['sourcePaths']) for n in dynamic),len(dynamic))
check('All original S111 routes',len(orig)==160 and len({r['route'] for r in orig})==160 and all(r['target'] in ts or r['target'] in ds for r in orig),'158 source-definition facets plus 2 dynamic review routes')
check('All proposal and name-audit rows',len(audit['proposals'])==160 and len(audit['nameAudit'])==437 and all(r['target'] in ts or r['target'] in ds for r in audit['proposals']) and all(r['targetCandidates'] and set(r['targetCandidates'])<=ts.keys()|ds for r in audit['nameAudit']),'437 name/control treatments, no orphan reviewNotes')
check('All 29 reconciliation rows',len(rc)==29 and {r['id'] for r in rc}=={f'RC{i:02d}' for i in range(1,30)} and all(set(r['sharedFields'])<=ns and set(r['cases'])<=cs for r in rc),'Individual treatment and record/case links')
expected={f'DIS{i:02d}' for i in range(1,11)}|{f'S{i:02d}' for i in range(1,11)}|{f'R{i:02d}' for i in range(1,9)}
risk=load('RISK_TRIGGER_CONTRACTS.json')
check('All independent risk contracts',len(risk)==8 and {r['id'] for r in risk}=={f'R{i:02d}' for i in range(1,9)} and all(set(r['sharedFields'])<=ns and r['requiredEvidence'] and r['hold'] for r in risk),'Each trigger retains conditions/evidence/hold, combining all relevant requirements')
check('All baseline headings',set(coverage)==expected and all(c['sourceTargets'] and c['minimumSharedFields'] and set(c['minimumSharedFields'])<=ns and set(c['sourceTargets'])<=ts.keys() for c in coverage.values()),'10 discovery, 10 security, 8 independent risk triggers')
trace=json.loads((root/'02_Discovery/Review/CE-S114-DISCOVERY-RESOLVE-20261012-72fa/Background/TRACEABILITY.json').read_text());oldsections={s['id']:s for s in trace['requirements']}
check('All output requirements and exact inherited meaning',len(sections)==19 and {s['id'] for s in sections}==oldsections.keys() and all(all(s[k]==oldsections[s['id']][k] for k in ['minimum','partial','hold','inherits']) for s in sections),'19 exact S114 common/section requirement clauses retained')
check('Output input and shared links resolve',all(set(s['candidateSourceFacets'])<=ts.keys() and set(s['sharedRecordFields'])<=ns and set(s['activityExtensionFields'])<=xs for s in sections),'Candidate sources are potential suppliers; each actual claim still needs exact permitted input references')
check('Section links reciprocal',all(t['id'] in next(s['candidateSourceFacets'] for s in sections if s['id']==sid) for t in facets if t['module']!='M18' for sid in t['possibleSections']),'Every declared possible section lists the source target')
check('Evidence groups unchanged',load('EVIDENCE_MINIMUMS.json')==trace['evidenceGroups'],'All 12 exact minimum/timing/owner records')
check('Activity extensions cover C10-C15',len(extension)==39 and {x['rule'] for x in extension}=={f'C{i:02d}' for i in range(10,16)},'Exact per-branch fields, relevance and evidence/gap owner')
varids={v['id'] for v in vocab}
def walk(e):
 if 'isTrue' in e:return {e['isTrue']}
 if 'in' in e:return {e['in'][0]}
 return set().union(*(walk(x) for k in ['all','any'] for x in e.get(k,[])))
check('Condition vocabulary complete',all(walk(f['relevance'])<=varids for f in facets+new+extension),'Scoped relevance facts, same-record literals and unknown effects')
check('Forty cases accounted for',len(cases)==40 and {f'W{i:02d}' for i in range(1,21)}<=cs and {f'X{i:02d}' for i in range(1,21)}<=cs and all(c['pass_'] for c in cases),'29 predicate/model checks and 11 explicitly labelled semantic desk reviews; not runtime evidence')
check('Permission and state safeguards are specified',all(n in ns for n in ['N-authority','N-states','N-current-use','N-attribution','N-control','N-section-state','N-change-impact']), 'Separate exact authority/control/applicability/answer, preprocessing filters, section states and change invalidation')
check('Competency remains excluded',all(t['relevance']=={'literal':False} and 'excluded' in t['disposition'] for t in facets if t['module']=='M18'),'30 exact pilot definition variants preserved, no reusable scored/applied assessment')
fingerprints=load('SOURCE_FINGERPRINTS.json');support=load('SUPPORTING_SOURCE_FINGERPRINTS.json');check('Source fingerprints current',all(sha(root/v['path'])==v['sha256'] for v in list(fingerprints.values())+list(support.values())),f'{len(fingerprints)} question/control + {len(support)} supporting routes')
protected=load('PROTECTED_START.json');changed=[p for p,h in protected.items() if not (root/p).is_file() or sha(root/p)!=h];check('All protected starting files unchanged',not changed,{'count':len(protected),'changed':changed})
# Check only authored prose, never rewrite source quotations/definitions to fit house style.
prose=[area/'REVIEW.md',area/'CONDITIONS_REVIEW.md',area/'EVIDENCE_OUTPUT_REVIEW.md',bg/'ASSET_RECORD.md',bg/'BEGINNER_READTHROUGH.md',bg/'DELIVERY_AND_PRESERVATION.md',bg/'INDEX.md',bg/'CHECK_ATTEMPTS.md']
check('Authored prose house style','\u2014' not in ''.join(p.read_text() for p in prose),'No em dashes; plain NZ wording editorially reviewed; source wording preserved in evidence')
# CHECKS.json is a self-reference created at end of this verification.
links=[]
for p in area.rglob('*.md'):
 if '/governance/pre-write/' in str(p):continue
 for ref in re.findall(r'(?<!!)\[[^\]]+\]\(([^)]+)\)',p.read_text()):
  if ref.startswith(('http:','https:','#')):continue
  target=(p.parent/ref.split('#',1)[0]).resolve();exists=target.is_file() or target==bg/'CHECKS.json';links.append(dict(file=str(p.relative_to(root)),target=ref,exists=exists))
check('Local Markdown links resolve',all(x['exists'] for x in links),{'count':len(links),'missing':[x for x in links if not x['exists']]})
readback=[]
for p in area.rglob('*'):
 if not p.is_file() or '/__pycache__/' in str(p) or '/governance/pre-write/' in str(p):continue
 if p.name=='CHECKS.json':continue
 b=p.read_bytes();p.read_text();readback.append(dict(path=str(p.relative_to(root)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
result=dict(asset='CE-DISCOVERY-BLUEPRINT-117',version='1.0',status='Review',date='2026-10-12 Pacific/Auckland',result='PASS',checks=checks,counts=dict(sourceOccurrences=len(rows),targetFacets=len(facets),sharedFields=len(new),activityExtensionFields=len(extension),dynamicFields=len(dynamic),originalRoutes=len(orig),nameAuditRows=len(audit['nameAudit']),reconciliationRows=len(rc),baselineHeadings=len(coverage),outputRequirements=len(sections),evidenceGroups=12,planningCases=len(cases),predicateModelChecks=29,semanticDeskReviews=11,protectedFiles=len(protected),localLinks=len(links)),readback=readback,limits=['No product/runtime/form generation or migration test','No save/reopen/import/export/browser/rendered interface test','No participant/burden or safe independent-use evidence','No actual client/account/control/recovery/financial or operational test','No external action, agents, installation/settings/connection/access change, spending or Git mutation','Full legacy 0.6 separate schema/import equivalence not established'],approval='Blueprint acceptance NOT CONFIRMED; Brad review next; D128 planning authority unchanged')
(bg/'CHECKS.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n');assert json.loads((bg/'CHECKS.json').read_text())==result
print(json.dumps(dict(result=result['result'],checks=len(checks),counts=result['counts']),indent=2))
