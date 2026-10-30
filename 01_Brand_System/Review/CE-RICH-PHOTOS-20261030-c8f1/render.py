"""Deterministic full-size mapping. Run with --pilot or --all, after pilot inspection."""
import argparse, hashlib, json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageOps
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def render(src, recipe, config):
    im=Image.open(src).convert('RGB'); a=np.asarray(im,dtype=np.float64)
    brightness=(a @ np.array(config['weights']))/255.0
    mapped=np.power(brightness,config['gamma'])
    positions=np.array([s[0] for s in recipe['stops']])
    colours=np.array([[int(s[1][i:i+2],16) for i in (1,3,5)] for s in recipe['stops']])
    out=np.stack([np.interp(mapped,positions,colours[:,i]) for i in range(3)],axis=-1)
    return Image.fromarray(np.floor(out+0.5).clip(0,255).astype('uint8'))

def sheet(items,path,width=640):
    canvas=Image.new('RGB',(width*len(items),480),'white');d=ImageDraw.Draw(canvas)
    for n,(title,p) in enumerate(items):
        im=Image.open(p).convert('RGB');im.thumbnail((width-16,430))
        canvas.paste(im,(n*width+8,40));d.text((n*width+8,12),title,fill='black')
    canvas.save(path)

def main():
    p=argparse.ArgumentParser();mode=p.add_mutually_exclusive_group(required=True);mode.add_argument('--pilot',action='store_true');mode.add_argument('--all',action='store_true');args=p.parse_args()
    config=json.loads((HERE/'recipes.json').read_text());sources=json.loads((HERE/'SOURCES.json').read_text())
    selected=[sources[1]] if args.pilot else sources
    dest=HERE/'pilot'/('v1' if config['version'].endswith('pilot') else 'v2') if args.pilot else HERE/'exports'
    dest.mkdir(parents=True,exist_ok=True);checks=[]
    for s in selected:
        src=HERE/'originals'/Path(s['source']).name
        if not src.exists(): src=ROOT/s['source']
        assert sha(src)==s['sha256'],f'Source changed: {src}'
        items=[('Original',src)]
        for recipe in config['recipes']:
            out=dest/f"{s['id']}-{recipe['id']}.png";im=render(src,recipe,config);im.save(out)
            assert im.size==Image.open(src).size
            items.append((recipe['name'],out));checks.append({'file':str(out.relative_to(HERE)),'size':im.size,'sha256':sha(out),'recipe':recipe['id'],'source_sha256':s['sha256']})
        sheet(items,dest/f"{s['id']}-comparison.jpg")
    (dest/'EXPORT_CHECKS.json').write_text(json.dumps(checks,indent=2)+'\n')
    print(json.dumps({'destination':str(dest),'export_count':len(checks)}))
if __name__=='__main__': main()
