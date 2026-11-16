#!/usr/bin/env python3
"""Builds ../COMPARISON_BACKGROUNDS.html from options.json (run options_tests.py first).
Run: python3 -I build_sheet.py"""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'scripts'))
from palette_tests import cr, oklch
opts = json.load(open(os.path.join(here, '..', 'options.json')))
for o in opts:
    c, y = o['canvas'], o['yellow']
    o['facts'] = {
        'edge': round(cr(y, c), 2),
        'text': round(cr('#ffffff' if o['dark'] else '#1c1b1f', c), 2),
        'support': round(cr('#d4d0c8' if o['dark'] else '#55525b', c), 2),
        'L': round(oklch(c)[0], 3), 'C': round(oklch(c)[1], 3), 'H': round(oklch(c)[2])}
tpl = open(os.path.join(here, 'sheet_template.html')).read()
open(os.path.join(here, '..', 'COMPARISON_BACKGROUNDS.html'), 'w').write(tpl.replace('__OPTIONS__', json.dumps(opts)))
print('written', len(opts), 'options')
