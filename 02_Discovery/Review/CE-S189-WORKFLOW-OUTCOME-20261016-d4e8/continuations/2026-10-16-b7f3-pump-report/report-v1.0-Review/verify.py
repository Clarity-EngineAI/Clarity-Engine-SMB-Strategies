"""Check source wording, page geometry, fonts and PDF destinations."""
from pathlib import Path
from html.parser import HTMLParser
import re,json,hashlib
import pdfplumber
from pypdf import PdfReader
HERE=Path(__file__).resolve().parent
class Text(HTMLParser):
 def __init__(self):super().__init__();self.parts=[]
 def handle_data(self,data):self.parts.append(data)
def visible(s):
 p=Text();p.feed(s);return ' '.join(p.parts)
def norm(s):return ''.join(c.lower() for c in s if c.isalnum())
html=(HERE/'Clarity-Engine-pump-repair-Review.html').read_text()
htmlnorm=norm(visible(html));trace=json.loads((HERE/'TRACEABILITY.json').read_text())
pages=[];texts=[]
with pdfplumber.open(HERE/'Clarity-Engine-pump-repair-Review.pdf') as pdf:
 for i,p in enumerate(pdf.pages):
  text=p.extract_text();texts.append(text)
  pages.append({'page':i+1,'width_pt':p.width,'height_pt':p.height,'min_text_pt':min(c['size'] for c in p.chars),'out_of_page_chars':sum(c['x0']<0 or c['x1']>p.width+1 or c['top']<0 or c['bottom']>p.height+1 for c in p.chars),'header':text.startswith('Clarity Engine'),'footer':f'{i+1} / {len(pdf.pages)}' in text})
# Table cells are extracted independently to preserve multi-column reading order.
cell_texts=[]
with pdfplumber.open(HERE/'Clarity-Engine-pump-repair-Review.pdf') as pdf:
 for cell in json.loads((HERE/'PDF_CELL_BOUNDS.json').read_text()):
  pg=pdf.pages[cell['page']-1];sx=pg.width/cell['sheetWidth'];sy=pg.height/cell['sheetHeight']
  rect=(cell['x']*sx,cell['y']*sy,(cell['x']+cell['width'])*sx,(cell['y']+cell['height'])*sy)
  cell_texts.append(pg.crop(rect).extract_text() or '')
pdfnorm=norm('\n'.join(texts+cell_texts));coverage=[]
for item in trace['items']:
 source=item['exact_source'];segments=[]
 if source.startswith('|'):
  for line in source.splitlines():
   if re.fullmatch(r'[| :\-]+',line):continue
   segments.extend(x.strip() for x in line.strip('|').split('|') if x.strip())
 else:segments=[source.lstrip('# ')]
 checks=[]
 for segment in segments:
  segment=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1 (source reference: \2)',segment)
  expected=norm(segment);checks.append({'html':expected in htmlnorm,'pdf':expected in pdfnorm})
 coverage.append({'target':item['target'],'pdf_page':item['pdf_page'],'segments':len(checks),'html':all(c['html'] for c in checks),'pdf':all(c['pdf'] for c in checks)})
reader=PdfReader(HERE/'Clarity-Engine-pump-repair-Review.pdf');destinations=reader.named_destinations;links=[]
for i,p in enumerate(reader.pages):
 for ref in p.get('/Annots',[]):
  a=ref.get_object();d=a.get('/Dest');target=str(d) if d else None
  valid=bool(target and target in destinations)
  links.append({'page':i+1,'target':target,'valid':valid})
def luminance(h):
 vals=[int(h[i:i+2],16)/255 for i in [0,2,4]];v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in vals];return .2126*v[0]+.7152*v[1]+.0722*v[2]
contrast={h:round((1.05)/(luminance(h)+.05),2) for h in ['1c1b1f','555057','77717b']}
fault='the pump switches off after about ten minutes'
result={'source_targets':len(coverage),'source_segments':sum(c['segments'] for c in coverage),'coverage':coverage,'pages':pages,'links':links,'contrast_against_white':contrast,'exact_source_snapshot':(HERE/'accepted-source-v1.0.md').read_bytes()==(HERE.parent.parent/'2026-10-16-a4d7-replacement-scope/SOURCE_AND_SCOPE_REVIEW.md').read_bytes(),'pdf_sha256':hashlib.sha256((HERE/'Clarity-Engine-pump-repair-Review.pdf').read_bytes()).hexdigest(),'html_sha256':hashlib.sha256((HERE/'Clarity-Engine-pump-repair-Review.html').read_bytes()).hexdigest()}
failures=[]
if any(not c['html'] or not c['pdf'] for c in coverage):failures.append('source coverage')
if any(p['min_text_pt']<11 or p['out_of_page_chars'] or not p['header'] or not p['footer'] for p in pages):failures.append('page text')
if len(pages)!=16 or not pages[0]['height_pt']>pages[0]['width_pt'] or any(pages[i]['width_pt']<pages[i]['height_pt'] for i in [1,2]):failures.append('orientation/count')
if any(not l['valid'] for l in links):failures.append('PDF links')
if any(v<4.5 for v in contrast.values()):failures.append('contrast')
if not result['exact_source_snapshot']:failures.append('source snapshot')
if '\u2014' in visible(html):failures.append('em dash')
result['failures']=failures;(HERE/'PDF_SOURCE_CHECKS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'pages':len(pages),'source_targets':len(coverage),'source_segments':result['source_segments'],'min_text_pt':min(p['min_text_pt'] for p in pages),'pdf_links':len(links),'contrast':contrast,'failures':failures,'failed_targets':[c for c in coverage if not c['html'] or not c['pdf']]}))
assert not failures
