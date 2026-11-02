from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,hashlib,re
root=Path('01_Brand_System/Website_Mockup_v6');review=Path('01_Brand_System/Review/CE-S073');checks=[];fails=[]
def check(ok,label):
 checks.append(label)
 if not ok:fails.append(label)
class Doc(HTMLParser):
 def __init__(self,s):super().__init__();self.refs=[];self.ids=[];self.books=[];self.h1=0;self.feed(s)
 def handle_starttag(self,t,a):
  a=dict(a)
  if 'id' in a:self.ids.append(a['id'])
  if t=='h1':self.h1+=1
  if t in ['a','link','script','img','source']:
   for k in ['href','src','srcset']:
    if k in a:self.refs.append(a[k])
  if 'data-book' in a:self.books.append(a.get('href'))
docs={p:Doc(p.read_text()) for p in root.rglob('*.html')}
for p,d in docs.items():
 check(d.h1==1,f'{p}: one heading');check(len(set(d.ids))==len(d.ids),f'{p}: unique IDs')
 check(all(b=='https://cal.com/brad-friis/ai-for-business' for b in d.books),f'{p}: exact booking')
 for ref in d.refs:
  u=urlsplit(ref)
  if u.scheme or u.netloc:continue
  target=(p.parent/unquote(u.path)).resolve() if u.path else p.resolve()
  if target.is_dir():target=target/'index.html'
  check(target.exists(),f'{p}: target {ref}')
  if u.fragment and target.exists() and target.suffix=='.html':check(unquote(u.fragment) in Doc(target.read_text()).ids,f'{p}: fragment {ref}')
 check('\u2014' not in p.read_text(),f'{p}: no em dashes')
for p in root.rglob('*.svg'):
 import xml.etree.ElementTree as ET
 try:ET.parse(p);ok=True
 except Exception:ok=False
 check(ok,f'{p}: valid SVG')
old=json.loads((review/'PRESERVED_BEFORE.json').read_text())
for f,h in old.items():check(hashlib.sha256(Path(f).read_bytes()).hexdigest()==h,f'{f}: preserved')
for p in (root/'downloads').rglob('*'):
 if p.is_file():check(p.read_bytes()==(Path('01_Brand_System/Website_Mockup_v5')/p.relative_to(root)).read_bytes(),f'{p}: PDF/download unchanged')
s=(root/'site.js').read_text();check(not re.search(r'fetch\(|XMLHttpRequest|sendBeacon|localStorage|sessionStorage|document.cookie|console\.',s),'No form network/storage/logging calls')
check("addEventListener('scroll'" not in s,'No scroll behaviour');check('IntersectionObserver' not in s,'No reveal behaviour')
check((root/'assets/clarity-engine-logomark.png').read_bytes()==Path('01_Brand_System/Website_Mockup_v5/assets/clarity-engine-logomark.png').read_bytes(),'Authentic logo bytes intact')
check(len(list(root.glob('assets/*-*.svg')))>=10,'Substantial original graphics present')
result={'checks':len(checks),'routes':len(docs),'preserved':len(old),'failures':fails,'passed':not fails};(review/'STATIC_CHECKS.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
