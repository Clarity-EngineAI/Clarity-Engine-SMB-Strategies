#!/usr/bin/env python3
"""Colour palette tests for Clarity Engine (CE-S304-COLOUR-20261028-9d2c).
Pure Python, no packages. Run: python3 palette_tests.py > results.txt
Calculates OKLCH, WCAG contrast, colour-blind simulation (Machado 2009, severity 1.0),
greyscale separation, and a pairing matrix for the CURRENT and RECOMMENDED palettes."""
import math, json, itertools, sys

CURRENT = {
 'charcoal':'#1c1b1f','white':'#ffffff','warm_white':'#f9f6f0','yellow':'#ffd64e',
 'mint':'#c5e5cb','purple':'#cec8f4','text2':'#55525b','rule_doc':'#d5d1d6',
 'muted_web':'#676367','sand':'#eae7e1','rule_web':'#d4d0c8','yellow_pressed':'#eac13c',
 'focus_amber':'#916600','error_red':'#8b2828'}

# Recommended: see PALETTE_RECOMMENDED.md. Every value is an existing value or derived by rule.
RECOMMENDED = {
 'charcoal':'#1c1b1f','white':'#ffffff','warm_white':'#f9f6f0','yellow':'#ffd64e',
 'mint':'#c5e5cb','purple':'#cec8f4','text2':'#55525b','rule':'#d4d0c8',
 'sand':'#eae7e1','yellow_pressed':'#eac13c','focus_amber':'#916600','error_red':'#8b2828'}

def h2r(h): h=h.lstrip('#'); return [int(h[i:i+2],16)/255 for i in (0,2,4)]
def lin(c): return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
def unlin(c): c=max(0,min(1,c)); return 12.92*c if c<=0.0031308 else 1.055*c**(1/2.4)-0.055
def r2h(r): return '#%02x%02x%02x'%tuple(round(unlin(x)*255) for x in r)
def lum(h):
    r,g,b=[lin(x) for x in h2r(h)]; return 0.2126*r+0.7152*g+0.0722*b
def cr(a,b):
    la,lb=lum(a),lum(b); hi,lo=max(la,lb),min(la,lb); return (hi+0.05)/(lo+0.05)
def oklch(h):
    r,g,b=[lin(x) for x in h2r(h)]
    l=0.4122214708*r+0.5363325363*g+0.0514459929*b
    m=0.2119034982*r+0.6806995451*g+0.1073969566*b
    s=0.0883024619*r+0.2817188376*g+0.6299787005*b
    l,m,s=[x**(1/3) for x in (l,m,s)]
    L=0.2104542553*l+0.7936177850*m-0.0040720468*s
    a=1.9779984951*l-2.4285922050*m+0.4505937099*s
    bb=0.0259040371*l+0.7827717662*m-0.8086757660*s
    C=math.hypot(a,bb); H=math.degrees(math.atan2(bb,a))%360
    return L,C,H
# Machado et al. 2009, severity 1.0, applied in linear RGB
CVD={
 'protan':[[0.152286,1.052583,-0.204868],[0.114503,0.786281,0.099216],[-0.003882,-0.048116,1.051998]],
 'deutan':[[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]],
 'tritan':[[1.255528,-0.076749,-0.178779],[-0.078411,0.930809,0.147602],[0.004733,0.691367,0.303900]]}
def sim(h,kind):
    c=[lin(x) for x in h2r(h)]; M=CVD[kind]
    return r2h([sum(M[i][j]*c[j] for j in range(3)) for i in range(3)])
def grey(h): y=lum(h); return r2h([y,y,y])
def de(a,b):  # OKLab distance x100
    def lab(h):
        L,C,H=oklch(h); return L,C*math.cos(math.radians(H)),C*math.sin(math.radians(H))
    x,y=lab(a),lab(b); return 100*math.sqrt(sum((p-q)**2 for p,q in zip(x,y)))

def report(name,P):
    print(f'\n=== {name} ===')
    print('\n-- OKLCH (L lightness 0-1, C chroma, H hue degrees)')
    for k,v in P.items():
        L,C,H=oklch(v); print(f'{k:15s}{v}  L={L:.3f} C={C:.3f} H={H:5.0f}  luminance={lum(v):.3f}')
    print('\n-- Fills that sit side by side: distance apart (OKLab x100; under 3 = hard to tell apart)')
    fills=[k for k in P if k in('white','warm_white','yellow','mint','purple','sand','charcoal')]
    for a,b in itertools.combinations(fills,2):
        print(f'{a:11s}{b:11s} apart={de(P[a],P[b]):5.1f}  contrast={cr(P[a],P[b]):5.2f}')
    print('\n-- Colour-blind and greyscale: contrast of the three pastel + yellow fills against the page (white) and each other')
    for kind in ('protan','deutan','tritan','grey'):
        f=(lambda h:grey(h)) if kind=='grey' else (lambda h,k=kind:sim(h,k))
        print(f'[{kind}]')
        for a,b in itertools.combinations(['yellow','mint','purple'],2):
            print(f'  {a}/{b}: distance {de(f(P[a]),f(P[b])):.1f}, contrast {cr(f(P[a]),f(P[b])):.2f}')
        for a in ('yellow','mint','purple'):
            print(f'  {a} on warm white: contrast {cr(f(P[a]),f(P["warm_white"])):.2f}')
        print(f'  charcoal on yellow/mint/purple: '+', '.join(f'{cr(f(P["charcoal"]),f(P[x])):.1f}' for x in('yellow','mint','purple')))
        print(f'  error_red vs charcoal text (is red still told from black?): distance {de(f(P["error_red"]),f(P["charcoal"])):.1f}')
        print(f'  focus_amber on warm white: {cr(f(P["focus_amber"]),f(P["warm_white"])):.2f} (needs 3)')
    print('\n-- Pairing matrix: text on background (WCAG)')
    texts=[k for k in P if k in('charcoal','text2','muted_web','error_red','focus_amber','white')]
    bgs=[k for k in P if k in('white','warm_white','sand','yellow','mint','purple','charcoal')]
    print(' '*12+''.join(f'{b:>11s}' for b in bgs))
    for t in texts:
        row=''
        for b in bgs:
            if t==b: row+=f'{"-":>11s}'; continue
            c=cr(P[t],P[b]); row+=f'{c:>9.2f}{"*" if c>=4.5 else " "} '[:11].rjust(11)
        print(f'{t:12s}{row}')
    print('(* = passes 4.5)')
    print('\n-- Graphics and borders (need 3)')
    for k in [x for x in P if x.startswith('rule') or x in('sand','yellow_pressed')]:
        print(f'{k:15s} on white {cr(P[k],"#ffffff"):.2f}  on warm white {cr(P[k],P["warm_white"]):.2f}')
    for k in ('text2','muted_web'):
        if k in P: print(f'{k:15s} as input border on white {cr(P[k],"#ffffff"):.2f}')
    print(f'yellow on white (as a shape edge) {cr(P["yellow"],"#ffffff"):.2f}; mint on white {cr(P["mint"],"#ffffff"):.2f}; purple on white {cr(P["purple"],"#ffffff"):.2f}')
    print(f'white logo mark on charcoal {cr("#ffffff",P["charcoal"]):.2f}; yellow on charcoal {cr(P["yellow"],P["charcoal"]):.2f}')
    print('\n-- Low-contrast displays and projectors: lightness steps lost if display is washed out (contrast reduced 40%)')
    def wash(h): return r2h([0.5+(unlin(lin(x))-0.5)*0.6 if False else 0.5+(x-0.5)*0.6 for x in h2r(h)])
    for a,b in (('charcoal','yellow'),('charcoal','mint'),('charcoal','purple'),('text2','purple'),('text2','warm_white')):
        print(f'  {a} on {b}: normal {cr(P[a],P[b]):.2f} -> washed {cr(wash(P[a]),wash(P[b])):.2f}')

if __name__=='__main__':
    report('CURRENT (BS1 draft 2)',CURRENT)
    report('RECOMMENDED',RECOMMENDED)
    print('\n=== Derived states (rule: move toward charcoal in OKLCH lightness, keep hue and chroma) ===')
    for name,base in (('yellow',RECOMMENDED['yellow']),('mint',RECOMMENDED['mint']),('purple',RECOMMENDED['purple'])):
        L,C,H=oklch(base); print(name,base,'L',round(L,3),'C',round(C,3),'H',round(H))

    def from_oklch(L,C,H):
        a=C*math.cos(math.radians(H)); b=C*math.sin(math.radians(H))
        l=(L+0.3963377774*a+0.2158037573*b)**3; m=(L-0.1055613458*a-0.0638541728*b)**3; s_=(L-0.0894841775*a-1.2914855480*b)**3
        r=4.0767416621*l-3.3077115913*m+0.2309699292*s_
        g=-1.2684380046*l+2.6097574011*m-0.3413193965*s_
        bl=-0.0041960863*l-0.7034186147*m+1.7076147010*s_
        return r2h([r,g,bl])
    print('\nRule check: pressed = same hue and chroma, lightness minus 0.063')
    L,C,H=oklch('#ffd64e'); print('  yellow pressed by rule:',from_oklch(L-0.063,C,H),'(website value #eac13c)')
    print('\nRule check: disabled = element at 50% over its background (disabled controls are exempt from 4.5, still must be visible and carry a word)')
    def mix(a,b,t): return r2h([lin(x)*t+lin(y)*(1-t) if False else (x*t+y*(1-t)) for x,y in zip(h2r(a),h2r(b))])
    for t,bg in (('#1c1b1f','#f9f6f0'),('#1c1b1f','#ffd64e')):
        m=mix(t,bg,0.5); print(f'  charcoal 50% on {bg}: {m} contrast {cr(m,bg):.2f}')
    print('\nSelected state: sand fill plus 3 px charcoal bar (shape, not colour alone). Hover on sand-filled rows: next step is rule colour.')
    print('  rule #d4d0c8 on sand', f'{cr("#d4d0c8","#eae7e1"):.2f}', ' sand on warm white', f'{cr("#eae7e1","#f9f6f0"):.2f}')
