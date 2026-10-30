from pathlib import Path
import json,re,collections,hashlib
root=Path.cwd();area=root/'02_Discovery/Review/CE-S117-SOURCE-RECONCILE-20261012-f2a8';bg=area/'Background'
d=json.loads((bg/'SOURCE_DEFINITIONS.json').read_text());r=d['fields'];audit=d['proposalAudit']
def save(name,v): (bg/name).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def active(code):return [x for x in r if x['source']==code and not x['namespace'].startswith(('retired','legacy','older'))]
def key(x):return x['namespace']+'.'+x['id']
def delta(a,b):return {f:{'before':a.get(f),'after':b.get(f)} for f in sorted(a.keys()|b.keys()) if a.get(f)!=b.get(f)}
def compare(code1,code2,scope=None):
 aa={key(x):x for x in active(code1)}; bb={key(x):x for x in active(code2)}
 if scope:aa={k:v for k,v in aa.items() if v['namespace'] in scope};bb={k:v for k,v in bb.items() if v['namespace'] in scope}
 out=[]
 for k in sorted(aa.keys()|bb.keys()):
  a,b=aa.get(k),bb.get(k);diff=delta(a['definition'],b['definition']) if a and b else None
  if a and b and not diff:continue
  out.append({'qualifiedId':k,'kind':'changed' if a and b else 'added' if b else 'removed-or-moved','beforeKey':a['key'] if a else None,'afterKey':b['key'] if b else None,'changes':diff})
 return {'from':code1,'to':code2,'scope':sorted(scope) if scope else 'all active definitions','beforeCount':len(aa),'afterCount':len(bb),'unchanged':len(aa.keys()&bb.keys())-sum(x['kind']=='changed' for x in out),'differences':out}
pairs=[('O','OH',None),('T','TH',None),('O','N106O',None),('T','N106T',None),('B108','N106B',None),('B108','B108H',{x['namespace'] for x in active('B108')}),('B112','B112H',{x['namespace'] for x in active('B112')}),('L112','B112H',{x['namespace'] for x in active('L112')}),('N106P','B108H',{'permission'}),('N106P','B112H',{'permission'}),('B108','B112',None)]
comps=[compare(*p) for p in pairs];save('FIELD_DIFFERENCES.json',comps)
# All original S111 audit routes matched to actual S108 source definitions and S112 preservation destinations.
old={key(x):x for x in active('B108')}; controls={x['id']:x for x in active('B108H') if x['namespace']=='permission'}
controls.update({q['id'].split('.',1)[1]:dict(key='B108H::runtime/render/review-extra-fields/'+q['id'].split('.',1)[1],definition={'id':q['id'].split('.',1)[1],'label':q['label']}) for q in audit if q['id'] in ['control.reviewer','control.reviewNotes']})
newactive=active('B112');newretired=[x for x in r if x['source']=='B112' and x['namespace'].startswith('retired')]
cross=[]
for q in audit:
 route=q['id'];src=controls.get(route.split('.',1)[1]) if route.startswith('control.') else old.get(route)
 assert src,route
 if route.startswith('control.'):
  candidates=[x for x in active('B112H') if x['namespace']=='permission' and x['id']==route.split('.',1)[1]]
  if not candidates: candidates=[dict(key='B112H::runtime/render/review-extra-fields/'+route.split('.',1)[1],definition=src['definition'])]
 else:
  candidates=[x for x in newactive if key(x)==route]
  if not candidates:candidates=[x for x in newactive if x['id']==src['id'] and not x['namespace'].startswith('repeat') and not route.startswith('repeat')]
  if not candidates:candidates=[x for x in newretired if x['id']==src['id'] and (x['namespace']=='retired.repeat.'+route.split('.')[1] if route.startswith('repeat') else x['namespace']=='retired')]
 assert len(candidates)==1,(route,[x['key'] for x in candidates])
 target=candidates[0];diff=delta(src['definition'],target['definition'])
 state='retired-original' if '/retired/' in target['key'] else 'same-definition' if not diff else 'changed-definition'
 cross.append({'route':route,'originalLabel':q['label'],'originalKey':src['key'],'S111Treatment':q['action'],'S112Key':target['key'],'S112Label':target['definition'].get('label'),'preservation':state,'definitionChanges':diff,'planningTreatment':'Keep the source-version value and label; do not infer new structured fields, controls, permissions or verification. Apply semantic reconciliation rows before reuse.'})
save('ORIGINAL_160_ROUTES.json',cross)
# Exact owner historical field/control differences, retaining per-version identity.
current={x['id']:x for x in active('O')};legacy=[]
for version in ['0.1','0.2','0.3']:
 for x in r:
  if x['source']!='O' or x['namespace']!='older.'+version:continue
  now=current.get(x['id']);diff=delta(x['definition'],now['definition']) if now else None
  if now and not diff:continue
  legacy.append({'fromVersion':version,'id':x['id'],'beforeKey':x['key'],'afterKey':now['key'] if now else None,'changes':diff,'treatment':'Preserve original value/label/version. No same-ID equivalence; confirm expanded meaning or new control values. Changed permission scope needs matching explicit authority.' if now else 'Preserve historical answer and meaning; include the original need in the full blueprint or explain exclusion. Disappearance from short form does not waive baseline requirements.'})
save('OWNER_HISTORY_DIFFERENCES.json',legacy)
# Static control comparison for the narrow name correction; no browser is executed.
name=[]
for a,b,ids in [('OH','N106O',['CE-PERM-PERSON','CE-OWNER-03']),('TH','N106T',['CE-STAFF-01','CE-NOTES-01'])]:
 ta=(root/d['sources'][a]['path']).read_text();tb=(root/d['sources'][b]['path']).read_text()
 for id in ids:
  flags={}
  for attr in ['data-unknown','data-na']:
   flags[attr]={'before':bool(re.search(attr+r'=[\"\']'+re.escape(id)+r'[\"\']',ta)),'after':bool(re.search(attr+r'=[\"\']'+re.escape(id)+r'[\"\']',tb))}
  name.append({'from':a,'to':b,'id':id,'staticButtons':flags,'meaning':'No change to question meaning or earlier answers; shortcut availability differs.'})
save('NAME_CONTROL_COMPARISON.json',name)
summary={'sourceCount':len(d['sources']),'sourceDefinitionOccurrences':len(r),'originalFieldSets':{'full':151,'ownerCurrent':len(active('O')),'staffCurrent':len(active('T')),'BOOST108Active':len(active('B108')),'BOOST112Active':len(active('B112')),'BOOST112Linked':len(active('L112'))},'comparisonCounts':[{'from':c['from'],'to':c['to'],'before':c['beforeCount'],'after':c['afterCount'],'unchanged':c['unchanged'],'differences':len(c['differences'])} for c in comps],'original160PreservationCounts':dict(collections.Counter(x['preservation'] for x in cross)),'ownerHistoricalDifferences':len(legacy),'nameControlComparisons':len(name)}
save('COMPARISON_SUMMARY.json',summary)
# Keep an inventory with exact locators and hashes; original source wording is evidence only, never neutral master wording.
lines=['# Clarity Engine source field inventory','','Internal comparison evidence. Definitions are source wording, including pilot-specific questions. They are not reusable master copy or client answers. Exact files and SHA-256 fingerprints are in SOURCE_DEFINITIONS.json. An occurrence is one definition at one locator, including archived versions and embedded duplicates. It is not one distinct question.','','| Source | Namespace | Field ID | Source question | Locator |','| --- | --- | --- | --- | --- |']
for x in r:
 q=x['definition'];s=q.get('title',q.get('label',''));s=s.replace('|','\\|').replace('\n',' ');lines.append(f"| {x['source']} | {x['namespace']} | {x['id']} | {s} | `{x['locator']}` |")
(bg/'FIELD_INVENTORY.md').write_text('\n'.join(lines)+'\n')
print(json.dumps(summary,indent=2));print('Final BOOST diff categories',dict(collections.Counter(x['kind'] for x in comps[-1]['differences'])))
