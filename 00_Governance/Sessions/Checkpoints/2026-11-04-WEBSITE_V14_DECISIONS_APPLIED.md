# Checkpoint: website v14, Brad's decisions applied (CE-WEB-DESIGN-RETHINK)

In plain words: v14 renames the product AI Clarity Check, rewrites the copy to follow Brilliant Noise's shapes, makes the FAQ match theirs, and adds a preview bar so Brad can flip fonts, colours, phone hero order and a word-for-word Brilliant Noise copy draft on the live preview.

Date: 4 November 2026. Status: Waiting on Brad. Branch `claude/vibrant-feynman-h9cd6z`, from `main` (v13 merged).

## Brad's answers and what was done
1. Fonts, "show me both": Type switch, Archivo or PP Neue Montreal. Montreal Bold is browser-thickened Medium because no Bold file is on hand.
2. Colours, "show Tidal ink and kōwhai as a mockup": Colour switch. Kit values from v12 `base.css`. Greys that were hard-coded on black are now tokens so the switch reaches them.
3. Name: AI Clarity Check, everywhere (titles, nav, hero lockup, stage card, note page, footer).
4. Phone hero, "not sure", then "both, show me on a phone": Phone hero switch. Headline first keeps the promise and buttons on the first screen; picker first pushes the headline below it on a 390px phone.
5. FAQ, "same as Brilliant Noise": every answer open, hairline between, plus marks removed (as their page, read 4 Nov 2026).
6. Other edits, "match Brilliant Noise more closely, use their copy with our name": two layers.
   - Ours: copy rewritten to mirror their section shapes and sentence lengths; stage cards take their name, tag and bold-first-sentence pattern; hero buttons, nav and footer links follow theirs.
   - BN copy: `shared/copy-bn.js`, their copy word for word with Brilliant Noise and MakeSense swapped. A yellow warning shows on screen whenever it is on. Not swapped in: their reviewers' names (real people), registration and VAT numbers, and the client-logo heading.

## Checks
- `site-check.js` on the default view: all word limits pass, sideways overflow 0 at 1440 and 390, no console errors, all Archivo and Geist Mono weights load. Every switch combination also has overflow 0.
- Screenshots in the session scratchpad only.

## Published
https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5 (same preview, now v14). Montreal files copied server side from the v12 artifact, never committed.

## For Brad
1. Pick Type, Colour and Phone hero from the bar. Then the losers and the bar get deleted.
2. Edit the copy. The BN copy layer is their writing and must not ship; use it only as a reference.
3. If Montreal wins, supply `PPNeueMontreal-Bold.woff2`.
4. Still open from v13: McKinsey figures at source, the six deliverables, the staff-confidentiality answer, real reviews.
