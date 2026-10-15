"""Build a separate Clarity Engine recovery candidate from checked source only.

No downloads, installation, private records, artwork or vendor files included.
The existing source app is never edited. An existing destination is refused.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import textwrap

HERE = Path(__file__).resolve().parent
APP_PREFIX = '02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/'
FILES = ('server.py', 'model.py', 'policies.py', 'collaboration.py', 'outputs.py',
         'full-questions.json', 'START_HERE.html', 'web/index.html', 'web/app.js',
         'web/style.css', 'web/reopen.js')


def build(source, destination):
    os.umask(0o077)
    inventory = json.loads((HERE / 'BASELINE.json').read_text())
    data = {}
    for name in FILES:
        raw = (source / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != inventory[name]:
            raise ValueError('Source changed: ' + name)
        data[name] = raw
    text = data['outputs.py'].decode()
    text = text.replace('import io\n', 'import io\nimport os\n', 1)
    begin = text.index('        roots = [p for p in Path(reportlab.__file__)')
    end = text.index('            if all(p.is_file()', begin)
    finish = text.index('        raise ExportUnavailable("The bundled Liberation', end)
    registration = textwrap.dedent(text[end:finish])
    text = text[:begin] + '''        selected = os.environ.get("CE_RECOVERY_FONT_DIR")
        if not selected or not Path(selected).is_absolute():
            raise ExportUnavailable("The checked recovery font folder is required. SVG and text remain available.")
        folder = Path(selected)
        regular, bold = (folder / name for name in ("LiberationSans-Regular.ttf", "LiberationSans-Bold.ttf"))
        licence = folder / "LICENSE"
        if not licence.is_file():
            licence = folder / "LICENSE_LIBERATION"
        if licence.is_file() and "SIL OPEN FONT LICENSE" not in licence.read_text():
            raise ExportUnavailable("The selected font licence needs review. SVG and text remain available.")
''' + textwrap.indent(registration, '        ') + text[finish:]
    text = text.replace('Use the installed bundle\'s licensed Arial-compatible font, never copy it.',
                        'Use the explicitly selected licensed Liberation Sans folder.')
    text = text.replace('The bundled Liberation Sans font and licence were not found.',
                        'The selected Liberation Sans font and licence were not found.')
    data['outputs.py'] = text.encode()
    for name in ('START_HERE.html', 'web/index.html'):
        text = data[name].decode()
        text, count = re.subn(r'<img\b[^>]*clarity-engine-logo\.png[^>]*>\s*', '', text)
        if count != 1:
            raise ValueError('Expected one artwork reference: ' + name)
        text = text.replace('OPEN_FORM.command', 'the checked recovery opener')
        text = text.replace('START_LOCAL.command', 'the checked recovery opener')
        if name == 'web/index.html':
            text = text.replace('reopen it using <strong>the checked recovery opener</strong> in the form folder',
                                'ask Brad to reopen the selected recovered record')
        data[name] = text.encode()
    data['START_HERE.html'] = b'''<!doctype html>
<html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Opening your record | Clarity Engine</title><link rel="stylesheet" href="web/style.css"><script src="web/reopen.js" defer></script></head>
<body class="getting-started"><header class="masthead"><a class="brand" href="START_HERE.html"><span>Clarity Engine</span></a><h1 class="document-title">Business Discovery</h1></header>
<main class="welcome error-view"><h2 class="section-title">Open your recovered record</h2><p class="lead">Ask Brad to check the selected record and open it for you.</p><!-- opening-status --><button id="reopen-form" type="button">Open form</button><p id="opening-feedback" class="small" role="status"></p><p>If this does not open your record, ask Brad to reopen it. Keep the opening window running while you work.</p><section class="guide-section guide-support"><h3>Need help?</h3><a class="help-link" href="mailto:support@clarityengine.co.nz">support@clarityengine.co.nz</a><p class="small">Cover private information and access links before sharing a screenshot.</p></section></main></body></html>
'''
    data['recovery_open.py'] = (HERE / 'recovery_open.py').read_bytes()
    # All inputs are checked before creating any output. Preserve partial output
    # after a write failure; never overwrite or silently clean it up.
    destination.mkdir(mode=0o700)
    for name, raw in data.items():
        path = destination / name
        path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        with path.open('xb') as stream:
            stream.write(raw)
    digest = {name: hashlib.sha256(raw).hexdigest() for name, raw in data.items()}
    (destination / 'SOURCE_FINGERPRINTS.json').write_text(json.dumps(digest, indent=2) + '\n')
    return digest


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Prepare separate Clarity Engine recovery source')
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--destination', type=Path, required=True)
    args = parser.parse_args()
    build(args.source, args.destination)
    print('Clarity Engine recovery source prepared. No installation or record recovery performed.')
