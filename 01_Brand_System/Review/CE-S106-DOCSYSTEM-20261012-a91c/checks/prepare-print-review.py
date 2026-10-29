"""Create local visual QA, never alter delivered artwork or PDF files."""
from pathlib import Path
import subprocess, json
from PIL import Image, ImageOps, ImageDraw
A=Path(__file__).resolve().parents[1]
Q=A/'checks/print-review';Q.mkdir(exist_ok=True)
records=[]
for name in ['report','workbook','quick-guide','landscape','component-catalogue']:
    subprocess.run(['pdftoppm','-r','80','-png',str(A/'checks'/f'{name}-no-background.pdf'),str(Q/name)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
    source=sorted((A/'checks/renders').glob(name+'-*.png'))
    source=[p for p in source if p.stem.rsplit('-',1)[-1].isdigit()]
    for p in source:
        page=int(p.stem.rsplit('-',1)[-1]);grey=Q/f'{name}-{page:02}-grey.png'
        ImageOps.grayscale(Image.open(p)).convert('RGB').save(grey)
        nogray=Q/f'{name}-{page:02}-no-background-grey.png'
        candidate=next(x for x in Q.glob(name+'-*.png') if x.stem.rsplit('-',1)[-1].isdigit() and int(x.stem.rsplit('-',1)[-1])==page)
        ImageOps.grayscale(Image.open(candidate)).convert('RGB').save(nogray)
        records.append({'name':name,'page':page,'grey':grey.name,'noBackground':nogray.name})
for mode in ['grey','noBackground']:
    for offset in range(0,len(records),9):
        sheet=Image.new('RGB',(960,1380),'#eae7e1');draw=ImageDraw.Draw(sheet)
        for j,r in enumerate(records[offset:offset+9]):
            tile=Image.open(Q/r[mode]);tile.thumbnail((300,420));x=(j%3)*320+(320-tile.width)//2;y=(j//3)*460+25
            sheet.paste(tile,(x,y));draw.text(((j%3)*320+12,(j//3)*460+7),f"{r['name']} {r['page']:02}",fill='black')
        sheet.save(Q/f'overview-{mode}-{offset//9+1}.png')
(Q/'INDEX.json').write_text(json.dumps(records,indent=2))
print('Created greyscale and no-background review for',len(records),'pages')
