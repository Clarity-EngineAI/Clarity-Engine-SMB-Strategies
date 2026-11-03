"""Verify the saved PDF's actual navigation and the text companion's links."""
from pathlib import Path
import hashlib
import json
import re
from pypdf import PdfReader

root = Path(__file__).resolve().parent.parent
pdf = root / 'Clarity_Engine_The_Machine.pdf'
reader = PdfReader(pdf)
nav = json.loads((root/'Review/navigation.json').read_text())
assert len(reader.pages) == len(nav['pages']) == 8
page_refs = {p.indirect_reference.idnum: i+1 for i,p in enumerate(reader.pages)}
observed=[]
for number,page in enumerate(reader.pages,1):
    actual=[]
    for ref in page.get('/Annots',[]):
        a=ref.get_object()
        assert a['/Subtype']=='/Link'
        dest=a.get('/Dest')
        assert dest is not None, f'Non-internal link on page {number}'
        target=page_refs[dest[0].idnum]
        rect=list(map(float,a['/Rect']))
        assert 0<=rect[0]<rect[2]<=float(page.mediabox.width)
        assert 0<=rect[1]<rect[3]<=float(page.mediabox.height)
        actual.append(target)
        observed.append({'from':number,'to':target})
    expected=[a['to'] for a in nav['links'] if a['from']==number]
    assert actual==expected,(number,actual,expected)
    extracted=page.extract_text()
    assert nav['pages'][number-1] in extracted
    assert 'Clarity Engine' in extracted
    if number>1:
        assert 'Back to overview' in extracted and 1 in actual
    assert '\u2014' not in extracted
    sizes=[]
    page.extract_text(visitor_text=lambda text,cm,tm,font,size: sizes.append(size) if text.strip() else None)
    assert min(sizes)>=11, (number,min(sizes))
assert len(reader.outline)==8
text='\n'.join(p.extract_text() for p in reader.pages)
for i in range(12):
    assert re.search(rf'\b{i:02}\s',text),f'Missing library area {i}'
readme=(root/'README.md').read_text()
headings=re.findall(r'^#+ (.+)$',readme,re.M)
anchors={re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-') for h in headings}
for target in re.findall(r'\]\(([^)]+)\)',readme):
    if target.startswith('#'): assert target[1:] in anchors,target
    else: assert (root/target).is_file(),target
result={
    'asset':'CE-MACHINE-090','version':'0.1','status':'Review','date':'2026-10-10',
    'pdf_pages':8,'pdf_internal_links':len(observed),'pdf_bookmarks':8,
    'all_pdf_link_targets_resolved':True,'all_detail_pages_return_to_overview':True,
    'all_twelve_library_areas_present':True,'essential_text_minimum_pt':11,
    'readme_anchors_and_files_resolved':True,'selectable_text_extracted_from_all_pages':True,
    'visual_review':'All eight rendered pages inspected; revised pages 1, 3 and 4 rechecked.',
    'font_warning':'Poppler reported missing default Fontconfig config; all eight PNG renders completed and were inspected.',
    'limits':['No participant trial','No physical print','No physical-device check','No full accessibility or PDF reading-order assessment','PDF is not tagged; structured text alternative supplied','No product/account/operational test'],
    'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),
    'readme_sha256':hashlib.sha256((root/'README.md').read_bytes()).hexdigest(),
    'navigation':observed,
}
(root/'Review/VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['navigation','limits']},indent=2))
