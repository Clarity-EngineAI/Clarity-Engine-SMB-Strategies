"""Builds the Claude Workspace Field Guide as one file that works offline and can be sent to a client.

Reads field_guide_source.html, puts the four brand fonts (fonts/) and the black Clarity Engine lockup inside it,
and writes "Claude Workspace Field Guide.html" beside this script.
Layout and fonts: 00_Governance/USER_GUIDE_FORMAT.md. Content: a neutral copy of Brad's Field Guide (17 Nov 2026).
Run: python3 build_field_guide.py
"""
import base64
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = HERE / 'field_guide_source.html'
OUT = HERE / 'Claude Workspace Field Guide.html'
LOGO = ROOT / '01_Brand_System/Current/LOGO_BRAND_KIT/MASTER_FILES/svg/ce-lockup-black.svg'
FONTS = [('PP Neue Montreal', 400, 'PPNeueMontreal-Regular.woff2'),
         ('PP Neue Montreal', 500, 'PPNeueMontreal-Medium.woff2'),
         ('PP Neue Montreal Mono', 400, 'PPNeueMontrealMono-Regular.woff2'),
         ('PP Neue Montreal Mono', 500, 'PPNeueMontrealMono-Medium.woff2')]


def font_faces():
    rules = []
    for family, weight, name in FONTS:
        data = base64.b64encode((HERE / 'fonts' / name).read_bytes()).decode('ascii')
        rules.append(f"@font-face{{font-family:'{family}';src:url(data:font/woff2;base64,{data}) format('woff2');"
                     f"font-weight:{weight};font-style:normal;font-display:swap}}")
    return '\n'.join(rules)


def logo():
    svg = LOGO.read_text(encoding='utf-8')
    svg = re.sub(r'<!--.*?-->', '', svg, flags=re.S)
    return svg.replace('<svg ', '<svg role="img" aria-label="Clarity Engine" ', 1)


def build():
    html = SOURCE.read_text(encoding='utf-8')
    for marker in ('/*FONTS*/', '<!--LOGO-->'):
        if html.count(marker) != 1:
            raise SystemExit(f'{SOURCE.name} must hold {marker} exactly once. Nothing was built.')
    html = html.replace('/*FONTS*/', font_faces()).replace('<!--LOGO-->', logo())
    OUT.write_text(html, encoding='utf-8')
    return OUT


if __name__ == '__main__':
    path = build()
    print(f'{path} ({path.stat().st_size // 1024} KB)')
