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

- `base.css` footer: the footer link lists stretch to the tallest column, so "More" links spread out. I added `.site-footer ul { align-content: start; }` in `design.css`. Please move it into `base.css` so all three designs get it.
- Nothing else.
