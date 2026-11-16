# Design C: "A builder's day"

Task CE-WEB-DESIGN-RETHINK, step 3. Built 4 November 2026 to `../DESIGN_BRIEF.md`.

Files: `index.html`, `design.css`, `design.js`. Links `../shared/base.css` and `../shared/base.js`. Header, floating button and footer are copied from `../shared/SNIPPETS.html`.

## The idea in plain words

The method leads. The first screen shows a builder's ordinary day as a pile of real papers on a Mist desk: a 7.12 am enquiry email, a pencil sketch from the site, a voice memo from Mike, a quote letter left half-written at 9.05 pm, and a payment reminder. One switch, "Their day" / "Mapped with us", moves the same papers into one row. Each paper sits on a rule above its step name, who does it, and its rating chip. It is one movement (520 ms, ease-out) with no lines, sparkles or untangling. Under reduced motion it is instant.

Each step name in that row links to the matching step in the walkthrough further down. The link opens that step, scrolls to it and moves focus to it, so the walkthrough opens straight from the hero.

The rest of the page is bright and plain. Foam and Mist bands alternate with Chalk. Headings are large PP Frama. The four rating colours are used boldly but only for their meaning: as chips, as a vertical colour bar on every walkthrough step, and as the highlighter on the two emails (yellow for problems, mint for what the setup got right).

Without JavaScript the pile shows with the mapped row (step names and chips) under it, and the switch is hidden. All walkthrough details are open, and every document page shows.

`#header-2` swaps the H1 and sub, and the screen 2 heading and line, to "Header version 2" in COPY.md. With JavaScript on, the swap also happens on `hashchange`.

## Where each kept TypeUI pattern went

1. **Ruled timeline band:** What happens first. There is a fixed 176 px when-column (Free chat, Week one, Week two, Then), with heavy rules top and bottom and thin rules between. No numbers or circles. On phones the label sits above the text.
2. **Split hero with outward-only growth:** the hero is text 5/12 and the desk 7/12 (8/4 left the H1 too narrow with PP Frama). The desk bleeds to the right page edge and never covers the headline. Below 1100 px it stacks under the text in reading order, full bleed.
3. **Selected row swaps the panel:** What you get. Six documents in a vertical tab list (ARIA tabs, with arrow keys, Home and End). The selected row has a white fill plus an ink left bar. The page to the right swaps in 220 ms.
4. **Step detail as a ruled band with a split:** the walkthrough. Steps are `button` elements with `aria-expanded`, and Enter and Space open them. Up and Down move between steps. The detail is a ruled list in two halves, "AI does this" (In, Out) and "A person does this" (Who checks, Stays private, If it's wrong). A thin vertical divider separates them, and on phones it becomes a horizontal rule. Steps that are Keep it human or Use your software show "Why" only.
5. **Editorial intro:** What you get, with the heading left and the lead right on the same centre line.
6. **Document button:** not used. Its label ("Open a sample page") has a banned word, and the tab list already says what opens.
7. **Objections in the open:** Questions people ask. Answers are visible, h3 questions, a single column of 62ch at most, and the inline "How pricing works" link is underlined. It closes with a ruled bar and an "Ask Brad" link.
8. **Button then text link on one row:** Close, with "Book a free 15-min chat" (gold) and then "Or start with a free cheat sheet". The gold button goes full width only below 380 px.
9. **Input plus button:** not used. COPY has no field wording.
10 to 12. **Header, dropdown, footer:** these come from the shared snippets as they are.

## Labels and text I added

Reader-facing labels that are not in COPY.md (each 1 to 4 words):
- "AI does this", "A person does this" (walkthrough detail halves, from TypeUI pattern 4)
- "Ask Brad" (FAQ closing bar, named in the brief)
- "What they're doing well", "One thing to try" (Skills check page; both come from the timeline copy)
- "Clarity Engine" as the small header on each document page

Hero fragments (made-up building company, first names only, metric, NZ spelling):
- Email: "Sarah", "7.12 am", "Deck quote?", "Hi there, we're after a new deck off the back of the house, about 6 × 4 m. Kwila if it's not crazy money. Could someone come and have a look this week?", "Thanks, Sarah"
- Site sketch (SVG): "Tue", "6000", "4000", "3 steps", "fall 300"
- Voice memo: "Voice memo · Mike", "11.40 am", "0:48", "Six by four. Ground falls about 300 mil to the back fence, so bearers on piles. Three steps down to the lawn. Check the hardwood price."
- Quote letter: "Quote Q-0412", "Saved 9.05 pm", "Dear Sarah,", "Thank you for having Mike out on Tuesday. We are pleased to quote for a new kwila deck, 6.0 × 4.0 m, on timber piles, with three steps down to the lawn.", "Includes:", "Excludes:" (left empty: the letter is half-written)
- Payment reminder: "Payment reminder", "8.00 am", "Invoice 0398 · bathroom, Glen Eden", "$4,820.00", "7 days overdue"

The fragments use the same deck job as the two emails (Sarah, Mike, Dave, hardwood price), so the page tells one story.

Hidden text only: `aria-label`s "A builder's day", "View", "Ratings", "Documents", the fragment labels, and alt text for the site sketch and Brad's photo ("Brad Friis, smiling, in an olive jacket and white shirt").

The two document pages built only from COPY lines are the Setup plan (the five stage openers as tick boxes) and the AI policy (three of the "Fitted" points). The Staff guide reuses the "Site notes to job note" record, the Workflow map shows all eight rated steps, and the Roadmap uses the stage 5 text.

## Gold count per view

Gold elements on the page: the "Book a free chat" button in What happens first, the kōwhai quiz band (its button is ink), and the "Book a free 15-min chat" button in Close. The floating button is ink.

I checked this by script. The script slides a viewport-sized window down the page in 40 px steps and counts kōwhai-filled elements in each window.

| Width | Most gold in any one view | Hero view |
|---|---|---|
| 1440 | 1 | 0 |
| 1024 | 1 | 0 |
| 768 | 1 | 0 |
| 375 | 1 | 0 |
| 320 | 1 | 0 |

The yellow #ffd64e rating chips and highlighter are the guide colour for "Fit with checks", not kōwhai. They stay small: chips, highlighter and 12 px step bars.

## Contrast (WCAG formula, computed)

| Pair | Ratio |
|---|---|
| Ink #051C1F on Chalk / White / Mist / Foam | 16.84 / 17.61 / 15.45 / 15.20 |
| Ink on Mint / Yellow / Lilac / Grey (chips, highlighter) | 12.95 / 12.56 / 11.06 / 14.62 |
| Ink on Kōwhai (gold buttons, quiz band) | 10.29 |
| Ink on tab hover #e8f9f8 (new) | 16.22 |
| Slate #445D60 on Chalk / White / Mist / Foam / #e8f9f8 | 6.74 / 7.05 / 6.18 / 6.08 / 6.49 |
| Tide #005860 (stage names, links) on Chalk / White / Mist / Foam | 7.83 / 8.19 / 7.18 / 7.07 |
| White on Ink (voice memo) | 17.61 |
| Memo grey #c3d0d3 on Ink (new, memo meta text) | 11.14 |
| Red #8D1B19 on White ("7 days overdue") | 9.12 |
| Pencil #3a4b4d on White (site sketch, new) | 9.16 |

The focus ring is Tide on light surfaces and ink inside the kōwhai quiz band (10.29:1), because a Tide ring on gold would be weak.

## Checks done

- No sideways scroll at 1440, 1024, 768, 375 and 320 (Playwright, `file://`).
- Full-page screenshots at 1440 and 375 (plus 1024, 768, 320 for the hero) were taken again with the real PP Frama and PP Neue Montreal and looked over. Heading breaks, the hero H1 (3 lines at 1440) and the header-2 H1 (4 lines) all sit well.
- Keyboard:
  - Tab order follows reading order.
  - The switch works with Enter, Space, Left and Right.
  - Hero step links open the matching walkthrough step and focus it.
  - Walkthrough steps open and close with Enter and Space, and Up and Down move between them.
  - Document tabs work with the arrows, Home and End.
- `#header-2` swaps H1, sub, screen 2 heading and line (tested on load and on hash change).
- Without JavaScript the pile shows with the mapped row under it, the switch is hidden, and all details and document pages are visible.
- With reduced motion, the paper transition is 0 s.
- No console errors.
- Grep for em dashes, "sample", "mockup", "draft", "placeholder": none in visible text. The only hits are "AI drafts" (a verb, from COPY).

## What I could not check

- Screen reader output with a real reader (VoiceOver, NVDA). I checked the ARIA by reading the markup only.
- Real touch devices and Safari. Only Chromium was used.
- A colour-blindness simulator pass. Every rating has its word and a distinct dot shape, so meaning should survive.
- 200% zoom at 1280 px.
- The Grok logo SVG contains a `foreignObject` with a backdrop blur. It renders as an image in Chromium but may differ in other browsers.

## Shared files

No shared file edited. The two earlier requests are done: `base.css` now has `.site-footer ul { align-content: start; }` (my local copy is removed), and the floating button now sits just before the footer in `index.html`.

## Step 5 review (4 November 2026)

Run with impeccable audit, distill, polish and harden on `index.html`, `design.css` and `design.js`. Checked in Chromium (Playwright, `file://`) at 1440, 1024, 768, 375 and 320.

### Brief fixes applied

- Tuned email: "finalising" now has the mint mark. The notes now read "finalising": NZ spelling, and "Cheers, Dave": Dave's own sign-off, so each note points at one thing. The tuned notes now follow the order of the email.
- The floating "Book a free chat" link moved to just before `<footer>`. Tab order is now skip link, menu, tool picker, hero switch, then the page. On screen it has not moved.
- Removed my local `.site-footer ul` rule.

### Audit (technical)

- Accessibility: landmarks, one H1, button and ARIA states were sound. The hero step links on phones had a 32 px minimum height. Changed: they now keep the 44 px minimum.
- Performance: no layout thrash. The paper move is transform-only. The `will-change` on five papers is fine at this size. No change.
- Theming: all colours come from tokens except `--pencil` and the memo grey (both listed in the contrast table). No change.
- Responsive: no sideways scroll at any width, in either hero state, or at 200% zoom. The phone pile hid most of the quote letter and half the voice memo. Changed: see Polish.
- Detector (`impeccable detect`): it flags "cramped padding" on ruled lists, the full-bleed bands and the hero row, and "tight leading" on the display headings. These are false positives: the rules are the editorial pattern, and the bands are padded by `.wrap`. No change.

### Distill

- Findings: the page already makes one move per section. The tool picker was the only crowded spot. It had five small inline links, a 14 px line and a 16 px line, all under a 17 px question.
- Changed: nothing removed. The picker became one ruled strip of five equal cells instead of a run-on row (see Polish).

### Polish

- Tool picker: the question is now set in PP Frama at 22 to 26 px. The five tools sit in one white ruled strip of equal cells, with 32 px logos (28 px on phones) above the names, and 88 px cells (76 px on phones). It reads as a picker, it holds weight beside the large H1, and it never leaves one tool alone on a second row. The hover is a Mist fill. The line under it is body size (17 px).
- Hero pile at 1440: the sketch covered the end of the quote letter, including "Includes:" and "Excludes:". Changed: the quote moved right and the sketch moved left and down, so the half-written letter reads in full. The reminder sits a little lower so the sketch's "3 steps" shows.
- Hero pile at 1024 and 768: positions are now tied to the paper widths, so the quote letter stays clear of the right edge and the sketch overlaps it less.
- Hero pile on phones: the pile is now a loose cascade. Each paper overlaps only the foot of the one above it, so every header and the first lines of every paper show. The cost is a taller hero on phones, with a desk about 990 px high instead of 750 px.
- Mapped row on phones: thumbnails are bigger (up to 140 × 152 px), so the row fills the same field and the papers read as the same papers. The row is centred in the field.
- Hero motion was checked end to end at 1440 and 375, including a mid-move reversal. Both states are readable, nothing overlaps the switch or the captions, and no paper is clipped at any width.

### Harden

- No JavaScript: the pile shows with the mapped row under it, the switch is hidden, and all eight details and six pages show.
- Reduced motion: the paper move is 0 s and the page swap has no animation.
- 320 px: the tool names drop to 13 px so "ChatGPT" fits its cell. No sideways scroll.
- 200% zoom (1280 × 800 window at 2×): the phone layout applies, there is no sideways scroll, and both hero states fit.
- Keyboard: the switch works with Enter, Space, Left and Right. From the mapped row, Tab reaches "Enquiry comes in", and Enter opens and focuses that step.
- `#header-2`: the four-line H1 sits well at 1440 and 375.
- Phones: tapping a document in What you get now brings its page into view, because on phones the page sits under the list of six. This happens on click only, never on arrow keys, and is instant under reduced motion.

### Contrast for pairs touched (computed)

| Pair | Ratio |
|---|---|
| Ink on White (tool cells) | 17.61 |
| Ink on Mist (tool cell hover) | 15.45 |
| Ink on Chalk (picker question) | 16.84 |
| Slate on Chalk ("Works with the tools you already pay for.") | 6.74 |
| Ink on Mint ("finalising" mark) | 12.95 |
| Rule #D0D9DD on White (cell borders; decorative, the names identify each cell) | 1.43 |

The gold count did not change (at most 1 in any view, and 0 in the hero).

### Nervous-owner read (12-person building company, wary of AI)

1. "Mapped with us" does not say what will happen until it is pressed. The motion explains it, but the label alone is vague.
2. The five tool names look like buttons and go nowhere (`#`). An owner who taps "ChatGPT" expects something specific to ChatGPT.
3. The first thing that happens (a free 15-minute chat) is about five screens down on a phone, after the emails, the photo and the five stages. The page order is fixed by the brief, so this is not changed. The floating button covers it.
4. "Untuned AI" and "Their setup" are insider words. A wary reader may not know what "tuned" means.
5. "Bigger AI projects" and "Roadmap" read like the upsell is already planned.
6. "What people say" shows three empty slots ("The client's own words go here"). Until it is filled, a wary reader sees an unfinished site.
7. "How much does it cost?" gives no figure or range. A wary owner reads that as "expensive".

### Copy issues for Brad (not changed)

- Items 1, 4, 5 and 7 above.
- COPY.md has "finalising": NZ spelling, and Dave's own sign-off as one note. Here it is split per the judging brief. COPY.md may want the same split.
- Tool picker links: they need a destination or a defined behaviour (a page per tool, or a note that it works with that tool).
- Grok logo: `shared/assets/logos/grok.svg` contains a `foreignObject` with `backdrop-filter: blur(16px)` (a Figma export). In Chromium it renders cleanly as a black rounded square. Firefox and Safari often do not render `foreignObject` inside an `<img>` SVG, and support for the backdrop blur there is uneven. Expect a visual difference at worst; the blur sits over the dark tile. Brad should get a flat SVG export. I did not replace it.

### Labels added in step 5

None.

### What I could not check

- Safari, Firefox and real touch devices, including how the Grok SVG renders there. Only Chromium was used.
- A real screen reader.
- Long translated text: the page is NZ English only.
