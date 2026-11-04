# v11 build brief (Design A, B and C)

Task CE-WEB-DESIGN-RETHINK, step 3. 4 November 2026. Read this whole file before building.

## The bar

Lively, vibrant, professional, trustworthy. It should look like a high-end studio built it for a person-led NZ service, not like a template or an AI product launch. A nervous owner of a building company with 12 staff must understand what happens, in what order, and that a real person does it.

## Read first (in this order)

1. `shared/COPY.md`: every word on the page. Use it exactly. Do not write new reader-facing copy. If a layout truly needs a short label not in the deck, keep it to 1 to 4 plain words and list it in your README.
2. `shared/SNIPPETS.html`: head, header, floating button and footer markup. Copy as is.
3. `shared/base.css` and `shared/base.js`: tokens, type, buttons, header, floating button, rating chips, footer. Link them; add your own `design.css` and `design.js` beside your `index.html`. Do not edit shared files. If you need something shared changed, say so in your README.
4. `../Website_Mockup_v11_TypeUI_Exploration/TYPEUI_EXPLORATION.md`, section "Kept for v11" (use the patterns where they fit).
5. `../Website_Mockup_v11_TypeUI_Exploration/FUNDAMENTALS_CHECKLIST.md` (build to it).
6. `../../12_Business/Marketing/WEBSITE_STRATEGY_V2.md` sections 5 to 8 and 13 (context, anti-slop list).

## Page order (all three)

1. Header (snippet) and floating "Book a free chat" (snippet).
2. Screen 1: H1, sub line, the design's hero object, "Which AI does your team use?" with five logos (`shared/assets/logos/`).
3. Screen 2: the question.
4. The difference: two emails (Design A has this in the hero instead, so A skips the separate section and goes straight on).
5. The full-width people picture `shared/assets/people-together.webp` (1660 x 948), edge to edge or nearly, alt text: "Three people working through a document together at a meeting table". Keep faces in the middle band.
6. How we work: "First safe. Then useful." and the five stages. `id="how"`.
7. What happens first: the ruled timeline (TypeUI kept pattern 1). Never numbered circles.
8. A building company, from enquiry to paid invoice: the rated workflow, steps open on tap/click and keyboard (button + `aria-expanded`), detail as a ruled band (kept pattern 4). Rating chips from base.css (`.rate .rate-good` etc.), always with the word.
9. What you get: six documents (Design B has the fan in the hero, so B shows them here as a readable list or a second, different view).
10. Fitted to your business. Careful with your clients.
11. What people say: three honest placeholder slots from the deck. No stars, no invented names.
12. Where do you stand with AI? quiz invite. `id="quiz"`.
13. You work with Brad: `shared/assets/brad-friis.webp` (945 x 1181), crop 4:5, face in the middle 70%. `id="brad"`.
14. Questions people ask: answers visible, not an accordion (kept pattern 7), h3 questions, close with a ruled bar and an "Ask Brad" link.
15. Close: approved words. `id="close"` (base.js hides the floating button here).
16. Footer (snippet).

## Header versions (Brad asked for both)

Build header version 1 as the page. Add a tiny script so that when the URL hash is `#header-2`, the H1 and screen 2 heading swap as written in COPY.md "Header version 2", including the sub lines. No visible switch on the page; the comparison page links to both.

## Rules (all three)

- One kōwhai gold moment per view: count gold buttons, bands and panels in every screen at 1440 and 375. The floating button is ink on purpose.
- 4 px corners. No shadows except on documents and paper objects. No gradients (the half-filled rating dot is fine), no glass, no glow, no gradient text.
- No badge pills above headings, no tiny numbered section labels, no icon tiles, no identical three-card grids, no numbered stage strip, no logo marquee, no stock illustration, no sparkles, no blinking cursor, no bouncy motion.
- Guide colours keep one meaning each: mint = Good fit, yellow #ffd64e = Fit with checks, lilac = Keep it human, grey #ebe9ef = Use your software. In the two emails, yellow highlighter marks the untuned problems; mint marks what the tuned setup got right. Text is always dark on these fills.
- No "sample", "mockup", "draft" or "placeholder" words visible to readers.
- Motion: one considered moment per section at most. Hover 100 to 150 ms, state changes 100 to 250 ms, ease-out. Everything readable at rest, nothing waits at opacity 0 for a scroll observer. Respect reduced motion.
- Accessibility: landmarks, one H1, logical headings, visible focus (Tide on light, Kōwhai on ink), 44 px targets, keyboard for every control, alt text, contrast 4.5:1 for text (compute it, do not eyeball).
- Layout: content max 1280 px, generous section padding (base `.section`), measure 45 to 75 characters. Works at 1440, 1024, 768, 375 and 320 px with no sideways scroll.
- Plain HTML, CSS and vanilla JS. No frameworks, no build step, no external scripts.
- Links: menu items go to in-page ids or `#`. Booking links keep `data-booking`.

## The three directions

### Design A: "Marked up" (the two emails lead)

The first screen is a desk with two printed replies. Left: H1, sub, tool picker. Right (8/4 split, kept pattern 2): the untuned email and the tuned email as two paper sheets, the untuned one marked up like a proof, with yellow highlighter over each problem and a short margin note on a thin leader line ("American spelling", "says nothing", "a promise nobody made", "nobody signed it"). A selected-row control (kept pattern 3, "Untuned AI" / "Their setup") swaps which sheet is on top. On the tuned sheet the notes switch to mint. The highlighter strokes draw in once on load (300 to 400 ms, then still).
The rest of the page keeps the editorial "marked-up document" idea quietly: margin notes beside section text, ruled lines, generous white Chalk. Colour comes from the highlighter and the rating chips, plus one Tidal ink band (How we work or Close). Gold: the closing button, and at most one other gold moment in a separate view.

### Design B: "What you get" (the documents lead)

The first screen sits on a full-bleed Tidal ink band (inside a thin Chalk frame, 4 px corners). Headline and sub in white on the left; on the right the six documents fanned like pages on a table: setup plan, AI policy (staff agreement), staff guide, skills check, workflow map, roadmap. Build each as a real HTML page preview (title, a few lines, the guide's lilac, mint and yellow label bands, a tick box or two) so the colour comes from the documents, as it does in the real guides. Click or Enter on a document brings it to the front with a readable first page (state change 200 to 250 ms). Under the fan, the tool picker in white.
The rest of the page alternates Chalk and Mist, with the documents recurring as proof: the timeline shows which document each step produces; the walkthrough's step detail looks like a page of the workflow map. Gold: one gold button per view, never on the ink hero beside the fan (use the ink-safe outline button there, or none).

### Design C: "A builder's day" (the method leads)

The first screen is a builder's day as a stack of real-looking fragments on a Mist surface: a 7.12 am enquiry email, a voice memo from site, a scrawled measurement note, a quote letter half-written at 9.05 pm, an invoice reminder. A two-position control ("Their day" / "Mapped with us") rearranges the same fragments into one clear row of rated steps, each with its rating chip (Good fit, Fit with checks, Keep it human, Use your software). The change is one orchestrated motion, 400 to 600 ms, ease-out, instant under reduced motion; both states are readable without JavaScript (show the mapped row below the pile when JS is off).
The rest of the page is bright and confident: Foam and Mist bands, the rating colours used boldly but only with their meanings, large PP Frama headings. The walkthrough section opens straight from the hero's mapped row. Watch the cliché risk: no tangled-to-straight line art, no sparkles; the fragments must look like real work (times, names, measurements in metric, NZ spelling).

## Deliverables per design

- `index.html`, `design.css`, `design.js` in your folder.
- `README.md` (NZ English, no em dashes): the idea in plain words; where each kept TypeUI pattern went; any label you added; gold count per view at 1440 and 375; contrast ratios you computed for each new colour pair; what you could not check; anything you need changed in shared files.
- Screenshots for your own check only (do not save them in the repo).

## Checks before you finish

Use Playwright (`require('playwright')`, `chromium.launch()`), pages opened by `file://` path:
1. No sideways scroll at 1440, 1024, 768, 375, 320.
2. Screenshot 1440 and 375 full page and look at them. Fix anything clipped, overlapping, crowded or sparse.
3. Keyboard: tab through, operate every control with Enter, Space and arrows where relevant.
4. `#header-2` swaps the headings.
5. Grep your files for em dashes, "sample", "mockup", "draft", "placeholder" in visible text.
