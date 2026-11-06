Logo, wordmark and brand kit: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Task CE-S307-LOGOKIT-20261028-9d2c. Status NOT STARTED, approval pending at each gate. Model: Claude Opus 5.5, reasoning high (highest the session allows). Machine: Mac. Skills worth loading: `impeccable`, `design-audit`, `stop-slop`, `foundation-audit`. Plain NZ English, no em dashes, no emojis. Brad is a non-technical client: open the final report with Done, Next, Decision needed, and ask one answerable question.

## Why this exists (Brad, 28 October 2026)

- Brad approved Direction A, Kōwhai, as the colour identity in chat (it is not yet written up or locked; that is a separate small job: `00_Governance/Sessions/Prompts/2026-10-28-306-9d2c_COLOUR_DECISION_WRITEUP.md`). Treat Kōwhai as the working colour. Do not start the colour write-up here.
- The logo often looks grainy and pixelated across the project. He has supplied SVG files and it still looks poor. He wants the cause found and fixed once and for all, and strict written rules for how the logo can and cannot be used, so every future piece of media follows them.
- He has never defined the font used beside the mark. He does not know what it is today. That is crucial work.
- He wants a professional branding agency standard result, handled with a fine-tooth comb, for the ongoing use of the Clarity Engine brand.
- No Inter and no other overused or generic AI-looking font may be proposed. He wants alternatives Clarity Engine can own, clean and minimal like the current look.

## Two failures Brad spotted in Claude's own colour pages (treat as evidence)

Pages: `01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/kit.html` and the other two, built by `COLOUR_IDENTITY/TESTS/build_kits.py`.
1. In the document sample the name "Clarity Engine" sits above or beside the mark inconsistently, and it is bold. The page asked for bold with `<b>`, but only Regular (400) and Medium (500) of PP Neue Montreal are loaded, so the browser faked a bold. Faked bold is heavy and blurry. Find the exact code.
2. In the website sample the name is lighter and sits correctly beside the mark, but the mark itself is blurry.
Do not assume the cause. Find it. Likely suspects to test, not conclusions:
- The black mark PNG is 1987 x 2048 and is shrunk to 28 to 64 px by the browser, which blurs thin rays. The white mark PNG is only 913 x 941.
- `assets/ce-logomark-black.svg` has no `viewBox` (checked: 0 matches; it has `width="913" height="941"` only). Scaled by CSS it may be resampled or clipped. The favicon SVG has one.
- The SVG looks like an automatic trace (hundreds of small curve segments, slightly wobbly edges). It may never be truly crisp at small sizes, and the rays are thin.
- There is no SVG of the white mark at all, only a PNG.
- Image width and height attributes missing or wrong, odd pixel positions, no 2x or 3x versions for phone screens, CSS filters, screenshot scaling, or a transparent PNG edge fringe.
Measure each one. Show a before and after picture for every cause found.

## What is fixed and what is open

Fixed: the mark's design. Never redraw, recolour or simplify it. The PP fonts for headings (PP Frama Regular) and reading text (PP Neue Montreal) are locked (`01_Brand_System/Current/FONT_DECISION.md`). Working copy `01_Brand_System/Current/fonts/` is read in place only, never copied, never committed (it is not git-ignored, so never `git add` it). Pangram order number, plan and licence terms are still unknown: any PP file used as part of a logo needs a licence check first.
Open: the wordmark (the name beside the mark), the lockup, every logo file format, every usage rule.
If the SVG is a poor trace: do not silently replace it. Report the evidence and offer Brad a choice between asking for the original vector source, or approving a faithful clean re-vectorisation checked by overlay against the current mark.

## Read first

`01_Brand_System/Current/assets/` (all files; look at the mark), `01_Brand_System/Current/ASSET_REGISTER.md`, `01_Brand_System/Current/CONFLICTS.md` conflict 5 (no approved wordmark or lockup file exists; the website types the name in its own font), `01_Brand_System/Current/BS1-draft-2/BRAND_SYSTEM.md` section 3 (logo), `01_Brand_System/Current/FONT_DECISION.md`, `01_Brand_System/Current/COLOUR_IDENTITY/RECOMMENDATION.md` and `DIRECTION_A/values.md`. For where the name is typed today: `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/index.html` (footer `a.brand`), its stylesheet, the discovery form and the old kit `01_Brand_System/Brand_Kit_v3/`. Several files named lockup in old folders belong to the wrong brand: do not use them.

## The work, in stages, with a Brad gate after each

**Stage 1. Audit and root cause (report to Brad, wait).**
- Inventory every logo file and every place the mark and name appear (website, form, documents, old kit, the new colour pages). For each: format, true pixel size, displayed size, whether it is crisp.
- Run a script to render the mark at 16, 24, 32, 48, 64, 96, 128 px at 1x, 2x and 3x, from the SVG and from each PNG, and measure sharpness. Show the results as one sheet.
- Identify exactly which font draws "Clarity Engine" in each place today (read the CSS, do not guess) and its real weight. Report in plain words.
- List the defects, ranked, with the fix for each.

**Stage 2. Wordmark and lockup options (Brad picks).**
- Propose three to four genuinely different wordmark directions, each shown beside the real mark at several sizes, in black and white and on Kōwhai gold and Tidal ink. Keep the clean minimal feel. Name each option's idea in two sentences.
- No Inter, Roboto, Open Sans, Montserrat, Poppins or other overused faces. Look first at what Brad already owns in the Pangram pack at `01_Brand_System/Current/fonts-local/` (families seen there include Acma, Agrandir, Casa, Charlevoix, Cirka, Gatwick, Gosha Sans, Grafier, Hatton, Kyoto, Migra, Model, Monument, Mori, Neue Machina, Object Sans, Pier Sans, Radio Grotesk, Right Grotesk, Supply, Telegraf, Woodland; read each folder, do not rely on this list). Also consider a lightly customised, outlined wordmark (a few modified letterforms, for example the two Cs or the y) so it becomes ownable, rather than a font typed in. Say what the licence needs for each option and what you could not verify.
- Check each option against the mark: ray thickness, optical weight match, x-height against the mark, spacing, and how it looks at 16 to 24 px.
- Recommend one, with honest cons. Brad picks.

**Stage 3. Files and rules (Brad approves).**
- Produce the master logo files from the approved choice: SVG with a correct `viewBox`, text converted to outlines, black, white and one-colour versions for mark alone and for the lockup, plus PNG at 1x, 2x and 3x for each size band, plus a favicon set. All checked by script for crispness and for clipping.
- Write `LOGO_RULES.md` and a visual logo chapter. It must be strict and specific: the one approved lockup (name to the right of the mark, never above unless a stacked version is deliberately approved), clear space, minimum sizes for screen and print, which logo goes on which Kōwhai-palette background (the colour tests already show which grounds the black and white mark pass on), never recolour, stretch, rotate, outline, shadow, glow, crop, rearrange, put on busy images or on the Rule colour, and how the name is typeset (weight, case, tracking, never a faked bold). Include a visual do and do not page with real examples, including the two failures above.
- Write a short HTML and email implementation standard: how to place the SVG (width and height set, `viewBox`, inline or `<img>`), when to use PNG, the 2x rule, no CSS filters on the mark.

**Stage 4. Brand kit assembly (Brad reviews).**
- Assemble a professional agency-style brand kit as one linked HTML kit: cover, brand idea and voice summary, logo chapter, colour chapter (Kōwhai, using the approved direction from `COLOUR_IDENTITY/`), type chapter (the locked PP fonts and the wordmark), layout and spacing, buttons and states, and an applications page (website header, document header, form, email, social tile) built with the corrected lockup. Plain, high end, no decorative gradients, glows or shadows.
- Rebuild the three old colour kit pages and `COMPARE.html` only if Brad asks, using the corrected lockup.

## Not allowed

Redrawing or changing the mark; editing the website, the form or any pointer file (`AGENTS.md`, `CURRENT_DESIGN_GUIDE.md`, `DESIGN_GUIDE_HISTORY.md`); committing fonts; claiming anything is approved; subagents unless Brad authorises in chat. Proposed new standards that future sessions must follow are written as a proposal for Brad to accept and then pointed to from `AGENTS.md` in a separate approved step.

## Outputs

`01_Brand_System/Current/LOGO_BRAND_KIT/` with `AUDIT/`, `WORDMARK_OPTIONS/`, `MASTER_FILES/`, `LOGO_RULES.md`, `KIT/`, `TESTS/` (scripts and results). Review record `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/REVIEW.md`: what was checked and what was not (real print, a real phone screen, screen reader, a person reading it, font licence).

## Close-out

Follow AGENTS.md close-out: checkpoint, prompt, manifest, NEXT_SESSION. One stage per sitting is fine: finish a stage, hand off with the next stage as the exact next task. Token ceiling 300k, warning at 200k.

Approval gate: Brad accepts each stage. Recommended next-session model: Claude Opus 5.5. Reasoning level: high. Reason: design judgement, font choice and a logo system every later output depends on.
