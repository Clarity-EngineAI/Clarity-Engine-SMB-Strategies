# Hero animation lab

Working copy of the Home hero animation for website v16. Lab only: nothing here is published. When Brad approves it, build it into `01_Brand_System/Website_Mockup_v16/index.html`.

- `hero-l3.html` and `hero-l3.js`: concept L3, "Into place". The black master mark on white, no panel. The 27 rays and nine services start scattered, then settle together: the rays into the mark, the services into a list under it. Uses `../Website_Mockup_v16/shared/` for CSS, fonts and the mark.
  - `?s=1` freezes the start frame, `?s=3` the end frame, and `?tag=0` hides the lab bar.
  - `prefers-reduced-motion` shows the end frame.
- `hero-l3-v1.html` and `hero-l3-v1.js`: the first L3 (about 6 seconds), kept for comparison.
- L3 v2 (5 Nov 2026), about 9 seconds, plays once and holds:
  - 0 to 0.8 s: the scattered state fades in. Nothing moves.
  - 1.0 s: "Everyone's using AI their own way." in slate. Hold to 4 s.
  - 4.0 s: the caption goes. 4.35 s: the rays come in one by one, clockwise from 12, each on an arc that turns to its final angle (1.55 s each, ease-out, no overshoot).
  - 4.9 s: the words follow, lowest first, on a curve (down, then across) so they pass outside the mark, into a two-column list with a hairline.
  - About 7 to 8 s: the mark alone. 8.0 s: "We set it up around your business." 8.15 s: the list comes up to full strength. Done by 9 s.
  - Every frame is a function of time: `?t=5.2` freezes any moment, `?pace=1.3` stretches the whole thing, `?check=1` logs words or rays that overlap.
  - Scattered positions are fixed (no randomness), so every visitor sees the same frame. Starts when half the figure is on screen.
- `tools/shoot.js`: screenshots at 1440 and iPhone 13, plus real-speed recordings. How to run it is in the file's top comment.

The history is in `12_Business/Marketing/WEBSITE_V16_NOTES.md`, Part B (rounds 1 to 3, then L3).
