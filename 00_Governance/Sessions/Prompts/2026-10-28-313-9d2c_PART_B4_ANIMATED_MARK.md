Brand kit Part B4 animated mark: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: cdc4f919; Checkpoints/2026-10-29-314-9d2c_ANIMATED_MARK_BUILT.md). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part B. Manifest v4.53. Status: Part A, Word templates, B1 icons and B3 movement REVIEW, not approved. Model: Claude Opus 5.5, reasoning high, Mac. Plain NZ English, no em dashes, no emojis. Open every report with Done, Next, Decision needed.

## Objective

B4 animated mark, then B2 image strategy if the session has room (stop and hand off at about 200,000 tokens). Full brief: `00_Governance/Sessions/Prompts/2026-10-28-308-9d2c_BRAND_KIT_V2.md`, B4 at line 107, B2 at line 94.

## Carried decisions (Brad, 28 October 2026)

- Word templates, icons (S312) and movement (S313) are done. Do not rebuild them.
- Order: Part B design, then ONE impeccable critique over all design work (its own Sonnet session, on `LOGO_BRAND_KIT/KIT/`, logo, fonts, colours, Title case of the name and never-bold locked, findings only), then Brad reviews everything.
- B4: start from `MOTION/make_gif.html` and the 240 px GIF. Only opacity or timing moves, the drawing never changes, the first frame (Outlook shows only that) and last frame are the exact master mark. Options: clockwise sweep, pulse, burst. Signature 96 x 96 shown at 48 px, under about 100 KB, white ground, long hold. Social MP4 1080 x 1080, plus white on Tidal ink. Hosting for Gmail waits for Brad: give steps only.
- The kit's waiting state (`KIT/motion.js`, `.rayload`) uses the same sweep idea. Keep it in line with whichever B4 option is chosen, and say so.
- Images (B2): strategy only. Making and using real images waits for Brad.
- Signature contact details are unconfirmed; use `{{clarity.email}}` style fields.

## Sources

`00_Governance/Sessions/Checkpoints/2026-10-28-313-9d2c_MOVEMENT_BUILT.md`, `LOGO_BRAND_KIT/MOVEMENT_RULES.md`, `KIT/README.md`, `LOGO_RULES.md` (sections 0 and 11), `MOTION/make_gif.html`.

## Limits

Never redraw or recolour the mark; never edit the website, the form, AGENTS.md, CURRENT_DESIGN_GUIDE.md or DESIGN_GUIDE_HISTORY.md; never git add `01_Brand_System/Current/fonts/` or `fonts-local/`; no subagents unless Brad says so; port 18309. Any download or install (for example a GIF or MP4 encoder) needs Brad's yes first: name the source, files and size. Check what is already installed first (`which ffmpeg gifsicle`). Phone screenshots: shoot inside a 375 px iframe. NEXT_SESSION.md and both manifests carry other sessions' unsaved entries: update them locally, do not git add them.

## Checks

`TESTS/kit_check.html`, `TESTS/wrap_check.html` and `TESTS/motion_check.html` after each part, quoting the result lines (motion check: visible browser for normal mode, headless with `--force-prefers-reduced-motion` for less motion). For the GIF and MP4: file size, frame count, first and last frame compared with the master, and watch it play. List what was not checked.

## Approval gate

Nothing in Part B is approved by being built. Brad picks the animated mark option at review.

Recommended next-session model: Claude Opus 5.5. Reasoning level: high. Reason: comparing animation options and frame-exact checks against the master mark are design and technical judgement.
