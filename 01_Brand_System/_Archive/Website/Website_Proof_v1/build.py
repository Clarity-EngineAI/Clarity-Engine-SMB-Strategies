# Builds index.html from index.src.html: puts the master mark and the kit icons inline,
# so CSS can colour them and the page shows them without scripts. Run: python3 build.py
import re
from pathlib import Path

here = Path(__file__).parent
src = (here / 'index.src.html').read_text()

mark = (here / 'assets/brand/ce-mark-white.svg').read_text()
mark = re.sub(r'<title>.*?</title>|<!--.*?-->', '', mark, flags=re.S)
mark = re.sub(r'\s(width|height)="\d+"', '', mark, count=2)
mark = re.sub(r'\sfill="#[0-9A-Fa-f]{6}"', '', mark)
mark = mark.replace('<svg ', '<svg focusable="false" ', 1).strip()

def icon(m):
    svg = (here / f'assets/icons/ce-icon-{m.group(1)}.svg').read_text()
    svg = re.sub(r'<!--.*?-->', '', svg, flags=re.S).strip()
    return svg.replace('<svg ', '<svg class="icon" aria-hidden="true" focusable="false" ', 1)

out = src.replace('<!--MARK-->', mark)
out = re.sub(r'<!--ICON:([a-z-]+)-->', icon, out)
(here / 'index.html').write_text(out)
print('index.html', len(out), 'bytes')
