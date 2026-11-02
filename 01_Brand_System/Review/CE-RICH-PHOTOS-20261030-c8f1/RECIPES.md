# Clarity Engine | Repeatable photographic recipes

30 October 2026. Three fixed recipes, used unchanged on all four source photographs.

The source of truth is `recipes.json`; `render.py` produces the finished PNGs. These are image colours, not additions to the approved brand palette.

## What changed

The earlier Blue and apricot recipe had seven evenly spaced colours and gamma 0.85. This lifted middle tones into pale blue, then apricot and white over a broad range. The new recipes use eight deliberately placed stops, near-black shadow anchors, stronger middle tones and a warm highlight ceiling below white. Gamma 1.03 no longer lifts all middle tones. No saturation adjustment to an old export is used.

The first building-site pilot was inspected before the remaining images were processed. Blue and teal made faces excessively cool. The corrected recipes move the cool/warm transition lower and reduce the colour jump through middle tones. Both pilot versions are retained. The final recipe is version 1.0.

## Exact method

1. Decode the original image as RGB at its native size. No resizing, crop, sharpening, local contrast or masks.
2. Calculate brightness `Y = (0.2126 R + 0.7152 G + 0.0722 B) / 255` from encoded sRGB channel values. This intentionally follows the saved canvas method; it is not a linear-light luminance calculation.
3. Map `T = Y ** 1.03`.
4. Find the stops on either side of T. Linearly interpolate each RGB channel using the recorded positions, then round half up to the nearest integer.
5. Save lossless RGB PNG. No per-image normalisation, auto exposure, histogram adjustment, blending with the original, generated details or individual tuning.

All stops have strictly increasing weighted brightness. This avoids tonal reversals. Equal-brightness source colours still collapse to one colour; geometry preservation does not preserve natural skin or all original colour-based separation.

## Colour stops

Positions run from 0 (darkest) to 1 (brightest).

### Richer blue and apricot

| Position | Hex colour |
| --- | --- |
| 0 | #050C1C |
| 0.1 | #10223D |
| 0.24 | #244C70 |
| 0.36 | #4D7188 |
| 0.49 | #A27B66 |
| 0.67 | #CC956B |
| 0.86 | #E6B486 |
| 1 | #F2D4AD |

### Deep teal and warm gold

| Position | Hex colour |
| --- | --- |
| 0 | #040F12 |
| 0.1 | #092C32 |
| 0.24 | #15545A |
| 0.36 | #426F6C |
| 0.49 | #94865B |
| 0.67 | #C3A060 |
| 0.86 | #E2BE7E |
| 1 | #EFDAAC |

### Black plum and copper

| Position | Hex colour |
| --- | --- |
| 0 | #100A13 |
| 0.1 | #291C30 |
| 0.24 | #54324D |
| 0.36 | #825158 |
| 0.49 | #AD755E |
| 0.67 | #CF996D |
| 0.86 | #E5B88C |
| 1 | #F0D7B2 |

## Why plum and copper

Black plum keeps a distinct dark base; copper and restrained amber light carry the face and working surfaces. Unlike the earlier soft rose experiment, this has dark anchors, no pale pink middle-tone run and no white endpoint. The result is warmer and less divided across faces than the blue/teal alternatives. The trade-off is that plum/copper is a separate photographic direction with a weaker connection to the current website colours. It does not propose a palette change.

## Repeat the exports

Use Python 3 with Pillow and NumPy available. In this project, run the supplied `render.py --pilot` for the final one-photo test or `render.py --all` for all twelve exports. The original photographs in `originals/` are byte-identical copies; the script checks their SHA-256 fingerprints before rendering. These fingerprints detect changed source files. If copies are absent, it uses the recorded project paths.

Keep `recipes.json`, `SOURCES.json`, `render.py` and `originals/` together when extracting the download. No internet or image-generation service is required. Do not replace source photographs or earlier experiment folders.

## Exceptions to carry forward

No individual adjustments were made. If natural-looking skin is required, all blue/teal versions need a separately agreed face-preserving method, especially building site and dentist/patient. Café also shows a strong blue/orange or green/yellow split across the face. The van has strong facial modelling but an obvious cool cheek. Plum gives the gentlest split, with a purple cast still present.

The building-site plans and lighter dental equipment become large warm regions. Their brightness is controlled, but their colour can still dominate. Source blur in café background faces and fine plans is unchanged. No recipe can recover missing original detail.
