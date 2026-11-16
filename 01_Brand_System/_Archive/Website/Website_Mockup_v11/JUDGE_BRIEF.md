# v11 judging brief (step 5)

Task CE-WEB-DESIGN-RETHINK, step 5. Brad's rule: every design review uses impeccable's audit, distill, polish and harden.

## Do, in this order

1. Read `DESIGN_BRIEF.md` (the rules) and your design's `README.md`.
2. Load the impeccable skill (Skill tool, skill "impeccable") and run, on your design's `index.html` + `design.css` + `design.js`:
   - **audit**: technical quality (accessibility, performance, responsive, theming).
   - **distill**: strip what isn't needed. Fewer, stronger moves.
   - **polish**: final detail pass (spacing rhythm, alignment, type, states, motion).
   - **harden**: edge cases, long content, no JS, reduced motion, 320 px, 200% zoom (Chromium zoom emulation), keyboard.
3. Contrast: compute (do not eyeball) every text and control pair you touch.
4. 375 px phone: full-page screenshot, read it top to bottom as a phone user. Fix crowding, tiny text (nothing readable under 12 px except decorative previews), tap targets under 44 px, awkward breaks.
5. Nervous-owner read: read the page as the owner of a 12-person building company who is wary of AI. Note in one short list anything confusing, salesy, or that doesn't say what happens first. Fix layout causes; flag copy issues for Brad (do not rewrite copy).
6. Apply fixes in your design folder only. Keep the idea of the design; do not restyle it into something else. Keep every rule in DESIGN_BRIEF.md (gold count, no slop list, copy only from shared/COPY.md).

## Fixes to apply in every design

- Tuned email: Dave's reply now reads "I'm finalising the timber price now". Mark "finalising" with the same mint mark as the other tuned marks, and make the note read: "finalising": NZ spelling. Keep "Dave's own sign-off" as a note on the sign-off (adjust so each note points at one thing).
- Tab order: move the floating `.float-cta` link from straight after the header to just before the `<footer>` in your `index.html`, so keyboard users reach the hero first. Its position on screen does not change (it is fixed).
- The shared `base.css` now has `.site-footer ul { align-content: start; }`; remove your local copy of that rule if you added one.

## Do not

- Edit anything in `shared/` or another design's folder.
- Commit to git.
- Add copy beyond 1 to 4 word labels (list any in your README).

## Report

Add a "Step 5 review" section to your design's README: for each of audit, distill, polish, harden, the findings (one line each) and what you changed; the nervous-owner list; copy issues for Brad; what you could not check. Reply with a 10-line summary.
