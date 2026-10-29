from PIL import Image,ImageDraw
from pathlib import Path
import json
p=Path('01_Brand_System/Review/CE-S073');(p/'comparisons').mkdir(exist_ok=True)
layout=json.loads((p/'HOME_LAYOUT_CHECKS.json').read_text())
for width in [1440,390]:
 ref=Image.open(p/'reference'/f'full-{width}.jpg');out=Image.open(p/'implementation'/f'full-{width}.jpg');cw=min(ref.width,out.width);data=next(d for d in layout if d['width']==width);sections=data['sections'];hhero=round(sections[0]['height']);hend=round(sections[1]['top']+sections[1]['height']);end=round(sections[-1]['top']+sections[-1]['height']);refhero,refov,refend=(983,1858,4424) if width==1440 else (1093,2531,5190)
 stops=[('hero',0,refhero,0,hhero),('overview',refhero,refov,hhero,hend),('all-process',refov,refend,hend,end),('complete-scope',0,refend,0,end)]
 for label,a,b,c,d in stops:
  h=max(b-a,d-c);im=Image.new('RGB',(cw*2+20,h+44),'#eae7e1');dr=ImageDraw.Draw(im);dr.text((12,12),'Clarvos reference',fill='#1c1b1f');dr.text((cw+32,12),'Clarity Engine v6',fill='#1c1b1f');im.paste(ref.crop((0,a,cw,b)),(0,44));im.paste(out.crop((0,c,cw,d)),(cw+20,44));im.save(p/'comparisons'/f'{label}-{width}.jpg',quality=92)
# Same-scale desktop section crops, convenient to inspect without a very tall page.
for i,(a,b) in enumerate([(1858,2480),(2480,3154),(3154,3776),(3776,4424)],1):
 im=Image.new('RGB',(2870,b-a+44),'#eae7e1');dr=ImageDraw.Draw(im);dr.text((12,12),f'Clarvos / 0{i}',fill='#1c1b1f');dr.text((1457,12),f'Clarity Engine / 0{i}',fill='#1c1b1f');im.paste(Image.open(p/'reference/full-1440.jpg').crop((0,a,1425,b)),(0,44));im.paste(Image.open(p/'implementation/full-1440.jpg').crop((0,a,1425,b)),(1445,44));im.save(p/'comparisons'/f'process-{i}-1440.jpg',quality=92)
# Contact sheet shows actual rendered openings, scaled uniformly within each column.
canvas=Image.new('RGB',(1500,650),'#eae7e1');dr=ImageDraw.Draw(canvas)
for i,w in enumerate([320,390,768,1024,1440]):
 im=Image.open(p/'implementation'/f'hero-{w}.jpg');im.thumbnail((288,600));dr.text((i*300+8,10),f'{w}px browser viewport',fill='#1c1b1f');canvas.paste(im,(i*300+6,36))
canvas.save(p/'comparisons/five-width-openings.jpg',quality=92)
print('Saved matching-width comparisons, four desktop section comparisons and five-width contact sheet.')
