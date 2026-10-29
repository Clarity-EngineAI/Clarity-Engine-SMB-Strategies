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
    assert all(c['x0']>=37.9 and c['x1']<=557.4 and c['top']>=23 and c['bottom']<=814 for c in chars)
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
        if g>200 and red>170 and b<150 and not(726<=y/im.height*841.89<=784):
            lime_outside+=1
assert purple==0 and lime_outside==0
assets=json.loads((ev/'ASSETS_BEFORE.json').read_text())
assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in assets.items())
ast.parse((base/'source/build_monthly.py').read_text())
layout=json.loads((base/'clarity-engine-monthly-01-chatgpt.layout.json').read_text())
# All authored text blocks and the icon must be separate in two dimensions.
for i,a in enumerate(layout):
    for b in layout[i+1:]:
        dx=min(a['x']+a['width'],b['x']+b['width'])-max(a['x'],b['x'])
        dy=min(a['bottom'],b['bottom'])-max(a['top'],b['top'])
        assert dx < .01 or dy < .01, (a['text'][:40],b['text'][:40],dx,dy)
icon=next(v for v in layout if v['kind']=='icon')
feature=[v for v in layout if v['kind']=='paragraph' and 621<=v['top']<727]
assert len(feature)==4 and all(v['x']>=icon['x']+icon['width']+12 for v in feature)
# Verify matched title/body grid edges across the two pairs of lessons.
for k1,k2 in [('brief','checklist'),('habits','followups')]:
    a=next(v for v in layout if v['text']==d[k1]['title'])
    b=next(v for v in layout if v['text']==d[k2]['title'])
    assert (a['x'],a['width'])==(b['x'],b['width'])
footer=next(v for v in layout if v['text']==d['footer'])
assert 841.89-footer['bottom']>=28
labels=[next(v for v in layout if v['text']==label) for label,_ in d['shortcuts']['labels']]
assert len({v['top'] for v in labels})==1
previous_txt=(ev/'originals'/relative/'clarity-engine-monthly-01-chatgpt.txt').read_text()
assert previous_txt.replace('v0.2 Review','v0.3 Review')==(base/'clarity-engine-monthly-01-chatgpt.txt').read_text()
preserved=json.loads((ev/'PRESERVED.json').read_text())
assert all(hashlib.sha256((ev/'originals'/p).read_bytes()).hexdigest()==h for p,h in preserved.items())
(ev/'PDF_TEXT.txt').write_text(text)
report={
    'asset':'CE-MONTHLY-001','version':'0.3','status':'Review','date':'2026-10-10 Pacific/Auckland',
    'checks':{'one_a4_page':True,'exact_footer':True,'editorial_content_unchanged':True,'complete_prompts_selectable':True,'custom_labels_and_definitions_selectable':True,'all_characters_within_page':True,'embedded_used_fonts':True,'three_signup_links':True,'official_source_links':True,'no_purple_blue_pixels':True,'lime_confined_to_closing_strip':True,'existing_website_and_kit_unchanged':True,'builder_parses':True,'no_text_block_or_icon_overlap':True,'full_feature_clears_bulb_by_12pt':True,'matching_lesson_column_edges':True,'command_labels_share_baseline':True,'footer_bottom_inset_above_28pt':True,'previous_version_preserved':True,'text_companion_unchanged_except_version':True},
    'links':links,'embedded_used_fonts':fonts,'page_count':len(r.pages),
    'character_colour_counts':{str(k):v for k,v in colours.items()},
    'purple_blue_pixel_count':purple,'lime_pixels_outside_closing_strip':lime_outside,
    'existing_asset_count':len(assets),'render_size':im.size,
    'visual_inspection':'Final full-page and detailed lower-page proof inspected: bounded vector bulb clears all feature copy; matched columns, stronger hierarchy, measured source-row alignment, contained white QR quiet zone and clear bottom margin. No clipping or overlap.',
    'qr_scan':'PASS: Apple Vision decoded the final 2000 px Poppler preview as https://www.ClarityEngine.co.nz/monthly using CE-S065/check-qr.swift this session.',
    'limits':['No participant or physical print trial','No live ChatGPT prompt execution or new product-claim verification; editorial copy unchanged','Not a verified tagged accessible PDF','/monthly proposed; no live subscription, inbox or unsubscribe test','No publication, sending, account changes, installation, subagents, commit or push']
}
(ev/'CHECKS.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['checks','purple_blue_pixel_count','lime_pixels_outside_closing_strip','existing_asset_count']},indent=2))
