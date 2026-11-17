"""Builds storage_explainer.html as one file that works offline and can be sent to a client.

Reads storage_explainer_source.html and puts the brand fonts and the black Clarity Engine lockup inside it,
using the same fonts and logo as the Workspace Field Guides (../Field_Guide/build_field_guide.py).
Run: python3 build_storage_explainer.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'Field_Guide'))
from build_field_guide import font_faces, logo  # noqa: E402

SOURCE = HERE / 'storage_explainer_source.html'
OUT = HERE / 'storage_explainer.html'

if __name__ == '__main__':
    html = SOURCE.read_text(encoding='utf-8')
    for marker in ('/*FONTS*/', '<!--LOGO-->'):
        if html.count(marker) != 1:
            raise SystemExit(f'{SOURCE.name} must hold {marker} exactly once. Nothing was built.')
    OUT.write_text(html.replace('/*FONTS*/', font_faces()).replace('<!--LOGO-->', logo()), encoding='utf-8')
    print(f'{OUT.name} ({OUT.stat().st_size // 1024} KB)')
