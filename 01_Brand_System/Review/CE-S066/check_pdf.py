"""Read-only PDF checks; saves evidence in this review folder."""
from pathlib import Path
from collections import Counter
import json, hashlib, re, ast
import pdfplumber
from pypdf import PdfReader
from PIL import Image

ROOT=Path(__file__).resolve().parents[3]
base=ROOT/'01_Brand_System/Monthly_Series';ev=Path(__file__).resolve().parent
relative=base.relative_to(ROOT)
d=json.loads((base/'source/issue-01-chatgpt.json').read_text())
r=PdfReader(base/'clarity-engine-monthly-01-chatgpt.pdf')
assert len(r.pages)==1
page=r.pages[0]
assert abs(float(page.mediabox.width)-595.276)<.01 and abs(float(page.mediabox.height)-841.89)<.01
text=page.extract_text()
normal=lambda s:re.sub(r'\s+',' ',s).strip()
nt=normal(text)
for s in [d['footer'],d['brief']['prompt'],d['checklist']['prompt'],d['shortcuts']['note'],d['shortcuts']['prompt'],d['shortcuts']['try'],d['fact']['body'],d['fact']['try']]:
    assert normal(s) in nt, 'Missing copy: '+s[:60]
for section in ['habits','shortcuts','followups']:
    for a,b in d[section].get('labels',d[section].get('items',[])):
        assert normal(a) in nt and normal(b) in nt
before=json.loads((ev/'originals'/relative/'source/issue-01-chatgpt.json').read_text())
assert {k:v for k,v in before.items() if k!='version'}=={k:v for k,v in d.items() if k!='version'}
links=[a.get_object()['/A']['/URI'] for a in page.get('/Annots',[]) if a.get_object().get('/A',{}).get('/URI')]
assert links.count(d['signup_url'])==3 and d['sources'][0]['url'] in links and d['sources'][1]['url'] in links
with pdfplumber.open(base/'clarity-engine-monthly-01-chatgpt.pdf') as pdf:
    chars=pdf.pages[0].chars
    assert all(c['x0']>=33 and c['x1']<=562 and c['top']>=0 and c['bottom']<=841.89 for c in chars)
    fontnames=set(c['fontname'] for c in chars)
    colours=Counter(tuple(c['non_stroking_color']) for c in chars)
    # Ignore tiny channel differences in near-neutral charcoal.
    assert all(not(b>.3 and b-red>.1 and b-g>.1) for red,g,b in colours)
    fonts=[]
    for f in page['/Resources']['/Font'].values():
        f=f.get_object()
        if str(f.get('/BaseFont','')).lstrip('/') in fontnames:
            fd=f['/FontDescriptor'].get_object()
            assert fd.get('/FontFile2') or fd.get('/FontFile3')
            fonts.append(str(f['/BaseFont']))
    assert len(fonts)==2
im=Image.open(base/'preview.png').convert('RGB')
purple=0;lime_outside=0
for y in range(im.height):
    for red,g,b in im.crop((0,y,im.width,y+1)).getdata():
        purple+=b>80 and b-red>25 and b-g>25
        if g>200 and red>170 and b<150 and not(742<=y/im.height*841.89<=803):
            lime_outside+=1
assert purple==0 and lime_outside==0
assets=json.loads((ev/'ASSETS_BEFORE.json').read_text())
assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in assets.items())
ast.parse((base/'source/build_monthly.py').read_text())
(ev/'PDF_TEXT.txt').write_text(text)
report={
    'asset':'CE-MONTHLY-001','version':'0.2','status':'Review','date':'2026-10-10 Pacific/Auckland',
    'checks':{'one_a4_page':True,'exact_footer':True,'editorial_content_unchanged':True,'complete_prompts_selectable':True,'custom_labels_and_definitions_selectable':True,'all_characters_within_page':True,'embedded_used_fonts':True,'three_signup_links':True,'official_source_links':True,'no_purple_blue_pixels':True,'lime_confined_to_closing_strip':True,'existing_website_and_kit_unchanged':True,'builder_parses':True},
    'links':links,'embedded_used_fonts':fonts,'page_count':len(r.pages),
    'character_colour_counts':{str(k):v for k,v in colours.items()},
    'purple_blue_pixel_count':purple,'lime_pixels_outside_closing_strip':lime_outside,
    'existing_asset_count':len(assets),'render_size':im.size,
    'visual_inspection':'Final full-page render inspected: aligned rules and column edges, consistent headings, readable complete prompts, no overlap or clipping. One neutral commands band; lime reserved for subscription strip.',
    'qr_scan':'PASS: Apple Vision decoded final preview as https://www.ClarityEngine.co.nz/monthly (separate Swift check).',
    'limits':['No participant or physical print trial','No live ChatGPT prompt execution or new product-claim verification; editorial copy unchanged','Not a verified tagged accessible PDF','/monthly proposed; no live subscription, inbox or unsubscribe test','No publication, sending, account changes, installation, subagents, commit or push']
}
(ev/'CHECKS.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['checks','purple_blue_pixel_count','lime_pixels_outside_closing_strip','existing_asset_count']},indent=2))
