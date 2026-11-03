# Clarity Engine surfaces and motion

## Corners

One corner size: 4 px, the `--r` token, on buttons, fields, panels, bands, tabs, footer and picture frames. Circles (`50%`) stay for round marks and dots.

One written exception (D-AUDITFIX-333-9d2c, Brad, 29 October 2026): the desktop header notch keeps 24 px lower corners in `style.css` (it drops to 4 px at the phone breakpoint), and the homepage header uses `calc(1.5 * var(--u))`. Treat these as known and ask before changing them.

## Lines

Lines are 1 px Rule (`--line`), for decoration only. Field borders are 1 px Slate. A Problem state adds a 2 px Deep red border with the word Problem. Thick coloured side bars are gone (S331, audit 2.15); only the book spines on cover pictures keep one. Do not add quote bars or side bars.

## Shadows

Only the illustrated documents and covers carry a soft shadow. No shadows on sections, cards or buttons. No gradients and no glass effects.

The checking photo keeps its dark overlay behind the caption, for legibility.

## Motion

Kit movement rules: `01_Brand_System/Current/LOGO_BRAND_KIT/MOVEMENT_RULES.md`. The animated mark is Sweep. On the website, homepage task and reveal panels fade in over 0.25 s, covers move over 0.4 s and buttons change colour over 0.15 s. Every movement respects reduced motion. No autoplay, carousel or continuous animation. Keep the print rules.
