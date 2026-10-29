from pathlib import Path
from PIL import Image
import sys,shutil,json,hashlib,subprocess
p=Path(__file__).resolve().parent;ident,source,prompt,reason=sys.argv[1:];q=json.loads((p/'QUEUE.json').read_text());r=next(x for x in q if x['id']==ident);dst=p/r['image'];attempt=r['attempts'];assert attempt<3
hist=p/'attempts'/f'{ident}-attempt{attempt}';hist.mkdir();shutil.move(str(dst),str(hist/dst.name));(hist/'RECORD.json').write_text(json.dumps(dict(r,failed_checks=reason),indent=2)+'\n')
r.setdefault('earlier_attempts',[]).append(str(hist.relative_to(p)));r['attempts']=attempt+1;r['source']=source;r['exact_submitted_prompt']=str(p/'used-prompts'/prompt);r['native']=list(Image.open(source).size);shutil.copy2(source,dst)
if r['native']!=r['expected']:subprocess.run(['sips','-z',str(r['expected'][1]),str(r['expected'][0]),str(dst)],check=True,capture_output=True)
r['saved']=list(Image.open(dst).size);assert r['saved']==r['expected'];r['sha256']=hashlib.sha256(dst.read_bytes()).hexdigest();r['resampling']='None' if r['native']==r['expected'] else 'sips dimension-only resampling; no added detail';r['visual_check']='Pending revised-export inspection'
(p/'QUEUE.json').write_text(json.dumps(q,indent=2)+'\n');(p.parent/'_records/QUEUE.json').write_text(json.dumps(q,indent=2)+'\n');print(dst)
