from pathlib import Path
import json,hashlib,subprocess,re
from pypdf import PdfReader,PdfWriter
from pypdf.generic import NameObject,TextStringObject
from PIL import Image,ImageChops
A=Path('01_Brand_System/Review/CE-S109-CATALOGUE-20261012-f19c'); old=Path('01_Brand_System/Review/CE-S106-DOCSYSTEM-20261012-a91c')
f=A/'pdf/component-catalogue-REVIEW.pdf';r=PdfReader(f);w=PdfWriter();w.clone_document_from_reader(r)
for page in w.pages:
 for ref in page.get('/Annots',[]):
  a=ref.get_object().get('/A',{});uri=str(a.get('/URI',''))
  if uri.startswith('file:'):
   if 'report-REVIEW.html' in uri:a[NameObject('/URI')]=TextStringObject('report-REVIEW.pdf#page=10' if '#appendix' in uri else 'report-REVIEW.pdf')
   elif 'workbook-REVIEW.html' in uri:a[NameObject('/URI')]=TextStringObject('workbook-REVIEW.pdf')
   elif 'REVIEW_INDEX.html' in uri:a[NameObject('/URI')]=TextStringObject('../REVIEW_INDEX.html')
w.add_metadata({'/Title':'Clarity Engine | Visual catalogue','/Author':'Clarity Engine','/Subject':'CE-DOC-109 v1.0.2 Review; isolated catalogue corrections'})
tmp=f.with_suffix('.tmp.pdf');w.write(tmp);tmp.replace(f)
for name,pdf in [('before',old/'pdf/component-catalogue-REVIEW.pdf'),('after',f),('no-background',A/'checks/no-background.pdf')]:
 (A/'checks'/name).mkdir(exist_ok=True)
 subprocess.run(['pdftoppm','-r','85','-png',str(pdf),str(A/'checks'/name/'page')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
changed=[]
for n in range(1,17):
 im1=Image.open(A/f'checks/before/page-{n:02}.png').convert('RGB');im2=Image.open(A/f'checks/after/page-{n:02}.png').convert('RGB')
 if ImageChops.difference(im1,im2).getbbox():changed.append(n)
r=PdfReader(f);assert len(r.pages)==16;assert changed==[10,11,13],changed
assert all(t in r.pages[10].extract_text() for t in ['Three stages, in order','01 / Agree','02 / Prepare','03 / Review','Figure 3'])
protected=json.loads((A/'checks/PROTECTED_BEFORE.json').read_text());mismatches=[p for p,h in protected.items() if not Path(p).is_file() or hashlib.sha256(Path(p).read_bytes()).hexdigest()!=h];assert not mismatches,mismatches
(A/'checks/FINAL.json').write_text(json.dumps({'pages':len(r.pages),'changedPages':changed,'pixelIdenticalPages':13,'protectedFiles':len(protected),'protectedMismatches':mismatches,'pdfSHA256':hashlib.sha256(f.read_bytes()).hexdigest(),'figure3StagesPresent':True},indent=2));print((A/'checks/FINAL.json').read_text())
