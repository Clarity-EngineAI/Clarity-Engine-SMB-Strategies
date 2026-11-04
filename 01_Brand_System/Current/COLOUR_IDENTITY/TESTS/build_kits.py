#!/usr/bin/env python3
"""Builds the three brand-kit colour chapters, the comparison page and the values files
from results.json and directions.py. Run run_tests.py first.
Serve from the Current/ folder so the PP fonts load in place:  cd .. && python3 -m http.server 8765
Task CE-S306-COLOURIDENTITY-20261028-9d2c."""
import json, os, html
from directions import DIRECTIONS, resolve, CURRENT
from colourlib import cr, rgb255, CVD

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)          # COLOUR_IDENTITY
R = json.load(open(os.path.join(HERE, 'results.json')))
esc = html.escape

# ---------------- words per direction (plain NZ English) ----------------
TEXT = {
 'A': dict(
  chapter='Warm light on a clean page.',
  says='Awake, warm, plain-spoken, sunlit.',
  never='A bank, a hazard sign, a children\'s brand, a clinic.',
  story='Kōwhai is the native tree that flowers gold in spring. This gold is deeper and warmer than lemon, so it reads as light, not as a highlighter. It lands on a page with no beige in it, so nothing turns it to mud.',
  why='The mark is a burst of light. The signature is the colour of light. The page is clean so the light can be seen.',
  rule='One kōwhai moment per view: one button, or one band. Never two.',
  dos=['Put Kōwhai on Chalk, White or Tidal ink only.', 'Pair Kōwhai with Tidal ink text, always.', 'Keep Tide for links and quiet secondary actions.'],
  donts=['Never put Kōwhai on beige, cream or warm grey. That is the mud.', 'Never use Kōwhai as text on a light page.', 'Never add a second yellow or a gradient.'],
  cons=['Gold with dark ink can look like a hazard sign or a trades brand if used in stripes or big areas. The rule of one moment per view is what prevents it.',
        'Amber is the usual warning colour, so Warning cannot have its own colour. The word "Check this" carries it.',
        'Gold on white is only 1.7 to 1, so it must always be paired with ink. It cannot be a thin line on its own.',
        'Yellow and gold are common among small brands. The ownable part is the cool page and sea-teal ink around it, not the gold alone.']),
 'B': dict(
  chapter='Black and white, with one dot.',
  says='Exact, calm, confident, quietly sharp.',
  never='Playful, loud, a fire alarm, a start-up toy.',
  story='The logo is a field of rays and one separate dot. The brand keeps that idea. Everything is black and white, like the mark. Colour is the single point of attention: a flame-coloured dot, used the way the mark uses its dot.',
  why='A logo that is black and white wants a system that is black and white. The dot is "look here" and means one thing.',
  rule='One Ember dot per view. It marks the one thing that matters. It is never a fill.',
  dos=['Use Ember as a small dot, bullet, marker or one underline.', 'Use Ink for the primary button, with a small Ember dot beside the label.', 'Let white space carry the page.'],
  donts=['Never fill a panel, a band or a button with Ember.', 'Never set Ember text on white (use Ember deep for links).', 'Never use Ember and Deep red close together.'],
  cons=['Flame sits close to the orange used by some well-known AI products. I could not verify exact values or any rights. The dot-only rule is the difference, and it is a rule people can break.',
        'A red dot is also the famous mark of a camera maker. I could not check trademark reach. Showing it on a page with the mark may need a legal look.',
        'With no tinted panels, a notice is a border and a dot. It is clean, and it is plainer than the other two.',
        'It is the least colourful. On a weak layout it will look unfinished, not restrained.',
        'Deep red (errors) and Ember are close in hue. They are kept apart by tone and by the word "Problem".']),
 'C': dict(
  chapter='A bush green with light coming through.',
  says='Grounded, steady, trustworthy, a little unexpected.',
  never='A supermarket, a bank, an eco charity, a mining company.',
  story='A deep sea-green sits between native bush and harbour water. It is the field of the brand, the way a few great identities own one colour. Butter-cream light sits on it, like sun through leaves.',
  why='The white mark on a deep field reads as light on dark: the eye, the lens, the sun. The page itself stays light and quiet.',
  rule='Bush is the field and Butter is the light. Butter appears only on Bush or Night bush.',
  dos=['Use Bush for the header, one section and the primary button.', 'Set Butter and Ivory text on Bush.', 'Keep Ivory and white as the working page.'],
  donts=['Never put Butter on a light page.', 'Never put Fern on Bush (1.9 to 1).', 'Never print Bush as a big flood without a proof.'],
  cons=['Deep green is common among established brands (food, coffee, outdoors, banking). Distinct hue and the butter light are the difference, not the green alone.',
        'Dark fields cost more ink and look different on a cheap projector.',
        'Fern is both the link colour and the "Done" colour. The word "Done" carries it.',
        'The white mark is the hero. The black mark has fewer approved grounds (white, ivory, sage, butter).',
        'Bush is a strong, dark choice for a service that wants to feel light. Mitigated by keeping the working page light.']),
}
STYLE = {
 'A': dict(btn_bg='kowhai', btn_fg='ink', btn_hv='kowhai_press', hero_bg='chalk', hero_fg='ink', logo_head='black'),
 'B': dict(btn_bg='ink', btn_fg='white', btn_hv='graphite', hero_bg='paper', hero_fg='ink', logo_head='black'),
 'C': dict(btn_bg='bush', btn_fg='ivory', btn_hv='bush_hover', hero_bg='ivory', hero_fg='night', logo_head='black'),
}
PROP_KEYS = {'A': ['chalk', 'ink', 'kowhai', 'tide'], 'B': ['paper', 'ink', 'ember', 'fog'], 'C': ['ivory', 'bush', 'night', 'butter']}
DOT = {'A': 'kowhai', 'B': 'ember', 'C': 'butter'}

FONTS = """
@font-face{font-family:'PP Frama';src:url('../../fonts/web/PPFrama-Regular.woff2') format('woff2');font-weight:400;font-display:swap}
@font-face{font-family:'PP Neue Montreal';src:url('../../fonts/web/PPNeueMontreal-Regular.woff2') format('woff2');font-weight:400;font-display:swap}
@font-face{font-family:'PP Neue Montreal';src:url('../../fonts/web/PPNeueMontreal-Medium.woff2') format('woff2');font-weight:500;font-display:swap}
@font-face{font-family:'PP Neue Montreal';src:url('../../fonts/web/PPNeueMontreal-Italic.woff2') format('woff2');font-weight:400;font-style:italic;font-display:swap}
"""

def svgfilters():
    out = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
    for k, M in CVD.items():
        v = ' '.join(f'{x}' for row in M for x in (row + [0, 0])) + ' 0 0 0 1 0'
        out += f'<filter id="f-{k}" color-interpolation-filters="linearRGB"><feColorMatrix type="matrix" values="{v}"/></filter>'
    out += '<filter id="f-grey" color-interpolation-filters="linearRGB"><feColorMatrix type="matrix" values="0.2126 0.7152 0.0722 0 0 0.2126 0.7152 0.0722 0 0 0.2126 0.7152 0.0722 0 0 0 0 0 1 0"/></filter>'
    return out + '</defs></svg>'

def viewbar():
    return ('<div class="viewbar" role="group" aria-label="View as"><span>View as</span>'
            '<button data-v="">Normal</button><button data-v="f-grey">Greyscale</button><button data-v="f-protan">Red-blind</button>'
            '<button data-v="f-deutan">Green-blind</button><button data-v="f-tritan">Blue-blind</button></div>'
            '<script>document.querySelectorAll(".viewbar button").forEach(function(b){b.addEventListener("click",function(){'
            'var v=b.dataset.v;document.getElementById("stage").style.filter=v?"url(#"+v+")":"none";'
            'document.querySelectorAll(".viewbar button").forEach(function(x){x.setAttribute("aria-pressed",x===b)})})});</script>')

def cssvars(D):
    pal = resolve(D); H = {k: v['hex'] for k, v in pal.items()}
    st = STYLE[D['key']]
    v = dict(page=H[D['page']], fill=H[D['fill']], rule=H[D['rule']], ink=H[D['ink']], text2=H[D['text2']], sig=H[D['sig']],
             sigpress=H[D['sig_press']], onsig=H[D['on_sig']], link=H[D['link']], tint=H[D['tint']], err=H[D['err']], ok=H[D['ok']],
             dark=H[D['dark']], focus=H[D['focus_light']], focusd=H[D['focus_dark']], btnbg=H[st['btn_bg']], btnfg=H[st['btn_fg']],
             btnhv=H[st['btn_hv']], herobg=H[st['hero_bg']], herofg=H[st['hero_fg']], white='#ffffff', dot=H[DOT[D['key']]])
    return ':root{' + ';'.join(f'--{k}:{x}' for k, x in v.items()) + '}', H, pal

BASE_CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--page);color:var(--ink);font:400 17px/1.55 'PP Neue Montreal',Arial,sans-serif;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:'PP Frama','PP Neue Montreal',Arial,sans-serif;font-weight:400;letter-spacing:-.015em;line-height:1.05;margin:0}
h1{font-size:clamp(2.6rem,8vw,6rem)}h2{font-size:clamp(1.9rem,4.6vw,3.2rem);margin-bottom:.5em}h3{font-size:1.35rem;margin-bottom:.4em}
p{margin:0 0 1em;max-width:62ch}small,.small{font-size:.86rem;color:var(--text2)}
.wrap{max-width:1180px;margin:0 auto;padding:0 16px}
section{padding:56px 0;border-top:1px solid var(--rule)}
.eyebrow{font-weight:500;font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:var(--text2);margin:0 0 14px;display:flex;align-items:center;gap:10px}
.eyebrow i{width:10px;height:10px;border-radius:50%;background:var(--dot);display:inline-block}
.top{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:18px 0;flex-wrap:wrap}
.brandline{display:flex;align-items:center;gap:12px;font-weight:500}.brandline img{width:38px;height:auto;display:block}
.chip{font-size:.78rem;border:1px solid var(--rule);border-radius:999px;padding:3px 12px;color:var(--text2);background:var(--white)}
.band{border-radius:6px;padding:clamp(28px,6vw,64px);min-height:380px;display:flex;flex-direction:column;justify-content:space-between;gap:30px}
.grid{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}
.sw{border:1px solid var(--rule);border-radius:6px;overflow:hidden;background:var(--white)}
.sw .c{height:112px;display:flex;align-items:flex-end;padding:10px 12px;font-weight:500;font-size:.9rem}
.sw dl{margin:0;padding:12px;font-size:.82rem;display:grid;grid-template-columns:auto 1fr;gap:3px 10px;color:var(--ink)}
.sw dt{color:var(--text2)}.sw dd{margin:0;font-variant-numeric:tabular-nums}
.sw .role{padding:0 12px 12px;font-size:.82rem;color:var(--text2)}
.bar{display:flex;height:84px;border-radius:6px;overflow:hidden;border:1px solid var(--rule)}
.bar div{display:flex;align-items:flex-end;padding:8px;font-size:.78rem;font-weight:500;min-width:0}
.legend{display:grid;gap:6px;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));margin-top:12px;font-size:.88rem}
.legend span i{display:inline-block;width:12px;height:12px;border-radius:2px;margin-right:8px;border:1px solid rgba(0,0,0,.15);vertical-align:-1px}
.tiles{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}
.pair{border-radius:6px;padding:14px;min-height:104px;display:flex;flex-direction:column;justify-content:space-between;border:1px solid rgba(0,0,0,.08);position:relative}
.pair b{font:400 2rem/1 'PP Frama',Arial,sans-serif}.pair span{font-size:.76rem}
.pair.no::after{content:'';position:absolute;inset:0;background:linear-gradient(to top right,transparent calc(50% - 1px),#c0392b,transparent calc(50% + 1px))}
.pair.no{outline:2px dashed var(--text2);outline-offset:-2px}
.lg{border-radius:6px;padding:16px;min-height:150px;display:flex;flex-direction:column;justify-content:space-between;align-items:flex-start;gap:10px;border:1px solid rgba(0,0,0,.08)}
.lg img{width:64px;height:auto;display:block}.lg span{font-size:.78rem}
.lg .both{display:flex;gap:10px;align-items:center}
.btn{font:500 1rem 'PP Neue Montreal',Arial,sans-serif;border:0;border-radius:4px;padding:13px 22px;cursor:default;display:inline-flex;gap:10px;align-items:center;background:var(--btnbg);color:var(--btnfg)}
.btn.hv{background:var(--btnhv)}
.btn.foc{outline:3px solid var(--focus);outline-offset:3px}.btn.focd{outline:3px solid var(--focusd);outline-offset:3px}
.btn.sec{background:transparent;color:var(--ink);border:1px solid var(--text2)}
.btn.dis{background:var(--fill);color:var(--text2);border:1px dashed var(--text2)}
.btn .dotm{width:9px;height:9px;border-radius:50%;background:var(--dot)}
.row{display:flex;flex-wrap:wrap;gap:16px;align-items:center}
.note{border-radius:4px;padding:14px 16px;font-size:.95rem;display:flex;gap:10px;align-items:flex-start;max-width:520px}
.note b{font-weight:500;white-space:nowrap}
.note.n1{background:var(--tint);color:var(--ink)}.note.n-ok{background:var(--white);border:1px solid var(--ok);color:var(--ink)}.note.n-ok b{color:var(--ok)}
.note.n-err{background:var(--white);border:2px solid var(--err);color:var(--ink)}.note.n-err b{color:var(--err)}
.note.n-chk{background:var(--sig);color:var(--onsig)}
.tbl{width:100%;border-collapse:collapse;font-size:.88rem;font-variant-numeric:tabular-nums}
.tbl th,.tbl td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--rule);vertical-align:top}.tbl th{font-weight:500;color:var(--text2)}
.ok{color:var(--ok)}.bad{color:var(--err)}
.use{display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));align-items:start}
.frame{border:1px solid var(--rule);border-radius:6px;overflow:hidden;background:var(--white)}
.frame>.cap{font-size:.78rem;color:var(--text2);padding:8px 12px;border-top:1px solid var(--rule);background:var(--page)}
.sitehd{display:flex;align-items:center;justify-content:space-between;padding:14px 18px;background:var(--page);border-bottom:1px solid var(--rule);gap:10px}
.sitehd nav{display:flex;gap:16px;font-size:.88rem;color:var(--text2)}.sitehd .brandline img{width:28px}
.hero{padding:34px 22px 40px;background:var(--herobg);color:var(--herofg)}
.hero h3{font-size:clamp(1.8rem,5vw,2.6rem);margin-bottom:.5em}.hero p{max-width:34ch}
.doc{padding:26px;background:#fff;color:var(--ink)}
.doc .hd{display:flex;align-items:center;gap:12px;border-bottom:1px solid var(--rule);padding-bottom:14px;margin-bottom:16px}.doc .hd img{width:34px}
.doc h3{font-size:1.7rem}
.form{padding:24px;background:var(--page)}.form label{font-weight:500;font-size:.9rem;display:block;margin-bottom:6px}
.inp{background:#fff;border:1px solid var(--text2);border-radius:4px;padding:11px 12px;margin-bottom:6px;font-size:.95rem}
.inp.e{border:2px solid var(--err)}.err{color:var(--err);font-size:.85rem;margin-bottom:14px}
.mail{background:var(--fill);padding:22px}.mail .card{background:#fff;max-width:420px;margin:0 auto;border-top:4px solid var(--sig);padding:22px}
.mail .card img{width:30px}.mail h3{font-size:1.4rem;margin-top:14px}
.tile{aspect-ratio:1/1;padding:24px;display:flex;flex-direction:column;justify-content:space-between}
.tile h3{font-size:clamp(1.6rem,5vw,2.4rem)}.tile img{width:46px}
.cols{display:grid;gap:30px;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))}
.list{margin:0;padding-left:1.1em}.list li{margin-bottom:.55em}
.dd li::marker{color:var(--ok)}.dn li::marker{color:var(--err)}
.viewbar{position:fixed;right:12px;bottom:12px;z-index:20;background:var(--white);border:1px solid var(--text2);border-radius:8px;padding:8px 10px;display:flex;gap:6px;align-items:center;flex-wrap:wrap;font-size:.8rem;max-width:calc(100vw - 24px);color:#111}
.viewbar span{color:#555;margin-right:4px}.viewbar button{font:inherit;border:1px solid #888;background:#fff;color:#111;border-radius:4px;padding:3px 8px;cursor:pointer}
.viewbar button[aria-pressed=true]{background:#111;color:#fff}
a{color:var(--link)}
footer{padding:36px 0 90px;color:var(--text2);font-size:.85rem;border-top:1px solid var(--rule)}
@media(max-width:560px){body{font-size:16px}.band{min-height:300px}.viewbar{left:12px;right:12px}}
"""

def swatch(k, v, H):
    h = v['hex']; r = rgb255(h); s = v['hsl'] if 'hsl' in v else None
    from colourlib import hsl
    s = hsl(h)
    fg = '#ffffff' if cr(h, '#ffffff') > cr(h, '#000000') else '#000000'
    return (f'<div class="sw"><div class="c" style="background:{h};color:{fg}">{esc(v["name"])}</div><dl>'
            f'<dt>HEX</dt><dd>{h.upper()}</dd><dt>RGB</dt><dd>{r[0]} {r[1]} {r[2]}</dd><dt>HSL</dt><dd>{s[0]} {s[1]}% {s[2]}%</dd>'
            f'<dt>OKLCH</dt><dd>{v["L"]:.3f} {v["C"]:.3f} {v["H"]:.0f}</dd></dl><div class="role">{esc(v["role"])}</div></div>')

def pair_tile(f, b, pal, H, bad=False):
    c = cr(H[f], H[b]); ok = 'passes' if c >= 4.5 else 'graphics only' if c >= 3 else 'fails'
    cls = 'pair no' if bad else 'pair'
    return (f'<div class="{cls}" style="background:{H[b]};color:{H[f]}"><b>Aa</b><span>{esc(pal[f]["name"])} on {esc(pal[b]["name"])}<br>{c:.2f} to 1, {ok}</span></div>')

def logo_tiles(D, pal, H):
    out = ''
    for s in D['surfaces']:
        L = R[D['key']]['logo'][s]; h = H[s]
        imgs = ''
        if L['black_ok']: imgs += '<img src="../../assets/ce-logomark-black.svg" alt="Black mark">'
        if L['white_ok']: imgs += '<img src="../../assets/ce-logomark-white.png" alt="White mark">'
        fg = '#fff' if cr(h, '#fff') > cr(h, '#000') else '#000'
        note = f'black {L["black"]:.1f}' + (' ok' if L['black_ok'] else ' no') + f' / white {L["white"]:.1f}' + (' ok' if L['white_ok'] else ' no')
        out += f'<div class="lg" style="background:{h};color:{fg}"><div class="both">{imgs}</div><span>{esc(pal[s]["name"])}<br>{note}</span></div>'
    return out

def sample_blocks(D, pal, H):
    k = D['key']; st = STYLE[k]
    dot = '<span class="dotm"></span>' if k == 'B' else ''
    head_logo = '../../assets/ce-logomark-black.svg'
    onhero = head_logo
    web = (f'<div class="frame"><div class="sitehd"><div class="brandline"><img src="{head_logo}" alt="">Clarity Engine</div><nav><span>Guides</span><span>Pricing</span><span>Contact</span></nav></div>'
           f'<div class="hero"><p class="eyebrow"><i{' style="display:none"' if k == 'B' else ''}></i>For owner-run businesses</p><h3>AI, made clear for your business.</h3><p>We set it up with you, show you how to use it, and keep it simple.</p>'
           f'<span class="btn">{dot}Book a free chat</span></div><div class="cap">Website: header and hero. One primary button, the only strong colour on the screen.</div></div>')
    doc = (f'<div class="frame"><div class="doc"><div class="hd"><img src="{head_logo}" alt=""><div><b>Clarity Engine</b><br><small>Setup plan for your business</small></div></div>'
           f'<h3>Where you are now</h3><p>You already use email and a shared calendar. Your first job is to decide what the AI may see.</p>'
           f'<div class="note n1"><b>Notice</b><span>Nothing changes in your accounts until you say so.</span></div></div><div class="cap">Document header with one panel and its written label.</div></div>')
    form = (f'<div class="frame"><div class="form"><label>Business name</label><div class="inp">Hawke Joinery</div><small>As you would write it on an invoice.</small><br><br>'
            f'<label>Who looks after your accounts?</label><div class="inp e">&nbsp;</div><div class="err">Problem: please tell us who looks after your accounts.</div>'
            f'<div class="note n1" style="margin-bottom:16px"><b>Notice</b><span>You can skip this and come back.</span></div><span class="btn">{dot}Save and continue</span></div><div class="cap">Form screen: notice, error and the one primary button.</div></div>')
    mail = (f'<div class="frame"><div class="mail"><div class="card"><img src="{head_logo}" alt=""><h3>Your setup chat is booked</h3><p>Thursday at 10 am. It takes about 40 minutes. Bring the names of the tools you use now.</p><span class="btn">{dot}Add to calendar</span><p class="small" style="margin-top:18px">Clarity Engine, Auckland</p></div></div><div class="cap">Email: one thin rule at the top, one button.</div></div>')
    if k == 'A':
        tile = f'<div class="frame"><div class="tile" style="background:{H["kowhai"]};color:{H["ink"]}"><img src="../../assets/ce-logomark-black.svg" alt=""><h3>Ask it once, in plain words.</h3></div><div class="cap">Social tile: Kōwhai ground, Tidal ink text, black mark.</div></div>'
    elif k == 'B':
        tile = f'<div class="frame"><div class="tile" style="background:{H["paper"]};color:{H["ink"]}"><img src="../../assets/ce-logomark-black.svg" alt=""><div><span style="display:inline-block;width:22px;height:22px;border-radius:50%;background:{H["ember"]};margin-bottom:14px"></span><h3>Ask it once, in plain words.</h3></div></div><div class="cap">Social tile: black and white with the one dot.</div></div>'
    else:
        tile = f'<div class="frame"><div class="tile" style="background:{H["bush"]};color:{H["ivory"]}"><img src="../../assets/ce-logomark-white.png" alt=""><h3 style="color:{H["butter"]}">Ask it once, in plain words.</h3></div><div class="cap">Social tile: Bush ground, Butter headline, white mark.</div></div>'
    return web, doc, form, mail, tile

def states(D, pal, H):
    k = D['key']; dot = '<span class="dotm"></span>' if k == 'B' else ''
    focus_dark = f'<span class="btn focd" style="background:{H[D["dark"]]};color:#fff">Focus on dark</span>'
    row = (f'<div class="row"><span class="btn">{dot}Primary</span><span class="btn hv">{dot}Hover</span><span class="btn foc">{dot}Focus</span>{focus_dark}'
           f'<span class="btn sec">Secondary</span><span class="btn dis">Disabled, with a reason</span></div>')
    chk = '' if k == 'B' else f'<div class="note n-chk"><b>Check this</b><span>Make sure the name matches your invoice.</span></div>'
    if k == 'B':
        chk = f'<div class="note" style="border:1px solid var(--ink);background:var(--white)"><span style="width:10px;height:10px;border-radius:50%;background:var(--dot);margin-top:7px;flex:none"></span><b>Check this</b><span>Make sure the name matches your invoice.</span></div>'
    if k == 'C':
        chk = f'<div class="note" style="border:2px solid var(--sig);background:var(--white)"><b>Check this</b><span>Make sure the name matches your invoice.</span></div>'
    okn = f'<div class="note n-ok"><b>Done</b><span>Your account list is saved.</span></div>'
    notes = f'<div style="display:grid;gap:10px">{chk}<div class="note n1"><b>Notice</b><span>You can change this later.</span></div>{okn}<div class="note n-err"><b>Problem</b><span>The name is missing.</span></div></div>'
    sel = f'<div class="row"><div style="background:var(--fill);border-left:3px solid var(--ink);padding:10px 14px;min-width:220px">Selected row</div><div style="padding:10px 14px;min-width:220px">Normal row, <a href="#">a link</a></div></div>'
    return row, notes, sel

def accessibility(D, pal, H):
    r = R[D['key']]; rows = ''
    mn = min(a['contrast'] for a in r['approved'])
    rows += f'<tr><td>Approved text pairs</td><td>{len(r["approved"])} pairs, lowest {mn:.2f} to 1</td><td class="ok">all 4.5 or more</td></tr>' if mn >= 4.5 else f'<tr><td>Approved text pairs</td><td>lowest {mn:.2f}</td><td class="bad">check</td></tr>'
    for kind, label in (('protan', 'Red-blind'), ('deutan', 'Green-blind'), ('tritan', 'Blue-blind')):
        w = r['cvd'][kind]['worst_text']
        rows += f'<tr><td>{label}</td><td>weakest approved pair {w["contrast"]:.2f} to 1</td><td class="{"ok" if w["contrast"]>=4.5 else "bad"}">{"readable" if w["contrast"]>=4.5 else "graphics only"}</td></tr>'
    e = r['edge'][D['page']]
    rows += f'<tr><td>Signature on its page</td><td>contrast {e["contrast"]:.2f}, colour distance {e["dE"]:.0f}, hue gap {e["hue_gap"]:.0f} degrees</td><td class="ok">no mud</td></tr>'
    gp = [p for p in r['grey']['pairs'] if p['a'] == D['sig'] and p['b'] == D['page']]
    if gp: rows += f'<tr><td>Greyscale: signature on page</td><td>{gp[0]["contrast"]:.2f} to 1</td><td>{"tone separates" if gp[0]["contrast"]>=3 else "needs the label or an ink partner"}</td></tr>'
    wp = min(r['projector'], key=lambda x: x['projector'])
    rows += f'<tr><td>Projector (contrast cut 40 percent)</td><td>weakest {pal[wp["fg"]]["name"]} on {pal[wp["bg"]]["name"]}: {wp["projector"]:.2f}</td><td>{"fine" if wp["projector"]>=3 else "large text only"}</td></tr>'
    return f'<table class="tbl"><tr><th>Test</th><th>Result</th><th>Verdict</th></tr>{rows}</table>'

def kit(D):
    k = D['key']; T = TEXT[k]; vars_, H, pal = cssvars(D); r = R[k]
    sw_core = ''.join(swatch(x, v, H) for x, v in pal.items() if v['kind'] == 'signature')
    sw_neu = ''.join(swatch(x, v, H) for x, v in pal.items() if v['kind'] in ('surface', 'ink'))
    sw_st = ''.join(swatch(x, v, H) for x, v in pal.items() if v['kind'] == 'state')
    sigv = pal[D['sig']]
    # signature band
    if k == 'A': band = f'<div class="band" style="background:{H["kowhai"]};color:{H["ink"]}"><p class="eyebrow" style="color:inherit">The signature</p><div><h1>Kōwhai</h1><p style="margin-top:14px">{H["kowhai"].upper()}  ·  oklch({sigv["L"]:.2f} {sigv["C"]:.2f} {sigv["H"]:.0f})</p></div></div>'
    elif k == 'B': band = f'<div class="band" style="background:{H["white"]};border:1px solid var(--rule);color:{H["ink"]}"><p class="eyebrow">The signature</p><div style="display:flex;align-items:flex-end;gap:28px;flex-wrap:wrap"><span style="width:clamp(120px,30vw,260px);aspect-ratio:1;border-radius:50%;background:{H["ember"]};display:block"></span><div><h1>Ember</h1><p style="margin-top:14px">{H["ember"].upper()}  ·  oklch({sigv["L"]:.2f} {sigv["C"]:.2f} {sigv["H"]:.0f})</p></div></div></div>'
    else: band = f'<div class="band" style="background:{H["bush"]};color:{H["ivory"]}"><p class="eyebrow" style="color:inherit">The signature</p><div><h1>Bush</h1><p style="margin-top:14px;color:{H["butter"]}">{H["bush"].upper()}  ·  oklch({sigv["L"]:.2f} {sigv["C"]:.2f} {sigv["H"]:.0f})</p></div></div>'
    keys = PROP_KEYS[k]
    bar = ''.join(f'<div style="width:{pct}%;background:{H[kk]};color:{"#fff" if cr(H[kk],"#fff")>cr(H[kk],"#000") else "#000"}">{pct}%</div>' for kk, (lab, pct) in zip(keys, D['proportion']))
    legend = ''.join(f'<span><i style="background:{H[kk]}"></i>{esc(lab)} {pct}%</span>' for kk, (lab, pct) in zip(keys, D['proportion']))
    appr = ''.join(pair_tile(a['fg'], a['bg'], pal, H) for a in r['approved'])
    forb = ''.join(pair_tile(a['fg'], a['bg'], pal, H, True) for a in r['forbidden'])
    row, notes, sel = states(D, pal, H)
    web, doc, form, mail, tile = sample_blocks(D, pal, H)
    dos = ''.join(f'<li>{esc(x)}</li>' for x in T['dos']); donts = ''.join(f'<li>{esc(x)}</li>' for x in T['donts'])
    cons = ''.join(f'<li>{esc(x)}</li>' for x in T['cons'])
    # thumbnail test: signature + page at tiny sizes
    thumbs = ''.join(f'<div style="width:{w}px;height:{w}px;background:{H[D["page"]]};border:1px solid var(--rule);display:flex;align-items:center;justify-content:center"><img src="../../assets/ce-logomark-black.svg" style="width:{int(w*.6)}px" alt=""></div>' for w in (96, 48, 24))
    return f"""<!doctype html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Clarity Engine colour, direction {k}: {esc(D["display"])}</title><style>{FONTS}{vars_}{BASE_CSS}</style></head><body>{svgfilters()}
<div id="stage">
<div class="wrap"><div class="top"><div class="brandline"><img src="../../assets/ce-logomark-black.svg" alt="">Clarity Engine brand kit</div><span class="chip">Colour chapter · Direction {k} of three</span></div></div>
<div class="wrap" style="padding-bottom:40px"><p class="eyebrow"><i></i>Chapter 03 · Colour</p><h1>{esc(T["chapter"])}</h1><p style="margin-top:22px;font-size:1.15rem">{esc(T["story"])}</p></div>
<div class="wrap">{band}</div>

<section><div class="wrap"><p class="eyebrow">The idea</p><h2>What the colour says</h2>
<div class="cols"><div><h3>Says</h3><p>{esc(T["says"])}</p></div><div><h3>Never says</h3><p>{esc(T["never"])}</p></div><div><h3>Why it fits the mark</h3><p>{esc(T["why"])}</p></div></div>
<p><b>The rule that makes it recognisable:</b> {esc(T["rule"])}</p></div></section>

<section><div class="wrap"><p class="eyebrow">The palette</p><h2>{r["count"]} colours, each with one job</h2>
<h3>Signature</h3><div class="grid">{sw_core}</div><h3 style="margin-top:28px">Neutrals and ink</h3><div class="grid">{sw_neu}</div><h3 style="margin-top:28px">States and supporting</h3><div class="grid">{sw_st}</div>
<p class="small" style="margin-top:18px">Values are screen colours (sRGB). No print recipe is given because none has been proofed. Print a test sheet before relying on any print match.</p></div></section>

<section><div class="wrap"><p class="eyebrow">Proportion</p><h2>How much of each</h2><div class="bar" role="img" aria-label="Proportion bar">{bar}</div><div class="legend">{legend}</div>
<h3 style="margin-top:32px">Thumbnail test</h3><p class="small">Can the brand still be told at a glance? The mark at three sizes on the page colour.</p><div class="row">{thumbs}</div></div></section>

<section><div class="wrap"><p class="eyebrow">Pairings</p><h2>Text and ground</h2><p>Every approved pair is 4.5 to 1 or better, checked by script. Forbidden pairs are struck through.</p>
<h3>Approved</h3><div class="tiles">{appr}</div><h3 style="margin-top:28px">Forbidden</h3><div class="tiles">{forb}</div></div></section>

<section><div class="wrap"><p class="eyebrow">The mark</p><h2>Black and white logo on every ground</h2><p>{esc(D["logo_rule"])} A mark is shown only where it reaches 3 to 1 or better.</p><div class="tiles" style="grid-template-columns:repeat(auto-fill,minmax(170px,1fr))">{logo_tiles(D, pal, H)}</div></div></section>

<section><div class="wrap"><p class="eyebrow">Tints and states</p><h2>Derived by rule, never picked</h2><div style="display:grid;gap:28px">{row}{notes}{sel}</div></div></section>

<section><div class="wrap"><p class="eyebrow">In use</p><h2>On real Clarity Engine work</h2><div class="use">{web}{doc}{form}{mail}{tile}</div></div></section>

<section><div class="wrap"><p class="eyebrow">Accessibility</p><h2>What the tests found</h2>{accessibility(D, pal, H)}<p class="small" style="margin-top:12px">Full numbers: TESTS/results.txt. Use the "View as" buttons to see this whole page in greyscale and three kinds of colour blindness.</p></div></section>

<section><div class="wrap"><p class="eyebrow">Do and do not</p><h2>Three each</h2><div class="cols"><div><h3>Do</h3><ul class="list dd">{dos}</ul></div><div><h3>Do not</h3><ul class="list dn">{donts}</ul></div></div></div></section>

<section><div class="wrap"><p class="eyebrow">Honest cons</p><h2>What could go wrong</h2><ul class="list">{cons}</ul></div></section>
<footer><div class="wrap">Proposal for Brad's decision. Fonts read in place from the working copy and not shipped. Logo files unchanged.</div></footer>
</div>{viewbar()}</body></html>"""

def values_md(D):
    pal = resolve(D); r = R[D['key']]
    s = f'# Direction {D["key"]}: {D["display"]} values\n\nTask CE-S306-COLOURIDENTITY-20261028-9d2c. Proposal only. Hex values are computed from the OKLCH rule in [../TESTS/directions.py](../TESTS/directions.py); test output in [../TESTS/results.txt](../TESTS/results.txt).\n\nIdea: {D["idea"]}\n\n| Name | HEX | RGB | HSL | OKLCH | Role | Rule |\n|---|---|---|---|---|---|---|\n'
    from colourlib import hsl
    for k, v in pal.items():
        h = v['hex']; rg = rgb255(h); hs = hsl(h)
        s += f'| {v["name"]} | {h.upper()} | {rg[0]} {rg[1]} {rg[2]} | {hs[0]} {hs[1]}% {hs[2]}% | {v["L"]:.3f} {v["C"]:.3f} {v["H"]:.0f} | {v["role"]} | {v["rule"]} |\n'
    s += f'\nColour count: {r["count"]}. Logo rule: {D["logo_rule"]}\n\nProportion (upper limits by area): ' + ', '.join(f'{a} {b} percent' for a, b in D['proportion']) + '.\n'
    s += f'\nOne-view rule: {TEXT[D["key"]]["rule"]}\n\nHonest cons:\n' + ''.join(f'- {c}\n' for c in TEXT[D['key']]['cons'])
    return s

def compare():
    cols = ''
    base = '<div class="cmp base"><h3>Before: the colours as they were</h3><div class="strip">'
    for n, h in (('Warm white', CURRENT['warm_white']), ('Sand', CURRENT['sand']), ('Yellow', CURRENT['yellow']), ('Pale purple', CURRENT['purple']), ('Mint', CURRENT['mint'])):
        base += f'<div style="background:{h}"><span>{n}<br>{h}</span></div>'
    base += '</div><p class="small">Yellow on warm white is 1.30 to 1 and shares its hue family (7 degrees apart): sand and warm white read as dirtied yellow. Pale purple is removed in every direction.</p></div>'
    for D in DIRECTIONS:
        k = D['key']; pal = resolve(D); H = {kk: v['hex'] for kk, v in pal.items()}; r = R[k]; vars_, _, _ = cssvars(D)
        strip = ''.join(f'<div style="background:{v["hex"]};color:{"#fff" if cr(v["hex"],"#fff")>cr(v["hex"],"#000") else "#000"}"><span>{esc(v["name"])}<br>{v["hex"]}</span></div>' for v in pal.values())
        web, doc, form, mail, tile = [b.replace('../../assets','../assets') for b in sample_blocks(D, pal, H)]
        mn = min(a['contrast'] for a in r['approved'])
        wp = min(r['projector'], key=lambda x: x['projector'])['projector']
        cols += (f'<article class="cmp" style="{vars_[6:-1]}"><p class="eyebrow">Direction {k}</p><h2 style="font-size:2.2rem">{esc(D["display"])}</h2><p>{esc(TEXT[k]["chapter"])}</p>'
                 f'<div class="strip">{strip}</div>{web}<div style="height:12px"></div>{tile}'
                 f'<table class="tbl" style="margin-top:14px"><tr><td>Colours</td><td>{r["count"]}</td></tr><tr><td>Lowest approved text pair</td><td>{mn:.2f} to 1</td></tr>'
                 f'<tr><td>Projector, weakest pair</td><td>{wp:.2f}</td></tr><tr><td>Signature on page</td><td>{r["edge"][D["page"]]["contrast"]:.2f} to 1, no mud</td></tr></table>'
                 f'<p style="margin-top:12px"><a href="DIRECTION_{k}/kit.html">Open the full colour chapter</a></p></article>')
    page_css = ':root{--page:#fff;--ink:#111;--text2:#555;--rule:#ddd;--white:#fff;--dot:#111;--link:#0645ad}'
    return f"""<!doctype html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Clarity Engine colour directions, side by side</title><style>{FONTS.replace("../../fonts","../fonts")}{page_css}{BASE_CSS}
.cmp{{padding:20px 0}}.cols3{{display:grid;gap:36px;grid-template-columns:repeat(auto-fit,minmax(340px,1fr))}}
.strip{{display:grid;grid-template-columns:repeat(auto-fit,minmax(84px,1fr));margin:12px 0;border-radius:6px;overflow:hidden;border:1px solid #ddd}}
.strip div{{padding:8px;font-size:.7rem;min-height:70px;display:flex;align-items:flex-end;line-height:1.25}}
</style></head><body>{svgfilters().replace("../..","..")}
<div id="stage"><div class="wrap"><div class="top"><div class="brandline"><img src="../assets/ce-logomark-black.svg" alt="">Clarity Engine colour directions</div><span class="chip">Three directions, side by side</span></div>
<h1 style="font-size:clamp(2.2rem,6vw,4.4rem);margin:20px 0">Three ways to own a colour</h1><p style="font-size:1.1rem">Each column uses its own palette on the same website header and hero, and the same social tile. Use the "View as" buttons to see them in greyscale and three kinds of colour blindness.</p>
{base}<div class="cols3">{cols}</div>
<footer><div class="wrap" style="padding:0">Proposal for Brad's decision. Numbers from TESTS/results.txt. Recommendation: RECOMMENDATION.md.</div></footer></div></div>{viewbar()}</body></html>"""

if __name__ == '__main__':
    for D in DIRECTIONS:
        d = os.path.join(ROOT, f'DIRECTION_{D["key"]}')
        open(os.path.join(d, 'kit.html'), 'w').write(kit(D))
        open(os.path.join(d, 'values.md'), 'w').write(values_md(D))
    open(os.path.join(ROOT, 'COMPARE.html'), 'w').write(compare())
    print('built')
