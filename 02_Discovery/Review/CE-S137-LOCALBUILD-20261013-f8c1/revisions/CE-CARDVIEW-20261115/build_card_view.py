"""Builds one readable page per platform card, so the owner can read what they are approving."""
import json, html, pathlib
HERE = pathlib.Path(__file__).parent
CARDS = HERE.parent.parent / 'platform_cards'
e = lambda s: html.escape(str(s))
CSS = """body{font:16px/1.5 system-ui,sans-serif;max-width:46rem;margin:0 auto;padding:1rem 16px 4rem;color:#1d1a2b}
h1{font-size:1.6rem}h2{margin-top:2.2rem;border-top:3px solid #cec8f4;padding-top:.8rem}h3{margin:1.2rem 0 .3rem}
.meta{background:#f1effc;padding:.7rem 1rem;border-radius:6px}.state{margin:.25rem 0;padding:.3rem .6rem;border-left:5px solid #888}
.Available{border-color:#2a8a5a}.NotChecked{border-color:#d49a00;background:#fff7e0}.Off{border-color:#b33;background:#fdeeee}
.src{font-size:.9rem;color:#555}ol{padding-left:1.3rem}"""
def cls(s): return {'Available':'Available','Not checked':'NotChecked','Not on this plan':'Off'}.get(s, 'Available')
def build(name):
    c = json.load(open(CARDS / f'{name}.json'))
    src = c['sources'] if isinstance(c['sources'], dict) else dict(c['sources'])
    o = [f'<h1>{e(c["provider"])} card, version {e(c["version"])}</h1>',
         f'<div class="meta"><p><strong>Status:</strong> {e(c["status"])} (not approved yet). <strong>Checked:</strong> {e(c["checked_on"])}. <strong>Check again by:</strong> {e(c["recheck_by"])}.</p>'
         f'<p><strong>How it was checked:</strong> {e(c["checked_by"])}</p>'
         f'<p>Amber means "Not checked": we have not confirmed it. Red means not on that plan. Green means available.</p></div>',
         '<p>To approve, tell Claude "approve the ' + e(name) + ' card". To send it back, say what is wrong.</p>']
    for fk, f in c['features'].items():
        o.append(f'<h2>{e(f["name"])}</h2><p>{e(f["plain"])}</p><h3>Steps</h3><ol>' + ''.join(f'<li>{e(s)}</li>' for s in f['steps']) + '</ol>')
        for pn, p in c['plans'].items():
            it = p['features'].get(fk)
            if not it: continue
            o.append(f'<div class="state {cls(it["state"])}"><strong>{e(pn)}:</strong> {e(it["state"])}. {e(it.get("note",""))}</div>')
            if it.get('steps'): o.append(f'<ol>' + ''.join(f'<li>{e(s)}</li>' for s in it['steps']) + '</ol>')
        codes = f.get('sources', [])
        if codes: o.append('<p class="src">Sources: ' + ', '.join(e(x) for x in codes) + '</p>')
    o.append('<h2>On each computer</h2>')
    for ck, cp in c['computers'].items():
        o.append(f'<h3>{e(cp["name"])}</h3>')
        for fk, fv in cp['features'].items():
            o.append(f'<p><strong>{e(c["features"][fk]["name"])}</strong></p><ol>' + ''.join(f'<li>{e(s)}</li>' for s in fv['steps']) + '</ol>')
    o.append('<h2>Backup and export</h2>')
    for pn, p in c['plans'].items():
        b = p.get('backup')
        if b: o.append(f'<h3>{e(pn)}</h3><p>{e(b["note"])}</p><ol>' + ''.join(f'<li>{e(s)}</li>' for s in b['steps']) + '</ol>')
    o.append('<h2>Sources</h2><ul>' + ''.join(f'<li>{e(k)}: <a href="{e(v["url"])}">{e(v["title"])}</a></li>' for k, v in src.items()) + '</ul>')
    out = HERE / f'CARD_{name}_v{c["version"]}.html'
    out.write_text(f'<!doctype html><html lang="en-NZ"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(c["provider"])} card v{e(c["version"])}</title><style>{CSS}</style><body>' + ''.join(o) + '</body></html>')
    return out
if __name__ == '__main__':
    for n in ('claude', 'chatgpt'): print(build(n))
