# Website v16, part 4: back to the reference

Task: CE-WEB-DESIGN-RETHINK, v16 part 4. Written 5 November 2026. This file wins over every earlier v16 prompt where they disagree.

## Brad's words (5 Nov 2026, word for word)

> show me the no-box version on the live site - I said no numbers!!
> No lines between text - its creating confusion and looks freaking messy!
> Pricing page - remove the small text under the image
> footer is very badly laid out!! remove the lines and space things better - its up against the section above it with zero padding! no flow if info down there - fonts sizes are wrong - sort it out.
> Go back to the original reference and apply the same visual design to it. how have we drifted so far?? I did not ask for you to drift away from the reference site????
> See the pricing page - can you see the mashup of styles on the page?? I want this clean and simple. you are repeating informaiton too. the procing should be simple and minimal text. somehow youve managed to make it a long page and mashup the design.
> work - who autorised that page name and the style on that pages matches nothing else on the site - wtf is going on???
> I want a plan to get thi sright - immediately and do not waste any more tokens - this has cost me all my cloud credits and we are not even close to somethign that could launch.

Answers to the three questions (word for word):

> 1 - yes brilliant noise, diagnostic page, remove the lines too
> 2 - How we work - you have called it Work
> 3 - delete the aniumation entirely - its shit
> 4 - remove any references to 'made up busienss' etc.
> Do not deviate from the original refrence site.

## The one rule

**Match the Brilliant Noise reference.** Do not invent anything. No concepts, no labs, no options, no recordings. If the reference doesn't have it, the site doesn't have it. Our words, their visual design.

## Where things are

- Branch `claude/sweet-shannon-g621v3`, draft PR Clarity-EngineAI/Clarity-Engine-SMB-Strategies#197. Work and push there.
- Site: `01_Brand_System/Website_Mockup_v16/` (five pages, `shared/site.css`, `shared/site.js`, `shared/hero.js`).
- Reference: find the Brilliant Noise replica and notes from v14. Start with `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_V14_EDIT_FROM_REPLICA.md` and follow its paths. If no saved copy of the reference exists in the repo, stop and ask Brad for the URL. Do not work from memory.
- History: `12_Business/Marketing/WEBSITE_V16_NOTES.md`. Read Part D only, not the whole file.
- Preview: https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5 (private, version 12).

## The work, in this order

1. **Style sheet from the reference (one page, Brad approves once).** Measure the reference and write `12_Business/Marketing/WEBSITE_V16_STYLE_SHEET.md`. It covers type sizes and weights (H1, H2, H3, body, small, footer), section padding, spacing between elements, buttons, lists, how sections are separated, the footer layout and the page header. Keep the decided brand (Archivo, Geist Mono only where the reference uses a mono, Tidal ink, kōwhai) inside the reference's structure. Send it to Brad as one short message with one reference screenshot. Build nothing until he says yes.
2. **Delete the hero animation entirely.** Remove the figure from `index.html`, delete `shared/hero.js`, remove the `.lw` rules from `shared/site.css` and the `js` class script from `index.html`. The Home hero right side follows the reference. If the reference has an image there and we have none, ask Brad (one question).
3. **Remove, on all five pages:**
   - every numeral used as a label (About "How we work with you" 01 to 04, any left elsewhere)
   - every line between text items (contact list, price rows, value rows, footer, anything else)
   - boxes and panels, wherever the reference has none
   - mono uppercase sub-labels, unless the reference uses that style in the same place
   - every "made up", "made-up business", "made-up examples" or similar caption, and the small caption under the Pricing image
4. **"How we work" naming.** Find everywhere it appears as "Work" (nav, footer, headings, page title) and make it "How we work". Confirm the menu matches the decided menu: How we work, AI Clarity Diagnostic, Pricing, AI Insights, About, Contact.
5. **AI Clarity Diagnostic page.** Restyle it to the style sheet so it matches the other pages (the dark on-ink sections are the main mismatch). Same words unless they repeat.
6. **Pricing, short and simple.** One hero, then the three parts (AI Clarity Diagnostic and Tailored setup, one fixed price / Team training and support, monthly / Bigger AI projects, priced on request), each with one or two lines. One short FAQ if the reference has one, then the close. Cut every repeated fact. Show Brad the new Pricing copy as plain text for a yes before building it. Keep the decided facts: no prices, no durations, quote within two working days, monthly with no minimum term.
7. **Footer.** Rebuild to the reference: proper padding from the section above, no lines, a clear order (sign-up, contact, links, legal), font sizes from the style sheet.
8. **Check and publish once.**
   - `cd 01_Brand_System/Website_Mockup_v16 && python3 -m http.server 8813` (run it as a background command)
   - `node 12_Business/Marketing/site-check.js <scratchpad>/check http://localhost:8813`: word limits pass, overflow 0, no console errors
   - grep the five pages for leftovers: `made up`, `made-up`, `>0[1-9]<`, `lw-`, `hero.js`, `border-top` and `border-bottom` in rules that sit between text items
   - `python3 12_Business/Marketing/site-publish-prep.py 01_Brand_System/Website_Mockup_v16 <scratchpad>/pub "Clarity Engine Website v16"`
   - read the preview with the Artifact tool, then publish `<scratchpad>/pub/page.html` with `root` set to `<scratchpad>/pub`, mapping the other four pages and changed `shared/` files (never `index.html`; delete `shared/hero.js` from the artifact with `null`)
   - send Brad one screenshot per page at 1440 and one at 390 (deviceScaleFactor 2), side by side with the matching reference page where one exists

## Token rules (Brad pays for this; he is out of cloud credits)

- Two check-ins with Brad only: the style sheet (step 1) and the Pricing copy (step 6). Ask both in one message if you can.
- No still frames or recordings before step 8. No subagents. No workflows.
- Read files with targeted `grep` and `sed -n`, not whole files.
- Don't re-check what a tool already confirmed.
- If you're unsure whether something matches the reference, compare it to the reference. Don't ask Brad.

## Copy rules (unchanged)

NZ English, "we" voice, no em dashes, no emojis, headings are statements with a full stop, word limits per `data-max`. Never invent clients, prices, figures or reviews. Don't add words without asking.

## Finish

- Record Brad's answers word for word in `WEBSITE_V16_NOTES.md`, Part D. Commit and push after each step.
- Write a checkpoint in `00_Governance/Sessions/Checkpoints/`.
- End with a 3 to 5 line summary for Brad.

## Also outstanding (not this session)

- Delete the GitHub branch `claude/sweet-shannon-l3-alt` (Brad, by hand; sessions can't delete branches).
- The launch list in `2026-11-05-WEBSITE_V16_HERO_CONCEPTS.md`.

## Status

- 5 Nov 2026: prompt written.
- 6 Nov 2026: done. Checkpoint `00_Governance/Sessions/Checkpoints/2026-11-06-WEBSITE_V16_BACK_TO_REFERENCE_DONE.md`.
