# Checkpoint: website v13, Brilliant Noise replica built (CE-WEB-DESIGN-RETHINK)

In plain words: the two pages are rebuilt on Brilliant Noise's measured layout, type scale and colours, with our logo and our words, and Brad's "solid type, fewer words, a graphic per idea" rules on top. Published privately for Brad to edit from.

Date: 4 November 2026. Status: Waiting on Brad. Branch `claude/nice-johnson-m107d1` (fast-forwarded from `claude/exciting-meitner-tafv0g`).

## What was built
- `01_Brand_System/Website_Mockup_v13/`: `index.html`, `business-assessment.html`, `shared/site.css` (all values as tokens), `shared/site.js`, assets copied from v12, `README.md`.
- Preview (private): https://claude.ai/artifact/R366VTz1kWbLCvfHvEJ7E5 (the reviews band shows a "made-up reviews" marker there only).
- No impeccable, no TypeUI. Values from the spec, plus fresh measurements with `bn-measure.js` (screenshots kept in the session scratchpad only).

## Matched (checked side by side at 1440 and 390)
- Grid: 1200px wrap; home hero text at 120px and panel at 784px; home sections at 152px; header 88px with nav ending at 1288px; assessment two columns of 568px; FAQ answers column at about 599px.
- Rhythm: home sections 128px with the 4px blue rule between them; assessment sections 96px (hero 104/112, reviews 88, close 104); phone 72px.
- Components: 52px buttons with 4px corners; outline caps buttons; rounded Subscribe; stats with ink rules and a blue rule on the key figure; soft grey "How it works" band with a 2px blue rule under the H2; black frames with mono captions; acid reviews band; blue close with white form card and black submit; footer with uppercase links right and a grey legal band.
- Word limits: every limited element is tagged `data-max` and counted by script. All pass.
- No sideways scroll at 1440 or 390; no console errors; all seven font weights load.

## Different on purpose (Brad's rules or our content)
- Type: Archivo 700 for H1, H2 and "Let's start." (theirs: Abril Fatface and 600); tracking -0.02em (theirs -0.03em); body 17px in #1A1A1A; leads 20px 500. Abril Fatface is no longer loaded because no heading uses it.
- Five stage cards in five columns at 208px with 24px gaps (theirs: four at 260px with 32px), so the text column stays readable.
- "How it works": the track runs horizontally under both columns, with the email desk beside the heading. Four nodes did not fit legibly inside their 568px left column.
- Phone hero: text first, picker second. Their phone hero puts the video first; our picker is about 600px tall and would push the headline off the first screen.
- Why now icons are white, not blue: blue on black fails contrast for graphics (about 2.2:1).
- FAQ plus marks are visual only; answers stay open as on their page.
- Section heights differ where our content does: the trust row is one line of five tools (their logo wall is 24 logos); home is 3,310px tall against their 3,933px.

## For Brad to decide
1. Swap the fonts to PP Neue Montreal (Bold for headings) and the blue, acid and black to Tidal ink and kōwhai? Each is one token in `shared/site.css`.
2. Is "Business Clarity Assessment" the confirmed product name?
3. Keep the phone hero text-first, or copy their visual-first order?
4. Should the FAQ plus marks open and close (an accordion), or stay as markers?
5. Still open from v12: McKinsey figures at source, the six deliverables, the staff-confidentiality answer, real reviews (launch checklist).
