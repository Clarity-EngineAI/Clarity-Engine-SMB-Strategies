"""Prepare a website mockup folder for publishing as a claude.ai artifact.

Usage: python3 12_Business/Marketing/site-publish-prep.py <mockup folder> <output folder> "<page title>"

What it does (v13/v14 recipe):
- copies every .html page and shared/ into the output folder
- swaps <!--PREVIEW-MARKER--> for the visible made-up-reviews line (published preview only)
- writes page.html: index.html as a page body (no doctype, html, head or body tags), titled as given

Then publish with the Artifact tool: file_path <output>/page.html, root <output>, and in `files`
every other .html page plus the shared/ files that changed. The page itself is index.html, so never
map "index.html" in `files`. Preview URL: https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5
"""
import pathlib, re, shutil, sys

src, out, title = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
MARKER = '<p class="preview-flag">Made-up reviews, for layout only. Replace with real ones before launch.</p>'
if out.exists():
    shutil.rmtree(out)
out.mkdir(parents=True)
for f in src.glob('*.html'):
    shutil.copy(f, out / f.name)
shutil.copytree(src / 'shared', out / 'shared', ignore=shutil.ignore_patterns('brand-fonts', '.gitignore', 'README.txt'))
for f in out.glob('*.html'):
    f.write_text(f.read_text().replace('<!--PREVIEW-MARKER-->', MARKER))
s = (out / 'index.html').read_text()
head = re.search(r'<head>(.*?)</head>', s, re.S).group(1)
body = re.search(r'<body>(.*?)</body>', s, re.S).group(1)
head = re.sub(r'<meta charset[^>]*>\s*|<meta name="viewport"[^>]*>\s*', '', head)
head = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', head)
(out / 'page.html').write_text(head.strip() + '\n' + body)
print('ready:', out / 'page.html')
