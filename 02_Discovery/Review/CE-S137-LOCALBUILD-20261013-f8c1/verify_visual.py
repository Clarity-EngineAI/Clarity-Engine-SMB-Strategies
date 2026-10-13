"""Local export layout checks and contact sheets using installed bundle only."""
import json
from pathlib import Path
import pypdfium2 as pdfium
import pdfplumber
from PIL import Image,ImageDraw
result={};sheets=[]
for p in Path('Tests/exports').glob('*.pdf'):
 doc=pdfium.PdfDocument(str(p));tiles=[];violations=[]
 for i in range(len(doc)):
  im=doc[i].render(scale=.55).to_pil().convert('RGB');tile=Image.new('RGB',(480,350),'#ddd');im.thumbnail((470,320));tile.paste(im,((480-im.width)//2,24));ImageDraw.Draw(tile).text((8,5),f'Page {i+1}',fill='black');tiles.append(tile)
 with pdfplumber.open(p) as pdf:
  for i,page in enumerate(pdf.pages):
   for word in page.extract_words():
    if word['x0']<20 or word['top']<10 or word['x1']>page.width-20 or word['bottom']>page.height-10:violations.append({'page':i+1,'word':word['text'][:50]})
 for start in range(0,len(tiles),16):
  group=tiles[start:start+16];sheet=Image.new('RGB',(1920,350*((len(group)+3)//4)),'#ddd')
  for j,t in enumerate(group):sheet.paste(t,((j%4)*480,(j//4)*350))
  target=p.with_name(p.stem+f'-pages-{start+1:03}.png');sheet.save(target);sheets.append(str(target))
 result[p.name]={'pages':len(doc),'text_within_bounds':not violations,'violations':violations};doc.close()
Path('Tests/PDF_LAYOUT_CHECKS.json').write_text(json.dumps({'files':result,'current_contact_sheets':sheets,'limits':'Every page rendered and text bounds checked; contact sheets require visual review. Not a physical-print or PDF accessibility certification.'},indent=2));print(json.dumps(result));assert all(x['text_within_bounds'] for x in result.values())
