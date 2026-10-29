from pathlib import Path
import re,json,subprocess,hashlib
from html import unescape
from pypdf import PdfReader,PdfWriter
from pypdf.generic import NameObject,TextStringObject
import pdfplumber
A=Path(__file__).parents[1];records=[]
for name in ['report','workbook','quick-guide','landscape','component-catalogue']:
 f=A/'pdf'/f'{name}-REVIEW.pdf';html=(A/'samples'/f'{name}-REVIEW.html').read_text();parts=re.split(r'<section class="page[^>]*>',html)[1:];titles=[]
 for part in parts:
  t=re.search(r'<h[12][^>]*>(.*?)</h[12]>',part,re.S);titles.append(unescape(re.sub('<[^>]+>',' ',t[1] if t else 'Document')).strip())
 reader=PdfReader(f);writer=PdfWriter();writer.clone_document_from_reader(reader);writer.root_object.pop(NameObject('/Outlines'),None)
 parent=writer.add_outline_item('Clarity Engine | '+name.replace('-',' ').title(),0)
 for i,t in enumerate(titles):writer.add_outline_item(f'{i+1:02} | {t}',i,parent=parent)
 rewritten=[]
 for page in writer.pages:
  for annot in page.get('/Annots',[]):
   a=annot.get_object();action=a.get('/A',{});uri=str(action.get('/URI',''))
   if uri.startswith('file:'):
    if 'workbook-REVIEW.html' in uri:target='workbook-REVIEW.pdf'
    elif 'report-REVIEW.html' in uri:target='report-REVIEW.pdf#page=10' if '#appendix' in uri else 'report-REVIEW.pdf'
    elif 'REVIEW_INDEX.html' in uri:target='../REVIEW_INDEX.html'
    else:target=None
    if target:action[NameObject('/URI')]=TextStringObject(target);rewritten.append({'from':uri,'to':target})
 writer.add_metadata({'/Title':'Clarity Engine | '+name.replace('-',' ').title(),'/Author':'Clarity Engine','/Subject':'CE-DOC-106 v1.0.1 portable typography','/Creator':'Clarity Engine HTML document system'})
 temp=f.with_suffix('.tmp.pdf');writer.write(temp);temp.replace(f)
 r=PdfReader(f);named=r.named_destinations;links=[];fontnames=set();fontflags=[]
 for i,page in enumerate(r.pages):
  for fontref in page.get('/Resources',{}).get('/Font',{}).values():
   font=fontref.get_object();fontnames.add(str(font.get('/BaseFont','')))
   desc=font.get('/FontDescriptor')
   if not desc and font.get('/DescendantFonts'):desc=font['/DescendantFonts'][0].get_object().get('/FontDescriptor')
   if desc:fontflags.append(any(k in desc.get_object() for k in ['/FontFile','/FontFile2','/FontFile3']))
  for ar in page.get('/Annots',[]):
   a=ar.get_object();dest=a.get('/Dest');action=a.get('/A',{});uri=str(action.get('/URI',''))
   if isinstance(dest,str):
    key=str(dest).lstrip('/');valid=key in named or str(dest) in named
    d=named.get(key,named.get(str(dest)));target=r.get_destination_page_number(d) if d else None
    links.append({'page':i+1,'kind':'internal','dest':str(dest),'valid':valid,'targetPage':target+1 if target is not None else None})
   elif uri:links.append({'page':i+1,'kind':'uri','uri':uri,'valid':(f.parent/uri.split('#')[0]).exists() if not uri.startswith('http') else True})
 with pdfplumber.open(f) as pdf:
  bounds=[];texts=[]
  for i,page in enumerate(pdf.pages):
   words=page.extract_words();bad=[w['text'] for w in words if w['x0']<0 or w['top']<0 or w['x1']>float(page.width)+1 or w['bottom']>float(page.height)+1]
   bounds.append({'page':i+1,'widthPt':float(page.width),'heightPt':float(page.height),'outOfBoundsWords':bad,'wordCount':len(words)})
   texts.append(page.extract_text() or '')
 notes={'name':name,'path':str(f),'pages':len(r.pages),'expectedPages':len(titles),'pageTitles':titles,'fontNames':sorted(fontnames),'allFontDescriptorsEmbedded':all(fontflags),'links':links,'outlineChildren':len(titles),'namedDestinations':len(named),'bounds':bounds,'textHasReplacementChar':any('\ufffd' in t for t in texts),'hasMacrons':any('Māori' in t or 'ngā' in t for t in texts),'tagged':bool(r.trailer['/Root'].get('/StructTreeRoot')),'rewrittenCrossLinks':rewritten,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()}
 records.append(notes)
 subprocess.run(['pdftoppm','-r','105','-png',str(f),str(A/'checks/renders'/name)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
long=PdfReader(A/'checks/long-table-flow.pdf');longtxt=[p.extract_text() for p in long.pages]
(A/'checks/PDF_RESULTS.json').write_text(json.dumps({'pdfs':records,'longTable':{'pages':len(long.pages),'headersOnEveryPage':all('Source check' in t and 'Who' in t for t in longtxt),'allRowsPresent':all(f'{i:02}' in '\n'.join(longtxt) for i in range(1,61))}},indent=2,ensure_ascii=False))
print(json.dumps({'totalPages':sum(r['pages'] for r in records),'pdfs':[{k:r[k] for k in ['name','pages','expectedPages','allFontDescriptorsEmbedded','tagged']} for r in records],'invalidLinks':[(r['name'],l) for r in records for l in r['links'] if not l['valid']],'longTableHeaders':all('Source check' in t for t in longtxt)},indent=2))
