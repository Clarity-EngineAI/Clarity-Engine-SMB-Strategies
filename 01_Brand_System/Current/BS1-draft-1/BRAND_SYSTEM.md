# Clarity Engine Brand System, BS1 draft 1

Status: Review (draft). Not accepted. CE-S304-BRANDBASICS-20261028-9d2c. 28 October 2026.

Name: "BS1 draft 1" is the version of this file. It is not the same thing as "Web and print style guide v1.0", which is the older PDF this builds on. When Brad accepts, the accepted copy is renamed "BS1 accepted" with the date and its hash recorded. Later changes become BS2, never edits to an accepted file.

How to read the tags: **(guide)** means the value comes straight from the style guide Brad designated on 28 October 2026. **(website)** means it comes from the unfinished website working copy. **(proposed)** means no source has it, I suggest it, and Brad decides. Open decisions are listed in `../CONFLICTS.md`.

## Before you make anything visual (six lines)

1. Colours come only from section 1. A colour that is not in the table is wrong.
2. Fonts come only from section 2, with the fallback for where you are working.
3. The logo is one of the three files in `../assets/`. Never draw, stretch, recolour or pick another one.
4. One solid button per screen or page, quiet everything else (section 5).
5. Yellow is a background, never text. Charcoal on yellow, mint or pale purple.
6. Check contrast and read the finished page or PDF. Then run the checker, if it exists (section 8).

## 1. Colour roles

All values (guide) unless tagged. Contrast ratios were calculated by script on 28 October 2026 (WCAG formula). Digital text needs 4.5 to 1; essential graphic edges need 3 to 1 (guide, page 8).

| Role | Name | Value | Used for |
|---|---|---|---|
| Text and headings | Charcoal | #1c1b1f | All headings and body text, icons, arrows. Also the dark page or panel background. |
| Reading page | White | #ffffff | Print page, form reading area, input boxes. |
| Canvas | Warm white | #f9f6f0 | Website and form page background; source notes. |
| Attention | Yellow | #ffd64e | One primary button, major sections, "Check this" panels. Background only. |
| Helpful | Mint | #c5e5cb | Helpful notes, worked results, "done" labels. |
| Reference | Pale purple | #cec8f4 | Reference headers, quote rules, "reference" labels. |
| Supporting text | Secondary text | #55525b | Captions and supporting lines in documents and the form. |
| Rule | Fine rule | #d5d1d6 | Decorative lines in documents only. |
| Website muted text | Muted | #676367 (website) | Supporting text on the website. |
| Website tint | Sand | #eae7e1 (website) | Quiet hover or tab fill. Also the secondary button hover. |
| Website rule | Line | #d4d0c8 (website) | Decorative lines on web pages and the form. |
| Button hover | Yellow, pressed | #eac13c (website) | Primary button hover only. |
| Focus ring, light | Amber | #916600 (website) | 3 px outline, 5 px away, on light backgrounds. |
| Focus ring, dark | Yellow | #ffd64e (website) | The same outline on charcoal. |
| Problem | Deep red | #8b2828 (form, proposed for the system) | Error text only. See conflict 7. |

Measured contrast pairs (text on background):

| Text | On | Ratio | Passes 4.5 |
|---|---|---|---|
| Charcoal #1c1b1f | White | 17.13 | Yes |
| Charcoal | Warm white | 15.88 | Yes |
| Charcoal | Yellow | 12.22 | Yes |
| Charcoal | Mint | 12.60 | Yes |
| Charcoal | Pale purple | 10.76 | Yes |
| Charcoal | Sand | 13.88 | Yes |
| Secondary #55525b | White | 7.65 | Yes |
| Secondary | Warm white | 7.09 | Yes |
| Secondary | Sand | 6.20 | Yes |
| Secondary | Mint | 5.63 | Yes |
| Secondary | Yellow | 5.46 | Yes |
| Secondary | Pale purple | 4.81 | Yes, narrowly |
| Muted #676367 | White | 5.90 | Yes |
| Muted | Warm white | 5.47 | Yes |
| Muted | Sand | 4.78 | Yes, narrowly |
| White | Charcoal | 17.13 | Yes |
| Yellow | Charcoal | 12.22 | Yes |
| Warm white | Charcoal | 15.88 | Yes |
| Deep red #8b2828 | White | 8.64 | Yes |
| Deep red | Warm white | 8.01 | Yes |
| Amber focus #916600 | White | 5.12 | Yes (needs 3 for a ring) |
| Amber focus | Warm white | 4.74 | Yes |

Decorative rules fail 3 to 1 on purpose: #d4d0c8 on warm white is 1.43, #d5d1d6 on white is 1.51. They are never the only thing marking a box or a control. **Input and button borders use muted #676367 (5.90 on white, proposed)**, not a fine rule.

Retired colours (never use): yellow #f1ff42, olive #cad62c and #c8d22c (form); lime #dfff62, blue #3448ee, coral #ff947c, #17191b, #fafbf8 (old kit tokens); form lilac #e9e3f5 and ink #242424; the S201 lilac and fluorescent green palette, rejected by S202. The website's pink #f9daf3 and #f3d2e7 and blue #bbcbf4 are website-only art colours, not part of this system.

## 2. Type

Headings: Satoshi Medium 500. Reading text: Instrument Sans, full width (guide, page 3). Both are on the website. Neither is installed on a client's computer.

| Where | Headings | Reading text | Why |
|---|---|---|---|
| Website | Satoshi 500, then Arial, then sans-serif | Instrument Sans, then Arial | Self-hosted from the website's own `assets/fonts/` (website `services.css` lines 1 and 2). |
| Discovery form, on Brad's Mac | Satoshi 500, then Arial | Instrument Sans, then Arial | Same files, copied by the form pass. Licence check below. |
| PDF documents Brad makes | Satoshi Medium, embedded | Instrument Sans, embedded | The licence allows embedding in PDFs where the font cannot be pulled out again (Satoshi-ITF-FFL.txt line 75). |
| Word documents | Arial (bold only if needed) | Arial | A client's Word has neither font. Do not send Word files expecting Satoshi. (proposed) |
| Google Docs | Arial | Arial. Instrument Sans is listed in Google Fonts, so it can be selected in a Google Doc; not tested here. | (proposed) |
| Email | Arial | Arial | Email clients show only fonts on the reader's computer. (proposed) |

Satoshi licence, read 28 October 2026 from `Satoshi-ITF-FFL.txt` (this is not legal advice):
- Allowed: self-host on our own websites and apps (line 53), embed in PDFs (line 75), share inside our own organisation.
- Not allowed: giving the font file to anyone else, including clients, designers or printers (lines 67 and 69), or serving it in a tool that other people use to make their own content (line 71).
- So: a form that runs only on Brad's Mac may carry the font. A form copy sent to a client must not include the file; it falls back to Arial. Delivery to clients is not approved yet.

Heading scale and spacing:

| Use | Heading 1 | Heading 2 | Body | Small and label | Source |
|---|---|---|---|---|---|
| Website, homepage | 40 to 79.2 px | 40 to 60 px | 17 px, line 1.55 | 11 to 14 px, check readable | guide, page 3 |
| Website, services | 48 to 82 px | 38 to 56 px | 17 px, line 1.55 | as above | guide, page 3 |
| Document, newsletter | 36.75 pt | 18.75 pt | 15 pt, line 23.25 pt | 9 pt minimum, line 12.6 pt | guide, page 3 (starting rule) |
| Document, guide or workbook | 33 pt | 21 pt | 15 pt, line 23.25 pt | 9 pt minimum | guide, page 3 (starting rule) |
| Email | 24 px | 20 px | 16 px, line 1.5 | 13 px | (proposed) |
| App and form | 32 to 48 px fluid | 24 px | 16 px, line 1.5 | 13 px, never below 12 px | (proposed) |

Spacing: print uses 2, 4, 6, 8 and 12 mm (guide, page 5). The website keeps its own spacing and does not get a new grid (guide, page 4). App and form: steps of 4, 8, 12, 16, 24, 32 and 48 px (proposed). Reading width: article column up to 760 px (guide, page 4); form reading width up to 800 px (form `style.css` line 58).

## 3. Logo

Files and uses are in `../ASSET_REGISTER.md`. Rules:
- Use the supplied mark in its original proportions. Do not redraw, stretch or recolour it (guide, page 1).
- On light backgrounds use the black mark. On charcoal use the white mark. Nothing else.
- Next to the name: the mark on the left and "Clarity Engine" typed beside it, as on the website header. No lockup file exists (conflict 5).
- Smallest size: 23 px wide on screen (website `home.css` line 321, the smallest the website uses). Print: 6 mm wide (proposed, not proof-printed).
- Clear space: keep a quarter of the mark's width clear on all sides (proposed). Never put the mark on a photo or a busy pattern.
- Browser tab icon: restricted to the website favicon file until conflict 6 is decided.

## 4. Layout

Print: A4 portrait, 15 mm side margins, 180 mm reading width, header 12 to 23 mm from the top, content ends by 269 mm, footer rule at 275 mm (guide, page 5). These are starting rules to check in the finished output, not proof.
Website: keep the existing page families and breakpoints (guide, page 4). App and form: maximum width 1440 px with a 270 px left sidebar, as the form has today (form `style.css` line 20); reading column 800 px.

## 5. Buttons

Only one solid primary button on a screen or page.

| Style | Look | When |
|---|---|---|
| Primary (solid) | Yellow #ffd64e, charcoal text, pill shape (corner radius 99 px), at least 50 px tall, 16 px text, weight 500. Hover #eac13c. (website `style.css` line 3) | The one thing you want the person to do next. |
| Primary on yellow | Charcoal #1c1b1f, white text, same shape. Hover #363636. (website `.button.dark`) | When the surrounding panel is already yellow. |
| Secondary (outline) | Transparent, charcoal text, 1 px muted #676367 border, same shape. Hover: sand #eae7e1 fill. (border and hover proposed) | A second choice beside the primary. |
| Secondary on dark | Transparent, white text, 1 px #afafaf border. Hover white fill, charcoal text. (website `.button.outline`) | On charcoal. |
| Quiet link | Underlined text, no box. (website `.text-link` has a 1 px underline) | Everything else: back, skip, view more. |

Every control has a visible focus ring (section 1). A button must not look like it works if it does not. Disabled: half strength, never colour alone.

## 6. Panels and status labels

A panel is a solid fill, charcoal text, a short label in capitals at the top, and nothing else on the colour. No gradients, glass or shadows.

| Panel | Fill | Label examples |
|---|---|---|
| Attention | Yellow #ffd64e | "Check this" |
| Helpful or result | Mint #c5e5cb | "Done", "Worked result" |
| Reference | Pale purple #cec8f4 | "Reference" |
| Source note | Warm white #f9f6f0 with a 1 px #d4d0c8 border | "Source" |
| Problem | White with a 3 px #8b2828 left rule, #8b2828 label text (proposed) | "Needs fixing" |

Use panels sparingly: no more than two on a page or screen.

## 7. Web and print differences

| | Web and app | Print and PDF |
|---|---|---|
| Page colour | Warm white canvas, charcoal and yellow sections | White reading page, selective yellow, mint and pale purple panels |
| Muted text | #676367 | #55525b |
| Rules | #d4d0c8 | #d5d1d6 |
| Yellow | Background and the one button | Background panel only |
| Colour proof | Screen values | Screen values are not a calibrated print recipe. No CMYK is recorded. Print greyscale before relying on it. |

## 8. How the lock works

Honest account of what is a rule and what is mechanical:

| Part | What it does | Can a session ignore it? |
|---|---|---|
| Pointer chain: `AGENTS.md` design section, then `CURRENT_DESIGN_GUIDE.md`, then this file | Tells every session where the one specification is | Yes. It only works if the session reads it. |
| The six-line check at the top | Short enough to be read every time | Yes. Same reason. |
| Retirement index in the old kit pointing to `Current/` | Stops a session landing on old tokens by accident | Partly. It only helps if the session opens the old folder. |
| Checker script (not built) | Reads a finished HTML, CSS or SVG file and lists any colour or font not in this file | No for files it can read. It cannot read a PDF image or a Word file. It catches the mistake after the work is done, not before. |

Recommendation: accept the pointer chain and the retirement index now, build the checker when the form pass starts so it has a real file to prove itself on. The checker is not built and needs Brad's yes.

## 9. Accepted exceptions

None yet. Each exception needs Brad's recorded choice. Known candidates: the website's supporting pages in DM Sans (conflict 4), the website's pink and blue art colours, deep red for errors (conflict 7).

## 10. Not tested

Screen reader use, a printed proof, Word and Google Docs rendering, email rendering in Gmail or Outlook, the quarter-width clear space on every use, and the 6 mm print minimum.
