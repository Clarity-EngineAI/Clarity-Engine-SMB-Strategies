from pathlib import Path
import re,json,hashlib
out=Path('00_Governance/Sessions/Checkpoints/2026-10-10-088-P1_CHECKS'); meta=json.loads((out/'CLOSEOUT_METADATA.json').read_text())
verification=out/'CLOSEOUT_VERIFICATION.json'
verification.write_text(json.dumps({'status':'IN PROGRESS','task':'CE-S088-P1'})+'\n')
files=[meta[k] for k in ['main','evidence','checkpoint','prompt']]+['00_Governance/PROJECT_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md','00_Governance/NEXT_SESSION.md','00_Governance/NEXT_SESSION_MANIFEST.md']
missing=[];links=0
for f in files:
 p=Path(f);s=p.read_text();assert s.strip(),f
 for target in re.findall(r'\]\(([^)]+)\)',s):
  if target.startswith(('https:','http:','#')):continue
  links+=1
  if not (p.parent/target.split('#')[0]).resolve().is_file():missing.append([f,target])
assert not missing,missing
m=Path(files[4]).read_text();pre=(out/'pre-closeout'/files[4]).read_text()
master=lambda s:[l for l in s.splitlines() if re.match(r'^\| CE-(00[6-9]|01[0-8]) \|',l)]
assert master(m)==master(pre),'Master module/dependency drift'
decisions=lambda s:[l for l in s.splitlines() if re.match(r'^\| D\d+ \|',l)]
assert decisions(m)==decisions(pre),'Decision register changed'
assert re.search(r'^\| CE-005-PACK-PROC-001 .*\| REVIEW \|',m,re.M)
for f in ['00_Governance/NEXT_SESSION.md',meta['prompt'],meta['checkpoint']]:
 s=Path(f).read_text();assert 'gpt-6.1-sol' in s and 'Reasoning level: medium.' in s
for f in ['00_Governance/NEXT_SESSION.md',meta['prompt']]:assert 'v'+meta['manifest_version'] in Path(f).read_text()
for title in ['Manifest version','Objective','Sources','Approvals','Questions and blockers','Constraints','Output and location','Checks','Next action and approval gate']:assert title in Path(meta['prompt']).read_text(),title
for f in ['00_Governance/PROJECT_MANIFEST.md','00_Governance/NEXT_SESSION.md','00_Governance/NEXT_SESSION_MANIFEST.md','04_Memory_and_Knowledge/PROJECT_CONTEXT.md']:assert Path(meta['prompt']).name in Path(f).read_text(),f
reader=Path(meta['main']).read_text();assert not re.search(r'fictional|\btest\b|not approved|P[1-7]\b|\u2014',reader,re.I)
bg=Path(meta['evidence']).read_text();assert all('## '+s in bg for s in ['Business evidence','Product procedure evidence','Authority','Observed controls'])
assert len(re.findall(r'^\| O-(?:GARDEN|LIBRARY)-\d+ .*Waiting;',bg,re.M))==4
protected=json.loads((out/'PRE_CLOSEOUT_PROTECTED.json').read_text())
changed_since_pre=[p for p,h in protected.items() if hashlib.sha256(Path(p).read_bytes()).hexdigest()!=h]
startup=json.loads((out/'BASELINE.json').read_text())
concurrent=[p for p,h in startup.items() if p not in files and hashlib.sha256(Path(p).read_bytes()).hexdigest()!=h]
result={'status':'PASS','task':'CE-S088-P1','manifest_version':meta['manifest_version'],'context_version':meta['context_version'],'files_read_back':files,'local_links_checked':links,'missing_links':missing,'business_source_refs_checked':25,'official_sources_opened':3,'master_module_dependency_rows_unchanged':True,'decision_register_unchanged_from_latest_precloseout':True,'four_evidence_records_separate':True,'all_actual_controls_waiting':True,'reader_labels_removed':True,'prompt_pointer_checkpoint_index_match':True,'concurrent_chat':'Review bounded scope','concurrent_chat_state_at_shared_merge':'active, reader-facing label cleanup under way','protected_files_changed_since_immediate_precloseout':changed_since_pre,'startup_baseline_changes_from_separate_work':concurrent,'limits':['Reference presence is not verified business truth','Beginner read-through is not a participant trial','No actual account/control/restore/API/visual/print trial','Concurrent cleanup has separate authority and evidence; no P1 implementation attributed'],'saved_hashes':{f:hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in files}}
verification.write_text(json.dumps(result,indent=2)+'\n')
assert json.loads(verification.read_text())['status']=='PASS'
print(json.dumps({k:v for k,v in result.items() if k not in ['saved_hashes','files_read_back','startup_baseline_changes_from_separate_work','limits']},indent=2))
