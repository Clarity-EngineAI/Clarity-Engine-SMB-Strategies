# Movement and interest rules (proposal)

Status: Review, not approved. CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part B3. Written 28 October 2026 by Claude (Opus 5.5), no subagents.

In plain words: seven ways to give a page life, each with one job (help people find, follow or remember something). The visual chapter is `KIT/10-movement.html`. This note is for whoever builds pages.

## Files

- Styles: `KIT/kit.css`, block "Movement and interest".
- Script: `KIT/motion.js` (fade and rise, waiting state). Pages work in full without it.
- Check: `TESTS/motion_check.html` (how to run it is in its top comment).

## The elements

1. **Background mark.** `LOGO_RULES.md` section 11 (proposal). Unchanged here. Never moves.
2. **Numbered steps** `.numsteps`. An `<ol>` of three to six steps. Number in PP Frama 48 px, Tide on light, Kōwhai on Tidal ink. Rule above each step in Tidal ink. Only for things done in order.
3. **Large figures** `.figures` / `.figure`. One to three per view. PP Frama 56 to 88 px. Every number is true and checkable and has its words beside it. Never rounded up.
4. **Pull quote** `.pullquote`. A line repeated from the same page, or a real person's words with their permission and name. Never a made-up testimonial. No side bar: the larger Frama size is what sets it apart.
5. **Section bands** `.band-mist`, `.band-foam`, `.band-ink`, `.band-kowhai`. One idea per band. Plain Chalk between two bands of the same colour. One kōwhai moment per view: one button, one band, or one gold touch in a picture. Never two of these together. The band is for the ask, with the ink button. Not Tide.
6. **Split layout** `.split` (`.flip` puts the picture first on wide screens). Words first on a phone. The picture side follows `IMAGES/IMAGE_STYLE_GUIDE.md` (Part B2). Until a picture is approved it is an empty Mist frame.
7. **Gentle web motion.**
   - Fade and rise: add `.reveal` to a whole block (section, card, list). 400 ms, rises 16 px, once. Blocks on screen at load show at once. Blocks a jump carries past show too, so nothing is left hidden.
   - Hover and focus: colour only, 150 ms, on `.btn`, nav links and `.textlink`.
   - Waiting state: `<div class="rayload" data-rayload="(path to ce-mark-black.svg)" role="status"><span>Words</span></div>`. Only for waits over 1 second. The 27 rays dim one after another, 2.2 seconds a round, the same movement and speed as the animated mark, Sweep (D-ANIMMARK-325-9d2c); the centre ring, the side dot and the drawing never change. Fixed 29 October 2026 (S314): it had dimmed the centre ring and measured the turn from the side dot.

## Timing values (in `kit.css` `:root`)

`--t-quick` 150 ms, `--t-reveal` 400 ms, `--rise` 16 px, `--ease-out` cubic-bezier(.2,.7,.2,1).

## Always

- `prefers-reduced-motion: reduce` turns all of it off on web pages: blocks show at once, rays stay still, colours change at once. Both CSS and `motion.js` check it. An email GIF or a social video cannot read that setting, so it plays at most three times and ends on the whole mark.
- The logo, the background mark and the navigation never move.
- No gradients, glows, shadows, bounces or parallax. Nothing loops except the waiting state and the 240 px preview of the animated mark on the kit movement page.
- Never move text while someone reads it, and never make people wait for a movement.

## Decisions in this note (Brad decides)

- Every value above, the seven elements and their limits.
- The waiting state moves parts of the mark. `LOGO_RULES.md` says the logo moves only in the approved animation, so the waiting state follows the animated mark Brad chose (Sweep) and uses its movement and speed.
