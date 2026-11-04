#!/usr/bin/env python3
"""Runs every colour test for the three directions and the old palette.
Usage: python3 run_tests.py   (writes results.txt and results.json next to this file)
Task CE-S306-COLOURIDENTITY-20261028-9d2c."""
import json, itertools, os
from colourlib import *
from directions import DIRECTIONS, CURRENT, resolve

HERE = os.path.dirname(os.path.abspath(__file__))
out, R = [], {}
def P(s=''): out.append(s)

def verdict(r): return 'AAA' if r >= 7 else 'AA text' if r >= 4.5 else 'large/graphic only' if r >= 3 else 'FAIL'

# ---------- Baseline: why yellow looks muddy on the warm greys ----------
P('=== BASELINE: the old palette, signature yellow #ffd64e against its neutrals ===')
P('Mud test: a neutral that shares the signature\'s hue family (hue gap under 35 degrees) and has any tint (chroma over 0.006)')
P('reads as a washed-out or darkened version of the signature, i.e. khaki, beige or mud. A cool or truly neutral ground does not.')
base = {}
for n in ('warm_white', 'sand', 'white', 'charcoal'):
    y, nb = CURRENT['yellow'], CURRENT[n]
    L, Cc, H = oklch(nb)
    gap = hue_gap(y, nb); mud = Cc > 0.006 and gap < 35
    base[n] = dict(neutral=nb, contrast=cr(y, nb), dE=de(y, nb), hue_gap=gap, neutral_chroma=Cc, mud=mud)
    P(f'  yellow vs {n:10s} {nb}  contrast {cr(y, nb):5.2f}  distance {de(y, nb):5.1f}  hue gap {gap:5.0f}  neutral chroma {Cc:.3f}  MUD={mud}')
R['baseline'] = base
P('  Pale purple #cec8f4 hue 291 and chroma 0.061 is the cliche set Brad named; it is removed in all three directions.')

for D in DIRECTIONS:
    key = D['key']; pal = resolve(D); H = {k: v['hex'] for k, v in pal.items()}
    res = dict(name=D['display'], palette=pal)
    P(f'\n\n######## DIRECTION {key}: {D["display"]} ########')
    P('\n-- Palette (HEX, RGB, HSL, OKLCH)')
    for k, v in pal.items():
        h = v['hex']; r = rgb255(h); s = hsl(h)
        P(f'{v["name"]:15s}{h}  rgb({r[0]},{r[1]},{r[2]})  hsl({s[0]},{s[1]}%,{s[2]}%)  oklch({v["L"]:.3f} {v["C"]:.3f} {v["H"]:.0f})  [{v["kind"]}]')
        v['rgb'] = r; v['hsl'] = s
    P(f'Colour count: {len(pal)} (limit about 12 including functional)')
    res['count'] = len(pal)

    # ---- Signature edge against each light neutral
    P('\n-- Signature against each neutral (the "does it sit well" test)')
    sig = H[D['sig']]; edge = {}
    for n in D['surfaces']:
        if n == D['sig']: continue
        nb = H[n]; Lc, Cc, Hh = oklch(nb); gap = hue_gap(sig, nb)
        # only a LIGHT signature turns to khaki beside a tinted neutral; a dark signature's tint is just a tint
        mud = Cc > 0.006 and gap < 35 and Lc > 0.6 and oklch(sig)[0] > 0.7
        edge[n] = dict(contrast=cr(sig, nb), dE=de(sig, nb), hue_gap=gap, neutral_chroma=Cc, mud=mud)
        P(f'  {pal[D["sig"]]["name"]} vs {pal[n]["name"]:12s} contrast {cr(sig, nb):5.2f}  distance {de(sig, nb):5.1f}  hue gap {gap:4.0f}  neutral chroma {Cc:.3f}  MUD={mud}')
    res['edge'] = edge

    # ---- Full matrix
    keys = list(pal.keys())
    P('\n-- Contrast, every foreground on every background (text needs 4.5, large text and graphics 3)')
    P(' ' * 16 + ''.join(f'{pal[b]["name"][:9]:>10s}' for b in keys))
    mat = {}
    for f in keys:
        row = ''
        for b in keys:
            c = cr(H[f], H[b]); mat[f'{f}|{b}'] = c
            row += f'{c:10.2f}' if f != b else '       n/a'
        P(f'{pal[f]["name"][:15]:16s}{row}')
    res['matrix'] = mat

    # ---- Approved and forbidden pairs
    P('\n-- Approved text pairs (must be 4.5 or more, or marked graphic)')
    appr = []
    for f, b in D['approve']:
        c = cr(H[f], H[b])
        ok = c >= 4.5
        appr.append(dict(fg=f, bg=b, contrast=c, ok=ok, verdict=verdict(c)))
        P(f'  {pal[f]["name"]:14s} on {pal[b]["name"]:12s} {c:6.2f}  {verdict(c)}')
    res['approved'] = appr
    P('\n-- Forbidden pairs (must fail or be unsafe for text)')
    forb = []
    for f, b in D['forbid']:
        c = cr(H[f], H[b]); forb.append(dict(fg=f, bg=b, contrast=c, verdict=verdict(c)))
        P(f'  {pal[f]["name"]:14s} on {pal[b]["name"]:12s} {c:6.2f}  {verdict(c)}')
    res['forbidden'] = forb

    # ---- Logo on every surface
    P('\n-- Logo mark (black and white) on every surface. Graphics need 3.')
    logo = {}
    for s in D['surfaces']:
        cb, cw = cr('#000000', H[s]), cr('#ffffff', H[s])
        logo[s] = dict(black=cb, white=cw, black_ok=cb >= 3, white_ok=cw >= 3)
        P(f'  on {pal[s]["name"]:12s} black mark {cb:6.2f} {"ok" if cb >= 3 else "NO"}   white mark {cw:6.2f} {"ok" if cw >= 3 else "NO"}')
    # Rule is a line colour: check it too so the "never on Rule" line is proven.
    r_ = H[D['rule']]; P(f'  on {pal[D["rule"]]["name"]:12s} black mark {cr("#000000", r_):6.2f}   white mark {cr("#ffffff", r_):6.2f}  (decoration colour, never a ground)')
    res['logo'] = logo

    # ---- Colour-blind
    P('\n-- Colour-blind simulation (protan = red-blind, deutan = green-blind, tritan = blue-blind)')
    cvd = {}
    for kind in ('protan', 'deutan', 'tritan'):
        sims = {k: sim(H[k], kind) for k in keys}
        worst_text = min((cr(sims[f], sims[b]), f, b) for f, b in D['approve'])
        # Pairs that must stay tellable apart: signature, link, error, success, tint, page
        must = [(D['sig'], D['page']), (D['err'], D['ink']), (D['err'], D['ok']), (D['sig'], D['err']), (D['link'], D['ink']), (D['tint'], D['page'])]
        seen = set(); prs = []
        for a, b in must:
            if a == b or (a, b) in seen or (b, a) in seen: continue
            seen.add((a, b)); prs.append(dict(a=a, b=b, dE=de(sims[a], sims[b]), contrast=cr(sims[a], sims[b])))
        cvd[kind] = dict(sims=sims, worst_text=dict(contrast=worst_text[0], fg=worst_text[1], bg=worst_text[2]), pairs=prs)
        P(f'  {kind}: weakest approved text pair {pal[worst_text[1]]["name"]} on {pal[worst_text[2]]["name"]} = {worst_text[0]:.2f}')
        for p in prs:
            P(f'      {pal[p["a"]]["name"]:14s} vs {pal[p["b"]]["name"]:12s} distance {p["dE"]:5.1f}  contrast {p["contrast"]:5.2f}')
    res['cvd'] = cvd

    # ---- Greyscale
    P('\n-- Greyscale (what a black-and-white printer or photocopier gives)')
    gs = {k: grey(H[k]) for k in keys}
    pg = [(D['sig'], D['page']), (D['tint'], D['page']), (D['fill'], D['page']), (D['sig'], D['tint']), (D['err'], D['ink']), (D['link'], D['ink'])]
    grey_pairs = []
    for a, b in pg:
        if a == b: continue
        c = cr(H[a], H[b]); grey_pairs.append(dict(a=a, b=b, contrast=c))
        flag = 'merges: the written label must carry it' if c < 1.5 else 'separates by tone'
        P(f'  {pal[a]["name"]:14s} vs {pal[b]["name"]:12s} contrast {c:5.2f}  {flag}')
    res['grey'] = dict(swatches=gs, pairs=grey_pairs)

    # ---- Dark backgrounds
    P('\n-- On the dark ground')
    dk = H[D['dark']]; dkres = {}
    for k in keys:
        if k == D['dark']: continue
        c = cr(H[k], dk); dkres[k] = c
    for k in ('white', D['sig'], D['page'], D['text2'], D['link']):
        if k in dkres: P(f'  {pal[k]["name"]:14s} on {pal[D["dark"]]["name"]:12s} {dkres[k]:6.2f}  {verdict(dkres[k])}')
    res['dark'] = dkres

    # ---- Projector and glare
    P('\n-- Projector (contrast cut by mixing 40 percent toward mid grey) and glare (25 percent white veil)')
    proj = []
    for f, b in D['approve']:
        cp = cr(mix(H[f], '#808080', 0.4), mix(H[b], '#808080', 0.4)); cg = cr(mix(H[f], '#ffffff', 0.25), mix(H[b], '#ffffff', 0.25))
        proj.append(dict(fg=f, bg=b, projector=cp, glare=cg))
    worst_p = min(proj, key=lambda x: x['projector']); worst_g = min(proj, key=lambda x: x['glare'])
    ink_pairs = [x for x in proj if x['fg'] == D['ink']]
    P(f'  Weakest on projector: {pal[worst_p["fg"]]["name"]} on {pal[worst_p["bg"]]["name"]} {worst_p["projector"]:.2f}')
    P(f'  Weakest in glare:     {pal[worst_g["fg"]]["name"]} on {pal[worst_g["bg"]]["name"]} {worst_g["glare"]:.2f}')
    P(f'  Main ink on its backgrounds on a projector: ' + ', '.join(f'{x["projector"]:.2f}' for x in ink_pairs))
    res['projector'] = proj

    R[key] = res

# ---------- Summary ----------
P('\n\n######## SUMMARY ########')
for D in DIRECTIONS:
    r = R[D['key']]; pal = r['palette']
    fails = [(a['fg'], a['bg'], a['contrast']) for a in r['approved'] if not a['ok']]
    P(f'Direction {D["key"]} {D["display"]}: {r["count"]} colours; approved pairs below 4.5: {len(fails)}')
    for f, b, c in fails: P(f'    {pal[f]["name"]} on {pal[b]["name"]} = {c:.2f}')
    muds = [pal[n]['name'] for n, e in r['edge'].items() if e['mud']]
    P(f'    signature mud flags: {muds if muds else "none"}')

open(os.path.join(HERE, 'results.txt'), 'w').write('\n'.join(out) + '\n')
json.dump(R, open(os.path.join(HERE, 'results.json'), 'w'), indent=1)
print('\n'.join(out[-30:]))
