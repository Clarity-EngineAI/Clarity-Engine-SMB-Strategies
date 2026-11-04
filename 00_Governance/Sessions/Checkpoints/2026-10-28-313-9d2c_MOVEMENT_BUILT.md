# Checkpoint S313: brand kit Part B3 movement built

In plain words: the Movement chapter, its rules and a motion check are built and checked. The animated mark (B4) is next.

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part B3. Status: Review, not approved. 28 October 2026, Claude Opus 5.5, no subagents.

## Done

- `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/10-movement.html`: background mark, numbered steps, large figures, pull quote, section bands, split layout, fade and rise, waiting state, timing, less motion, do and do not.
- `MOVEMENT_RULES.md` (rules and values), `KIT/motion.js`, "Movement and interest" block in `KIT/kit.css`, `TESTS/motion_check.html`.
- Movement added to the navigation of every kit page, contents entry 10, Next link on 09-icons, `KIT_PAGES` in `TESTS/kit_check.js`. `KIT/README.md` entry added.
- Fault found and fixed: blocks skipped by a jump down the page stayed hidden.

## Checks (28 October 2026)

- Kit check: `KIT/10-movement.html` @375 and @1200 "broken 0; heavy 0; ... bgmarks 1; fails 0". Every other page "fails 0" except the logo chapter's deliberate bad examples, as before.
- Wrap check: "TOTAL fails 0"; 10-movement "blocks 92; sentences 111; fails 0" at 375, 768, 1200 px; negative control PASS.
- Motion check: all 7 lines PASS in a visible browser (normal) and all 7 PASS headless with forced less motion. Headless normal mode gives false fails (no scroll events or fades in the frame); recorded in the check's comment.
- Looked at by eye at 1200 and 375 px. Waiting state measured: ray brightness runs as a smooth clockwise wave, centre dot steady at full.

## Not checked

Real phone, Safari, Firefox, print, screen reader, a person reading it, a real Mac or iPhone Reduce motion setting (Chrome's forced setting only).

## Open points for Brad (at review)

- The waiting state moves the mark's rays; it waits with the B4 choice.
- The 150 ms colour fade now applies to buttons and links on every kit page.
