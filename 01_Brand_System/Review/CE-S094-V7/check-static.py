from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,hashlib,re,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[3];review=Path(__file__).resolve().parent;site=root/'01_Brand_System/Website_Mockup_v7';v6=root/'01_Brand_System/Website_Mockup_v6';failures=[];count=0
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def check(ok,label):
 global count
 count+=1
 if not ok:failures.append(label)
class Doc(HTMLParser):
 def __init__(self,s):super().__init__();self.refs=[];self.ids=[];self.h1=0;self.text=[];self.hidden=0;self.feed(s)
 def handle_starttag(self,t,a):
  a=dict(a)
  if t in ['script','style']:self.hidden+=1
  if t=='h1':self.h1+=1
  if 'id' in a:self.ids.append(a['id'])
  if t in ['a','link','script','img','source']:
   for k in ['href','src','srcset']:
    if k in a:self.refs.append(a[k])
 def handle_endtag(self,t):
  if t in ['script','style']:self.hidden-=1
 def handle_data(self,s):
  if not self.hidden and s.strip():self.text.append(s.strip())
docs={p:Doc(p.read_text()) for p in site.rglob('*.html')}
for p,d in docs.items():
 check(d.h1==1,f'{p.relative_to(site)}: one h1');check(len(d.ids)==len(set(d.ids)),f'{p}: unique IDs')
 for ref in d.refs:
  u=urlsplit(ref)
  if u.scheme or u.netloc:continue
  target=(p.parent/unquote(u.path)).resolve() if u.path else p.resolve()
  if target.is_dir():target=target/'index.html'
  check(target.exists(),f'{p.relative_to(site)}: target {ref}')
  if u.fragment and target.exists() and target.suffix=='.html':check(unquote(u.fragment) in Doc(target.read_text()).ids,f'{p}: fragment {ref}')
 check('\u2014' not in p.read_text(),f'{p}: no em dashes')
for p in site.rglob('*.svg'):ET.parse(p);count+=1
old=Doc((v6/'index.html').read_text());new=docs[site/'index.html']
check(old.text==new.text,'Homepage text unchanged');check(old.refs==new.refs,'Homepage references unchanged');check(old.ids==new.ids,'Homepage IDs unchanged')
changed=[];copied=[]
for p in v6.rglob('*'):
 if not p.is_file():continue
 rel=p.relative_to(v6);q=site/rel
 if p.read_bytes()==q.read_bytes():copied.append(str(rel))
 else:changed.append(str(rel))
check(sorted(changed)==['README.md','home.css','index.html'],'Only expected v7 source files differ')
base=json.loads((review/'BASELINE.json').read_text());drift=[p for p,digest in base['protected'].items() if not (root/p).exists() or h(root/p)!=digest]
check(not drift,'Protected v6/prior font and correction evidence unchanged')
fontindex=json.loads((review/'INSTRUMENT_SOURCE_INDEX.json').read_text())
# The saved index is a list of source objects.
for r in fontindex:
 if 'InstrumentSans-variable.ttf' in r.get('path',''):check(h(site/'assets/fonts/instrument-sans.ttf')==r['sha256'],'Instrument bytes match official source record')
css=(site/'home.css').read_text()
for ref in re.findall(r"url\(['\"]?([^)'\"]+)",css):check((site/ref).exists(),f'CSS asset {ref}')
check('font-stretch: 75% 100%' in css and 'font-weight: 400 700' in css,'Instrument supported axes declared')
check('fetch(' not in (site/'site.js').read_text(),'No added network form delivery')
def lum(hex):
 v=[int(hex[i:i+2],16)/255 for i in [1,3,5]];v=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v];return sum(a*b for a,b in zip(v,[.2126,.7152,.0722]))
contrast=[]
for name,fg,bg,threshold in [('body','#1c1b1f','#f9f6f0',4.5),('nav','#666267','#f9f6f0',4.5),('hero copy','#dedbdf','#1c1b1f',4.5),('white headings and controls','#ffffff','#1c1b1f',4.5),('highlight','#ffd64e','#1c1b1f',4.5),('yellow sections','#1c1b1f','#ffd64e',4.5),('focus on paper','#916600','#f9f6f0',3),('focus on yellow','#916600','#ffd64e',3),('hero focus','#ffd64e','#1c1b1f',3)]:
 a,b=sorted([lum(fg),lum(bg)]);ratio=(b+.05)/(a+.05);contrast.append({'role':name,'foreground':fg,'background':bg,'ratio':round(ratio,2),'threshold':threshold});check(ratio>=threshold,'Contrast: '+name)
result={'checks':count,'htmlRoutes':len(docs),'protectedFiles':len(base['protected']),'protectedDrift':drift,'v7ChangedCopies':changed,'v7IdenticalCopies':copied,'pdfFilesPreserved':len(list((site/'downloads').glob('*.pdf'))),'contrast':contrast,'failures':failures,'passed':not failures}
(review/'STATIC_CHECKS.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='v7IdenticalCopies'},indent=2));assert not failures
