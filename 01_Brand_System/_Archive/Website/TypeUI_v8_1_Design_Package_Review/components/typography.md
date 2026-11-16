# Clarity Engine typography

## Fonts and scope

| Pages | Font use | Local source |
| --- | --- | --- |
| Homepage | `CE Satoshi` headings at 500; `CE Instrument` body and brand | `assets/fonts/satoshi-500.woff2`, `assets/fonts/instrument-sans.ttf` |
| Services | Satoshi headings at 500; Instrument body at 400 | Same files |
| Other supporting pages | DM Sans, normally 400 | `assets/dm-sans.ttf` |

Each stack falls back to Arial, sans-serif. Font display is swap. The homepage and services disable synthetic font styles. Satoshi is the supplied static Medium 500, not a variable font. Instrument declares weights 400 to 700; homepage declares stretch 75% to 100% and uses 100%. DM Sans declares 100 to 1000. `space-grotesk.ttf` is retained but has no active font-face declaration in the website. Do not apply it.

## Observed sizes

- Shared body: 17 px, line-height 1.55. Shared headings: weight 400, line-height 1.09, letter-spacing -0.045 em. These remain on supporting pages.
- Homepage h1: `clamp(40px, calc(24.36px + 3.258333vw), 79.2px)`, line-height 1.2, explicit `.headline-line` spans. It becomes 40 px below 480 px and 36 px below 360 px. Keep the source line-break behaviour.
- Homepage chapter h2: `clamp(40px,4vw,60px)`, line-height 1.12, letter-spacing -0.035 em. At 991 px and below it is 48 px; at 600 px and below 40 px; below 360 px 36 px. Closing h2 has its own larger scale.
- Homepage hero paragraph: 20 px/1.5; at 991 px and below 18 px; at 600 px and below 16 px/1.6. Section introduction: 22 px/1.45, then 20 px at 600 px and below. Supporting chapter paragraphs: 17 px/1.6, then 16 px on phones.
- Services h1: `clamp(48px,5.7vw,82px)`, then 46 px at 767 px and below, 40 px below 360 px. h2: `clamp(38px,4vw,56px)`, then 38 px, 34 px. Lead: 22 px/1.5, then 20 px.
- Supporting detail/article h1: `clamp(40px,5.3vw,76px)`, then 42 px at 767 px and below. Article body: 19 px/1.7, then 18 px. Resource pages load `resources/resources.css` as well; preserve their overrides, including the 64 px maximum title from shared CSS.

Labels often use 11 to 14 px. Preserve these observations for the continuation baseline; review small-label readability separately before changing it.
