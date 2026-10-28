"""The three colour directions, defined by rule in OKLCH (L lightness 0-1, C chroma, H hue degrees).
Hex values are computed by colourlib.oklch_to_hex, never typed by hand.
Task CE-S306-COLOURIDENTITY-20261028-9d2c. Status DRAFT until Brad decides."""
from colourlib import oklch_to_hex

# Earlier palette, kept only as the baseline the tests compare against.
CURRENT = {
 'charcoal': '#1c1b1f', 'warm_white': '#f9f6f0', 'sand': '#eae7e1', 'yellow': '#ffd64e',
 'mint': '#c5e5cb', 'purple': '#cec8f4', 'white': '#ffffff'}

# Each colour: key -> (display name, (L, C, H) or '#hex' for pure white, role, kind, rule that produced it)
# kind: surface (can be a background), ink (text), signature, state
A = {
 'key': 'A', 'name': 'Kowhai', 'display': 'Kōwhai',
 'idea': 'Warm light on a cool, clean page. The signature is a deep kōwhai gold, the yellow of the native flowering tree, placed on near-white paper that has no beige in it, with sea-teal ink doing the quiet work.',
 'colours': {
  'white':  ('White',        '#ffffff',          'Print page, inputs, white logo text-free zones', 'surface', 'Fixed pure white.'),
  'chalk':  ('Chalk',        (0.985, 0.004, 240), 'Web and form page', 'surface', 'Near-white, hue 240 (cool). Never hue 60 to 110: that is what turned gold into mud.'),
  'mist':   ('Mist',         (0.955, 0.008, 225), 'Quiet fill, hover, selected row', 'surface', 'Chalk lightness minus 0.03, hue 225.'),
  'rule':   ('Rule',         (0.880, 0.012, 225), 'Lines and dividers (decoration only)', 'surface', 'Mist lightness minus 0.075.'),
  'foam':   ('Foam',         (0.945, 0.030, 195), 'Quiet notice panel (tint of Tide)', 'surface', 'Tide hue 195, lightness 0.945, chroma 0.03.'),
  'ink':    ('Tidal ink',    (0.210, 0.030, 205), 'Text, headings, dark panels, black logo ground inverse', 'ink', 'Hue 205, lightness 0.21, chroma 0.03. A deep sea-green black, not neutral black.'),
  'slate':  ('Slate',        (0.460, 0.030, 205), 'Supporting text, text-box borders, disabled text', 'ink', 'Ink hue, lightness 0.46.'),
  'kowhai': ('Kōwhai',       (0.830, 0.165, 82),  'The signature: one button, one band, one mark per view', 'signature', 'Hue 82 (gold, not lemon at 95+), lightness 0.83, chroma 0.165. Lower and warmer than #ffd64e.'),
  'kowhai_press': ('Kōwhai pressed', (0.767, 0.165, 82), 'Primary button hover and pressed', 'state', 'Signature lightness minus 0.063.'),
  'tide':   ('Tide',         (0.420, 0.075, 205), 'Links, secondary actions, focus ring on light', 'state', 'Hue 205, lightness 0.42.'),
  'error':  ('Deep red',     (0.420, 0.150, 27),  'Problem: red words plus a 2 px red border plus the word Problem', 'state', 'Hue 27, lightness 0.42.'),
  'success':('Leaf',         (0.450, 0.095, 150), 'Done: green words plus the word Done', 'state', 'Hue 150, lightness 0.45.'),
 },
 'surfaces': ['white', 'chalk', 'mist', 'foam', 'kowhai', 'tide', 'ink'],
 'page': 'chalk', 'fill': 'mist', 'sig': 'kowhai', 'sig_press': 'kowhai_press', 'ink': 'ink', 'text2': 'slate',
 'link': 'tide', 'tint': 'foam', 'err': 'error', 'ok': 'success', 'rule': 'rule', 'dark': 'ink',
 'on_sig': 'ink', 'focus_light': 'tide', 'focus_dark': 'kowhai', 'support': 'tide',
 # intended text pairs (foreground, background) that the kit approves, and ones it forbids
 'approve': [('ink', 'white'), ('ink', 'chalk'), ('ink', 'mist'), ('ink', 'foam'), ('ink', 'kowhai'), ('slate', 'chalk'), ('slate', 'white'),
             ('slate', 'foam'), ('tide', 'white'), ('tide', 'chalk'), ('chalk', 'ink'), ('kowhai', 'ink'), ('error', 'white'), ('error', 'chalk'),
             ('success', 'white'), ('white', 'tide')],
 'forbid': [('kowhai', 'white'), ('kowhai', 'chalk'), ('white', 'kowhai'), ('slate', 'kowhai'), ('tide', 'ink'), ('slate', 'ink')],
 'proportion': [('Chalk and white', 78), ('Tidal ink', 12), ('Kōwhai', 7), ('Tide, Foam, states', 3)],
 'logo_rule': 'Black mark on white, chalk, mist, foam and Kōwhai. White mark on Tidal ink and on Tide.',
}

B = {
 'key': 'B', 'name': 'The Dot', 'display': 'The Dot',
 'idea': 'Black and white, like the mark itself, with one hot dot. The brand is the logo\'s own idea: a field of radiating light and one separate point of attention. Colour appears only as that dot, never as a fill.',
 'colours': {
  'white': ('White',     '#ffffff',          'Page, print page, inputs', 'surface', 'Fixed pure white.'),
  'paper': ('Paper',     (0.975, 0.0, 0),    'Web and form page', 'surface', 'Neutral, chroma 0, lightness 0.975.'),
  'fog':   ('Fog',       (0.940, 0.0, 0),    'Quiet fill, hover, selected row', 'surface', 'Neutral, lightness 0.94.'),
  'rule':  ('Rule',      (0.870, 0.0, 0),    'Lines and dividers (decoration only)', 'surface', 'Neutral, lightness 0.87.'),
  'ink':   ('Ink',       (0.170, 0.0, 0),    'Text, headings, dark panels, primary button', 'ink', 'Neutral, lightness 0.17. Matches the black mark.'),
  'graphite': ('Graphite', (0.450, 0.0, 0),  'Supporting text, text-box borders, disabled text', 'ink', 'Neutral, lightness 0.45.'),
  'ember': ('Ember',     (0.630, 0.200, 38), 'The signature: the dot. Marker, bullet, one underline. Never a fill larger than a coin.', 'signature', 'Hue 38 (flame, between red and orange), lightness 0.63, chroma 0.20.'),
  'ember_press': ('Ember pressed', (0.567, 0.200, 38), 'Dot hover or pressed', 'state', 'Signature lightness minus 0.063.'),
  'ember_text': ('Ember deep', (0.500, 0.170, 36), 'Links on white or paper (text version of Ember)', 'state', 'Hue 36, lightness 0.50, chosen to clear 4.5 on white.'),
  'error': ('Deep red', (0.420, 0.150, 22),  'Problem: red words plus a 2 px red border plus the word Problem', 'state', 'Hue 22, lightness 0.42. Must always carry the word.'),
  'success': ('Leaf',   (0.450, 0.100, 150), 'Done: green words plus the word Done', 'state', 'Hue 150, lightness 0.45.'),
 },
 'surfaces': ['white', 'paper', 'fog', 'ember', 'ink'],
 'page': 'paper', 'fill': 'fog', 'sig': 'ember', 'sig_press': 'ember_press', 'ink': 'ink', 'text2': 'graphite',
 'link': 'ember_text', 'tint': 'fog', 'err': 'error', 'ok': 'success', 'rule': 'rule', 'dark': 'ink',
 'on_sig': 'ink', 'focus_light': 'ink', 'focus_dark': 'white', 'support': 'graphite',
 'approve': [('ink', 'white'), ('ink', 'paper'), ('ink', 'fog'), ('graphite', 'white'), ('graphite', 'paper'), ('graphite', 'fog'), ('white', 'ink'),
             ('ember_text', 'white'), ('ember_text', 'paper'), ('error', 'white'), ('error', 'paper'), ('success', 'white'), ('ink', 'ember'), ('ember', 'ink')],
 'forbid': [('ember', 'white'), ('ember', 'paper'), ('white', 'ember'), ('graphite', 'ember'), ('graphite', 'ink'), ('error', 'ember')],
 'proportion': [('White and paper', 86), ('Ink', 12), ('Ember', 1), ('Fog, Rule, states', 1)],
 'logo_rule': 'Black mark on white, paper, fog and Ember. White mark on Ink.',
}

C = {
 'key': 'C', 'name': 'Bush', 'display': 'Bush',
 'idea': 'A deep, slightly sea-green native-bush colour owns the brand as a field, the way a few great identities own one colour. Butter-cream light sits on it, like sun through leaves. The white logo lives here.',
 'colours': {
  'white':  ('White',   '#ffffff',          'Print page, inputs', 'surface', 'Fixed pure white.'),
  'ivory':  ('Ivory',   (0.975, 0.008, 120), 'Web and form page', 'surface', 'Lightness 0.975, chroma 0.008, hue 120 (green side of neutral, never yellow-brown).'),
  'sage':   ('Sage',    (0.920, 0.030, 155), 'Quiet fill, hover, selected row, notice panel', 'surface', 'Bush hue shifted to 155, lightness 0.92.'),
  'rule':   ('Rule',    (0.870, 0.018, 155), 'Lines and dividers (decoration only)', 'surface', 'Sage lightness minus 0.05.'),
  'night':  ('Night bush', (0.200, 0.035, 168), 'Text, headings', 'ink', 'Bush hue 168, lightness 0.20.'),
  'slate':  ('Moss grey', (0.440, 0.040, 168), 'Supporting text, text-box borders, disabled text', 'ink', 'Bush hue, lightness 0.44.'),
  'bush':   ('Bush',    (0.350, 0.075, 168), 'The signature: header band, primary button, one dark section', 'signature', 'Hue 168 (sea-green, between bush and harbour), lightness 0.35, chroma 0.075.'),
  'bush_hover': ('Bush hover', (0.413, 0.075, 168), 'Primary button hover', 'state', 'Signature lightness plus 0.063 (it is a dark colour, so hover goes lighter).'),
  'fern':   ('Fern',    (0.500, 0.095, 158), 'Links, secondary actions, focus ring on light, Done', 'state', 'Hue 158, lightness 0.50.'),
  'butter': ('Butter',  (0.910, 0.090, 105), 'Light on Bush: highlight text, the dot, focus ring on dark', 'state', 'Hue 105, lightness 0.91. Used only on Bush or Night bush.'),
  'error':  ('Deep red', (0.420, 0.150, 27), 'Problem: red words plus a 2 px red border plus the word Problem', 'state', 'Hue 27, lightness 0.42.'),
 },
 'surfaces': ['white', 'ivory', 'sage', 'bush', 'night', 'butter'],
 'page': 'ivory', 'fill': 'sage', 'sig': 'bush', 'sig_press': 'bush_hover', 'ink': 'night', 'text2': 'slate',
 'link': 'fern', 'tint': 'sage', 'err': 'error', 'ok': 'fern', 'rule': 'rule', 'dark': 'bush',
 'on_sig': 'ivory', 'focus_light': 'fern', 'focus_dark': 'butter', 'support': 'butter',
 'approve': [('night', 'white'), ('night', 'ivory'), ('night', 'sage'), ('night', 'butter'), ('slate', 'ivory'), ('slate', 'white'), ('slate', 'sage'),
             ('ivory', 'bush'), ('white', 'bush'), ('butter', 'bush'), ('butter', 'night'), ('fern', 'white'), ('fern', 'ivory'), ('error', 'white'), ('error', 'ivory'), ('ivory', 'night')],
 'forbid': [('butter', 'white'), ('butter', 'ivory'), ('bush', 'night'), ('slate', 'bush'), ('fern', 'bush'), ('error', 'bush')],
 'proportion': [('Ivory and white', 62), ('Bush', 25), ('Night bush', 8), ('Butter, Sage, Fern, states', 5)],
 'logo_rule': 'Black mark on white, ivory, sage and Butter. White mark on Bush and Night bush.',
}

DIRECTIONS = [A, B, C]

def resolve(d):
    """Return {key: dict(name, hex, L, C, H, role, kind, rule)}."""
    from colourlib import oklch
    out = {}
    for k, (name, spec, role, kind, rule) in d['colours'].items():
        if isinstance(spec, str): hx = spec
        else: hx, _ = oklch_to_hex(*spec)
        L, Cc, H = oklch(hx)
        out[k] = dict(name=name, hex=hx, L=L, C=Cc, H=H, role=role, kind=kind, rule=rule)
    return out
