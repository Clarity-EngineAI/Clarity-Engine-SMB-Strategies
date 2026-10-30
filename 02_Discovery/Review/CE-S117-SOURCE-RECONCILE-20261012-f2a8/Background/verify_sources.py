from pathlib import Path
import hashlib,json,re,collections,os
root=Path(__file__).resolve().parents[4];area=Path(__file__).resolve().parents[1];bg=area/'Background'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def read(name):return json.loads((bg/name).read_text())
d=read('SOURCE_DEFINITIONS.json'); rows=d['fields'];comparisons=read('FIELD_DIFFERENCES.json'); audit=read('ORIGINAL_160_ROUTES.json')
issues=[]
for c,s in d['sources'].items():
 if sha(root/s['path'])!=s['sha256']:issues.append('Source changed: '+c)
for c,s in read('SUPPORTING_SOURCE_HASHES.json').items():
 if sha(root/s['path'])!=s['sha256']:issues.append('Supporting source changed: '+c)
assert len(rows)==2447
assert len({x['key'] for x in rows})==len(rows)
for c,count in [('F',151),('O',102),('T',24),('B108',153),('B112',136),('L112',88)]:
 active=[x for x in rows if x['source']==c and not x['namespace'].startswith(('retired','legacy','older'))]
 assert len(active)==count,(c,len(active));assert len({(x['namespace'],x['id']) for x in active})==count
for c in comparisons:
 beforeChanged=sum(x['kind'] in ['changed','removed-or-moved'] for x in c['differences']);afterChanged=sum(x['kind'] in ['changed','added'] for x in c['differences'])
 assert c['beforeCount']==c['unchanged']+beforeChanged,c
 assert c['afterCount']==c['unchanged']+afterChanged,c
assert len(audit)==160 and len({x['route'] for x in audit})==160
sourceKeys={x['key'] for x in rows}
for x in audit:
 for k in ['originalKey','S112Key']:
  loc=x[k]
  if 'runtime/render/review-extra-fields' in loc:
   code,id=loc.split('::',1)[0],loc.rsplit('/',1)[1];s=(root/d['sources'][code]['path']).read_text()
   assert "id:'"+id+"'" in s
  else:assert loc in sourceKeys,loc
assert dict(collections.Counter(x['preservation'] for x in audit))=={'same-definition':9,'changed-definition':64,'retired-original':87}
assert len(read('OWNER_HISTORY_DIFFERENCES.json'))==53
full=read('FULL_STATIC_LABEL_CHECK.json');assert full['sourceFieldCount']==151 and full['mismatches']==[]
names=read('NAME_CONTROL_COMPARISON.json');assert len(names)==4
for n in names:assert n['staticButtons']['data-unknown']=={'before':True,'after':False},n
semantic=(bg/'MEANING_AND_PERMISSION_REVIEW.md').read_text();assert re.findall(r'^\| (RC\d+) \|',semantic,re.M)==['RC'+str(i).zfill(2) for i in range(1,30)]
protected=read('PROTECTED_START.json');changed=[p for p,h in protected.items() if not (root/p).is_file() or sha(root/p)!=h];issues.extend('Protected changed: '+p for p in changed)
links=[];deferred=[]
for p in area.rglob('*.md'):
 if 'governance/pre-write' in str(p):continue
 text=p.read_text()
 for dest in re.findall(r'(?<!!)\[[^\]]+\]\(([^)]+)\)',text):
  if re.match(r'https?://',dest):continue
  target=dest.split('#',1)[0]
  if not target:continue
  path=(p.parent/target).resolve();links.append({'from':str(p.relative_to(root)),'to':str(path.relative_to(root))})
  if not path.exists():
   if path==bg/'CHECKS.json':deferred.append(str(path))
   else:issues.append('Missing local link: '+str(path))
# Evidence copy readback and stable current fields, no rendering claimed.
result={'status':'PASS' if not issues else 'FAIL','scope':'Source reconciliation and static definitions only; full blueprint IN PROGRESS','questionControlSources':len(d['sources']),'supportingRoutes':len(read('SUPPORTING_SOURCE_HASHES.json')),'definitionOccurrences':len(rows),'pairedComparisons':len(comparisons),'original160':dict(collections.Counter(x['preservation'] for x in audit)),'ownerHistoryDifferences':53,'semanticReconciliations':29,'fullStaticLabels':151,'nameControlChecks':4,'protectedFiles':len(protected),'protectedChanges':changed,'localLinksChecked':len(links),'localLinks':links,'issues':issues,'notPerformed':['complete reusable field map','DIS/S/R field-to-output coverage audit','20 written cases translated to exact fields','runtime/import/save/reopen/generation','rendered interface','participant/burden','actual client/account/handling controls','financial test'],'readbackHashes':{str(p.relative_to(area)):sha(p) for p in sorted(area.rglob('*')) if p.is_file() and p.name not in ['CHECKS.json'] and 'governance' not in p.parts}}
(bg/'CHECKS.json').write_text(json.dumps(result,indent=2)+'\n');assert json.loads((bg/'CHECKS.json').read_text())==result
print(json.dumps({k:v for k,v in result.items() if k not in ['localLinks','readbackHashes','notPerformed']},indent=2))
if issues:raise SystemExit(1)
