#!/usr/bin/env python3
"""Make web-page reading copies of every .md file the mind map links to.
Run from this folder: python3 build_views.py
Sources are looked for in the main folder first, then in the save-and-join copy."""
import re, subprocess, pathlib, datetime, html, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FALLBACKS = [pathlib.Path('/private/tmp/ce-save-join-20261030'), pathlib.Path('/private/tmp/ce-platforms-macwin-save')]
src = (HERE/'index.html').read_text()
paths = set(re.findall(r"'((?:[\w.\-\s]+/)*[\w.\-]+\.md)'", src))
paths |= {p.split('file:///private/tmp/ce-platforms-macwin-save/')[1] for p in re.findall(r"file:///private/tmp/ce-platforms-macwin-save/[^']+\.md", src)}
paths |= set(re.findall(r"href=\"([\w.\-/]+\.md)\"", src))
paths |= {'01_Brand_System/PHOTO_INDEX.md','BRAD_ANSWERS_2026-10-30.md'}
slug = lambda p: p.replace('/', '__').replace('.md', '.html')
def find(p):
    for base in [ROOT] + FALLBACKS:
        f = base/p
        if f.is_file(): return f, base
    return None, None
made, missing = [], []
today = datetime.date.today().strftime('%-d %B %Y')
for p in sorted(paths):
    if p.startswith('Session_Reports') or p.startswith(('CONSOLIDATION','BRAD_ANSWERS')):
        f = HERE/p; base = HERE
    else:
        f, base = find(p)
    if not f: missing.append(p); continue
    body = subprocess.run(['pandoc', '-f', 'gfm', '-t', 'html5', '--wrap=none', str(f)], capture_output=True, text=True, check=True).stdout
    where = 'the main folder' if base == ROOT else ('the save-and-join copy at ' + str(base) if base != HERE else 'this review folder')
    title = html.escape(f.stem.replace('_', ' ').title())
    # keep links inside the page working: relative image/links in source are not rewritten
    out = f'''<!doctype html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><link rel="stylesheet" href="view.css"></head><body>
<div class="top"><a href="../index.html">Back to the map</a></div><main>
<p class="note">Reading copy made {today}. The working file is <code>{html.escape(p)}</code>, found in {html.escape(where)}.</p>
{body}</main></body></html>'''
    (HERE/'Views'/slug(p)).write_text(out)
    made.append(p)
print(len(made), 'made;', len(missing), 'missing')
for m in missing: print('MISSING', m)
