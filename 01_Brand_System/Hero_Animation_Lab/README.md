# Hero animation lab

Working copy of the Home hero animation for website v16. Lab only: nothing here is published. When Brad approves it, build it into `01_Brand_System/Website_Mockup_v16/index.html`.

- `hero-l3.html` and `hero-l3.js`: L3, "Into place", finished build (part 3). The black master mark on white, no panel. About 11.5 seconds, plays once, holds.
  - Beats: arrive (0 to 0.8 s), the problem held with caption 1 (to 4 s), caption 1 out, rays arc in clockwise from 12 (4.4 to 7.3 s), words follow from 5 s into a ruled two-column list, the mark alone (to 8.3 s), caption 2, one Sweep pass at 9.5 s.
  - Rays: one shared 24 degree clockwise arc, three alternating radii, small tilts; the six rays after the side dot ease into the swing. Fixed pattern, same frame for everyone. They fade as one group, so crossings never darken.
  - Words: Archivo, sentence case, three sizes in the scattered state (by transform scale), no tilt. Ruled list at the end.
  - Starts when 60% of the visual is in view (IntersectionObserver). `prefers-reduced-motion` shows the end frame.
  - `?s=1` start frame, `?s=2` the mark alone, `?s=3` end frame, `?k=1.2` plays 20% slower, `?sweep=0` drops the Sweep, `?tag=0` hides the lab bar.
- `hero-l3-v1.html` and `hero-l3-v1.js`: the first L3 (about 6 seconds), kept for comparison.
- `tools/shoot2.js`: frames 1 to 3 at 1440 and iPhone 13, an overlap report (words on rays, caption or each other, out of column), centring against the hero text, and real-speed recordings. `tools/shoot.js` is the v1 shooter.

The history is in `12_Business/Marketing/WEBSITE_V16_NOTES.md`, Part B (rounds 1 to 3, then L3).
- Word paths and frame freeze (5 Nov 2026, brought across from the parallel build): the words travel on a curve, down first and then across, so they pass outside the mark. The lowest leaves first and each column starts on its own side, so no two words cross. Every frame is now a function of time, so `?t=5.2` freezes any moment and `?t=3.5&check=1` logs any word touching a ray or another word, at rest and every 50 ms of the flight.
