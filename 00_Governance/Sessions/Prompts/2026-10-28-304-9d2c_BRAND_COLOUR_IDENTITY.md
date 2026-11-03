Brand colour identity: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Manifest v4.42. Task CE-S306-COLOURIDENTITY-20261028-9d2c (replaces the second background pass of CE-S304-COLOUR-20261028-9d2c). Status DRAFT until Brad decides. Model: Claude Opus 5.5, reasoning high (use the highest the session allows). Machine: Mac. Skills worth loading: `impeccable`, `design-audit`, `stop-slop`.

## Why this exists (Brad, 28 October 2026)

- He does not like how yellow sits on the grey-brown background (warm white #f9f6f0, sand #eae7e1, the form's warm greys).
- He wants the purple gone. Pale purple #cec8f4 is "typical AI slop design colour".
- He wants a palette that is unmistakably unique and defines the brand, not "a bunch of nice colours".
- He wants to see the colour guidelines laid out as a brand kit would, not a table in a markdown file.
- This is the future look and feel of all Clarity Engine media. He does not want to change colours or fonts again. Put deep work into it.
- The brand has a black logo and a white logo. The palette must work for both, on light and on dark.

## What is fixed and what is open

Fixed, do not reopen: the logo mark itself (never change, redraw or pick another file; use `01_Brand_System/Current/assets/ce-logomark-black.svg`, `.png` and `ce-logomark-white.png`); the fonts (`01_Brand_System/Current/FONT_DECISION.md`: PP Frama Regular headings, PP Neue Montreal Regular, Medium, Italic, Arial fallback; working copy `01_Brand_System/Current/fonts/`, read it in place, never copy elsewhere, never commit it).

Open, and Brad invites a fresh look: every colour. Yellow #ffd64e, charcoal #1c1b1f and the guide's palette are the starting evidence, not a limit. If the evidence says yellow itself should change, say so. Purple goes. Mint is not protected either.

Earlier evidence to read first: `01_Brand_System/Current/BS1-draft-2/BRAND_SYSTEM.md` (section 1, 6, 7), `01_Brand_System/Current/COLOUR_REVIEW/` (ANALYSIS.md, PALETTE_RECOMMENDED.md, results.txt, scripts, COMPARISON_SHEET.html), `01_Brand_System/Current/CONFLICTS.md`, `Approved_Library/Web_and_Print_Style_Guide_v1.0/GUIDE_TEXT.md` page 2, and the mark itself (look at it: a radiating sunburst around a solid centre, with a single separate dot). Do not treat the earlier recommendation as settled: Brad has reopened it.

## The work (do it properly, in this order)

1. Brand meaning first. What is Clarity Engine? Owner-run small businesses in Auckland and New Zealand who know little about AI; the service makes AI clear, calm and useful; the logo reads as light, an eye, an engine, attention. Write the brand's colour idea in plain words: what the colours should say, what they must never say. Name what to avoid: the AI cliche set (purple and indigo gradients, neon on black, cold tech blue, glow, glass), the generic "warm neutral plus pastel" startup look, and anything that reads as a bank, a clinic or a children's brand. Cite what you actually checked; do not invent market claims. Look at how comparable service brands and respected identity systems build colour (restraint, one signature, proportion) using web research where useful, and say what you could not verify.
2. Source of uniqueness. A palette that defines a brand has one signature colour or colour relationship that is ownable, plus rules of proportion and pairing that make it recognisable at a glance in a thumbnail, in greyscale and in a lone logo. Find it from the brand's own meaning and from New Zealand and Auckland context where honest (light, sea, volcanic stone, harbour, native plants), not from trend. Show the reasoning, not just the swatches.
3. Three genuinely different directions, each fully built, not three variations of one idea. For each: a name, the idea in two sentences, the full palette (core, supporting, neutrals, functional: focus, error, success, warning, link, selected, disabled), exact values with OKLCH figures and the rule that produced them, the proportion guide, and the black-logo and white-logo behaviour on every background. Keep the total colour count small and justified (under about 12 including functional). No gradients, glows or shadows.
4. Test every direction by script, not by eye alone: contrast for every text and background pair (text 4.5, large text and graphics 3), colour-blind simulation (protan, deutan, tritan), greyscale, how yellow or any signature colour sits against each neutral (edge contrast and perceived mud), dark backgrounds, low-quality screens and projectors, and what the black and white logo look like on every surface. State where a pairing fails and what the rule is.
5. A brand kit colour chapter for each direction, built the way a professional identity guideline presents colour: a statement of the colour idea; the signature colour large; the palette with names, roles and values (HEX, RGB, HSL, OKLCH; print values only if you can justify them and say they are not a calibrated recipe); proportion bars; approved pairings and forbidden pairings shown visually; the logo on each approved background, black and white; tints and states by rule; accessibility results; do and do not examples. One HTML page per direction, shown in the PP fonts (read from `Current/fonts-local` or `Current/fonts` through a local server), at desktop and 375 px, plus one side-by-side comparison page. Use real Clarity Engine samples: website header and hero, a document header with a panel, a form screen with notice, error and primary button, an email, a social post tile.
6. Recommend one outcome. Say plainly what is strongest, the honest cons, which direction is the runner-up and why it lost. If you think the current palette should be kept, say so only if the tests and the brand argument support it. Ask Brad one answerable question.
7. After Brad picks: write the chosen direction into a proposed `BS1-draft-3` colour sections (do not change BS1-draft-2), a `COLOUR_DECISION.md` ready for his lock, and update `CONFLICTS.md` conflicts 1, 2, 3 and 7. Do not apply the pointer changes until he accepts the whole specification.

## Output

`01_Brand_System/Current/COLOUR_IDENTITY/`: `STRATEGY.md` (steps 1 and 2), `DIRECTION_A/`, `DIRECTION_B/`, `DIRECTION_C/` (each with its kit page and values file), `COMPARE.html`, `TESTS/` (scripts and results), `RECOMMENDATION.md`. Record: `00_Governance/Reviews/CE-S306-COLOURIDENTITY-20261028-9d2c/REVIEW.md` with what was checked and what was not (real print, email dark mode, a person reading the sheet, screen reader). The earlier `COLOUR_REVIEW/` folder stays as history; the "BACKGROUND_OPTIONS" second pass is folded into this task.

## Not allowed

Changing the logo or fonts, editing the website or the form, building templates, applying pointer changes, publishing, committing fonts. Subagents or parallel agents only if Brad authorises it in chat. Do not claim anything is approved: Brad decides once at the end.

## Close-out and style

Brad is a non-technical client: begin the final report with Done, Next, Decision needed; plain NZ English, short bullets, no em dashes, no emojis. Link every file. Follow AGENTS.md close-out (checkpoint, prompt, manifest, NEXT_SESSION). Brad wants this squared away so the form design (`00_Governance/Sessions/Prompts/2026-10-28-303-f1a3_APPLY_STYLE_GUIDE_TO_FORM.md`, task CE-S305-FORMSTYLE-20261028-4e7a) can start straight after he confirms; say so in the next prompt.

## Still open from earlier

Pangram order number, plan name and licence terms from Brad before any PP file ships. Pointer files (`AGENTS.md`, `CURRENT_DESIGN_GUIDE.md`, `DESIGN_GUIDE_HISTORY.md`, the website copy, the old kit) are untracked in git; confirm the backup before saving. Save lock unreadable earlier; hold git saves unless it can be read.

Next action: Claude does the brand colour identity work. Approval gate: Brad picks a direction or names changes.
Recommended next-session model: Claude Opus 5.5. Reasoning level: high. Reason: the colour identity every later output depends on.
