"""Colour maths for the Clarity Engine colour identity task (CE-S306-COLOURIDENTITY-20261028-9d2c).
Pure Python, no packages. OKLCH to sRGB with chroma reduction to stay in gamut,
WCAG contrast, OKLab distance, Machado 2009 colour-blind simulation."""
import math

def lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def unlin(c):
    c = max(0.0, min(1.0, c))
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055

def oklch_to_lin(L, C, H):
    a = C * math.cos(math.radians(H)); b = C * math.sin(math.radians(H))
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return [4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
            -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s]

def in_gamut(rgb): return all(-0.0005 <= x <= 1.0005 for x in rgb)

def oklch_to_hex(L, C, H):
    """Reduce chroma until the colour fits sRGB. Returns (hex, chroma_used)."""
    c = C
    while c > 0 and not in_gamut(oklch_to_lin(L, c, H)): c -= 0.001
    rgb = oklch_to_lin(L, max(c, 0), H)
    return '#%02x%02x%02x' % tuple(round(unlin(x) * 255) for x in rgb), max(c, 0)

def h2r(h):
    h = h.lstrip('#')
    if len(h) == 3: h = ''.join(c * 2 for c in h)
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
def r2h(r): return '#%02x%02x%02x' % tuple(round(unlin(x) * 255) for x in r)
def lum(h):
    r, g, b = [lin(x) for x in h2r(h)]; return 0.2126 * r + 0.7152 * g + 0.0722 * b
def cr(a, b):
    la, lb = lum(a), lum(b); hi, lo = max(la, lb), min(la, lb); return (hi + 0.05) / (lo + 0.05)

def oklch(h):
    r, g, b = [lin(x) for x in h2r(h)]
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = [x ** (1 / 3) for x in (l, m, s)]
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    bb = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return L, math.hypot(a, bb), math.degrees(math.atan2(bb, a)) % 360

def rgb255(h): return tuple(round(x * 255) for x in h2r(h))

def hsl(h):
    r, g, b = h2r(h); mx, mn = max(r, g, b), min(r, g, b); l = (mx + mn) / 2
    if mx == mn: return 0, 0, round(l * 100)
    d = mx - mn; s = d / (2 - mx - mn) if l > 0.5 else d / (mx + mn)
    if mx == r: hh = ((g - b) / d) % 6
    elif mx == g: hh = (b - r) / d + 2
    else: hh = (r - g) / d + 4
    return round(hh * 60), round(s * 100), round(l * 100)

def de(a, b):
    """OKLab distance x100. Under about 3 is hard to tell apart side by side."""
    def lab(h):
        L, C, H = oklch(h); return L, C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    x, y = lab(a), lab(b); return 100 * math.sqrt(sum((p - q) ** 2 for p, q in zip(x, y)))

def hue_gap(a, b):
    d = abs(oklch(a)[2] - oklch(b)[2]) % 360; return min(d, 360 - d)

CVD = {
 'protan': [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
 'deutan': [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]],
 'tritan': [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]]}
def sim(h, kind):
    c = [lin(x) for x in h2r(h)]; M = CVD[kind]
    return r2h([sum(M[i][j] * c[j] for j in range(3)) for i in range(3)])
def grey(h): y = lum(h); return r2h([y, y, y])
def mix(a, b, t):
    """Mix a toward b by t, in linear light."""
    A, B = [lin(x) for x in h2r(a)], [lin(x) for x in h2r(b)]
    return r2h([x * (1 - t) + y * t for x, y in zip(A, B)])
