# User guide format: layout and fonts

In plain words: this is how a Clarity Engine guide, manual or training lesson looks. It copies the layout of Brad's Field Guide and uses the brand fonts and colours.

Status: approved by Brad as written, 17 November 2026. It moves to `01_Brand_System/Current/` beside the guide and document style page. The words follow [WRITING_RULES.md](WRITING_RULES.md).

Sample page: [USER_GUIDE_FORMAT_SAMPLE.html](USER_GUIDE_FORMAT_SAMPLE.html) (open in Chrome).

## Why this page exists

Three faults made every build repeat the same mistakes:

1. `00_Governance/PROJECT_SCOPE_SUMMARY.md` line 49 (main folder) still calls the web and print guide v1.0 "the project design guide". That guide was retired on 29 October 2026 (`01_Brand_System/CURRENT_DESIGN_GUIDE.md` line 33). It gives Satoshi and Instrument Sans, and newsletter and workbook layouts. A session that reads the scope summary builds a magazine.
2. The current page, `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`, is written for checklists and setup plans (Ask this, Do this, Good to know bands). It has no rules for a guide someone follows at a screen: no font for prompts, menu paths or keys, no "You should see" line, no step time, no contents list.
3. It names two fonts only. With no third font, the training builder sets prompt text in the reading font. Only the prompt's name gets a plain system mono font.

## Fonts: one job each

1. Headings: PP Neue Montreal Medium (500). Brad's call is still open for document headings (`FONT_DECISION.md`). Recommended because Brad said this font "works well" for documents.
2. Reading text and action lines: PP Neue Montreal Regular, 17 px, line spacing 1.6.
3. Anything the reader copies, types or matches exactly: PP Neue Montreal Mono Regular. This covers prompt text in copy boxes, words to type in a line, file and folder names, commands such as /log-this, and keys such as Cmd V.
4. Small labels: PP Neue Montreal Mono Medium, 12 px, capitals, spaced 0.08 em. This covers section eyebrows, callout labels (YOU SHOULD SEE, GOOD TO KNOW, STOP), the step time and table headings.
5. Menu paths and buttons: PP Neue Montreal Medium inside a key shape, with › between keys. Key shape: white, 1 px Rule border, 2 px bottom border, 6 px corners.
6. A button named in a sentence without a path: PP Neue Montreal Medium, no key shape.
7. Step numbers and action-line numbers: plain numbers in PP Neue Montreal Medium, such as "1.". No box, tile or circle around a number (Brad, 17 Nov 2026: boxed numbers mess the page up and make it harder to follow).

PP Neue Montreal Mono is in the Pangram pack already in `01_Brand_System/Current/fonts-local/Neue Montreal Mono/web/`. Two files are needed: Regular and Medium.

How this maps from the Field Guide: Bricolage Grotesque becomes Neue Montreal Medium. Atkinson Hyperlegible becomes Neue Montreal Regular. IBM Plex Mono becomes Neue Montreal Mono.

## Colours (no new colours)

From the guide and document style page:

1. Text, links and focus outline: Tidal ink #051C1F. Page: white.
2. Done state and progress bar: mint #c5e5cb.
3. Copy box: lilac #cec8f4 header band, prompt text on pale grey #ebe9ef.
4. Words to type in a line, file names, keys: pale grey #ebe9ef behind them.
5. You should see: 4 px mint left edge, no fill.
6. Good to know: yellow #ffd64e label band.
7. Stop: yellow fill with a 6 px ink left edge and the label STOP. No red (retired for training, 15 November 2026).
8. Weak and better prompt boxes: pale grey label for weak, mint label for better.

## Page parts, top to bottom

1. Header: logo lockup and the document-kind block, as now. Then eyebrow, title, one line under it (25 words or fewer), and a facts row: total time, number of steps, sittings.
2. Contents: sticky left column from 980 px wide. On a phone, a closed list at the top. Groups: Before you start, Set it up, Use it every day, Get good at it. A progress line: "3 of 9 steps done" with a bar.
3. What you need: short list. Item in Medium, then one clause.
4. Stop box: one at most, before step 1.
5. How it fits together: one diagram of boxes and arrows, with a written version for screen readers. Stacks top to bottom on a phone.
6. Steps. Head row: plain step number, heading, time, one Done tick. Then why line, action lines, copy box, You should see.
7. Use it every day: command cards and short recipes.
8. Get good at it: weak and better prompt boxes, a prompt library (closed rows, each a copy box), a fixes table (What happened, What to do), and Words to know at the end.
9. Footer: who to contact when a screen does not match the guide.

## Leave these out

1. Satoshi, Instrument Sans, DM Sans and Arial as visible fonts.
2. Newsletter and workbook parts: lead story, sidebar, writing lines, fixed page counts.
3. Charcoal #1c1b1f and warm white #f9f6f0 from the retired guide.
4. Teal, red and leaf green.
5. A tick box on every line.
6. Explaining paragraphs.

## Phone and print

1. Phone: one column below 980 px, 16 px side gutter, 44 px tap targets. Prompt text wraps; no sideways scrolling. Check at 320 px.
2. Print: steps and copy boxes do not split. Copy buttons hidden. Closed rows print open.

## Not checked yet

1. Contrast of ink on pale grey and on lilac at 12 px label size.
2. How PP Neue Montreal Mono reads at 14 px in long prompts. Look at the sample page.
3. The sample page in Safari and on a phone.
