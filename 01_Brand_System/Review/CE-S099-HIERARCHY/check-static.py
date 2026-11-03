from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import hashlib,json
root=Path.cwd();site=root/'01_Brand_System/Website_Mockup_v8';out=root/'01_Brand_System/Review/CE-S099-HIERARCHY'
class Page(HTMLParser):
 def __init__(self,s):
  super().__init__();self.ids=[];self.refs=[];self.h1=0;self.feed(s)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag=='h1':self.h1+=1
  for attr in ['href','src']:
   if attr in a:self.refs.append(a[attr])
pages={p:Page(p.read_text()) for p in site.rglob('*.html')};errors=[];refs=0
for p,page in pages.items():
 if len(page.ids)!=len(set(page.ids)):errors.append(str(p)+': duplicate id')
 if page.h1!=1:errors.append(str(p)+': h1 count '+str(page.h1))
 for ref in page.refs:
  u=urlsplit(ref)
  if u.scheme or u.netloc:continue
  q=(p.parent/unquote(u.path)).resolve() if u.path else p
  refs+=1
  if not q.exists():errors.append(str(p)+': missing '+ref)
  elif u.fragment and q in pages and unquote(u.fragment) not in pages[q].ids:errors.append(str(p)+': missing fragment '+ref)
phrase='Independent consultancy. Provider names and logos belong to their owners. No affiliation or endorsement implied.'
remaining=[str(p.relative_to(root)) for p in pages if phrase in p.read_text()]
baseline=json.loads((out/'BASELINE.json').read_text());protected=baseline.get('v7',{})
changed_protected=[p for p,h in protected.items() if hashlib.sha256((root/p).read_bytes()).hexdigest()!=h]
changed=[p for p,h in baseline['site'].items() if hashlib.sha256((root/p).read_bytes()).hexdigest()!=h]
new=[str(p.relative_to(root)) for p in site.rglob('*') if p.is_file() and str(p.relative_to(root)) not in baseline['site']]
footer_only=[]
for rel in changed:
 if not rel.endswith('.html') or rel=='01_Brand_System/Website_Mockup_v8/index.html' or rel.endswith('/services.html'):continue
 before=(out/'originals/Website_Mockup_v8'/Path(rel).relative_to(site.relative_to(root))).read_text()
 after=(root/rel).read_text()
 if before.replace('<span>'+phrase+'</span>','').replace(phrase,'')!=after:errors.append(rel+': unexpected supporting page edits')
 else:footer_only.append(rel)
result={'html_routes':len(pages),'local_references':refs,'errors':errors,'footer_phrase_remaining':remaining,'v7_fingerprints_checked':len(protected),'v7_changed':changed_protected,'changed_site_files':changed,'new_site_files':new,'footer_only_supporting_pages':footer_only}
(out/'STATIC_CHECKS.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
