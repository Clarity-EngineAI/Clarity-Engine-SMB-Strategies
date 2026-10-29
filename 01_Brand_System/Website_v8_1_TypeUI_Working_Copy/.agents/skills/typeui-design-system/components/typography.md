# Clarity Engine typography

Locked fonts (D-FONTS-LOCKED-304-9d2c): `01_Brand_System/Current/FONT_DECISION.md`.

| Role | Font | Weight |
| --- | --- | --- |
| Headings | PP Frama | Regular 400 only |
| Reading text | PP Neue Montreal | Regular 400 |
| Buttons, labels, emphasis | PP Neue Montreal | Medium 500 |
| Italic for titles and terms | PP Neue Montreal | Italic 400 |

## Files and stacks

`style.css` declares four faces from `assets/brand-fonts/`: `PPFrama-Regular.woff2`, `PPNeueMontreal-Regular.woff2`, `-Medium.woff2` and `-Italic.woff2`, all with `font-display: swap`. Stacks fall back to Arial, sans-serif, for a slow load only. Never set a heading in bold or a faked bold; PP Frama has Regular only.

The old Satoshi, Instrument Sans and DM Sans faces are removed from every stylesheet. `assets/dm-sans.ttf` and `assets/space-grotesk.ttf` remain as unused files. Do not apply them.

## Sizes

- Shared body: 17 px, line-height 1.55.
- Shared headings: weight 400, line-height 1.09, letter-spacing -0.015 em, `text-wrap: balance`. h1 `clamp(42px, 5.7vw, 82px)`, h2 `clamp(34px, 3.6vw, 52px)`, h3 28 px.
- Homepage and services keep their own heading scales in `home.css` and `services.css`. Read the source before changing them. Keep the homepage's explicit `.headline-line` breaks.
- Section lead 21 px, line-height 1.45. Article body larger, centred column up to 760 px.
- Eyebrow and step labels 13 px, capitals, letter-spacing 0.09 em.
- Small text is 12 px or more (S330 polish rule).

The kit sizes were first set for Satoshi. PP Frama is a different width, so re-measure line breaks at desktop and 375 px after any heading change.
