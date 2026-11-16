# Colour-only comparison: settings and checks

30 October 2026. CE-PHOTO-WASH-20261030-d9f6. Version 1.0. Status: Review. This is a photographic treatment proposal, not a new brand palette.

Authority: [Brad’s correction](../DECISION.md), executed under the full COLOUR_ONLY session prompt and Brad’s direct request in this session. All nine earlier graphic treatments remain rejected history. No source or website file changed.

## Actual settings

| Option | Shadow colour | Highlight colour | Tint strength | Base saturation | Warm-colour protection | Feel and limitation |
|---|---|---|---|---|---|---|
| Slate and warmth | #385572 | #C9AA94 | 28% | 78% | 85% | Quiet, clear and restrained. Warm wood is protected along with skin, so it remains warmer than the rest. |
| Marine blue | #163A70 | #84B6DC | 53% | 64% | 35% | Cooler, calm and distinctly blue. Faces and white paper are noticeably cooler; less suitable when natural colour matters. |
| Forest and open light | #285C41 | #B9C2AF | 46% | 73% | 65% | Grounded green with soft, open highlights. Foliage and the apron move closer together; skin keeps warmth but is less lively. |
| Indigo and rose | #403978 | #CB929F | 47% | 69% | 45% | Soft violet shadows and a muted rose warmth. Paper carries a faint rose cast and cooler clothing becomes purple. |
| Muted berry | #465B73 | #A84E70 | 48% | 68% | 40% | A warmer berry wash against blue-grey shadows. Skin takes on more pink; coloured flowers become less varied. |
| Copper and ink | #173C43 | #C67755 | 48% | 77% | 60% | Warm copper with cool, deep shadows. Timber and brown paper become stronger; the warm areas can compete with a gold button. |
| Petrol and cyan | #145969 | #73B8BF | 50% | 66% | 45% | A clear blue-green wash, close to Tide. Skin and paper are cooler; foliage and dark clothing lose some colour separation. |
| Natural balance | #57778A | #C6AE9B | 13% | 98% | 95% | Natural faces with gently cooler surroundings. The least visible treatment; differences are subtle beside the original. |

## How the adjustments work

Only each pixel's colour channels are changed. No spatial sampling, masks based on location, crop, blur, sharpening, rescaling or generation occurs in a photo export. Comparison sheets use reduced-size previews with separate labels and white space outside the photos. Original copies are byte-identical.

The script calculates weighted brightness from sRGB values using 0.2126 red + 0.7152 green + 0.0722 blue. These are sRGB code values, not linear-light physical luminance. It reduces colour intensity by the listed base saturation, then adds the colour component of the shadow/highlight swatches. Their brightness component is removed, so the original weighted brightness is retained. Shadow weight is (1 - brightness); highlight weight is brightness; both fade at black and white through 4 × brightness × (1 - brightness). Tint strength scales this addition; it is not a flat opacity.

Warm-colour protection is a smooth colour-based weight: Gaussian hue distance from 25 degrees with width 23 degrees, multiplied by (1 - exp(-18 × RGB channel range)). It reduces both tint and desaturation by the listed protection. It is not face detection and also protects timber, brown paper and warm clothing. Slate and Natural deliberately protect warm colours most strongly. The same recipe is used on all three photos, without hand-painted masks.

If the new colour would leave the RGB range, colour intensity is reduced towards the unchanged brightness before rounding to 8-bit PNG. The final numerical clamp is a floating-point guard. No new contrast curve or exposure change is used. No gold swatch is used in any photo recipe. The separate comparison strip shows website anchors only.

[Machine-readable recipes](recipes.json) · [Reusable script](repeat_colour_washes.py) · [Measured checks](CHECKS.json).

Repeat only within an authorised scope. With Pillow and NumPy already available, run the script with `--output` followed by a new empty-folder path. It reads the three untouched copies in `originals/` and refuses to overwrite an existing output folder. No package installation or configuration change is needed in the current bundled runtime. The preview labels use macOS Arial. A different computer may need an available font path for labels; this does not change photo calculations.

## Checks completed

- 24 full-size PNG variants, eight options on each of three originals.
- Builder and adviser: 1536 × 1024. Florist: 1024 × 1024. Exact source dimensions, aspect ratios and RGB mode retained; no alpha channel added.
- All three original source SHA-256 hashes before/after match, as do the three portable untouched copies. No originals overwritten.
- Implementation inspected: only per-pixel colour operations in exports. Subjects and geometry are not regenerated or resampled. Preview scaling is confined to comparison sheets.
- Maximum weighted sRGB brightness difference after 8-bit rounding: 0.499 on the 0 to 255 scale. This supports retained tonal detail; it is not a claim that RGB values are unchanged.
- Opened all three comparison sheets. Checked faces, hands, paper/windows, clothing and shadow detail. No newly broad flat yellow areas or murky black faces observed. Blue, rose and cyan casts are deliberate and recorded as trade-offs.
- Opened full-size Marine florist, Berry adviser/couple, and Forest builder for closer checks. Fine paper marks, facial texture, hair and hands remain visible.

Not completed: individual 100% visual inspection of every export, calibrated-screen or print checks, real website/mobile placement, independent reader trial and Brad’s acceptance. No full-set rollout or website change.

## Save and shared-record boundary

The root has extensive pre-existing unsaved changes in shared governance/navigation records. Preserve those records. This session owns the exclusive save lock while preparing its bounded save; fresh fingerprints are checked. Task-specific checkpoint/prompt and pending shared additions supply the handover without overwriting another session's work. The separate execution save receipt records exact included paths, restore results and exclusions. Earlier prompt-preparation receipts remain history.
