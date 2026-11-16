"""Palette test CE-S338-PALETTETEST-20261029-5e1b. Status: Review (proposals for Brad's choice, nothing approved).

Three palettes for the home first screen. Kowhai and Bush come straight from the kit's own rules
(Current/COLOUR_IDENTITY/TESTS/directions.py). Ironsand is new and is defined the same way: by an OKLCH rule,
with hex values computed by colourlib.oklch_to_hex, never typed by hand.

Run: python3 palettes.py > results.txt
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'Current', 'COLOUR_IDENTITY', 'TESTS'))
from colourlib import oklch_to_hex, cr, de, hue_gap, sim, oklch, mix  # noqa: E402
from directions import A, C  # noqa: E402


def hexes(colours):
    out = {}
    for k, v in colours.items():
        spec = v[1]
        out[k] = spec if isinstance(spec, str) else oklch_to_hex(*spec)[0]
    return out


# Option 3, Ironsand. Named for the black-sand beaches of the west coast. Warm, not pastel, no purple, no blue page tint.
# Each colour: key -> (display name, (L, C, H) or '#hex', role, rule)
IRONSAND = {
 'white':    ('White',        '#ffffff',           'Print page, inputs, logo buttons', 'Fixed pure white.'),
 'shell':    ('Shell',        (0.982, 0.004, 70),  'Web and form page', 'Near-white, chroma 0.004, so it reads as white with no blue and no beige.'),
 'line':     ('Driftwood',    (0.880, 0.010, 70),  'Lines and dividers (decoration only)', 'Shell hue, lightness 0.88.'),
 'ink':      ('Ironsand',     (0.215, 0.012, 55),  'Text, headings, dark bands, first screen', 'Hue 55, lightness 0.215, chroma 0.012. A warm near-black, not blue-black.'),
 'basalt':   ('Basalt',       (0.470, 0.014, 55),  'Supporting text, text-box borders', 'Ink hue, lightness 0.47.'),
 'pumice':   ('Pumice',       (0.860, 0.012, 70),  'Supporting text on Ironsand', 'Shell hue, lightness 0.86.'),
 'flax':     ('Flax',         (0.900, 0.045, 85),  'Highlight words on Ironsand only', 'Hue 85, lightness 0.90, chroma 0.045. Warm light, never used on the light page.'),
 'accent':   ('Pōhutukawa',   (0.530, 0.190, 30),  'The one accent: one button per view', 'Hue 30, lightness 0.53, chroma 0.19. White words on it.'),
 'accent_press': ('Pōhutukawa pressed', (0.467, 0.190, 30), 'Button hover and pressed', 'Accent lightness minus 0.063.'),
 'error':    ('Deep red',     (0.420, 0.150, 27),  'Problem: red words plus a 2 px border plus the word Problem', 'Same as the kit.'),
 'success':  ('Leaf',         (0.450, 0.095, 150), 'Done: green words plus the word Done', 'Same as the kit.'),
}

KOWHAI = hexes(A['colours'])
BUSH = hexes(C['colours'])
IRON = hexes(IRONSAND)
# Photo only: a warm mid-tone halfway between Pōhutukawa and Flax, so the picture glows amber and the red stays on the one button.
EMBER = mix(IRON['accent'], IRON['flax'], 0.5)

# What each option paints on the first screen. Option 1 applies Brad's web rule D-HOMEPLAN-335-9d2c
# (white page, no pale tints, gold for buttons only) to the approved Kowhai values.
OPTIONS = {
 'kowhai': dict(
    title='Kōwhai, pictures matched', page=KOWHAI['white'], hero=KOWHAI['ink'], ink=KOWHAI['ink'], muted=KOWHAI['slate'],
    heading='#ffffff', highlight='#ffffff', copy=KOWHAI['rule'], note=KOWHAI['rule'], line=KOWHAI['rule'],
    accent=KOWHAI['kowhai'], accent_press=KOWHAI['kowhai_press'], on_accent=KOWHAI['ink'], tide=KOWHAI['tide'],
    band=KOWHAI['tide'], band_text='#ffffff', leaf=KOWHAI['success'],
    ramp=[KOWHAI['ink'], KOWHAI['ink'], KOWHAI['tide'], KOWHAI['slate'], KOWHAI['kowhai_press'], KOWHAI['kowhai'], '#ffffff']),
 'bush': dict(
    title='Bush', page=BUSH['ivory'], hero=BUSH['bush'], ink=BUSH['night'], muted=BUSH['slate'],
    heading='#ffffff', highlight=BUSH['butter'], copy=BUSH['sage'], note=BUSH['sage'], line=BUSH['rule'],
    accent=BUSH['bush'], accent_press=BUSH['bush_hover'], on_accent='#ffffff', tide=BUSH['fern'],
    band=BUSH['bush'], band_text='#ffffff', leaf=BUSH['fern'],
    ramp=[BUSH['night'], BUSH['bush'], BUSH['fern'], BUSH['butter'], '#ffffff']),
 'ironsand': dict(
    title='Ironsand (new)', page=IRON['shell'], hero=IRON['ink'], ink=IRON['ink'], muted=IRON['basalt'],
    heading='#ffffff', highlight=IRON['flax'], copy=IRON['pumice'], note=IRON['pumice'], line=IRON['line'],
    accent=IRON['accent'], accent_press=IRON['accent_press'], on_accent='#ffffff', tide=IRON['ink'],
    band=IRON['ink'], band_text='#ffffff', leaf=IRON['success'],
    ramp=[IRON['ink'], IRON['ink'], IRON['basalt'], EMBER, IRON['flax'], '#ffffff']),
}

# Every text pair that shows on the home first screen, as (label, foreground key, background key, size class).
PAIRS = [
 ('Heading, first line', 'heading', 'hero', 'large'),
 ('Heading, highlight line', 'highlight', 'hero', 'large'),
 ('Line under the heading', 'copy', 'hero', 'body'),
 ('"Which AI does your team use?"', 'heading', 'hero', 'body'),
 ('"Using more than one..." note', 'note', 'hero', 'body'),
 ('AI tool names on the logo buttons', 'ink', '#ffffff', 'body'),
 ('Menu links', 'muted', 'page', 'body'),
 ('"Let\'s talk" button words', 'on_accent', 'accent', 'body'),
 ('Picture caption "People lead. AI helps."', 'ink', 'page', 'body'),
]


def val(o, k):
    return k if k.startswith('#') else o[k]


def main():
    print('Palette test CE-S338-PALETTETEST-20261029-5e1b. Contrast by WCAG 2 formula (colourlib.cr).')
    print('Needs: body text 4.5 to 1; large text (heading, 24 px and up) 3 to 1.\n')
    print('Ironsand values (computed from the OKLCH rules above):')
    for k, (n, spec, role, rule) in IRONSAND.items():
        L, Cc, H = oklch(IRON[k])
        print(f'  {n:20s} {IRON[k].upper()}  oklch {L:.3f} {Cc:.3f} {H:5.0f}  {role}')
    print()
    worst_all = []
    for key, o in OPTIONS.items():
        print(f'== {o["title"]} ==')
        for label, f, b, size in PAIRS:
            fg, bg = val(o, f), val(o, b)
            c = cr(fg, bg)
            need = 3.0 if size == 'large' else 4.5
            ok = 'pass' if c >= need else 'FAIL'
            worst_all.append((c, key, label))
            print(f'  {label:42s} {fg.upper()} on {bg.upper()}  {c:5.2f} to 1  needs {need}  {ok}')
        # The logo buttons are white tiles on the first-screen colour; their edge needs 3 to 1.
        print(f'  {"Logo button edge (white tile on first screen)":42s} #FFFFFF on {o["hero"].upper()}  {cr("#ffffff", o["hero"]):5.2f} to 1  needs 3.0  '
              f'{"pass" if cr("#ffffff", o["hero"]) >= 3 else "FAIL"}')
        # Colour-blind check on the weakest body pair.
        body = [(val(o, f), val(o, b)) for _, f, b, s in PAIRS if s == 'body']
        for kind in ('protan', 'deutan', 'tritan'):
            w = min(cr(sim(f, kind), sim(b, kind)) for f, b in body)
            print(f'  weakest body pair, {kind} simulation: {w:5.2f} to 1')
        print(f'  accent against page: {cr(o["accent"], o["page"]):5.2f} to 1, hue gap {hue_gap(o["accent"], o["page"]):4.0f}, '
              f'page chroma {oklch(o["page"])[1]:.3f}')
        print()
    if 'error' in IRONSAND:
        print(f'Ironsand accent vs Deep red (Problem): distance {de(IRON["accent"], IRON["error"]):4.1f} '
              f'(under about 3 is hard to tell apart side by side), contrast {cr(IRON["accent"], IRON["error"]):4.2f}')
    print(f'Lowest pair across all options: {min(worst_all)[0]:.2f} to 1 ({min(worst_all)[1]}, {min(worst_all)[2]})')


if __name__ == '__main__':
    main()
