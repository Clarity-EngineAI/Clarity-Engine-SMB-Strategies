from pathlib import Path
import json,subprocess,re
import pdfplumber
from PIL import Image,ImageOps,ImageDraw
r=Path(__file__).resolve().parent.parent;out=r/'Checks/print-variants';records=[];violations=[]
files=list((r/'Samples').rglob('*.pdf'))+[r/'tests/runs/final/SAMPLE_PRINT.pdf']+list(out.glob('*.pdf'))
for p in files:
 with pdfplumber.open(p) as doc:
  for i,page in enumerate(doc.pages,1):
   words=page.extract_words();assert abs(page.width-595.28)<1 and abs(page.height-841.89)<1
   text=page.extract_text() or '';assert 'Clarity Engine' in text
   if p.name!='Document_Style_Sample.pdf' and p.name!='sample-no-background.pdf': assert re.search(rf'\b{i} / {len(doc.pages)}\b',text), (p,i,'page counter missing')
   body=[w for w in words if w['top']>=35 and w['bottom']<=page.height-30]
   bad=[w for w in body if w['x0']<50 or w['x1']>page.width-50 or w['top']<39 or w['bottom']>page.height-33]
   if bad:violations.append({'file':str(p.relative_to(r)),'page':i,'words':bad})
  records.append({'file':str(p.relative_to(r)),'pages':len(doc.pages),'A4':True,'brandEveryPage':True,'runningCounters':p.name not in ['Document_Style_Sample.pdf','sample-no-background.pdf']})
  if p.name=='table-stress.pdf':
   assert len(doc.pages)>1
   for page in doc.pages: assert 'Record number' in page.extract_text() and 'Details to check' in page.extract_text()
assert not violations,violations
for p in out.glob('*.pdf'):
 folder=out/p.stem;folder.mkdir(exist_ok=True);subprocess.run(['/opt/homebrew/bin/pdftoppm','-scale-to','1000','-png',str(p),str(folder/'page')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
for p in sorted((r/'Checks/renders/Document_Style_Sample').glob('page-*.png')):ImageOps.grayscale(Image.open(p)).save(out/('greyscale-'+p.name))
images=[*sorted(out.glob('greyscale-*.png')),*sorted((out/'sample-no-background').glob('page-*.png')),*sorted((out/'table-stress').glob('page-*.png'))]
sheet=Image.new('RGB',(1440,728*((len(images)+2)//3)),'#ddd');d=ImageDraw.Draw(sheet)
for i,p in enumerate(images):
 im=Image.open(p).convert('RGB');im.thumbnail((460,670));x=(i%3)*480+10;y=(i//3)*728+32;sheet.paste(im,(x,y));d.text((x,y-22),p.parent.name+'/'+p.name,fill='black')
sheet.save(out/'VARIANT_OVERVIEW.png')
(r/'Checks/PRINT_VERIFICATION.json').write_text(json.dumps({'status':'PASS','pageCount':sum(x['pages'] for x in records),'outputs':records,'bodyMarginViolations':violations,'tableHeadersRepeated':True,'limits':['PDF extraction supplements visual inspection','Running margin boxes verified in Chrome155 only','Physical printing and PDF-UA unverified']},indent=2))
print('PASS',len(records),'PDFs',sum(x['pages'] for x in records),'pages; A4/body bounds/running metadata/table headers')
