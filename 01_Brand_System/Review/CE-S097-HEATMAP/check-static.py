from pathlib import Path
from html.parser import HTMLParser
import hashlib,json,re
root=Path.cwd();review=root/'01_Brand_System/Review/CE-S097-HEATMAP';site=root/'01_Brand_System/Website_Mockup_v8';old=root/'01_Brand_System/Website_Mockup_v7'
class Page(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.refs=[];self.h1=0
 def handle_starttag(self,t,a):
  d=dict(a)
  if 'id' in d:self.ids.append(d['id'])
  if t=='h1':self.h1+=1
  for k in ('src','href'):
   if k in d:self.refs.append(d[k])
parsed={}
for p in site.rglob('*.html'):
 x=Page();x.feed(p.read_text());parsed[p.resolve()]=x
broken=[];fragments=[];duplicates=[];h1=[]
for p,x in parsed.items():
 if len(x.ids)!=len(set(x.ids)):duplicates.append(str(p.relative_to(site)))
 if x.h1!=1:h1.append(str(p.relative_to(site)))
 for ref in x.refs:
  if re.match(r'^(?:[a-z]+:|//)',ref):continue
  raw,_,frag=ref.partition('#');raw=raw.split('?')[0]
  target=(p.parent/raw).resolve() if raw else p
  if not target.exists():broken.append({'page':str(p.relative_to(site)),'ref':ref})
  if frag and target in parsed and frag not in parsed[target].ids:fragments.append({'page':str(p.relative_to(site)),'ref':ref})
base=json.loads((review/'BASELINE.json').read_text())
changed=[p for p,h in base['v7'].items() if hashlib.sha256((root/p).read_bytes()).hexdigest()!=h]
a=(old/'index.html').read_text();b=(site/'index.html').read_text()
header=lambda s:re.search(r'<header class="header">.*?</header>',s).group()
heading=lambda s:re.search(r'<h1 id="hero-heading">.*?</h1>',s).group()
support=[str(p.relative_to(old)) for p in old.rglob('*') if p.is_file() and str(p.relative_to(old)) not in ['index.html','README.md'] and p.read_bytes()!=(site/p.relative_to(old)).read_bytes()]
text= re.sub(r'<[^>]*>',' ',b)
labels=[x for x in ['fictional example','test version','development version','not approved','draft'] if x in text.lower()]
result={'date':'2026-10-12','htmlRoutes':len(parsed),'brokenLocalReferences':broken,'brokenFragments':fragments,'duplicateIds':duplicates,'wrongH1Counts':h1,'headerIdentical':header(a)==header(b),'mainHeadingIdentical':heading(a)==heading(b),'priorV7Changed':changed,'copiedSupportingFilesChanged':support,'readerLabelMatches':labels,'newImages':[{'file':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in site.glob('assets/people-*.webp')]}
assert not any([broken,fragments,duplicates,h1,changed,support,labels]) and result['headerIdentical'] and result['mainHeadingIdentical'],result
(review/'STATIC_CHECKS.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
