"""Read-only brightness-ramp proof. Natural originals remain unchanged."""
from pathlib import Path
import json,numpy as np
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parent
STOPS=['#051C1F','#051C1F','#005860','#445D60','#E5A700','#FCBB20','#FFFFFF']
def rgb(h): return [int(h[i:i+2],16) for i in (1,3,5)]
ramp=np.array([rgb(h) for h in STOPS],dtype=float)
xs=np.linspace(0,1,len(STOPS))
def recolour(img):
 a=np.asarray(img.convert('RGB'),dtype=float)/255
 y=a@np.array([.2126,.7152,.0722])
 out=np.stack([np.interp(y,xs,ramp[:,c]) for c in range(3)],axis=-1)
 return Image.fromarray(np.clip(out+.5,0,255).astype('uint8'))
out=ROOT/'_treatment_test';out.mkdir(exist_ok=True)
rows=[]; paths=list((ROOT/'_references').glob('*.webp'))+sorted(ROOT.glob('[0-9][0-9]-*.png'))
for p in paths:
 im=Image.open(p).convert('RGB'); y=np.asarray(im,dtype=float)/255@np.array([.2126,.7152,.0722]); target=out/(p.stem+'.png');recolour(im).save(target)
 rows.append(dict(image=str(p.relative_to(ROOT)),treated=str(target.relative_to(ROOT)),above_067=float((y>.67).mean()),below_017=float((y<.17).mean()),faces_hands='Pending visual inspection',gold_block='Pending visual inspection'))
(out/'MEASUREMENTS.json').write_text(json.dumps(rows,indent=2)+'\n')
canvas=Image.new('RGB',(1000,len(paths)*240),'white');d=ImageDraw.Draw(canvas)
for i,p in enumerate(paths):
 for j,src in enumerate([p,out/(p.stem+'.png')]):
  im=Image.open(src); im.thumbnail((485,210));canvas.paste(im,(j*500,i*240));d.text((j*500,i*240+213),p.stem+(' natural' if j==0 else ' proof'),fill='black')
canvas.save(out/'comparison.jpg')
print(json.dumps(rows,indent=2))
