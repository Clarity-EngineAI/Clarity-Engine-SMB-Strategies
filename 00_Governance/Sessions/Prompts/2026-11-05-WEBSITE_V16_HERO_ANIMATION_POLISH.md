Website v16, part 3: take the Home hero logo animation (L3) from a rough lab piece to a finished one. Slower, better type, higher quality. Read this whole file first and follow it.

Task: CE-WEB-DESIGN-RETHINK, v16 part 3. Written 5 November 2026. Continues `00_Governance/Sessions/Prompts/2026-11-05-WEBSITE_V16_HERO_CONCEPTS.md` (this file wins where they disagree).

## Brad's brief, word for word (5 Nov 2026)
> run a new prompt to continue developing the animation - a slower sequence, better font use and overall quality

## Where things stand
- **Branch:** `claude/sweet-shannon-g621v3`. It holds v15, v16 part 1 and the hero concept rounds. Work and push there. Open a draft PR to `main` if none is open for this branch. PR Clarity-EngineAI/Clarity-Engine-SMB-Strategies#196 (`claude/trusting-turing-0tt67t`) is older and also unmerged.
- **The animation:** `01_Brand_System/Hero_Animation_Lab/hero-l3.html` and `hero-l3.js`. Read its `README.md`.
  - Serve with `cd 01_Brand_System && python3 -m http.server 8821`, then open `http://localhost:8821/Hero_Animation_Lab/hero-l3.html`.
  - `?s=1` shows the start frame, `?s=3` the end frame, and `?tag=0` hides the lab bar.
- **How we got here:** read `12_Business/Marketing/WEBSITE_V16_NOTES.md`, Part B, all of it.
  - Brad rejected nine static or UI-style concepts, "typical AI slop", and underlines in particular.
  - He asked for an animation of the logo, then for it on white with the black logo, no box, and with the services shown.
- **Not touched yet:** `01_Brand_System/Website_Mockup_v16/index.html` still has the old demo. The private preview still shows v15.

## What L3 does now (about 6 seconds, plays once, holds)
1. The 27 rays are scattered, faded and rotated around the centre ring. Nine services are scattered round them in tilted, grey Geist Mono capitals: Your voice, Brand rules, How to reply, What never to say, Prices and quotes, Email, Calendar, Knowledge base, Your team. Caption: "Everyone's using AI their own way."
2. At 2.6 seconds the rays fly into the mark over 1.6 seconds, and the services slide into a 3-column list under the caption (2 columns on phones).
3. At 4.5 seconds the caption changes to "We set it up around your business."

## What's wrong with it (read before changing anything)
- **Too fast.** The scattered state holds 2.6 seconds and the settle takes 1.6. People can't take in the problem before it's solved. The testers' complaint about the old demo applies: "by the time they thought they knew it had changed."
- **Weak type.**
  - The scattered services are 12 px mono capitals with wide tracking, tilted and grey. They read as debris, not as words, and they're too small to matter.
  - The end list is a 3 by 3 grid of the same tag style, so it looks like a tag cloud put in order.
  - The caption is a second headline next to the H1, at nearly the same weight.
- **Rough motion.** Each ray moves in a straight line and spins, like confetti. Each ray's start is random within limits. Nothing about the movement feels designed: no order, no sense of the parts being drawn together.
- **Loose composition.**
  - At 1440 the end frame has a 96 px gap between the mark and the caption.
  - The visual isn't centred on the hero text.
  - On phones the whole thing sits below the buttons and is tall.

## The job
Make one finished version of L3. Not more concepts. Brad has chosen the idea; this round is about craft.

### 1. A slower sequence, with clear beats
Aim for about 9 to 11 seconds, played once, then hold. A starting point to tune by eye:

| Beat | Time | What happens |
|---|---|---|
| Arrive | 0 to 0.8 s | The scattered state fades in. Nothing moves. |
| The problem | 0.8 to 4 s | Hold. Caption 1 in at about 1 s. Let people read the services. |
| Draw together | 4 to 7 s | Caption 1 out first. The rays come in, in a designed order (for example clockwise from 12, or inner rays first), easing out. The services follow a beat behind. |
| The mark | 7 to 8 s | The finished mark alone, still. |
| The answer | 8 to 9.5 s | Caption 2 in. The list settles. Optionally one Sweep pass (the approved motion, `01_Brand_System/Current/LOGO_BRAND_KIT/MOTION/README.md`). |

Rules:
- Never move text while someone could be reading it.
- Each moment is understood before the next starts.
- Nothing loops.
- A small, quiet "Replay" control is allowed if it earns its place; ask Brad.

### 2. Better type
- Use Archivo for the services, in sentence case: "Your voice", not "YOUR VOICE". Keep Geist Mono only for small labels, if any.
- In the scattered state, give the services a deliberate scale: two or three sizes, the larger ones for the most persuasive items (voice, what never to say, prices and quotes). Brad decides which matter most; ask him.
- **Tilt:** drop it or keep it to 2 degrees or less. Heavy tilt reads as a gimmick.
- **The end list:** design it as typography, not tags. For example, one or two calm lines with spaced separators, or a two-column list with a hairline rule. Keep the reading order logical:
  1. voice, rules, how to reply, what never to say
  2. prices and quotes
  3. email, calendar, knowledge base
  4. your team
- **Caption hierarchy:** the caption must sit clearly below the H1. Use a smaller size, a lighter weight, or Slate for caption 1. Test both captions against the headline on one screen.
- **Rules:** Archivo 700 is for headings only, tracking no tighter than -0.02em, `text-wrap: balance` on the captions, and no faked bold.

### 3. Overall quality
- **Motion paths:**
  - rays travel on gentle arcs that turn to their final angle as they arrive, not straight lines with a spin
  - stagger them in a visible order
  - ease out with no overshoot
  - `transform` and `opacity` only
- **Scattered composition:**
  - balanced and hand-placed, not random
  - no ray over any word
  - nothing outside the column
  - seed or hard-code positions so every visitor sees the same frame
- **End frame:**
  - tighten the mark-to-caption gap
  - centre the visual on the hero text block
  - the mark ends as the exact master file, at full strength
- **Phone:**
  - keep the headline first (decided)
  - make the visual shorter and the mark smaller, and test the services' sizes at 390 px
  - consider starting the animation only when the visual scrolls into view (IntersectionObserver), so phone visitors don't miss it
- **Performance:** check it runs smoothly. Record at real speed, and watch for jank in Chrome's performance panel if needed.
- **Accessibility:**
  - one `aria-label` describing the idea
  - `prefers-reduced-motion` shows the end frame
  - no layout shift when it starts

## Rules (on top of the copy and look rules in the part 2 prompt)
- **The logo:** Brad: "its my logo and I own it so youcan do as you're instructed". The hero animation may move and rearrange the rays. It always ends on the exact master mark.
- **No boxes or panels** behind the animation. Black mark on white.
- **Banned:** underlines, highlighter marks, gradients, glows, shadows, blur, bounce or overshoot, confetti or particle clichés, typewriter text, and blinking cursors.
- **Colour:** kōwhai at most once, and only if it adds meaning. None is fine.
- **Words:** "We" voice, NZ English, no em dashes, no emojis. Don't add words without asking.

## Process
1. **Read and serve:**
   - read the files above
   - serve the lab and watch L3 at real speed
   - write down the timings you start from
2. **Rebuild in place:** work in `hero-l3.html` and `hero-l3.js`. Keep a copy of the current version as `hero-l3-v1.*` for comparison.
3. **Show Brad recordings, not stills:**
   - `tools/shoot.js` saves start and end frames and `.webm` recordings
   - convert each recording with `ffmpeg -i in.webm -c:v libx264 -pix_fmt yuv420p -movflags +faststart out.mp4`
   - send a desktop recording, a phone recording, and the start and end frames with SendUserFile (`deviceScaleFactor: 2` for stills)
   - Brad reads on his phone
4. **Ask at most four questions per turn,** with AskUserQuestion (recommended option first). Likely questions:
   - which services matter most for the size scale
   - the end-list layout
   - Replay, yes or no
   - pace (feel free to show two speeds side by side)
5. **Write down Brad's answers word for word** in `WEBSITE_V16_NOTES.md`, Part B. Commit and push after each topic. The container restarts often, so check the server port before you shoot.
6. **When Brad approves:**
   - build it into `Website_Mockup_v16/index.html` in place of the demo
   - remove the demo's markup and CSS (`.demo`, `.flow`, `.ind-tabs`, `.voices-key`, `.replay` and their rules) and the demo block in `shared/site.js`
   - keep the four-business demo only in v14
   - move the animation's CSS into `shared/site.css` and its JS into `shared/site.js`, or into a small `shared/hero.js`
7. **Check and publish,** following the part 2 prompt:
   - `node 12_Business/Marketing/site-check.js <scratchpad>/check http://localhost:8813`: word limits, overflow 0, no console errors
   - `site-publish-prep.py`
   - read the preview https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5, then publish to it
8. **Finish:**
   - commit and push
   - draft PR
   - a checkpoint in `00_Governance/Sessions/Checkpoints/`
   - a status line below

## Still open after this (don't start unless Brad asks)
- The 5-second test with the five testers: a one-page sheet. Show the animation once, then ask "What does this business do?"
- Brad's on-screen review of the rebuilt About page.
- The visual-language proposal (v16 brief, Part D).
- The launch list in the part 2 prompt.

## Status
- 5 Nov 2026: prompt written. L3 saved to `01_Brand_System/Hero_Animation_Lab/`. Not started.
- 5 Nov 2026: L3 v2 built in the lab, recordings sent, four questions put to Brad. Next: his answers, then build into `Website_Mockup_v16`.
- 5 Nov 2026: Brad's answers in. Curved word paths and `?t=` freeze added. "AI policy" added as a tenth item. Built into `Website_Mockup_v16` and published to the preview. Done.
