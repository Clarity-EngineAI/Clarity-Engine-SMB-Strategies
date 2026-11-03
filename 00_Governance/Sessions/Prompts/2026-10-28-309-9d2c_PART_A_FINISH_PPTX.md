Brand kit Part A finish, PowerPoint file: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part A, last pieces. Manifest v4.49. Model: Claude Sonnet 5.5, reasoning high, Mac. Plain NZ English, no em dashes, no emojis. Open every report with Done, Next, Decision needed.

## Objective

Finish Part A so Brad can review it whole:
1. Build `LOGO_BRAND_KIT/TEMPLATES/clarity-engine-slides.pptx` from the nine layouts in `KIT/examples/slides.html` (copy its "Copy this" list exactly). Use the pptx skill, structured deck: Arial, theme colours from `COLOUR_IDENTITY/DIRECTION_A/values.md`, one layout per slide type, the lockup as the 3x PNG on the layout, the white background mark at 92% transparency on the title and closing layouts (LOGO_RULES.md section 11). Validate, render every slide to an image and look at each one. PowerPoint is installed on the Mac: open it there too.
2. Look by eye at 375 and 1200 px at the pages not yet seen: letter, flyer, signature, newsletter, business card, video background, cheat sheet, form, colour in use, 08-examples. Fix what is wrong, rerun the wrap tool and both checks.
3. Update `KIT/README.md` and the review record.
4. Design critique, once, before Brad reviews (Brad's decision, 28 October 2026, relayed by the "Brand kit version 2" session): run the impeccable critique as its own session on Sonnet, pointed at `LOGO_BRAND_KIT/KIT/examples/`. Tell it the logo, fonts, colours, Title case and the never-bold rule are approved and locked, so it judges only layout, spacing, hierarchy, generic look, and whether each example can be copied straight into a real job. It reports findings only and changes nothing. Do not run it alongside the build. Brad then picks which fixes to make.
5. Hand Part A to Brad for review, with the critique findings.

## Gate before step 1

Installing pptxgenjs (or python-pptx) needs Brad's yes. Check chat for his answer. If yes: install it in the scratchpad or a local folder, never globally, and record what was installed. If no: build the deck by writing the XML directly, or stop and say so.

## Sources

`00_Governance/Sessions/Checkpoints/2026-10-28-309-9d2c_PART_A_BUILT.md` first, then `KIT/README.md`, `KIT/examples/slides.html`, `LOGO_RULES.md` section 11, `SENTENCE_WRAP_RULE.md`, `FONT_DECISION.md`, the earlier prompt `2026-10-28-308-9d2c_BRAND_KIT_V2.md` (Parts A and B in full).

## Carried decisions and reminders from Brad (28 October 2026)

- Session budget up to 400k tokens if quality holds.
- Icons (Part B1): think carefully about what each icon says and where it is used. Each icon gets a register line: meaning, where to use, where never to use, colour on each background (Tidal ink or Tide on light, Chalk on dark, never Kōwhai on white). B1 may run while Part A waits for review.
- Images (Part B2): when Part A is approved, write a full strategy for building a library of images with ChatGPT (style guide, ready-to-paste prompts, inbox and register, checks, OpenAI terms quoted with date).
- The email signature draft holds a phone number, email and website that nobody has confirmed. Ask Brad to confirm before they are used anywhere else; until then other examples use `{{clarity.email}}` style fields.

## Limits

Same as the Stage 5 prompt: never redraw or recolour the mark; never edit the website, the form, AGENTS.md, CURRENT_DESIGN_GUIDE.md or DESIGN_GUIDE_HISTORY.md; never git add `01_Brand_System/Current/fonts/` or `fonts-local/`; no subagents unless Brad says so; port 18309. PP fonts never go in a .pptx, PDF or email.

## Checks

`TESTS/kit_check.html` and `TESTS/wrap_check.html` (commands in the files): quote the result lines. The .pptx validated, rendered and each slide looked at. List what was not checked: real phone, Safari, print, Outlook, Gmail, Apple Mail, PowerPoint on Windows, screen reader, a person reading it.

## Approval gate

The critique (step 4) runs first, then Brad reviews Part A whole and picks critique fixes. Part B images wait for that approval.

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: high. Reason: building and checking one PowerPoint file from finished designs, plus a careful look at ten pages.
