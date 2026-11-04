# Design B: "What you get"

Task CE-WEB-DESIGN-RETHINK, step 3. Built 4 November 2026 to `../DESIGN_BRIEF.md`. Files: `index.html`, `design.css`, `design.js`. Shared files are linked, not changed.

## The idea in plain words

The documents lead. The first screen is a Tidal ink band inside a thin Chalk frame. The headline sits on the left in white. On the right, six real-looking pages lie fanned on the table: setup plan, AI policy, staff guide, skills check, workflow map and roadmap. Each one is built in HTML with the guide's lilac, mint and yellow label bands, number tiles and tick boxes, so the colour on the page comes from the documents, as it does in the real guides. Click a page, or press Enter or Space on it, and it swaps to the front in 230 ms. Arrow keys move along the fan.

The tool picker sits under the fan in white. Picking a tool puts its name into the documents and brings the staff guide forward ("Office team, on Claude"). The documents are written for your tools.

The rest of the page alternates Chalk and Mist, and the documents keep coming back as proof:
- How we work: each stage shows the small paper it produces. Clicking one opens it in "What you get".
- What happens first: Week two shows the setup plan; "Then" shows the short note each person gets.
- The walkthrough: each step opens to a sheet styled as a page of the workflow map.
- What you get: a readable list of the six documents beside a full-size first page (the second, different view).
- Fitted to your business: the AI policy page sits beside the four points.

The two emails are two printed sheets side by side, with yellow highlighter on the untuned problems and mint on what the tuned setup got right, each with a small tag.

## Where each kept TypeUI pattern went

1. Ruled timeline band: What happens first. Rule above the first row and below the last, fixed-width "when" column, the document each moment produces on the right. On phones the when-label sits above the text, rules kept.
2. Hero split with outward-only growth: the hero. Adapted from 8/4 to 5/7, because the H1 at full size needs about 5 columns and the fan needs the rest. The fan grows towards the right page edge but stays inside the ink band; it stacks under the headline below 900 px.
3. Selected-row swaps the panel: What you get. The six documents are a vertical tab list (selected row has a white fill plus a dark left bar and a filled icon), the page on the right swaps. Arrow keys, Home and End work.
4. Step detail as a ruled band with a split: the walkthrough. Ruled rows of In / Out on the left and Who checks / Stays private / If it's wrong on the right, with a thin vertical divider that becomes a horizontal rule on phones. Steps are buttons with `aria-expanded`; the rating chip always has its word.
5. Editorial intro with an object matched to the text height: What you get and Fitted to your business (text left, page right, sharing a vertical centre).
6. Document button: the six rows in What you get each carry a small leading document icon, the only leading icons on the page. No "Open a sample page" button, because "sample" is banned and the deck has no button here.
7. Objections answered in the open: Questions people ask. Single column, h3 questions, answers visible, closed by a ruled bar with an "Ask Brad" button and Brad's phone and email.
8. Button then text link on one row: Close. "Book a free 15-min chat" then "Or start with a free cheat sheet" on one row; full width and stacked on phones.
9 to 12. Not used: there is no form, the header and footer are the shared snippets.

## Labels I added (not in COPY.md)

- "Doing well" and "One thing to try": on the small note card in the timeline (taken from the deck line "what they're doing well, and one thing to try").
- "Ask Brad": the FAQ bar button (named in the brief).
- Thumbnail captions use the deck's document names; "AI policy" is shortened from "AI policy (staff agreement)" under the How we work thumbnail.
- Hidden labels for screen readers: "What you get" (fan group), "Documents" (tab list).
- Alt text for Brad's photo: "Brad Friis, smiling, in a jacket and open-necked white shirt". Please check you are happy with it.

## Document text written for the previews

For a made-up building company with 12 staff. No company name, no client names.

- Setup plan: "Approved by the owner, step by step"; "1. Protect first"; "Business accounts for the office"; Who must agree "The owner"; Do this "Move three people to ChatGPT business accounts Done", "Turn off training on company chats"; Good to know "Personal accounts may keep chats. Nothing moves until the owner says yes."
- AI policy: "Staff agreement, read and signed by each person"; "1. What stays out"; "Client details"; Do this "Write “the client”, never their name", "Keep site addresses in the job system"; Good to know "Margins and prices never go into AI."; Write down this "I agree" / "Not yet".
- Staff guide: "Office team, on ChatGPT" (tool changes with the picker); "One page for one task"; "Quotes"; "Follow up a quiet quote"; steps "Open the Quotes project in ChatGPT", "Paste the job name and the date it went out", "Read the follow-up before you send it"; Good to know "Leave the price out. The quote already has it."
- Skills check: "Office lead"; "Week one, and again at week six"; "Checking what AI writes"; "Promises and prices"; Ask this "How sure are you that an AI reply promises nothing you haven't agreed?"; choices "Not yet / Getting there / Sure"; table "Week one: Getting there", "Week six: Not found out yet".
- Workflow map: "From enquiry to paid invoice" and the eight deck steps with their ratings.
- Roadmap: "Bigger projects worth doing"; "Next six months"; "Job notes from site voice memos" ("About three weeks. Builders and office."); "A scope library for decks and fences" ("About four weeks. Owner and office."); Who must agree "The owner, after a fixed quote".
- Every page header: "Clarity Engine" and "Building company, 12 staff".

## One colour question for Brad

Inside the document previews, the bands follow the guide meanings (mint = Do this, yellow = Good to know, lilac = Ask this / Write down this / group heading, grey = Who must agree), as the brief asks. On the rest of the page the same colours mean the AI-fit ratings (mint = Good fit, and so on). Every band and chip carries its words, so nothing relies on colour alone, but the two systems share colours. If this reads as confusing, the fix is in the guide, not the website.

## Gold count per view

Gold means Kōwhai #FCBB20 fills. Counted by script with a sliding window the height of the screen (900 px at 1440, 812 px at 375) down the whole page. The most gold in any one view is 1 at both widths.

| Gold item | Where |
|---|---|
| "Book a free chat" button | What happens first |
| "Take the quiz" button | Where do you stand with AI? |
| "Book a free 15-min chat" button | Close |

Hero, emails, picture, How we work, walkthrough, What you get, Fitted, What people say, Brad and FAQ have no gold. The ink hero has none beside the fan. The floating button is ink (its 8 px dot is the shared design). The yellow #ffd64e in chips, bands and highlighter is not Kōwhai and is not counted.

## Contrast I computed (WCAG formula)

| Pair | Ratio |
|---|---|
| White on Tidal ink | 17.61 |
| New: soft text #C2CDD1 on ink (hero sub, picker lines) | 10.86 |
| New: tool button border, white at 45% on ink (non-text) | 4.44 |
| Kōwhai focus ring on ink | 10.29 |
| Ink on Kōwhai / pressed Kōwhai | 10.29 / 8.27 |
| Ink on mint / yellow / lilac / grey | 12.95 / 12.56 / 11.06 / 14.62 |
| Slate on Chalk / Mist / White | 6.74 / 6.18 / 7.05 |
| Tide links on Chalk / Mist / White | 7.83 / 7.18 / 8.19 |
| Leaf ("Done") on white | 7.08 |
| Ink on white / Mist / Chalk | 17.61 / 15.45 / 16.84 |

This also covers the "not checked" note in `GUIDE_AND_DOCUMENT_STYLE.md`: dark text on each guide fill passes AAA.

## Checks run (Playwright, file:// path, real PP fonts loaded)

- No sideways scroll at 1440, 1024, 768, 375 and 320.
- Full-page screenshots at 1440 and 375 looked at and fixed (fan overlap with the headline, page clipping on phones, 320 px overflow in screen 2, footer list spacing).
- Keyboard: tab order follows the page; fan pages swap on Enter, Space and arrows; tool picker on Enter; document tabs on arrows, Home and End; walkthrough steps open and close on Enter and Space, arrows move between steps; mobile menu opens and Escape closes.
- `#header-2` swaps the H1, the sub line, the screen 2 heading and its line.
- One H1, no skipped heading levels, no console errors.
- No em dashes. No "sample", "mockup" or "placeholder" in visible text. "Draft" appears only in approved deck lines ("AI drafts").

## What I could not check

- Screen readers (VoiceOver, NVDA): the fan exposes only the front page's text; worth hearing once.
- Safari and Firefox. The document pages size their text with container query units (`cqw`), which current versions support.
- Colour-blind simulation and 200% zoom.
- On phones the hero page text is about 10 px. It is a picture of a page; the readable version is the full-width page in What you get (about 13 px).
- Tags in the emails and labels inside the document previews are 13 px or smaller (micro labels).

## Shared-file changes I would like

- Done in step 5: `base.css` now carries `.site-footer ul { align-content: start; }` and the local copy is gone.
- Footer links are 40 px tall in `base.css` (`.site-footer li a { min-height: 40px; }`). The brief asks for 44 px targets. Please raise it to 44 px.

## Step 5 review

Run 4 November 2026 with impeccable audit, distill, polish and harden, then a Playwright pass (file:// path, PP fonts loaded) at 1440, 1024, 768, 375 and 320, 200% zoom emulated (720 and 640 px at 2x), no JavaScript and reduced motion. Screenshots are in a private scratch folder, not the repo.

### Fixes every design had to apply

- Tuned email: "finalising" now carries the mint mark with its own note "NZ spelling"; the sign-off note now reads only "Dave's own sign-off".
- The floating "Book a free chat" link now sits just before the footer in the source, so keyboard users reach the hero first. It still shows in the same place on screen.
- Removed my local `.site-footer ul` rule (now in `base.css`).

### Audit (technical)

- Accessibility: the six fan pages were six tab stops in a row. Changed them to one tab stop (roving tabindex); arrow keys still move along the fan.
- Accessibility: on phones the back pages of the fan were slivers about 20 px wide, so they failed as tap targets. Added a caption row under the fan (phones only): the front page's name plus 48 px previous and next buttons.
- Accessibility: in the "What you get" reader the labels inside the page dropped to 9 to 11 px on phones and at 1024. Set a 12 px floor for the reader's header, band labels and rating chips. On phones the reader page now grows to fit its text, so nothing is clipped.
- Walkthrough sheets: every sheet had a yellow rule under its header, but yellow means "Fit with checks". That gave "Keep it human" steps a yellow page. Fixed under Distill (life lower down).
- Contrast, performance, theming: no new problems. A scripted scan finds no visible text under 12 px outside the decorative pages (fan, small mini pages, the AI policy copy), and no horizontal scroll at any width.
- Detector (`impeccable detect`): only static-source false positives. "Cramped padding" fires on ruled rows and sections whose padding sits on their children or `.wrap`. "Tight leading" fires on display headings. The one "side-tab" hit is the 3 px ink bar on a mini page's group band. That bar copies the guide's own group heading, so I kept it on purpose.

### Distill

- The full-size AI policy copy beside "Fitted to your business" was the third time that page appears. It is now hidden on phones, where it was a long run of tiny text right after the readable version. It stays on wider screens, where it sits beside the four points.
- Fan: six tab stops became one (see Audit).
- Life lower down, using the documents' own colours with their meanings (the design note asked for one or two places):
  1. The document thumbnails in How we work and What happens first are now small pages drawn with each guide's real band order. For example, the setup plan shows lilac group, grey "Who must agree", mint "Do this" and yellow "Good to know"; the workflow map shows its eight rows with their rating colours in step order. Before, each was a grey page with a single band. Sizes went from 64 x 90 to 80 x 112.
  2. In the walkthrough, each open step's sheet now has a full-width header band in that step's own rating colour (mint, yellow, lilac or grey), like a page of the workflow map. The rating word stays in the chip on the row above, so colour is never the only signal.
  Neither adds gold. The most gold in any one screen is still 1 at 1440 and 375 (rechecked by script).

### Polish

- Email marks: on screens wider than 600 px, a highlighted phrase stays on the same line as its note and the full stop after it, so no note starts a line alone. On phones they wrap as before, because some phrases plus their notes are wider than the sheet.
- FAQ: the row rules now run the full width of the list, matching the top rule and the "Ask Brad" bar. The text keeps its 68ch measure.
- Timeline note card: text went from 11 px to 12 px and the card is slightly wider.

### Harden

- No JavaScript: every walkthrough step is open (the markup ships open, and the script closes all but the first). The empty reader and the empty AI policy slot are hidden. The phone caption under the fan stays hidden. The page reads top to bottom without gaps.
- 320 px, 200% zoom (720 and 640 px wide), reduced motion: no sideways scroll, no clipped headings, buttons or tool names. The tool picker and fan still work, with no console errors.
- Keyboard: the tab order is skip link, logo, menu, then the fan (one stop), then the tool picker, thumbnails and so on. Arrows and Enter work on the fan. Arrows, Home and End work on the document tabs. Enter and Space work on the walkthrough steps.
- Long content: the longest document name, "AI policy (staff agreement)", wraps cleanly in the phone caption.

### Hero text on phones (about 10 px)

On phones, the fan pages are pictures of documents. Nothing a reader needs is only in them: the six names and lines are in "What you get" as a list at 16 px, beside a reading page with a 12 px floor. The front page's name now also shows at 17 px in the caption under the fan.

### Labels added in step 5

- Hidden labels for screen readers: "Previous document", "Next document" (the caption buttons). The visible caption only shows the deck's document names.

### Nervous-owner read (12-person building company, wary of AI)

- The first screen says what Clarity Engine does, but the first step (a free 15-minute chat) is not named until "What happens first", about five screens down on a phone. The floating button says "Book a free chat" but does not say what happens in it.
- Six documents fanned in the hero could read as "a lot of paperwork" before the owner knows what the work involves.
- "Tap a step to see what we write down": "record" can sound like recording calls or staff.
- The page mixes "we" (How we work, Fitted) and "I" (What happens first, Brad). It is clear by the Brad section that it is one person, but not before.
- Price: "fixed quote after the free chat" is only in the FAQ. An owner looking for cost will not find it before then.
- The three "What people say" slots read as unfinished until real quotes go in.

### Copy issues for Brad (not changed)

- Consider naming the free chat as the first step near the top (deck line, not mine to write).
- "Tap a step to see what we write down": maybe "what we write down".
- The "How we work" text link at the end of the How we work section repeats the section's own name; it may read as a link to the same place.
- Skills check preview row "Week six: Not found out yet" reads oddly. It is document text written in step 3, not from the deck. Suggest "Week six: to come", or a deck line.
- "I" and "we" voice: decide one for the stage lines and timeline.

### What I could not check

- Screen readers (VoiceOver, NVDA), Safari and Firefox. The walkthrough band colour uses `:has()`, which current versions of all three support. An older browser falls back to a grey band.
- Real touch devices: tap targets were measured by script and the phone caption buttons were clicked in emulation only.
- Colour-blind simulation (every band and chip still carries its word).
