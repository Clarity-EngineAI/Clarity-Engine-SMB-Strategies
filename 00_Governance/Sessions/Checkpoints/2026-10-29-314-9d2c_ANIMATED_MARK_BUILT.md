# Checkpoint S314: brand kit Part B4 animated mark built

In plain words: three animated mark options are built and checked, and shown on the Movement page. Brad picks one at review. The image plan (B2) is next.

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part B4. Status: Review, not approved. 29 October 2026, Claude Opus 5.5, no subagents.

## Done

- `01_Brand_System/Current/LOGO_BRAND_KIT/MOTION/`: `make_animated_mark.html`, `build_animated_mark.sh`, `check_results.txt`, `README.md`; `signature/` (3 GIFs, 96 px), `preview/` (3 GIFs, 240 px), `social/` (6 MP4s, 1080 px, white ground and Tidal ink ground).
- Options: Sweep, Pulse, Burst. Only ray opacity moves. Recommendation: Sweep (smallest, matches the waiting state). Detail and Gmail hosting steps: `MOTION/README.md`.
- `KIT/10-movement.html`: new "Animated mark" section (three options, signature-size view, video links), timing row, loop rule now allows the mark's three plays.
- ffmpeg was already installed. Nothing downloaded or installed.

## Fault found and fixed

The master mark has 31 shapes: 27 rays, the centre ring, and the side dot drawn three times on top of itself. My first build treated the side dot as a ray. The S313 waiting state (`KIT/motion.js`) treated the centre ring as a ray and measured its turn from the side dot, so the S313 note "centre dot steady at full" was only true of one dot copy. Both fixed. `TESTS/motion_check.html` now expects 27 rays and checks the 4 fixed shapes never move. `MOVEMENT_RULES.md` corrected.

## Checks (29 October 2026)

- `MOTION/check_results.txt`: all 9 GIFs, first and last frame vs master "maxdiff=0". Signature GIFs 47.1, 95.7, 66.8 KB, 205 frames, 10.25 s. MP4 mean difference 1.80 (white) and 2.04 (ink) of 255; video compression, not exact.
- Kit check: `KIT/10-movement.html` @375 and @1200 "fails 0"; only the logo chapter's deliberate bad examples flagged, as before.
- Wrap check: "TOTAL fails 0"; 10-movement "blocks 108; sentences 136; fails 0" at 375, 768, 1200 px; negative control PASS (66 fails).
- Motion check: 8 of 8 PASS in a visible browser (normal) and 8 of 8 PASS headless with forced less motion, including "waiting state has 27 rays: 27" and "centre ring and side dot never change: 4 shapes".
- Watched the GIFs play on the kit page; looked at four frames from each Tidal ink video.

## Not checked

Gmail, Outlook, Apple Mail, phones, Safari, Firefox, real social posting, a person's view.

## Open points for Brad (at review)

- Pick Sweep, Pulse or Burst. If not Sweep, the waiting state changes to match.
- `EMAIL_SIGNATURE/signature.html` still shows the old draft GIF (blank first frame) at 72 px. Swap after the pick.
- Hosting for Gmail waits for Brad's go: steps in `MOTION/README.md`.
- Signature contact details still unconfirmed.
