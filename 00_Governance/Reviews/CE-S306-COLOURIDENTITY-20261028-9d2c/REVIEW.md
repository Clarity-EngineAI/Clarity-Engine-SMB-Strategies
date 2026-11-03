# Review record: brand colour identity

Task CE-S306-COLOURIDENTITY-20261028-9d2c. 28 October 2026. Status DRAFT until Brad decides. Replaces the second background pass of CE-S304-COLOUR-20261028-9d2c (the `COLOUR_REVIEW/` folder stays as history).

Work is in `01_Brand_System/Current/COLOUR_IDENTITY/`: [STRATEGY.md](../../../01_Brand_System/Current/COLOUR_IDENTITY/STRATEGY.md), [RECOMMENDATION.md](../../../01_Brand_System/Current/COLOUR_IDENTITY/RECOMMENDATION.md), [COMPARE.html](../../../01_Brand_System/Current/COLOUR_IDENTITY/COMPARE.html), `DIRECTION_A/`, `DIRECTION_B/`, `DIRECTION_C/` (each `kit.html` and `values.md`), `TESTS/` (scripts and `results.txt`, `results.json`).

## What was checked

- Mark viewed. Logo PNGs have transparency (`sips`: hasAlpha yes). Logo files, fonts, website, form and pointer files were not edited.
- PP Frama and PP Neue Montreal load in place from `Current/fonts/web/` through a local server (browser font status: Frama loaded, Neue Montreal Regular and Medium loaded; Italic not used on the pages).
- `TESTS/run_tests.py`: every pair by script. Contrast, colour-blind simulation (Machado 2009), greyscale, projector (40 percent toward grey) and glare (25 percent white veil), black and white mark on every surface, signature against neutrals (mud test). Result: 0 approved pairs under 4.5 in all three directions; 0 mud flags.
- Pages at 1280 px and at 375 px: no horizontal overflow on the three kits and the comparison page. "View as" colour-blind and greyscale filter confirmed to apply (deutan filter set).
- Rendered screenshots of all three kits (cover, marks, states, in-use) once on desktop. Phone width viewed for Direction A only; the others checked for overflow by script.

## What was not checked

- Real print or any print recipe. Values are screen sRGB only.
- Email dark mode and real email clients.
- A person reading the sheets. No participant trial.
- Screen reader behaviour on the pages.
- A calibrated screen, a real projector and a real phone.
- Trademark reach and the exact colours of competing brands (see STRATEGY.md section 4).
- Phone-width visual review of Directions B and C (overflow checked only).

## Limits to know

- The mud test is my own rule, not a standard.
- Colour-blind simulation is a model, not a person.
- Hex values are computed from OKLCH rules and clipped to sRGB, so a few are slightly less strong than asked (for example Bush chroma).
- The in-use samples use made-up sample text and one invented sample business name.

## Not allowed and not done

No change to logo, fonts, website, form, pointer files. No templates. No commit of fonts. Nothing is approved. Brad decides once.
