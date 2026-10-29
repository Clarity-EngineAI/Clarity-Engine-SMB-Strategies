from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import hashlib,json,subprocess
from pypdf import PdfReader
import pdfplumber
from PIL import Image
root=Path.cwd();out=root/'01_Brand_System/Review/CE-S059';site=root/'01_Brand_System/Website_Mockup_v3';kit=root/'01_Brand_System/Brand_Kit_v3'
data=json.loads((kit/'source/provider-sheets.json').read_text());result={'pdfs':[],'links':0,'preserved':{},'contrast':{}}
files=sorted((site/'downloads').glob('*.pdf'))+[kit/'clarity-engine-marketing-brand-guide.pdf']
for f in files:
 r=PdfReader(f);expected=8 if f.parent==kit else 2;assert len(r.pages)==expected
 texts=[p.extract_text() for p in r.pages];assert all('Clarity Engine' in t or 'clarity engine' in t for t in texts);assert all('Review' in t or 'REVIEW' in t for t in texts)
 links=[str(a.get_object().get('/A',{}).get('/URI','')) for p in r.pages for a in p.get('/Annots',[]) if a.get_object().get('/Subtype')=='/Link']
 if expected==2:
  slug=f.stem.replace('clarity-engine-','').replace('-cheat-sheet','');p=next(p for p in data['providers'] if p['slug']==slug);assert set(links)==set(u for _,u in p['sources']);assert 'replace {{business.name}}' in texts[0]
 with pdfplumber.open(f) as doc:
  fonts=set()
  for page in doc.pages:
   assert abs(page.width-595.276)<.1 and abs(page.height-841.89)<.1
   for ch in page.chars:
    assert 22<=ch['x0']<ch['x1']<=page.width-22,(f,ch)
    assert 22<=ch['top']<ch['bottom']<=page.height-22,(f,ch)
    fonts.add(ch['fontname'])
 embedded=[]
 for p in r.pages:
  for font in p['/Resources']['/Font'].get_object().values():
   fo=font.get_object();fd=fo.get('/FontDescriptor');
   if fd:
    fd=fd.get_object();assert '/FontFile2' in fd or '/FontFile3' in fd;embedded.append(str(fo.get('/BaseFont')))
 result['pdfs'].append({'path':str(f.relative_to(root)),'pages':len(r.pages),'sourceLinks':links,'fonts':sorted(fonts),'embedded':sorted(set(embedded)),'bounds':'pass','bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
 subprocess.run(['/opt/homebrew/bin/pdftoppm','-scale-to','1100','-png',str(f),str(out/'renders'/f.stem)],check=True,capture_output=True)
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=[]
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  for k in ['href','src']:
   if k in d:self.links.append(d[k])
  if 'id' in d:self.ids.append(d['id'])
htmls=list(site.rglob('*.html'))+[kit/'index.html',kit/'TECHNICAL_BRIDGE.html']
for f in htmls:
 p=Links();p.feed(f.read_text());assert len(p.ids)==len(set(p.ids)),f
 for u in p.links:
  parsed=urlsplit(u)
  if parsed.scheme or parsed.netloc:continue
  target=(f.parent/unquote(parsed.path)).resolve() if parsed.path else f
  assert target.exists(),(f,u)
  if parsed.fragment and target.suffix=='.html':
   t=Links();t.feed(target.read_text());assert parsed.fragment in t.ids,(f,u)
  result['links']+=1
hashes=json.loads((root/'01_Brand_System/Review/CE-S058/PRESERVATION.json').read_text())
for rel in ['01_Brand_System/CE-012_DOCUMENT_STYLE_GUIDE.md','01_Brand_System/CE-012_DOCUMENT_STYLE_PREVIEW.html']:
 assert hashlib.sha256((root/rel).read_bytes()).hexdigest()==hashes[rel];result['preserved'][rel]='unchanged'
originals=root/'00_Governance/Sessions/Checkpoints/2026-10-10-58_ORIGINALS'
assert all(hashlib.sha256((originals/rel).read_bytes()).hexdigest()==sha for rel,sha in hashes.items());result['originalSnapshotFiles']=len(hashes)
for folder in ['Website_Mockup_v0.1','Website_Mockup_v2']:
 result['preserved'][folder]='not edited this session'
def luminance(h):
 rgb=[int(h[i:i+2],16)/255 for i in (1,3,5)];rgb=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in rgb];return sum(a*b for a,b in zip(rgb,[.2126,.7152,.0722]))
for a,b in [('#17191b','#fafbf8'),('#17191b','#dfff62'),('#17191b','#ff947c'),('#fafbf8','#3448ee'),('#646863','#fafbf8'),('#3448ee','#ffffff')]:
 l=sorted([luminance(a),luminance(b)]);ratio=(l[1]+.05)/(l[0]+.05);assert ratio>=4.5,(a,b,ratio);result['contrast'][a+' / '+b]=round(ratio,2)
# Refresh final spreads after all text changes.
imgs=sorted((out/'renders').glob('*.png'))
for i in range(0,len(imgs),2):
 ims=[Image.open(x).convert('RGB') for x in imgs[i:i+2]];contact=Image.new('RGB',(sum(x.width for x in ims),max(x.height for x in ims)),'#ddd');x=0
 for im in ims:contact.paste(im,(x,0));x+=im.width
 contact.save(out/f'pdf-spread-{i//2+1:02}.png')
result['limits']=['No logged-in provider account test','No physical print proof','No screen-reader or PDF tag/reading-order audit','No participant trial','No live booking or enquiry delivery','No publication or brand adoption']
(out/'ASSET_CHECKS.json').write_text(json.dumps(result,indent=2))
print(json.dumps({'passed':True,'pdfs':len(files),'pages':sum(x['pages'] for x in result['pdfs']),'localTargets':result['links'],'snapshot':len(hashes),'contrast':result['contrast']}))
