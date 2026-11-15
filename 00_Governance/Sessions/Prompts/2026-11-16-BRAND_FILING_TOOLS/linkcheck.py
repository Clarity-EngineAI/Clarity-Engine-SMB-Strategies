import os, re, sys, json, urllib.parse
ROOT = os.path.realpath(sys.argv[1]); MODE = sys.argv[2]  # 'scan'
MOVE = [l.strip() for l in open(sys.argv[3]) if l.strip()]  # paths relative to ROOT
SKIPDIRS = {'.git', 'node_modules', 'worktrees'}
EXT = {'.md', '.html', '.htm', '.css', '.js', '.py', '.svg'}
pat_md = re.compile(r'\]\(\s*<([^>]+)>|\]\(\s*([^)\s]+)')
pat_attr = re.compile(r'''(?:href|src|srcset|poster|data)\s*=\s*["']([^"']+)["']''', re.I)
pat_url = re.compile(r'''url\(\s*["']?([^"')]+)["']?\s*\)''', re.I)
def in_move(rel):
    return any(rel == m or rel.startswith(m + '/') for m in MOVE)
out = []
for dp, dns, fns in os.walk(ROOT):
    dns[:] = [d for d in dns if d not in SKIPDIRS and not d.startswith('the-pangram') and not (d == '.claude')]
    if os.path.exists(os.path.join(dp, '.git')) and dp != ROOT: dns[:] = []; continue
    for fn in fns:
        if os.path.splitext(fn)[1].lower() not in EXT: continue
        fp = os.path.join(dp, fn); rel = os.path.relpath(fp, ROOT)
        try: txt = open(fp, encoding='utf-8', errors='ignore').read()
        except Exception: continue
        ext = os.path.splitext(fn)[1].lower()
        cands = []
        if ext == '.md': cands += [a or b for a, b in pat_md.findall(txt)]
        if ext in ('.html', '.htm', '.svg', '.md'): cands += pat_attr.findall(txt)
        if ext in ('.css', '.html', '.htm'): cands += pat_url.findall(txt)
        for c in cands:
            c = c.strip()
            if not c or re.match(r'^(https?:|mailto:|tel:|data:|javascript:|#|//|\{|\$)', c, re.I): continue
            p = urllib.parse.unquote(c.split('#')[0].split('?')[0])
            if not p: continue
            if ',' in p and ext in ('.html','.htm'): p = p.split(',')[0].split(' ')[0]
            if p.startswith('file://'): p = p[7:]
            tgt = os.path.normpath(p if p.startswith('/') else os.path.join(dp, p))
            if not tgt.startswith(ROOT): continue
            trel = os.path.relpath(tgt, ROOT)
            exists = os.path.exists(tgt)
            src_m, tgt_m = in_move(rel), in_move(trel)
            absolute = p.startswith('/')
            # will it break after moving MOVE items into _Archive (one level deeper)?
            if not exists: verdict = 'ALREADY_BROKEN'
            elif src_m and tgt_m:
                same = next(m for m in MOVE if rel == m or rel.startswith(m+'/')) == next(m for m in MOVE if trel == m or trel.startswith(m+'/'))
                verdict = 'OK' if (same or not absolute) and not (absolute) else 'BREAKS_abs'
                if absolute: verdict = 'BREAKS_abs'
            elif src_m and not tgt_m: verdict = 'OK' if absolute else 'BREAKS_out'
            elif not src_m and tgt_m: verdict = 'BREAKS_in'
            else: verdict = 'OK'
            out.append((verdict, rel, c, trel))
json.dump(out, open(sys.argv[4], 'w'))
from collections import Counter
print(Counter(v for v, *_ in out))
