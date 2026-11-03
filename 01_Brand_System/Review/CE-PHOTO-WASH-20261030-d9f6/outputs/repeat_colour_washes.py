from pathlib import Path
import json, hashlib, os
from datetime import datetime, timezone
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import argparse
parser=argparse.ArgumentParser(description='Repeat the Clarity Engine colour-only comparison. Requires Pillow and NumPy.')
parser.add_argument('--output',type=Path,required=True,help='New output folder; reviewed originals and variants are never overwritten.')
args=parser.parse_args()
BASE=Path(__file__).resolve().parent
OUT=args.output.resolve()
OUT.mkdir(parents=True,exist_ok=False)
SRC=BASE/'originals'
names=['02-builder-in-office.png','08-florist-preparing-order.png','09-insurance-advisor-and-couple.png']
recipes=json.loads((BASE/'recipes.json').read_text())
hashfile=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
weights=np.array([.2126,.7152,.0722],dtype=np.float32)
def rgb(h): return np.array([int(h[i:i+2],16)/255 for i in (1,3,5)],dtype=np.float32)
def grade(a,r):
    y=(a@weights)[...,None]
    # Smooth warm-colour protection, not face recognition. Also protects warm wood/paper.
    mx=a.max(2); mn=a.min(2); delta=mx-mn
    hue=np.zeros_like(mx); nz=delta>1e-6
    red=(mx==a[:,:,0])&nz; green=(mx==a[:,:,1])&nz; blue=(mx==a[:,:,2])&nz
    hue[red]=((a[:,:,1]-a[:,:,2])[red]/delta[red])%6
    hue[green]=(a[:,:,2]-a[:,:,0])[green]/delta[green]+2
    hue[blue]=(a[:,:,0]-a[:,:,1])[blue]/delta[blue]+4
    hue*=60
    dist=np.minimum(abs(hue-25),360-abs(hue-25))
    warm=np.exp(-.5*(dist/23)**2)*(1-np.exp(-delta*18))
    protection=1-r['protect']*warm[...,None]
    sat=1-(1-r['saturation'])*protection
    colour=y+(a-y)*sat
    sh=rgb(r['shadow']); hi=rgb(r['highlight'])
    sh-=sh@weights; hi-=hi@weights
    # Tonal weights fade to zero at black/white; all operations are per pixel.
    tint=4*y*(1-y)*((1-y)*sh+y*hi)*r['strength']*protection
    chroma=colour-y+tint
    # Compress chroma towards unchanged luma before gamut limits; no hard channel clipping.
    scale=np.ones_like(chroma)
    np.divide(1-y,chroma,out=scale,where=chroma>1e-8)
    neg=chroma < -1e-8
    np.divide(-y,chroma,out=scale,where=neg)
    factor=np.minimum(1,scale.min(2,keepdims=True))
    result=y+chroma*factor
    return np.rint(np.clip(result,0,1)*255).astype('uint8')
fontpath='/System/Library/Fonts/Supplemental/Arial.ttf'
font=ImageFont.truetype(fontpath,27); small=ImageFont.truetype(fontpath,21); titlefont=ImageFont.truetype(fontpath,36)
checks={'method':'Deterministic pointwise sRGB chroma adjustment; unchanged weighted sRGB luma before 8-bit rounding. No spatial operations on exports.','sources':{},'exports':[]}
for name in names:
    source=SRC/name; im=Image.open(source); before=hashfile(source)
    checks['sources'][name]={'sha256_before':before,'size':list(im.size),'mode':im.mode}
    a=np.asarray(im.convert('RGB'),dtype=np.float32)/255
    variants=[('Original',im.copy())]
    for r in recipes:
        target=OUT/r['id']/name; target.parent.mkdir(exist_ok=True)
        arr=grade(a,r); result=Image.fromarray(arr)
        if 'A' in im.getbands(): result.putalpha(im.getchannel('A'))
        result.save(target)
        exported=Image.open(target); e=np.asarray(exported.convert('RGB'),dtype=np.float32)/255
        err=abs((e-a)@weights)
        assert exported.size==im.size
        assert ('A' in exported.getbands())==('A' in im.getbands())
        if 'A' in im.getbands(): assert np.array_equal(np.asarray(exported.getchannel('A')),np.asarray(im.getchannel('A')))
        checks['exports'].append({'path':str(target.relative_to(OUT)),'size':list(exported.size),'sha256':hashfile(target),'luma_error_max_8bit':float(err.max()*255),'zero_or_255_channel_fraction':float(((e==0)|(e==1)).mean()),'source_zero_or_255_fraction':float(((a==0)|(a==1)).mean())})
        variants.append((r['name'],exported.copy()))
    # Comparison thumbnails only: contain entire photo, never crop. Export photos above remain full size.
    sheet=Image.new('RGB',(1860,2190),'white'); d=ImageDraw.Draw(sheet)
    d.text((30,22),'Clarity Engine | '+name[3:-4].replace('-',' '),font=titlefont,fill='#051C1F')
    d.text((30,72),'Colour only. Full photograph shown in every panel.',font=small,fill='#445D60')
    for i,(label,picture) in enumerate(variants):
        x=30+(i%3)*610; y0=130+(i//3)*675
        d.text((x,y0),label,font=font,fill='#051C1F')
        picture.thumbnail((580,580),Image.Resampling.LANCZOS)
        sheet.paste(picture,(x,y0+48+(580-picture.height)//2))
    for i,(label,c) in enumerate([('White','#FFFFFF'),('Ink','#051C1F'),('Tide','#005860'),('Gold','#FCBB20')]):
        x=30+i*220; d.rectangle((x,2160,x+30,2182),fill=c,outline='#445D60'); d.text((x+40,2158),label,font=small,fill='#051C1F')
    sheet.save(OUT/(name[:2]+'-comparison.jpg'),quality=94)
    checks['sources'][name]['sha256_after']=hashfile(source)
    assert before==hashfile(source)
(OUT/'CHECKS.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps({'exports':len(checks['exports']),'sources':checks['sources']},indent=2))
