# Clarity Engine layout and spacing

## Source order

- Homepage: `style.css` then `home.css` then `experience.css`.
- Services: `style.css` then `services.css`.
- Supporting pages: `style.css`; resource sheets also use `resources/resources.css`.

Do not flatten the cascade or apply homepage styling across the other pages. Preserve body classes, selector scope and existing HTML order.

## Desktop composition

Homepage: Tidal ink full-width hero inside the Chalk frame; three headline lines with Foam accent words, introduction, primary action, wide thermal scene, four process anchors. Then Discover introduction and task tabs above one example; Mist Create section and business-brief diagram; dark Check section with image beside checking example; Chalk Use section and layered cover selector; Kōwhai closing section with an ink button; light inline footer. Each view keeps to one kōwhai moment. The content introduces each example before the example appears.

Homepage `--u` is 0.9 vw, capped at 14.4 px from 1600 px; below 992 px it becomes 16 px. This variable affects the retained header, hero and type rules. Standard chapters have width `calc(100% - 104px)`, maximum 1340 px, vertical padding 88 px. Coloured chapters (Mist, ink, Kōwhai) have width `calc(100% - 32px)`, maximum 1500 px, padding 64 px 50 px and 4 px corners. Keep the wider coloured bands.

Services: maximum content width 1200 px within `calc(100% - 104px)`. Hero padding 170 px 0 64 px; stage padding 80 px vertically. Starting band, Chalk business brief, dark tools band, wide training image, three handover covers, Mist scope band, closing action and Tidal ink footer. Check the one-kōwhai-moment rule in each view before adding gold.

Supporting pages use `.wrap`: maximum 1280 px inside `calc(100% - 80px)`. Shared sections use 100 px vertical padding. Articles use a centred maximum 760 px body. These are distinct existing page families.

There is no single enforced spacing scale. Repeated values include 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 64, 72, 80, 88 and 100 px, plus viewport-derived values. Preserve component values rather than snapping them to a new grid.

## Responsive behaviour

- Shared navigation switches to the Menu button at 1050 px and below; the homepage uses 991 px. Keep the different thresholds.
- Homepage 991 px: chapters lose some outer space, h2 becomes 48 px, coloured section padding 44 px 32 px.
- Homepage 767 px: business-brief diagram changes from positioned inputs/core/output to a vertical flex layout; checking image and example stack; cover sizes reduce.
- Homepage 600 px: hero padding 152 px 28 px 0; image aspect ratio 1.16 with object-position 60% 50%; process anchors form two columns. Chapters use width `calc(100% - 48px)` and 52 px vertical padding. Coloured chapters use width `calc(100% - 24px)` and padding 32 px 20 px. Task buttons share one row and wrap their text within their button.
- Services 1050 px: content becomes `calc(100% - 64px)`. At 767 px: `calc(100% - 40px)`, hero padding 130 px 0 48 px, stages 56 px, business-brief rows stack, route links become vertical, covers become one column, scene aspect ratio 1.4.
- Shared supporting pages 767 px: body padding becomes 8 px, wrap width `calc(100% - 40px)`, columns stack, form fields become one column, footer becomes vertical. Shared desktop body padding is 12 px; homepage overrides it to zero.
- Below 360 px, retain the existing smaller heading and cover rules. Check 320 px before accepting future changes.

Preserve the image crops in each context. Homepage hero uses aspect ratio 2.4 and 50% 40% position on desktop; services uses 2.8 and centre 45%. The checking scene covers its panel, then uses 50% 35% on mobile. Keep original artwork files, not a recreated approximation.
