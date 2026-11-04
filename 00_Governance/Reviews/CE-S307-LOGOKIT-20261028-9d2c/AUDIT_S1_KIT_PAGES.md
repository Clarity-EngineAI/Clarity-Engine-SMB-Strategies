# Audit session 1: kit web pages

In plain words: the S317 fixes mostly hold, and no kit page is broken; the biggest remaining problems are phone-width previews that show only a cropped corner, a menu that hides the page you are on, and build notes and file names still in reader text.

Task CE-S307-LOGOKIT-20261028-9d2c, audit session 1 (S318), 29 October 2026. Claude Sonnet 5.5, high reasoning, no helper agents. Read-only: nothing in the kit was changed. Status: findings only, nothing approved. Coverage: [AUDIT_LEDGER.md](AUDIT_LEDGER.md).

**Done:** all 26 kit web pages looked at by eye at 375 px and at 1200 px in the built-in browser and measured by script; the fixes to confirm are checked. **Next:** Claude runs session 2, the public website. **Decision needed:** none to start. Brad decides which of these findings get fixed after session 7.

## How it was checked, and the limits

- Eye: built-in browser, 375 px (phone) and 1200 px (desktop). Phone pages were read in slices at readable size. The 1200 px look was one reduced-size picture per page, so small text on desktop was judged from the page source and the measurements, not by eye.
- Measured: a script ran inside every page at both widths: sideways scroll, tap target size, smallest text, colour contrast of every text run, broken pictures, missing alt text, bold weights, em dashes, headings and landmarks. Every colour pair printed on `03-colour.html` and `09-icons.html` was also recomputed by hand and matches.
- The impeccable detector ran in **reduced mode** (HTML parser modules missing, regex fallback). It is an undercount, not a clean result. It reported 5 hits, all judged: 3 are false alarms (a list of words to avoid on page 01, two size ladders that are diagrams), 1 is real (finding 1.10), 1 is the deliberate Arial "do not" example in the approved logo chapter (held, not counted).
- Not checked: a real phone, Safari, Firefox, a screen reader, keyboard tabbing through every page, the reduced motion path (the DevTools tool would not connect, so it could not be emulated), print, and `KIT/motion.js` (not read). A first false alarm of 9 "broken pictures" on `08-examples.html` was lazy loading in a hidden test frame; with the page open there are 0.

## Fixes to confirm

| Item | Result | Evidence |
|---|---|---|
| Critique 4, cover contents | Confirmed | Descriptions under each title at 375 px and in a right column at 1200 px |
| Critique 5, build wording and file names | **Still faulty in part** | "three Brad found" and "draft by an earlier session" are gone. Process notes and file names remain: finding 1.3 |
| Critique 11, "fonts need a backup" | Confirmed | Now a small note under "The four styles" on `04-type.html` |
| Second opinion 1, page 07 | Confirmed | Short page, links to examples. One orphan: finding 1.14 |
| Second opinion 2, scaled examples | Works, but see 1.2 | They scroll sideways with a hint line; the first view is a cropped corner |
| Second opinion 4, phone menu | Confirmed, with a side effect | One scrolling row, links 44 px tall. Side effect: finding 1.1 |
| Second opinion 5, plain rows | Confirmed | Plain ruled rows on 01, 04 and the mark section of 10 |
| Second opinion 6, icons and page 10 | Confirmed, one remainder | Six groups of four. Chapter 10 has no open choice, but still lists three animated marks without a rule: 1.9 |
| Critique 1, preview pictures | Confirmed | 13 pictures on `08-examples.html`, each the right example, none broken. Small at 375 px (about 84 px wide) |
| Critique 3, signature fields | Confirmed | `signature-preview.html` shows `{{clarity.name}}`, role, phone, email; no real details |
| Critique 7, large figures | Confirmed | "8 / 3 / 40" in the large style on the setup plan |
| Critique 9, repeated headline | Confirmed | Flyer, banner and website hero all say different things |
| Critique 11, colour grid and newsletter | Confirmed at 1200 px | Seventh (Tide) card spans its row; no white block under the email. At 375 px the preview frames have their own problem: 1.4 |

## Findings, most serious first

**1.1 Phone menu hides the page you are on (medium).** `KIT/kit.css:51` makes the menu one sideways-scrolling row. It starts at "Idea", so on pages 07 to 10 and every example page the current item is off screen and nothing shows where you are. At 1200 px the current item is bold and fine. Fix: scroll the current link into view on load. Pages: 07, 08, 09, 10 and all 13 examples.

**1.2 Scaled examples open on a cropped corner at phone width (medium).** Flyer, setup plan, letter, cheat sheet, slides, video background, signature and the LinkedIn banner show a readable-size piece of the item inside a sideways box. The first thing a phone reader sees is a fragment: the flyer headline reads "Get your A", the video background shows only a dark ring with no logo and no keep-clear shape, the letter loses the right half of every line. The hint line helps, but there is no whole-item view. Fix: show the whole item shrunk first, with "Enlarge" or the sideways box as the second step. Seen in `examples/flyer.html`, `setup-plan.html`, `letter.html`, `cheat-sheet.html`, `slides.html`, `video-background.html`, `social.html` (banner), `signature.html`.

**1.3 Build notes, check-status wording and file names still in reader text (medium).** The S317 fix removed two lines but the same kind of wording remains. Quoted:
- `examples/signature.html:44` "This waits for your go, because the website is not changed in this task." and "The final moving mark is Part B of this kit." (line 56 area). Both are project notes, not guidance.
- `examples/signature.html:56` "ce-lockup-black-48px@2x.png"; `examples/newsletter.html:34` area "email/newsletter.html"; `09-icons.html:214` "ICONS/svg ... ICONS/ce-icons.svg"; `examples/cheat-sheet.html:64`, `letter.html:58`, `setup-plan.html:141` the `.docx` names (these are real download links, so lower concern).
- `examples/social.html` Fonts row: "Saving these as pictures waits for the font licence check." `examples/website.html:137`: "the font licence for other uses is not yet checked."
- `07-applications.html:52`: "Not yet tested in Outlook, Gmail or Apple Mail." `LOGO_CHAPTER.html:162` footer: "Not yet checked on a real phone, Safari, paper or in email apps." (approved file, held).
Why it matters: AGENTS.md keeps provenance and approval states out of reader pages. Fix: move these to the background notes; keep file names only where the reader must download or open the file.

**1.4 Newsletter page previews at phone width (medium).** `examples/newsletter.html:34-35` use fixed 375 and 680 px frames. At 375 px the "Computer, 680 wide" frame is squeezed to phone width, so the caption is wrong, both frames show their own scrollbar, and the phone frame ends above the dark footer. At 1200 px both frames are right. Fix: stack the frames and let the computer one scroll sideways inside a box, or drop it on phones.

**1.5 Timing table is clipped on phones with no cue (medium).** `10-movement.html`, "Timing": the "How" column is cut ("Colour changes on hove"), the thin scrollbar is the only hint. The table is the content. Fix: stack each row as label then text on phones, as other pages do.

**1.6 Sample figures on page 10 read as facts (medium).** `10-movement.html:68-70` shows "60 minutes for the first setup session", "4 steps", "0 changes made without your yes" under the rule "Every number must be true and checkable." AGENTS.md says not to invent commitments. Fix: label them as examples or use obviously dummy numbers.

**1.7 Newsletter footer has no sender details (medium).** `examples/email/newsletter.html:60` has only "Stop these emails". No business name beyond the logo, no postal or contact line. NZ marketing email rules expect clear sender details and a working unsubscribe, so check this with a lawyer or the regulator's guide before anyone sends it. Fix: add a sender line with `{{clarity.email}}`.

**1.8 Small tap targets (low to medium).** Measured at 375 px on every chapter page: footer "Back" and "Next" links are 23 px tall (WCAG 2.2 AA asks for 24 px, the kit's own rule for controls is 48 px), the header logo link is 132 x 32, the "Idea" menu link is 42 px wide. In examples, "Read the plan" links are 26 px tall. Fix: give `.pager a` a 44 px minimum height.

**1.9 Three animated marks, no rule on which to use (low, held).** `10-movement.html` "sweep, pulse and burst" still lists all three and calls Burst "the most eye-catching". Brad's choice is open (recommended Sweep). Until then a reader has no rule. No fix now; noted so session 7 checks it.

**1.10 Pull quote bar contradicts the line rule (low).** `KIT/kit.css:160` `border-left:4px solid var(--tide)`. `05-layout.html` says lines are 1 px and "never decorate". The bar shows on the pull quote (10) and the website article quote. Fix: a larger quote size and no bar, or write the exception into 05.

**1.11 "Neue Montreal" splits mid-word on phones (low).** `04-type.html`, specimen heading breaks as "Neue Montr / eal" at 375 px. Fix: smaller specimen size on phones.

**1.12 "Crossed-out pairs" are not crossed out (low).** `03-colour.html:109` says "The crossed-out pairs are never used for text." The four pairs under "Never for text" are plain. Search covered `03-colour.html` for `line-through` and "crossed": only that sentence. Fix: reword to "the pairs under Never for text".

**1.13 Colour share bar labels collide on phones (low).** `03-colour.html:98-99` "Ink 12%" and "7%" overlap at 375 px. Fix: put the figures in a list under the bar.

**1.14 Orphan "5" on page 07 (low).** At 1200 px the five-step order sits as four across and one alone. Fix: five columns or a two-column list.

**1.15 Text under 12 px (low).** Measured smallest text: 05 diagram labels 10 px; mockup text inside scaled examples (social 7 px, business card 9 px, slides 10 px, letter and setup plan about 10 px) is the real item shrunk, so this is the item, not the page. The 05 labels are page text. Fix: 12 px for the diagram labels.

**1.16 Small structure gaps (low).** The cover has no header or navigation landmark and no kit menu (fine for a cover, but it is the only page with none besides the standalone email). `examples/signature-preview.html` has no heading and no title text (a test frame, not a reader page). The logo chapter uses its own header and footer rather than the kit chrome (held as critique 6).

## What looked right

All 26 pages: no sideways page scroll at 375 or 1200 px, no broken pictures, no missing alt text, no text heavier than Medium (one bold in the logo chapter is the deliberate "do not" example), no em dashes, one h1 per page except the A4 and slide examples that contain their own headings, fonts only PP Frama and PP Neue Montreal (Arial appears on screen only in the logo chapter "do not" example). Every text colour pair on 03 and 09 is stated correctly. Low-contrast text found by the script: only the intentional "Never for text" samples.

## Coverage counts (session 1)

Listed 42; looked at 41 (26 pages by eye at both widths and measured, 13 thumbnails in context on `08-examples.html`, 2 stylesheets by source and by effect); rows with findings 23; not fully checked 1 (`KIT/motion.js`, not read; the fade-and-rise it drives worked on page 10). Counts and per-row results are in the ledger.

## Not part of this session

The impeccable critique of the information design (does a business owner who arrives with a job find it?) is session 7. The "start with the job" route is still Brad's design decision.
