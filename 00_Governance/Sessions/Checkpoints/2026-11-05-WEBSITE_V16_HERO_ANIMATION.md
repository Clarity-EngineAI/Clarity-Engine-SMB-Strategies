# Checkpoint: website v16, part 3: hero logo animation built and published (CE-WEB-DESIGN-RETHINK)

In plain words: the Home hero now plays the logo animation instead of the four-business demo. The rays and ten parts of a business draw together into the master mark and a ruled list. It plays once, then holds. It's live on the private preview.

Date: 5 November 2026. Status: done. Branch `claude/sweet-shannon-g621v3` (PR #197, draft, unmerged; PR #196 also unmerged).

## Done
- Lab: `01_Brand_System/Hero_Animation_Lab/hero-l3.*` (v1 kept as `hero-l3-v1.*`). About 11.5 s: arrive, caption 1 held to 4 s, rays arc in clockwise from 12, words follow on curves outside the mark, the mark alone, caption 2, one Sweep pass.
- Brad's answers (word for word in `WEBSITE_V16_NOTES.md`, Part B): larger sizes for Your voice, What never to say, Prices and quotes; two ruled columns; no Replay; pace as is; add "AI policy" bottom right.
- Site: `Website_Mockup_v16/index.html` (mark inline), `shared/site.css`, new `shared/hero.js`. Demo markup, CSS, JS and icons removed. The demo stays only in v14.
- Checks: word limits pass, overflow 0, no console errors (five pages, 1440 and 390). 60 fps in headless Chromium. No overlaps between words and rays, at rest or in flight.
- Published: https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5, version 11 (private).
- A parallel session's 9 s alternative is parked on `claude/sweet-shannon-l3-alt` (not merged; can be deleted).

## Not checked
- Safari and Firefox, real phones, and how it feels to a person seeing it cold.

## Next (only when Brad asks)
- The 5-second test with the five testers: a one-page sheet. Show the animation once, then ask "What does this business do?"
- Brad's on-screen review of the rebuilt About page.
- The visual-language proposal (v16 brief, Part D).
- The launch list in `2026-11-05-WEBSITE_V16_HERO_CONCEPTS.md`.
