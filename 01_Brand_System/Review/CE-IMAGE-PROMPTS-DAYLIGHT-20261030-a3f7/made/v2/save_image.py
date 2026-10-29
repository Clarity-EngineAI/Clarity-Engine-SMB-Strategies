from pathlib import Path
from PIL import Image
import sys,shutil,json,hashlib,datetime,subprocess
p=Path(__file__).resolve().parent; ident,source=sys.argv[1:];q=json.loads((p/'QUEUE.json').read_text());row=next(x for x in q if x['id']==ident);src=Path(source);dst=p/row['image'];assert not dst.exists(),'Preserve existing output'
native=Image.open(src).size;assert abs(native[0]/native[1]-row['expected'][0]/row['expected'][1])<.025
shutil.copy2(src,dst)
if list(native)!=row['expected']:subprocess.run(['sips','-z',str(row['expected'][1]),str(row['expected'][0]),str(dst)],check=True,capture_output=True)
assert list(Image.open(dst).size)==row['expected']
row.update(status='Review',attempts=row['attempts']+1,source=str(src),target=str(dst),native=list(native),saved=row['expected'],resampling='None' if list(native)==row['expected'] else 'sips dimension-only resampling; no added detail',sha256=hashlib.sha256(dst.read_bytes()).hexdigest(),exact_submitted_prompt=str(p/'used-prompts'/row['prompt']),saved_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),visual_check='Pending saved-export inspection')
(p/'QUEUE.json').write_text(json.dumps(q,indent=2)+'\n');(p.parent/'_records/QUEUE.json').write_text(json.dumps(q,indent=2)+'\n')
print(dst)
