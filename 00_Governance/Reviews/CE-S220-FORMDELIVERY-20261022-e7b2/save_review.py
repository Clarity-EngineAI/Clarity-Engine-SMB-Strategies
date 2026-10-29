"""Stage only reviewed S220 evidence/current neutral additions in an isolated index."""
from pathlib import Path
import datetime,hashlib,json,os,re,shutil,subprocess
R=Path(__file__).resolve().parent;ROOT=R.parents[2]
WT=Path('/Users/admin/Developer/clarity-form-delivery-save-220-e7b2')
TASK='CE-S220-FORMDELIVERY-20261022-e7b2'
lock=json.loads((ROOT/'.git/clarity-engine-save.lock').read_text());assert lock['owner']==TASK
record=json.loads((R/'CURRENT_SESSION_RECORD.json').read_text())
def run(args,cwd=ROOT):return subprocess.check_output(args,cwd=cwd,text=True).strip()
def api(route):return json.loads(run(['gh','api',route]))
repo='repos/Clarity-EngineAI/Clarity-Engine-SMB-Strategies'
meta=api(repo);assert meta['private'] and not meta['archived'] and not meta['has_pages']
assert api('user')['login']=='Clarity-EngineAI'
checks={'workflows':api(repo+'/actions/workflows')['total_count'],'runs':api(repo+'/actions/runs')['total_count'],'webhooks':len(api(repo+'/hooks')),'deployments':len(api(repo+'/deployments'))}
assert all(v==0 for v in checks.values()),checks
assert run(['git','branch','--show-current'])=='main'
assert run(['git','branch','--show-current'],WT)=='codex/form-to-delivery-review-20261022-e7b2'
assert not run(['git','status','--porcelain'],WT)
base=run(['git','rev-parse','HEAD'],WT)
remote=run(['git','ls-remote','origin','refs/heads/codex/client-journey-review-20261022-d4b8']).split()[0]
assert base==remote=='cd5fe6da7675b5fcbf352248b01907da7918fc83'
active_hooks=[str(p) for p in (ROOT/'.git/hooks').iterdir() if p.is_file() and not p.name.endswith('.sample') and os.access(p,os.X_OK)]
assert not active_hooks
hooks=subprocess.run(['git','config','--get','core.hooksPath'],cwd=ROOT,capture_output=True,text=True);assert not hooks.stdout.strip()
preflight={'task':TASK,'checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'account':'Clarity-EngineAI','private':True,'archived':False,'pages':False,**checks,'external_connections':'full inventory unverified; no expansion or unexpected behaviour observed','active_local_hooks':active_hooks,'hooks_override':'none','base':base,'save_branch':'codex/form-to-delivery-review-20261022-e7b2','root_branch':'main preserved','one_writer_and_saver':'root only','exclusive_lock':TASK,'isolated_worktree':str(WT),'sequence':'one content commit plus one final receipt-record commit; private draft PR, no merge'}
(R/'PREFLIGHT.json').write_text(json.dumps(preflight,indent=2))
# Full bodies include old mixed local material. Transfer only today's neutral additions.
shared=list(record['shared_prepends'])+list(record['shared_appends'])
shared_hash={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in shared}
new=[p for p in R.iterdir() if p.is_file() and p.suffix in ['.md','.json','.py','.cjs'] and p.name not in ['SAVE_RECEIPT.md','REMOTE_VERIFICATION.json']]
paths=[str(p.relative_to(ROOT)) for p in sorted(new)]
paths += [record['checkpoint'],record['prompt']]+shared
paths += [str((R/'INCLUSION.json').relative_to(ROOT))]
paths=list(dict.fromkeys(paths))
inc={'task':TASK,'authority':'D-SAVE-130-3f82','status':'v1.0 Review; no repair or real-client release authority','explicit_paths':paths,'review':'Original neutral review/requirements/source maps, transformed project-authored synthetic case, deterministic report evidence without images/fonts, test summaries and original test/save/handover helpers; full new contents read, no client information or secrets','shared_method':'Apply only CURRENT_SESSION_RECORD.json prepends/appends to freshly verified S219 remote-base bodies; never copy full local historical shared files','rights':'Project-authored prose/code/question and neutral-case output only. No third-party artwork/fonts/binaries. Source pointers and fingerprints are evidence, not copied private records.','exclusions_dated_2026_10_22':['local-evidence including databases/keys/access configs, screenshots/font-bearing binary payloads, partial runs/before/restore records','full mixed historical shared bodies and unrelated dirty main work','all runtime/website/assets/artwork/fonts/private/client/recovery material and uncertain-rights backlog'],'not_complete_backup':True,'receipt_sequence':['verify exact content commit and all named files by network restore','one final receipt/verification record commit; stop']}
(R/'INCLUSION.json').write_text(json.dumps(inc,indent=2))
for p,h in shared_hash.items():assert hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h,p
for rel in paths:
 dest=WT/rel;dest.parent.mkdir(parents=True,exist_ok=True)
 if rel in shared:
  old=dest.read_text()
  if rel in record['shared_prepends']:dest.write_text(record['shared_prepends'][rel]+old)
  else:dest.write_text(old+record['shared_appends'][rel])
 else:shutil.copyfile(ROOT/rel,dest)
# Review staged names, not a blanket add.
subprocess.run(['git','add','--',*paths],cwd=WT,check=True)
staged=run(['git','diff','--cached','--name-only'],WT).splitlines();assert set(staged)==set(paths),(set(paths)-set(staged),set(staged)-set(paths))
assert not any('/local-evidence/' in p for p in staged)
scan=[]
for p in staged:
 text=(WT/p).read_text()
 for pattern in [r'-----BEGIN PRIVATE KEY-----\s+[A-Za-z0-9+/=]{40,}',r'ghp_[A-Za-z0-9]{30,}',r'sk-proj-[A-Za-z0-9_-]{30,}']:
  if re.search(pattern,text):scan.append({'path':p,'kind':'credential-shaped content'})
assert not scan,scan
(R/'local-evidence/STAGED_REVIEW.json').write_text(json.dumps({'paths':staged,'sha256':{p:hashlib.sha256((WT/p).read_bytes()).hexdigest() for p in staged},'credential_markers':scan,'privacy_rights_review':'full contents reviewed, synthetic case only','shared_method':'today additions against remote S219 history'},indent=2))
print('Reviewed/staged explicit files:',len(staged))
