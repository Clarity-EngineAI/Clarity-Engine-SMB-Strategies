"""Build the linked photo catalogue without moving or altering source images."""
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime
from zoneinfo import ZoneInfo
import hashlib
import json
import os
import re
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
DOC = ROOT / '01_Brand_System/PHOTO_INDEX.md'
DAY = ROOT / '01_Brand_System/Review/CE-IMAGE-PROMPTS-DAYLIGHT-20261030-a3f7/made'
TREAT = ROOT / '01_Brand_System/Review/CE-PHOTO-TREATMENTS-20261030-f7d2'
PAL = ROOT / '01_Brand_System/Review/CE-S338-PALETTETEST-20261029-5e1b/STEP3_PICTURES'
WEB = ROOT / '01_Brand_System/Website_v8_1_TypeUI_Working_Copy/assets'
KIT = ROOT / '01_Brand_System/Current/LOGO_BRAND_KIT/IMAGES'
GEN = Path('/Users/admin/.codex/generated_images')
EXT = {'.png', '.jpg', '.jpeg', '.webp'}
TZ = ZoneInfo('Pacific/Auckland')
ROWS = []

def link(label, path, base=DOC.parent):
    path = Path(path)
    target = os.path.relpath(path, base) if path.is_relative_to(ROOT) else str(path)
    return f'[{label}](<{target}>)'

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def images(folder, recursive=False):
    return sorted(p for p in (folder.rglob('*') if recursive else folder.glob('*'))
                  if p.is_file() and p.suffix.lower() in EXT)

def add(p, group, date, stage, kind, title=None, date_basis='dated project record'):
    p = p.resolve()
    with Image.open(p) as im:
        im.load()
        size = list(im.size)
    ROWS.append(dict(path=str(p), title=title or p.stem.replace('-', ' '), group=group,
                     developed=date, date_basis=date_basis, stage=stage, kind=kind,
                     pixels=size, bytes=p.stat().st_size, sha256=digest(p)))

scene_names = ['Tradesperson in a van', 'Builder in an office', 'Consultant and builder on site',
               'Dentist and patient', 'Mechanic at a bench', 'Tourism booking counter',
               'Bicycle hire', 'Florist checking an order', 'Insurance adviser and couple',
               'Team whiteboard session', 'Café owner at the counter', 'Restaurant planning']
queue = json.loads((DAY / 'v2/QUEUE.json').read_text())
for row in queue:
    name = row['image']
    title = scene_names[int(row['id']) - 1]
    add(DAY/'v2'/name, 'Latest natural photos v2', '30 October 2026', 'Review', 'Natural photo', title)
    add(DAY/'v2/_treatment_test'/name, 'Colour proofs of latest photos', '30 October 2026',
        'Review: test only', 'Full colour-ramp proof', title)

treat_names = ['Open Arch', 'Paper Stage', 'Ink Impression', 'Painted Daylight', 'Colour Echo',
               'Shared Work', 'Open Arch: Cobalt and Gold', 'Open Arch: Emerald and Coral',
               'Open Arch: Teal and Raspberry']
for p, name in zip(images(TREAT/'images'), treat_names):
    add(p, 'Finished treatment alternatives', '30 October 2026', 'Rejected by Brad, 30 October 2026', 'Designed treatment', name)
assert len(images(TREAT/'images')) == 9

for p in images(PAL/'new'):
    add(p, 'Palette step 3 recolours', '29 October 2026', 'Review', 'Recoloured website photo')
for p in images(PAL/'old'):
    add(p, 'Palette step 3 before copies', '29 October 2026', 'Earlier reference', 'Untreated comparison copy',
        date_basis='comparison saved 29 October; original creation may be earlier')

for code, group in [('f4c8', 'First heatmap people set'), ('b7e2', 'Larger trades and manual-work set')]:
    folder = ROOT / f'01_Brand_System/Review/CE-IMAGES-20261029-{code}'
    for p in images(folder/'assets'):
        add(p, group, '29 October 2026', 'Review', 'Heatmap people photo')
    if code == 'b7e2':
        for p in images(folder/'clarity-engine-hero-and-manual-work-2048x1152'):
            add(p, 'Download-pack copies', '29 October 2026', 'Review', 'Duplicate delivery copy')

style = ROOT/'01_Brand_System/Review/CE-PHOTOSTYLE-20261030-f6c1/consultant-builder-natural-v1.png'
add(style, 'Single natural-style test', '30 October 2026', 'Review', 'Natural photo')
for p in images(DAY):
    add(p, 'Earlier daylight set', '30 October 2026', 'Earlier candidate: v2 now available', 'Natural photo')
for p in images(DAY/'_records/earlier-device-led'):
    add(p, 'Earlier device-led set', '30 October 2026', 'Earlier candidate: superseded direction', 'Natural photo')
for p in images(DAY/'v2/attempts', True):
    add(p, 'Earlier v2 attempts', '30 October 2026', 'Earlier attempt: corrected version available', 'Natural photo')

thread_names = {
    '01a1823d-57d8-7150-81a2-07ded151380a': ('Desk and plumber-office generations', '29 October 2026'),
    '01a185c9-1442-7e70-9a81-45443da42a52': ('Trades generations', '29 October 2026'),
    '01a1891b-c648-79b1-9c06-fef17749e981': ('Natural-style and earlier daylight generations', '30 October 2026'),
    '01a18988-714d-7c93-b8f6-b97b539e1066': ('Daylight v2 generations', '30 October 2026'),
    '01a189c3-b48c-71a2-9b5c-c9ab5474d807': ('Treatment generations', '30 October 2026'),
    '01a12300-cddc-7291-8f28-682fb3a707e0': ('Original business and learning generations', '10 October 2026'),
}
metadata = {r['path']: r for r in json.loads((OUT/'THREAD_IMAGE_SOURCES.json').read_text())}
native_titles = {
    'exec-1ae003e9-3cab-449b-996e-a6cdc54174f1.png': 'Quiet desk: first test',
    'exec-d2c2b645-04d2-4e42-9d66-5dba14991dd8.png': 'Quiet desk: composition correction',
    'exec-31fe7e47-f680-4cbd-963e-f2d3224b077a.png': 'Plumbing counter: first test',
    'exec-4ac2dbb2-7e0a-49b2-853a-9710a4561ce9.png': 'Plumbing counter: stool and vest correction',
    'exec-e7801006-2712-411a-a9a9-9fbcc4b6543c.png': 'Plumber reading a job sheet: source',
    'exec-4d31b981-fc0d-4a16-be38-8014ad374a50.png': 'Plumber office: generated framing attempt',
    'plumbing-office-16x9.png': 'Plumber office: delivered 16:9 crop',
    'plumbing-office-16x9-8k.png': 'Plumber office: delivered 8K enlargement',
}
# Named delivery records connect cryptic native filenames to recognisable scenes.
for q in [DAY/'_records/EARLIER_GENERATIONS.json', DAY/'_records/QUEUE.json', DAY/'v2/QUEUE.json',
          ROOT/'01_Brand_System/Review/CE-IMAGES-20261029-f4c8/GENERATION_SOURCES.json',
          ROOT/'01_Brand_System/Review/CE-IMAGES-20261029-b7e2/GENERATION_SOURCES.json']:
    data = json.loads(q.read_text())
    if not isinstance(data,list):
        continue
    for r in data:
        if r.get('source'):
            title = r.get('image') or r.get('id') or ''
            native_titles.setdefault(Path(r['source']).name, title.replace('.png','').replace('-',' '))
for thread_id, (group, date) in thread_names.items():
    for p in images(GEN/thread_id):
        add(p, group, date, 'Generation archive: see named project export for review state',
            'Native generation or export in session folder', title=native_titles.get(p.name),
            date_basis='session record or checked provenance')

for p in images(KIT/'INBOX'):
    add(p, 'Brand image inbox', '29 October 2026', 'See T1 to T4 and item 1 in image register',
        'Earlier hero test or enlarged source')
for p in images(KIT/'CHECKED'):
    add(p, 'Checked plumber-office candidate', '29 October 2026', 'Checked: waits for Brad acceptance',
        'Natural photo')
for name in ['business-work.webp','team-learning.webp','people-together.webp','people-together-830.webp','people-checking.webp']:
    add(WEB/name, 'Existing website photo sources',
        '10 October 2026' if name in ['business-work.webp','team-learning.webp'] else 'Creation date not confirmed',
        'Existing website file: no new approval inferred', 'Reference photo or size variant',
        date_basis='PROVENANCE.json' if name in ['business-work.webp','team-learning.webp'] else 'file present; generation date not established')
for p in images(ROOT/'01_Brand_System/Review/CE-PHOTO-TREATMENT-CHATGPT-20261030/photos'):
    add(p, 'Treatment brief source copies', '30 October 2026', 'Reference only', 'Untreated JPEG copy',
        date_basis='brief/copy date; original generated 10 October 2026')
for name in ['business-work-old.png','team-learning-old.png']:
    add(DAY/'v2/_treatment_test'/name, 'Old-reference colour proofs', '30 October 2026', 'Test only', 'Reference treatment proof')

# Retain a fingerprinted inventory of every located file, including duplicate exports.
assert len({r['path'] for r in ROWS}) == len(ROWS)
by_hash = defaultdict(list)
for r in ROWS:
    by_hash[r['sha256']].append(r['path'])
for r in ROWS:
    r['identical_files'] = [p for p in by_hash[r['sha256']] if p != r['path']]
(OUT/'PHOTO_FILES.json').write_text(json.dumps(ROWS, indent=2, ensure_ascii=False)+'\n')

# A labelled contact sheet is a navigation preview, not a new treatment or source edit.
font_path = '/System/Library/Fonts/Supplemental/Arial.ttf'
font = ImageFont.truetype(font_path, 23)
small = ImageFont.truetype(font_path, 18)
sheet = Image.new('RGB', (1320, 1050), 'white')
draw = ImageDraw.Draw(sheet)
draw.text((24, 15), 'Clarity Engine | Photo treatment choices', fill='#051C1F', font=font)
draw.text((24, 48), 'Made 30 October 2026 | Rejected by Brad', fill='#445D60', font=small)
for n, p in enumerate(images(TREAT/'images')):
    x = 20 + (n % 3)*440
    y = 88 + (n//3)*320
    with Image.open(p) as im:
        thumb = ImageOps.contain(im.convert('RGB'), (420, 280))
        sheet.paste(thumb, (x+(420-thumb.width)//2, y))
    draw.text((x+6,y+282), f'{n+1}. {treat_names[n].replace("Open Arch: ", "")}', fill='#051C1F', font=small)
sheet.save(OUT/'TREATMENT_OVERVIEW.jpg', quality=93)

main = ['# Clarity Engine photo library', '', 'One place to find the photos and colour treatments. Checked 30 October 2026.', '',
        '**Start here:** '+link('New session: colour washes only', ROOT/'00_Governance/Sessions/Prompts/2026-10-30-PHOTO-WASH-d9f6_COLOUR_ONLY.md')+' · '+link('See the latest twelve natural photos', DAY/'v2/CONTACT_SHEET.png')+'.', '',
        'Current direction, corrected by Brad on 30 October: adjust the colours of the photographs themselves, using a wider range of colour washes than gold and teal. Keep the photographs intact. All nine graphic treatments below are rejected. The latest twelve natural photos have separate gold/teal test copies, but the wider colour-only comparison has not started.', '',
        '## Latest photos: twelve natural-colour candidates', '',
        'Developed **30 October 2026**. Stage: **Review, none approved**. These are the latest candidates, not the older files directly inside `made/`. Each row opens the original natural-colour export or its separate colour test.', '',
        '| Photo | Natural colour | Recoloured test | Review note |', '|---|---|---|---|']
notes = {'02':'Wide crop needs a lower position to retain the pencil and hands.',
         '03':'Darker storm sky and dark undershirt. Attempt limit reached.',
         '07':'Bicycle hire replaces the earlier guided-walk scene.',
         '09':'Some bright background still becomes gold in the test.',
         '10':'Board looks grey. Attempt limit reached.',
         '11':'Light counter occupies more space than intended.'}
for row in queue:
    i = row['id']; name=row['image']; title=scene_names[int(i)-1]
    main.append(f'| {i}. {title} | '+link('Open photo', DAY/'v2'/name)+' | '+link('Open colour test', DAY/'v2/_treatment_test'/name)+' | '+notes.get(i,'Awaiting Brad’s review.')+' |')
main += ['', link('Natural photos and treatment tests together', DAY/'v2/_treatment_test/comparison.jpg')+' · '+link('Checks and remaining limits', DAY/'v2/REVIEW_CHECKS.md')+'.', '',
         'Seven photos are 1024 × 1024 pixels; five are 1536 × 1024. These tests turn brightness into ink, teal and gold. They are separate files: the natural photos remain untouched. They do not show the arch, paper or painted treatments below applied to all twelve photos.', '',
         '## Rejected graphic treatments: history only', '',
         'Developed **30 October 2026**. Stage: **Rejected by Brad, 30 October 2026**. These nine images add shapes, borders or textures. They were the wrong interpretation. Preserve them as history; do not choose from them or use them as creative references for the colour-only task.', '',
         '!['+'Nine photo treatments'+']('+os.path.relpath(OUT/'TREATMENT_OVERVIEW.jpg',DOC.parent)+')', '',
         '| Design | Colours and treatment |', '|---|---|']
descriptions = ['Teal arch and gold accent around a natural-colour photo.', 'Cobalt and coral paper behind the photo, with a torn lower edge.',
                'Cyan, raspberry and teal print marks around the edges.', 'Emerald and gold brush strokes around the scene.',
                'Violet and cyan shapes behind a rounded photo.', 'Two photos with emerald and gold rectangles.',
                'The arch in cobalt blue with gold.', 'The arch in emerald green with coral.', 'The arch in teal with raspberry.']
for n,p in enumerate(images(TREAT/'images')):
    main.append('| '+link(f'{n+1}. {treat_names[n]}',p)+' | '+descriptions[n]+' |')
main += ['', link('Full-size images, colour codes and repeatable recipes', TREAT/'README.md')+'.', '',
         'These rejected images do not define the new colour direction or approved brand colours. The new brief requires non-generative colour adjustments to the original photographs, preserving their form and detail.', '',
         '## Earlier sets and preserved versions', '',
         '| Developed | Set | Stage and what is there |', '|---|---|---|']
collections = [
    ('29 October 2026', 'Five heatmap people photos', ROOT/'01_Brand_System/Review/CE-IMAGES-20261029-f4c8/README.md', 'Review. Trades office, workshop, café kitchen, orchard and paperwork. Five native PNGs, 1672 × 941.'),
    ('29 October 2026', 'Four larger trades/manual-work pictures', ROOT/'01_Brand_System/Review/CE-IMAGES-20261029-b7e2/README.md', 'Review. Hero, two desk scenes and van call. 2048 × 1152 exports; enlargement adds pixels, not source detail.'),
    ('29 October 2026', 'Desk and plumber-office tests', GEN/'01a1823d-57d8-7150-81a2-07ded151380a', 'Eight session files. Early desk/counter tests, plumber-office versions and 8K enlargement. Individual links in the history list.'),
    ('29 October 2026', 'Checked plumber-office JPG', KIT/'CHECKED/ce-img-hero-plumber-office-20261029-01.jpg', 'Checked, awaiting Brad acceptance. 2560 × 1440. Register retains failed and retired earlier tests.'),
    ('30 October 2026', 'One natural-style test', ROOT/'01_Brand_System/Review/CE-PHOTOSTYLE-20261030-f6c1/REVIEW.md', 'Review. Consultant and builder before the later photo series.'),
    ('30 October 2026', 'Earlier daylight photos', DAY, 'Ten named earlier candidates, plus six device-led versions in the records folder. Twelve v2 photos above now lead review.'),
    ('30 October 2026', 'Earlier v2 attempts', DAY/'v2/attempts', 'Eleven earlier attempts preserved. Use the named v2 exports above for the current review.'),
    ('10 October 2026', 'Original business-work photo', GEN/'01a12300-cddc-7291-8f28-682fb3a707e0/exec-618e518d-82c2-4c1b-9e77-1c5ca033add5.png', 'Historical generated source, later used as a reference and on the website.'),
    ('10 October 2026', 'Original team-learning photo', GEN/'01a12300-cddc-7291-8f28-682fb3a707e0/exec-12e6d00a-a6fc-472c-94db-3a9837b207fe.png', 'Historical generated source, later used as a reference and on the website.'),
]
for date,label,p,note in collections:
    main.append(f'| {date} | {link(label,p)} | {note} |')
main += ['', link('Every located photo file, earlier attempt and session original', OUT/'PHOTO_HISTORY.md')+' · '+link('Earlier hero test decisions', KIT/'IMAGE_REGISTER.md')+'.', '',
         '## Earlier colour tests', '', '**29 October: five actual recoloured files.** Stage: Review. Five files cover four scenes: the two people-together files are different sizes.', '',
         '| Picture | Before | Recoloured |', '|---|---|---|']
for p in images(PAL/'new'):
    main.append('| '+p.stem+' | '+link('Before', PAL/'old'/p.name)+' | '+link('Recoloured file',p)+' |')
main += ['', link('Original side-by-side comparison',PAL/'compare.html')+'. The bright business-work and team-learning scenes became large gold areas. Ink-and-teal-only treatment was recommended in that record but is not recorded there as completed or accepted.', '',
         '**30 October: browser experiments.** '+link('Earlier colour-ramp and design tests', ROOT/'01_Brand_System/Review/CE-RAMP-EXAMPLES-20261030')+' contain five comparison pages and a home-page mock-up. These draw effects in the browser, rather than supplying a saved photo for every variation. They were not accepted as the treatment. Individual pages are linked in the history list; the source brief says they need a local web server.', '',
         '## What is finished, and what still waits', '',
         '- **Finished files:** latest twelve natural photos, their twelve colour proofs, nine designed treatment choices, earlier recolours and historical versions linked here.',
         '- **Next photo-treatment task:** start the linked colour-only session to make a wider comparison. All nine graphic treatments are rejected. No new colour-only variants have been made yet. Photo selections and full-set rollout remain separate.',
         '- **Website:** this index does not change the site. Treatment choice, website application and publication remain separate.',
         '- **Finding files:** originals stay in their existing folders. This is the common entry point; it does not duplicate or replace the images.',
         '- **Coverage:** checked the project photo folders, the five relevant recent Codex image chats and their generation folders, plus the two older source photos traced through website provenance. Other website copies are not new photos. Screenshots, logos, icons and document renders are excluded. Chat-only work outside these checked sources is not claimed complete.',
         '- **Recovery:** some session originals and inbox files are local only. An index is not a backup. '+link('Evidence and save limits',OUT/'BACKGROUND.md')+'.', '',
         'When a photo is revised, add its new link here and keep the old file and its history entry. Change a stage only when the decision is recorded.', '']
DOC.write_text('\n'.join(main))

history = ['# Clarity Engine photo file history', '', 'Checked 30 October 2026. '+link('Back to the simple photo library',DOC,OUT)+'.', '',
           f'{len(ROWS)} file locations; {len(by_hash)} distinct file fingerprints. Identical copies are retained in this list but do not count as new photographs. Different sizes or formats can depict the same photo while having different fingerprints.', '',
           'Dates come from session or project records. A copy date is identified as such. Filenames and raw generation folders do not prove approval. Use the latest-review links in the main library first.', '']
for group in dict.fromkeys(r['group'] for r in ROWS):
    history += ['## '+group, '', '| File | Developed / saved | Pixels | Stage |', '|---|---|---|---|']
    for r in (r for r in ROWS if r['group']==group):
        title = r['title']+' ('+Path(r['path']).name+')'
        if group.endswith('generations') or 'Generation' in group:
            meta = metadata.get(r['path'])
            if meta:
                # The prompt is evidence in JSON; keep the file list easy to scan.
                r['generation_prompt'] = meta['prompt']
        history.append('| '+link(title,r['path'],OUT)+' | '+r['developed']+' | '+' × '.join(map(str,r['pixels']))+' | '+r['stage']+' |')
    history.append('')
history += ['## Browser-only treatment experiments', '', '30 October 2026. Earlier proposals, not accepted. These are browser-generated comparisons, not a folder of exported photos.', '']
for name in ['ramps.html','ramps2.html','ramps3.html','ramps4.html','ramps5.html','home-mock.html']:
    history.append('- '+link(name,ROOT/'01_Brand_System/Review/CE-RAMP-EXAMPLES-20261030'/name,OUT))
history += ['', '## Read the source records', '']
for label,p in [('Latest photo log',DAY/'MADE_LOG.md'),('Latest checks',DAY/'v2/REVIEW_CHECKS.md'),('Latest source queue',DAY/'v2/QUEUE.json'),
                ('Treatment recipes',TREAT/'README.md'),('Treatment authority and limits',TREAT/'BACKGROUND.md'),
                ('Earlier hero check decisions',KIT/'IMAGE_REGISTER.md'),('Website source provenance',WEB/'PROVENANCE.json'),
                ('Full fingerprinted inventory',OUT/'PHOTO_FILES.json')]:
    history.append('- '+link(label,p,OUT))
(OUT/'PHOTO_HISTORY.md').write_text('\n'.join(history)+'\n')
(OUT/'PHOTO_FILES.json').write_text(json.dumps(ROWS,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'files':len(ROWS),'distinct_fingerprints':len(by_hash),'groups':dict(Counter(r['group'] for r in ROWS))},indent=2))
