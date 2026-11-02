"""Recreate selected masters and website exports from this package's untouched copies.
Requires existing Pillow and NumPy; installs nothing. New output folder only.
"""
from pathlib import Path
import argparse,hashlib,json
from PIL import Image
import numpy as np
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);a=p.parse_args()
base=Path(__file__).resolve().parent;manifest=json.loads((base/'image-manifest.json').read_text())
if a.output.exists():raise SystemExit('Output already exists. Choose a new folder.')
for s in manifest['sources']:
 if hashlib.sha256((base/s['original_copy']).read_bytes()).hexdigest()!=s['source_sha256']:raise SystemExit('Source fingerprint mismatch: '+s['id'])
a.output.mkdir(parents=True);(a.output/'masters').mkdir();(a.output/'web').mkdir()
masters={};checks=[]
for s in manifest['sources']:
 im=Image.open(base/s['original_copy']).convert('RGB');v=np.asarray(im,dtype=np.float64)/255;k=2**s['recipe']['exposure_ev'];v=v*k/(1+(k-1)*v)
 y=v@np.array(s['recipe']['luma_weights']);v=y[:,:,None]+s['recipe']['saturation']*(v-y[:,:,None]);im=Image.fromarray(np.clip(np.rint(v*255),0,255).astype('uint8'));masters[s['id']]=im
 out=a.output/s['master'];im.save(out);checks.append({'file':s['master'],'match':hashlib.sha256(out.read_bytes()).hexdigest()==s['master_sha256']})
for e in manifest['exports']:
 im=masters[e['image']].crop(e['crop_box_ltrb']);size=tuple(e['export_dimensions'])
 if size[0]>im.width or size[1]>im.height:raise SystemExit('Upscale refused: '+e['file'])
 out=a.output/e['file'];im.resize(size,Image.Resampling.LANCZOS).save(out,format='WEBP',quality=e['quality'],method=e['method'],exact=True)
 checks.append({'file':e['file'],'match':hashlib.sha256(out.read_bytes()).hexdigest()==e['sha256']})
(a.output/'rebuild-checks.json').write_text(json.dumps(checks,indent=2)+'\n')
print(f'{len(checks)} files recreated; exact byte matches: {sum(c["match"] for c in checks)}. Different library versions can change encoding.')
if not all(c['match'] for c in checks):raise SystemExit(1)
