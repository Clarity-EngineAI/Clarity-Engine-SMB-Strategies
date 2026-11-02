from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,re,hashlib
root=Path('01_Brand_System/Website_Mockup_v5').resolve();out=Path('01_Brand_System/Review/CE-S071');errors=[];checks=0;targets=0
class Page(HTMLParser):
 def __init__(self,s):super().__init__();self.items=[];self.ids=[];self.feed(s)
 def handle_starttag(self,t,a):
  d=dict(a);self.items.append((t,d))
  if 'id' in d:self.ids.append(d['id'])
for p in root.rglob('*.html'):
 s=p.read_text();doc=Page(s);checks+=1
 if len(doc.ids)!=len(set(doc.ids)):errors.append([str(p),'Duplicate id'])
 if '—' in s:errors.append([str(p),'Em dash'])
 for tag,a in doc.items:
  href=a.get('href') or a.get('src')
  if not href:continue
  url=urlsplit(href)
  if url.scheme or url.netloc:continue
  target=(p.parent/unquote(url.path)).resolve() if url.path else p
  if target.is_dir():target=target/'index.html'
  targets+=1;checks+=1
  if not target.exists():errors.append([p.name,href,'Missing file']);continue
  if url.fragment and target.suffix=='.html' and unquote(url.fragment) not in Page(target.read_text()).ids:errors.append([p.relative_to(root).as_posix(),href,'Missing fragment'])
 for form in re.findall(r'<form\b.*?</form>',s,re.S):
  checks+=1
  if not re.search(r'<fieldset\s+disabled',form):errors.append([str(p),'Form missing disabled fallback'])
  if re.search(r'\b(action|method)\s*=',form):errors.append([str(p),'Unexpected live form action'])
js='\n'.join(p.read_text() for p in root.glob('*.js')); checks+=1
if re.search(r'localStorage|sessionStorage|document.cookie|fetch\(|XMLHttpRequest|sendBeacon|console\.',js):errors.append(['JS','Unexpected storage/network/logging'])
old=json.loads((out/'PRESERVED_BEFORE.json').read_text());changed=[f for f,h in old.items() if not Path(f).exists() or hashlib.sha256(Path(f).read_bytes()).hexdigest()!=h];checks+=len(old)
if changed:errors.append(['Preserved originals changed',changed])
result={'passed':not errors,'checks':checks,'local_targets':targets,'preserved_files':len(old),'errors':errors,'no_javascript':'Static navigation and exact booking href present; forms disabled until handlers installed. Runtime JS-off test not performed.'};(out/'STATIC_CHECKS.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result));raise SystemExit(bool(errors))
