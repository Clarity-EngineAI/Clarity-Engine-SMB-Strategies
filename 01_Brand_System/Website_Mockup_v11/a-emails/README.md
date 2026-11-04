# Design A: "Marked up"

Task CE-WEB-DESIGN-RETHINK, step 3. Built 4 November 2026. Files: `index.html`, `design.css`, `design.js` (links `../shared/base.css` and `../shared/base.js`).

## The idea in plain words

The first screen is a desk with two printed replies to the same customer. The untuned reply is marked up like a proof: yellow highlighter over each problem, and a short note in the margin on a thin leader line. Pick "Their setup" and the tuned reply comes to the top, with its notes in mint. The rest of the page reads like the same edited document, kept quiet: ruled lines, italic margin notes beside section text, plenty of white Chalk. Colour comes from the highlighter, the rating chips, the people picture and one Tidal ink band (How we work).

How the desk works:
- Wide screens: notes sit in the margin beside the line they mark. A dotted run goes from the end of the highlight to the text edge, then a solid leader to the note. design.js places them and stops them overlapping. The tuned reply's last note ("Nothing promised that Dave hasn't agreed to") covers the whole reply, so it sits last in the margin with no leader.
- Phones (and with no JavaScript): each note shows inline, right after the words it marks, as a small tag in the same colour.
- No JavaScript: both replies show one after the other and the tabs are hidden.
- The yellow strokes draw in once on load (360 ms each, staggered 160 ms, then still). The text is readable the whole time. They do not move under reduced motion.

## Where each kept TypeUI pattern went

1. Ruled timeline: What happens first. Closed band (ink rule above and below), a 144 px "when" column, the label and paragraph on one baseline, stacked on phones.
2. 8/4 hero split: text in 4 columns, desk in 8. From 1200 px up the desk bleeds to the right page edge only. Below 1200 px it stacks under the text instead of hiding.
3. Selected row swaps the panel: the desk ("Untuned AI" / "Their setup") and What you get (six documents, each opening its first page). Selected row: white fill plus a 2 px ink left rule and medium weight. Arrow keys, Home and End move between rows. The desk rows sit in a vertical list when the desk is 880 px or wider, and in one row above the paper when it is narrower.
4. Step detail as a ruled band with a split: walkthrough. Steps are buttons with `aria-expanded`. In and Out sit on the left, and Who checks, Stays private and If it's wrong on the right, with a vertical rule between them. On phones the vertical rule becomes a horizontal ink rule. Rating chips always carry the word. The first step is open at rest.
5. Editorial intro: What you get has its heading and lead above the list and paper.
7. FAQ: answers always visible, single column, h3 questions, closed by a ruled bar with contact details on the left and "Ask Brad" on the right.
8. Button then text link: Close ("Book a free 15-min chat" then "Or start with a free cheat sheet").
6, 9, 10, 11, 12: not used. Pattern 6 needs words not in the deck. The quiz has no sign-up field. The header, dropdown and footer come from the shared snippet.

## Labels I added (not in COPY.md)

- "Ask Brad" (FAQ bar button, named in the brief).
- "Which reply" (`aria-label` on the desk tab list, screen readers only).
- On the walkthrough and document pages I reused words that are already in the deck (Step, Who, Rating, stage 2's "Privacy settings / Business instructions / Your voice", "Office / Builder / Owner", the step names). No new reader-facing sentences.
- Brad's photo alt text: "Brad Friis, smiling, in a brown jacket and white shirt".

## Gold count per view

Each view was measured at 1440 x 900 and 375 x 812 by scrolling in 100 px steps and counting `.btn-gold` on screen.

| View | 1440 | 375 |
|---|---|---|
| Hero (desk) | 0 | 0 |
| The question, people picture | 0 | 0 |
| How we work (ink band) | 0 | 0 |
| What happens first ("Book a free chat") | 1 | 1 |
| Walkthrough, What you get, Fitted, What people say | 0 | 0 |
| Quiz (ink button), Brad, FAQ (outline button) | 0 | 0 |
| Close ("Book a free 15-min chat") | 1 | 1 |
| Highest count in any one view | 1 | 1 |

The floating button stays ink. Yellow #ffd64e is used only for the highlighter, the untuned notes and the "Fit with checks" chip. It is not kōwhai.

## Contrast (computed, WCAG relative luminance)

| Pair | Ratio |
|---|---|
| Ink #051C1F on Mist #EBF1F4 (desk, document stage) | 15.45:1 |
| Slate #445D60 on Mist (desk set-up line, tabs) | 6.18:1 |
| Slate on White (paper labels, document lines) | 7.05:1 |
| Slate on Chalk (margin notes, captions) | 6.74:1 |
| Ink on yellow #ffd64e (highlights, untuned notes) | 12.56:1 |
| Ink on mint #c5e5cb (highlights, tuned notes) | 12.95:1 |
| Ink on lilac #cec8f4 / grey #ebe9ef (chips) | 11.06:1 / 14.62:1 |
| White on Ink (How we work headings) | 17.61:1 |
| #E6ECEE on Ink (How we work body) | 14.76:1 |
| Rule #D0D9DD on Ink (stage names, margin note) | 12.29:1 |
| Tide #005860 on Chalk (links) | 7.83:1 |
| Ink on Kōwhai (gold buttons) | 10.29:1 |
| Focus: Tide on White / Mist, Kōwhai on Ink | 8.19:1 / 7.18:1 / 10.29:1 |
| Slate leader lines on White (non-text) | 7.05:1 |

## Checks run (Playwright, file://, real PP fonts loaded)

- No sideways scroll at 1440, 1024, 768, 375 and 320.
- Full-page screenshots at 1440 and 375 looked over. Line breaks were checked with PP Frama and PP Neue Montreal (the fonts were confirmed loaded). Screenshots were kept out of the repo.
- Keyboard: Tab order follows the page. Desk tabs answer ArrowDown, Home and End. Walkthrough steps open on Enter and close on Space. Document tabs answer the arrow keys. Tool buttons toggle on Space (`aria-pressed`).
- `#header-2` swaps the H1, the sub line, the screen 2 heading and its line. Changing the hash swaps them back. There is exactly one H1.
- No em dashes in any file. "sample", "mockup", "draft" and "placeholder" do not appear in visible text. The only match is the verb "drafts", which comes from the deck.

## What I could not check

- Real devices, Safari and Firefox. Only Chromium was tested. The desk layout relies on container queries and `inert`, which current browsers support.
- Screen readers. Only the roles and labels in the markup were checked.
- Text at 200% zoom, a colour-blindness simulator and the text-spacing override (SC 1.4.12).
- The draw-in timing as a person sees it. It was only confirmed in a mid-stroke screenshot.

## Notes and requests for shared files

- `base.css`: `.site-footer ul` is a grid that stretches its rows, so the shorter "More" column spreads out. I fixed it locally with `.site-footer ul { align-content: start; }` in design.css. Suggest moving that rule into base.css.
- The highlighter fill uses a single-colour `linear-gradient` so the stroke can draw across line breaks. It looks flat, not like a gradient. Flagging it because the rules ban gradients.
- `COPY.md`: the tuned email has no word that shows NZ spelling, so the note "NZ spelling and Dave's own sign-off" points at the sign-off only. Brad may want a word such as "organise" in the reply, or the note changed to "Dave's own sign-off".
