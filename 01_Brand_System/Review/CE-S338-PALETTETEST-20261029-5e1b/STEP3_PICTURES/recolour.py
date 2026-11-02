"""Step 3 palette redo: map each photo's brightness onto the approved Kowhai ramp and save real files.
Same ramp as the on-screen test filter (palettes.py, option 1). Run: python recolour.py <assets dir> <out dir>"""
import sys, os
import numpy as np
from PIL import Image

STOPS = ['#051C1F', '#051C1F', '#005860', '#445D60', '#E5A700', '#FCBB20', '#FFFFFF']  # ink, ink, Tide, Slate, Kowhai pressed, Kowhai, White
FILES = ['people-together.webp', 'people-together-830.webp', 'people-checking.webp', 'business-work.webp', 'team-learning.webp']

def rgb(h): return [int(h[i:i+2], 16) for i in (1, 3, 5)]
ramp = np.array([rgb(h) for h in STOPS], dtype=float)
xs = np.linspace(0, 1, len(STOPS))

def recolour(img):
    a = np.asarray(img.convert('RGB'), dtype=float) / 255
    y = a @ np.array([.2126, .7152, .0722])
    out = np.stack([np.interp(y, xs, ramp[:, c]) for c in range(3)], axis=-1)
    return Image.fromarray(np.clip(out + .5, 0, 255).astype('uint8'))

src, dst = sys.argv[1], sys.argv[2]
for f in FILES:
    im = Image.open(os.path.join(src, f))
    recolour(im).save(os.path.join(dst, f), 'WEBP', quality=82, method=6)
    print(f, im.size, os.path.getsize(os.path.join(src, f)), '->', os.path.getsize(os.path.join(dst, f)))
