Palette test: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: 2b775249, 25faa662; Checkpoints/2026-10-29-PALETTE-5e1b_PALETTE_TEST_READY.md). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Paste into Claude (a new session).

Model: Opus. Machine: Mac. Reason: choosing a palette is a design judgement call. Recolouring later is simple and can go to Sonnet.

Task ID: CE-S338-PALETTETEST-20261029-5e1b. Status: Review (proposals only, nothing approved).

---

## What Brad asked for

Brad said (29 October 2026) the light blue and purple are "not translating well into the website" and he wants to explore other palette options first. Build a side-by-side test of three palettes on the home first screen so he can pick one. Do not recolour anything else until he approves a palette.

## What is already known (checked 29 October 2026)

- The approved palette is Direction A, Kōwhai: `01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/values.md`. It has a cool near-white page (Chalk #F8FAFD), pale blue-white fills (Mist #EBF1F4, Foam #D7F4F3) and no purple.
- The v8.2 website styles already use those colours. The `:root` line in `01_Brand_System/Website_v8_2_First_Screen_Copy/style.css` holds them under old token names (`--paper`, `--yellow`, `--sand`, `--foam` and so on). The five CSS files hold only 11 different hex values between them.
- 11 pictures in `Website_v8_2_First_Screen_Copy/assets/` still carry at least one OLD-palette colour (old yellow #ffd64e, old charcoal #1c1b1f, old warm white #f9f6f0 or pale purple #cec8f4): `hero-collage.svg`, `hero-collage-mobile.svg`, `launch-pack.svg`, the five `icon-*.svg`, `create-brief.svg`, `discover-work.svg`, `test-together.svg`. I opened only `hero-collage.svg` and `launch-pack.svg`; they also hold pastel blue #bbcbf4, pink-purple #f9daf3 and mint #bfecc7. Check the other nine yourself.
- Best guess: the "light blue and purple" Brad sees is the old-palette pictures sitting on the new cool page. NOT confirmed. Look at the real page in the browser before building, and say what you actually see.
- Not checked: the colours inside the `.webp` photos (`people-together*.webp`, `people-checking.webp`, `business-work.webp`). They are heatmap-style pictures; check whether they clash with each option.
- Earlier directions B (The Dot, black and white with one orange dot) and C (Bush, deep green) are in `COLOUR_IDENTITY/DIRECTION_B` and `DIRECTION_C`. Direction C's runner-up reasoning is in `COLOUR_IDENTITY/RECOMMENDATION.md`.

## Read first, in this order

1. `AGENTS.md` (ROLES, STYLE, CLOSE-OUT) and `00_Governance/NEXT_SESSION.md`.
2. `01_Brand_System/CURRENT_DESIGN_GUIDE.md`, then `Current/COLOUR_IDENTITY/DIRECTION_A/values.md`, `DIRECTION_C/values.md`, `RECOMMENDATION.md`, and the contrast tests in `Current/COLOUR_IDENTITY/TESTS/` (`directions.py`, `results.txt`).
3. `git log -8` for the S335 to S337 commits. They record Brad's requirements for the home first screen: the five AI tool logos must be visible, the cheat sheets move down, and he rejected earlier first-screen pictures. Find those records and follow them. Do not change the approved first-screen words (D-FIRSTWORDS-336-9d2c).
4. `Website_v8_2_First_Screen_Copy/index.html` (first section only, `v6-hero`), `style.css` (`:root`), `first-screen.css`, `home.css`.

## What to build

Work only in a NEW folder: `01_Brand_System/Review/CE-S338-PALETTETEST-20261029-5e1b/`. Do not edit `Website_v8_2_First_Screen_Copy` or any file in `Current/`.

Three options, each shown on the same home first screen (desktop and 390 px phone):

1. **Kōwhai, pictures matched.** Palette exactly as approved. Recolour copies of the hero pictures into Kōwhai colours only. This tests whether the pictures were the problem.
2. **Bush.** Direction C values, with matching pictures.
3. **One new option.** Brad gave no hint, so use this: warmer and less pastel, no purple, no light-blue page tint, a deep colour for text and bands, one accent used once per view. Name it, give the hex values and the reasons, and state its honest cons. Keep the kit fonts (PP Frama, PP Neue Montreal).

Suggested method: a small override stylesheet per option that swaps the `:root` tokens, plus recoloured copies of the hero SVGs, loaded over the real home page. Then one `compare.html` that shows the three side by side with a short plain note under each. Serve it from a local server so the PP fonts load.

## Checks (run them, quote the output)

- Contrast for every text pair that shows on the first screen, in each option. Use the existing `TESTS/directions.py` method. Minimum 4.5 to 1 for body text.
- The five AI logos stay clearly visible in each option.
- One strong accent moment per view in each option.
- Screenshot each option at desktop width and 390 px, and look at them.
- State what you did not check (for example print, email dark mode, a person reading the page).

## Brad's review

Link `compare.html`. Say what to look for in plain terms: does the page feel like one brand, is the text easy to read, do the pictures belong, does it feel like Clarity Engine. Give one recommendation with its main reason and its downside. Ask one answerable question. State exactly what approval permits (this palette becomes the proposed choice and the redo list is written) and what still waits (recolouring the rest of the site, forms, guides, PDFs, templates and the brand kit).

## Rules that apply

- Brad's rule: never pick colours, fonts or logos silently. These are proposals for his choice. Label status in the background note and filenames, not on the page itself.
- Plain NZ English, no em dashes, no emojis, short bullets. Start every update with Done / Next / Decision needed.
- One task only. If the work shows other fixes, add them as rows in the handover. Do not do them.
- Do not start a different palette task, template work or any publication.
- Follow the close-out in `AGENTS.md`: update the manifest, checkpoint, prompt, `NEXT_SESSION_MANIFEST.md` and `NEXT_SESSION.md`; save under the routine saving policy on a `claude/` branch with the lock; verify the remote commit. The working tree already has many unsaved edits from earlier sessions, so stage explicit paths only.
- If the palette is approved, the next task is the redo plan: the redo list is in the 29 October 2026 estimate (website pictures, user guides, cheat sheet PDFs, then check and sign-off; about 4 to 6 sessions if Kōwhai, about 8 to 12 if a new palette).

## Done means

A review folder with the three options, `compare.html`, screenshots, a contrast table, a short `REVIEW.md` (Done / Next / Decision needed), Brad's question asked, and the close-out finished.
