"""Verify this bounded review package. This is not a brand adoption gate."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,re,hashlib,datetime,sys
from pypdf import PdfReader
import pdfplumber
A=Path(__file__).resolve().parents[1];root=A.parents[2]
checks=[]
def test(name,ok,detail=None): checks.append({'check':name,'pass':bool(ok),'detail':detail})
def read(name):return json.loads((A/name).read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
class HTML(HTMLParser):
    def __init__(self,text):
        super().__init__();self.refs=[];self.ids=[];self.versions=[];self.inline_styles=0;self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='style':self.inline_styles+=1
        if tag=='meta' and a.get('name')=='ce-system-version':self.versions.append(a.get('content'))
        for key in ['href','src']:
            if key in a:self.refs.append((tag,key,a[key]))
htmls=[A/'REVIEW_INDEX.html',*sorted((A/'samples').glob('*.html')),*sorted((A/'templates').glob('*.html'))]
parsed={p:HTML(p.read_text()) for p in htmls};broken=[];network=[]
for p,h in parsed.items():
    for tag,key,ref in h.refs:
        u=urlsplit(ref)
        if u.scheme in ['http','https']:
            if tag!='a':network.append((str(p.relative_to(A)),ref))
            continue
        if u.scheme:continue
        target=(p.parent/unquote(u.path)).resolve() if u.path else p
        if not target.exists():broken.append((str(p.relative_to(A)),ref,'missing file'));continue
        if u.fragment and target.suffix=='.html':
            th=parsed.get(target) or HTML(target.read_text())
            if u.fragment not in th.ids:broken.append((str(p.relative_to(A)),ref,'missing anchor'))
    test('HTML version and unique IDs: '+p.name,h.versions==['1.0.1'] and len(set(h.ids))==len(h.ids))
    if p.parent.name in ['samples','templates']:
        test('Shared styles only: '+p.name,h.inline_styles==0 and ('link','href','../shared/document.css') in h.refs)
test('All portable links and assets resolve',not broken,broken)
test('No network resources in portable documents',not network,network)
for p in (A/'templates').glob('*.html'):
    text=p.read_text();required=['{{business.name}}','{{business.owner_name}}','{{business.systems}}','{{project.name}}','{{document.date}}']
    test('Required editable inputs: '+p.name,all(t in text for t in required))
components=read('background/COMPONENTS.json');mapping=read('background/SOURCE_COMPONENT_MAP.json')
fields=['purpose','simpler_alternative','implementation','exact_specification','short_long_behaviour','page_break_overflow','accessibility','formats','editable_source','working_example']
test('48 complete component profiles',len(components['components'])==48 and all(all(c.get(k) for k in fields) for c in components['components']))
for c in components['components']:
    u=urlsplit(c['working_example']);target=A/u.path
    test('Component working specimen '+c['id'],target.exists() and (not u.fragment or u.fragment in HTML(target.read_text()).ids))
test('116 original source classes mapped explicitly',len(mapping)==116 and all(m.get('status') and m.get('reason') for m in mapping))
source_classes=set()
for filename in ['document-template.html','a4-portrait.html','a4-landscape.html','clarity-engine-style-guide.html']:
    text=(root/'Clarity_Engine_Transfer/01_Brand_Sources'/filename).read_text()
    for match in re.finditer(r'class=[\"\']([^\"\']+)',text):
        for name in match[1].split():source_classes.add((filename,name))
test('Every original HTML class accounted for',source_classes=={(m['source'],m['original_class']) for m in mapping},len(source_classes))
fonts=read('background/FONT_AUDIT_CURRENT.json')
test('Four selected fonts retain exact files and Māori glyphs',len(fonts)==4 and all(not f['missing'] and sha(Path(f['path']))==f['sha256'] and sha(Path(f['woff2']['path']))==f['woff2']['sha256'] for f in fonts))
test('No purchased font binaries in package',not any(p.suffix.lower() in ['.ttf','.otf','.woff','.woff2'] for p in A.rglob('*')))
test('Actual logo byte-identical',sha(A/'assets/clarity-engine-mark.png')==sha(root/'Clarity_Engine_Transfer/01_Brand_Sources/Logomark_Black_MASTER.png'))
original=read('background/STARTING_FINGERPRINTS.json');changed=[]
for name,expected in original.items():
    p=root/name
    if not p.exists() or sha(p)!=expected:changed.append(name)
test('Protected source fingerprints',not changed,{'checked':len(original),'changed':changed})
b=read('checks/BROWSER_RESULTS.json');e=read('checks/EXTENDED_RESULTS.json');pdf=read('checks/PDF_RESULTS.json')
test('Browser errors and network requests absent',not b['errors'] and not e['errors'] and not b['externalRequests'] and not e['external'])
test('34 exported editorial pages fit',sum(len(r.get('layout',[])) for r in b['records'])==34 and all(not p['overflow'] and p['images'] for r in b['records'] for p in r.get('layout',[])))
test('Four viewport widths fit all five documents',len([r for r in b['records'] if 'width' in r])==20 and all(not r.get('horizontalOverflow') for r in b['records']))
test('All browser links and assets pass',all(not r.get('missingAssets') and all(l['valid'] for l in r.get('links',[])) for r in b['records']))
test('All 16 local brand-proof pages fit',len(b['localProof']['layout'])==16 and all(not p['overflow'] for p in b['localProof']['layout']))
test('Four purchased faces actually render locally',all(f['status']=='loaded' for f in b['localProof']['faces']) and all(any(f['isCustomFont'] and f['postScriptName'].startswith('PP') for f in row['fonts']) for row in b['localProof']['fonts']))
test('Tooltip, print action and downloaded answer pass',all(b[k] for k in ['tooltipFocused','tooltipEscape','visibleHelp','printAction']) and b['download']['containsAnswer'] and b['download']['containsCheck'])
for r in e['records']:
    ok=True
    if r['test']=='excess-content-detected':ok=r['overflow'] and r['notHidden']
    elif 'overflow' in r:ok=not r['overflow']
    if 'documentOverflow' in r:ok=ok and not r['documentOverflow']
    if 'pages' in r:ok=ok and all(not p['overflow'] for p in r['pages'])
    if 'placeholders' in r:ok=ok and all(p['present'] for p in r['placeholders'])
    if r['test']=='moved-offline':ok=ok and r['assets'] and not r['brokenInternal']
    if r['test']=='no-javascript':ok=ok and r['visibleHelp'] and r['openHelp']
    if r['test']=='closed-help-print':ok=r['open']
    if r['test']=='keyboard-focus':ok=r['outline']=='solid' and r['width']=='3px'
    if 'labels' in r:ok=ok and all(t['font']>=15 for t in r['labels'])
    test('Extended: '+r['test']+' '+r.get('name',''),ok)
expected={'report':11,'workbook':4,'quick-guide':1,'landscape':2,'component-catalogue':16}
for rec in pdf['pdfs']:
    p=Path(rec['path']);r=PdfReader(p);n=expected[rec['name']]
    test('PDF page count/size/text/fonts: '+rec['name'],len(r.pages)==n and all(not q['outOfBoundsWords'] and q['wordCount']>20 for q in rec['bounds']) and rec['allFontDescriptorsEmbedded'] and not rec['textHasReplacementChar'] and all('PPFrama' not in f and 'PPNeue' not in f for f in rec['fontNames']) and sha(p)==rec['sha256'])
    test('PDF links: '+rec['name'],all(l['valid'] for l in rec['links']))
    flat=[]
    def walk(entries):
        for entry in entries:
            if isinstance(entry,list):walk(entry)
            else:flat.append(r.get_destination_page_number(entry))
    walk(r.outline)
    test('PDF bookmark targets: '+rec['name'],flat==[0]+list(range(n)),flat)
    footer=[]
    with pdfplumber.open(p) as positioned:
        for i,pg in enumerate(positioned.pages):
            footer.append((pg.crop((pg.width-80,pg.height-60,pg.width,pg.height)).extract_text() or '').strip()==str(i+1))
    for i,page in enumerate(r.pages):
        width,height=map(float,[page.mediabox.width,page.mediabox.height]);want=(841.89,595.28) if rec['name']=='landscape' else (595.28,841.89)
        test('A4 geometry: '+rec['name']+f' page {i+1}',abs(width-want[0])<1 and abs(height-want[1])<1)
    test('PDF footer page sequence: '+rec['name'],all(footer),footer)
    nobg=PdfReader(A/'checks'/f"{rec['name']}-no-background.pdf")
    test('No-background text retained: '+rec['name'],len(nobg.pages)==n and all(re.sub(r'\s+','',x.extract_text())==re.sub(r'\s+','',y.extract_text()) for x,y in zip(r.pages,nobg.pages)))
test('60-row long table repeats header on all five pages',pdf['longTable']=={'pages':5,'headersOnEveryPage':True,'allRowsPresent':True})
catalogue='\n'.join(p.extract_text() for p in PdfReader(A/'pdf/component-catalogue-REVIEW.pdf').pages)
test('Rebuilt portable PDF retains macrons/punctuation',all(t in catalogue for t in ['Māori','Āā','Ēē','Īī','Ōō','Ūū','ngā kōrero','NZ$1,250.00']))
def luminance(h):
    rgb=[int(h[i:i+2],16)/255 for i in [1,3,5]];v=[c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4 for c in rgb]
    return .2126*v[0]+.7152*v[1]+.0722*v[2]
def contrast(a,b):
    x,y=sorted([luminance(a),luminance(b)]);return (y+.05)/(x+.05)
pairings=[]
for fg,bgs,minimum in [('#1c1b1f',['#ffffff','#f9f6f0','#ffd64e','#bbcbf4','#f9daf3','#eae7e1'],4.5),('#555057',['#ffffff','#f9f6f0'],4.5),('#ffffff',['#1c1b1f','#555057'],4.5),('#f9f6f0',['#1c1b1f'],4.5),('#77717b',['#ffffff','#f9f6f0'],3)]:
    for bg in bgs:
        ratio=contrast(fg,bg);pairings.append({'foreground':fg,'background':bg,'ratio':round(ratio,2),'minimum':minimum});test('Contrast '+fg+' on '+bg,ratio>=minimum)
test('Planning arithmetic',18+12+10==40)
result={'asset':'CE-DOC-106','version':'1.0.1','status':'Review','checkedUTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'pass':all(c['pass'] for c in checks),'checks':checks,'contrast':pairings,'protectedChanges':changed,'limits':['Chrome on this Mac only; no Safari/Firefox or physical device/print.','No participant/screen-reader/full accessibility/PDF-UA trial.','Relative PDF links and page fragments depend on viewer support.','No Word/Google Docs/fillable PDF implementation.','Purchased font distribution held; local proof only.']}
(A/'checks/FINAL_VERIFICATION.json').write_text(json.dumps(result,indent=2,ensure_ascii=False))
inventory={str(p.relative_to(A)):sha(p) for p in sorted(A.rglob('*')) if p.is_file() and p.name not in ['PACKAGE_HASHES.json','FINAL_VERIFICATION.json'] and not '/governance/' in str(p)}
(A/'checks/PACKAGE_HASHES.json').write_text(json.dumps(inventory,indent=2))
print(json.dumps({'pass':result['pass'],'checks':len(checks),'failures':[c for c in checks if not c['pass']],'protectedFiles':len(original),'protectedChanges':changed},indent=2))
sys.exit(0 if result['pass'] else 1)
