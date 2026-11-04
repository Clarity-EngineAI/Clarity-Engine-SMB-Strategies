#!/usr/bin/env python3
"""Background options tests (CE-S304-COLOUR-20261028-9d2c, second pass).
Pure Python. Run: python3 -I options_tests.py > ../results.txt  (also writes ../options.json)
Reuses the colour maths from ../../scripts/palette_tests.py."""
import sys, os, json, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scripts'))
from palette_tests import h2r, r2h, lum, cr, oklch, sim, grey, de, unlin

def from_oklch(L, C, H):
    a = C*math.cos(math.radians(H)); b = C*math.sin(math.radians(H))
    l = (L+0.3963377774*a+0.2158037573*b)**3; m = (L-0.1055613458*a-0.0638541728*b)**3; s = (L-0.0894841775*a-1.2914855480*b)**3
    rgb = [4.0767416621*l-3.3077115913*m+0.2309699292*s, -1.2684380046*l+2.6097574011*m-0.3413193965*s, -0.0041960863*l-0.7034186147*m+1.7076147010*s]
    assert all(-0.001 <= x <= 1.001 for x in rgb), ('out of gamut', L, C, H, rgb)
    return r2h(rgb)

YELLOW='#ffd64e'; MINT='#c5e5cb'; PURPLE='#cec8f4'; CHAR='#1c1b1f'; T2='#55525b'; AMBER='#916600'; RULE='#d4d0c8'

# Each option: canvas (page background) and quiet fill (tabs, hover, selected, source note). Rule for each is stated.
# nudged yellow for G: hue 92 -> 100, same lightness, chroma 0.158 (smallest move that opens a hue gap)
Y_NUDGE = from_oklch(0.888, 0.158, 100)
def derive_pressed(y):
    L,C,H = oklch(y); return from_oklch(L-0.063, C, H)

OPTIONS = [
 dict(id='0', name='Current', rule='As in BS1 draft 2: warm white #f9f6f0 canvas, sand #eae7e1 quiet fill.',
      canvas='#f9f6f0', quiet='#eae7e1', yellow=YELLOW, pressed='#eac13c', dark=False),
 dict(id='A', name='Cool white', rule='Hue of charcoal (297), lightness 0.985, chroma 0.004. Quiet fill: same hue, lightness 0.955.',
      canvas=from_oklch(0.985,0.004,297), quiet=from_oklch(0.955,0.006,297), yellow=YELLOW, pressed='#eac13c', dark=False),
 dict(id='B', name='Neutral paper', rule='Chroma 0.002, hue 90, lightness 0.975. Quiet fill: lightness 0.940. No tint at all.',
      canvas=from_oklch(0.975,0.002,90), quiet=from_oklch(0.940,0.002,90), yellow=YELLOW, pressed='#eac13c', dark=False),
 dict(id='C', name='Violet mist', rule='Hue of pale purple (291), the opposite of yellow (199 degrees away), chroma 0.012, lightness 0.972. Quiet fill: chroma 0.016, lightness 0.935.',
      canvas=from_oklch(0.972,0.012,291), quiet=from_oklch(0.935,0.016,291), yellow=YELLOW, pressed='#eac13c', dark=False),
 dict(id='D', name='Mint mist', rule='Hue of mint (151), the bridge colour between yellow and violet, chroma 0.010, lightness 0.975. Quiet fill: chroma 0.014, lightness 0.940.',
      canvas=from_oklch(0.975,0.010,151), quiet=from_oklch(0.940,0.014,151), yellow=YELLOW, pressed='#eac13c', dark=False),
 dict(id='E', name='Greige stone', rule='Deeper warm stone: hue 80, chroma 0.014, lightness 0.915. Quiet fill: lightness 0.880. Inputs and print stay white.',
      canvas=from_oklch(0.915,0.014,80), quiet=from_oklch(0.880,0.014,80), yellow=YELLOW, pressed='#eac13c', dark=False),
 dict(id='F', name='Charcoal canvas', rule='Charcoal #1c1b1f is the page. Quiet fill: charcoal lifted to lightness 0.30, same hue. Supporting text on dark: rule colour #d4d0c8. Warm white stays as the light reading surface.',
      canvas=CHAR, quiet=from_oklch(0.30,0.010,297), yellow=YELLOW, pressed='#eac13c', dark=True),
 dict(id='G', name='Yellow nudged', rule='Smallest change to the yellow only: hue 92 to 100, lightness 0.888 and near-equal chroma (0.158). Canvas and sand unchanged. Pressed derived by the same rule (lightness minus 0.063).',
      canvas='#f9f6f0', quiet='#eae7e1', yellow=Y_NUDGE, pressed=derive_pressed(Y_NUDGE), dark=False),
 dict(id='H', name='White canvas', rule='Canvas is pure white. Warm white #f9f6f0 is demoted to the quiet fill; sand stays for hover only.',
      canvas='#ffffff', quiet='#f9f6f0', yellow=YELLOW, pressed='#eac13c', dark=False),
]

def lch(h):
    L,C,H = oklch(h); return f'L {L:.3f} C {C:.3f} H {H:3.0f}'

def main():
    print('=== A. DIAGNOSIS: yellow against each neutral ===')
    print('yellow', YELLOW, lch(YELLOW))
    for n,h in (('warm white (website canvas)','#f9f6f0'),('sand (tab and hover fill)','#eae7e1'),('form page #f8f7f3','#f8f7f3'),('form panel #f1f0eb','#f1f0eb'),('form page override #f6f5f1','#f6f5f1')):
        yL,yC,yH = oklch(YELLOW); nL,nC,nH = oklch(h)
        print(f'{n:30s}{h}  {lch(h)}  hue gap {abs(yH-nH):4.1f}  chroma ratio yellow:neutral {yC/nC:5.1f}  lightness gap {yL-nL:+.3f}  edge contrast {cr(YELLOW,h):.2f}  distance {de(YELLOW,h):.1f}')
    print('\nHow much of the neutral\'s own warmth is the yellow\'s warmth: neutral hue minus yellow hue (a small gap means the neutral is a pale copy of the yellow).')
    print('\n=== B. THE OPTIONS ===')
    for o in OPTIONS:
        print(f"[{o['id']}] {o['name']}: canvas {o['canvas']} ({lch(o['canvas'])}), quiet {o['quiet']} ({lch(o['quiet'])}), yellow {o['yellow']} ({lch(o['yellow'])}), pressed {o['pressed']}")
        print('    rule:', o['rule'])
    print('\n=== C. CHECKS PER OPTION ===')
    for o in OPTIONS:
        c,q,y = o['canvas'], o['quiet'], o['yellow']
        print(f"\n--- [{o['id']}] {o['name']}  canvas {c}  quiet {q}")
        if o['dark']:
            print(f"  text: white on canvas {cr('#ffffff',c):.2f}; supporting (#d4d0c8) on canvas {cr(RULE,c):.2f}; supporting on quiet {cr(RULE,q):.2f}")
            print(f"  yellow focus ring on canvas {cr(y,c):.2f}; amber focus on canvas {cr(AMBER,c):.2f} (amber not used on dark)")
            print(f"  charcoal text on yellow {cr(CHAR,y):.2f}, mint {cr(CHAR,MINT):.2f}, purple {cr(CHAR,PURPLE):.2f}")
            edges = {'yellow':y,'mint':MINT,'purple':PURPLE,'quiet':q}
        else:
            print(f"  charcoal on canvas {cr(CHAR,c):.2f}, on quiet {cr(CHAR,q):.2f}")
            print(f"  supporting #55525b on canvas {cr(T2,c):.2f}, on quiet {cr(T2,q):.2f}")
            print(f"  amber #916600 focus on canvas {cr(AMBER,c):.2f}, on quiet {cr(AMBER,q):.2f} (needs 3)")
            print(f"  charcoal on yellow {cr(CHAR,y):.2f}")
            edges = {'yellow':y,'mint':MINT,'purple':PURPLE,'quiet':q}
        print('  edge contrast against canvas: ' + ', '.join(f'{k} {cr(v,c):.2f}' for k,v in edges.items()))
        yL,yC,yH = oklch(y); nL,nC,nH = oklch(c)
        print(f"  hue gap yellow to canvas {abs(yH-nH):.0f} deg, chroma ratio {yC/max(nC,1e-3):.1f}, distance yellow-canvas {de(y,c):.1f}")
        print('  panel tell-apart on canvas (distance from canvas; under 3 means the panel melts in):  ' + ', '.join(f'{k} {de(v,c):.1f}' for k,v in edges.items()))
        for kind in ('protan','deutan','tritan','grey'):
            f = (lambda h: grey(h)) if kind=='grey' else (lambda h,k=kind: sim(h,k))
            worst_name, worst = min(((k, de(f(v), f(c))) for k,v in edges.items() if k!='quiet'), key=lambda t:t[1])
            print(f"  [{kind}] yellow vs canvas distance {de(f(y),f(c)):.1f}, contrast {cr(f(y),f(c)):.2f}; weakest panel is {worst_name} at {worst:.1f}; yellow vs mint {de(f(y),f(MINT)):.1f}, yellow vs purple {de(f(y),f(PURPLE)):.1f}")
        if o['dark']:
            print(f"  logo: white mark on canvas {cr('#ffffff',c):.2f}; black mark not used on this canvas (on yellow button {cr('#000000',y):.2f})")
        else:
            print(f"  logo: black mark on canvas {cr('#000000',c):.2f}, on quiet {cr('#000000',q):.2f}; white mark on charcoal sections {cr('#ffffff',CHAR):.2f}; black mark on yellow {cr('#000000',y):.2f}")
        print(f"  pressed {o['pressed']}: charcoal on pressed {cr(CHAR,o['pressed']):.2f}; pressed vs yellow distance {de(y,o['pressed']):.1f}")
    json.dump(OPTIONS, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'options.json'),'w'), indent=1)

def extras():
    print('\n=== D. RECOMMENDED OPTION A: matching rule colour and value count ===')
    r = from_oklch(0.859, 0.008, 297); a = OPTIONS[1]['canvas']
    print(f'cool rule {r} (lightness 0.859 like today, hue of charcoal): on canvas {cr(r,a):.2f}, on white {cr(r,"#ffffff"):.2f}; today warm rule #d4d0c8 on canvas A {cr(RULE,a):.2f}')
    print('\nValue count per option (colours in the whole system):')
    base = ['charcoal','white','canvas','yellow','mint','purple','supporting text','rule','quiet fill','pressed','amber','deep red']
    print('  0, A, B, C, D, E, G: 12 (canvas and quiet fill replace warm white and sand)')
    print('  H: 12 (white is the canvas; warm white becomes the quiet fill; sand stays for hover)')
    print('  F: 13 if sand is kept; 12 only if sand is dropped and hover on light surfaces uses warm white (contrast 1.08 against white, weak)')

main()
extras()
