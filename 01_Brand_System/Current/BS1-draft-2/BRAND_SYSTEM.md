# Clarity Engine Brand System, BS1 draft 2

**Note, 29 October 2026 (S326):** the kit in `01_Brand_System/Current/` is the one current brand (D-ONEBRAND-325-9d2c). Where this draft disagrees, the kit wins: colours from `../COLOUR_IDENTITY/DIRECTION_A/values.md` (the #ffd64e yellow and v1.0 colours here are retired), fonts from `../FONT_DECISION.md` (section 2's use-by-use hold rows no longer apply), logo from `../LOGO_BRAND_KIT/LOGO_RULES.md`. Type sizes, print page and web widths in sections 2d and 4 still apply.

Status: Review (draft). Not accepted as a whole. **Fonts locked by Brad on 28 October 2026 (`../FONT_DECISION.md`, D-FONTS-LOCKED-304-9d2c): PP Frama Regular headings, PP Neue Montreal Regular, Medium and Italic.** Colours are under expert review before sign-off (`00_Governance/Sessions/Prompts/2026-10-28-304-9d2c_COLOUR_REVIEW.md`). CE-S304-BRANDBASICS-20261028-9d2c. 28 October 2026.

Name: "BS1 draft 2" is the version of this file. Draft 2 adds the purchased Pangram Pangram fonts (section 2). Draft 1 is kept unchanged beside it. It is not the same thing as "Web and print style guide v1.0", which is the older PDF this builds on. When Brad accepts, the accepted copy is renamed "BS1 accepted" with the date and its hash recorded. Later changes become BS2, never edits to an accepted file.

How to read the tags: **(guide)** means the value comes straight from the style guide Brad designated on 28 October 2026. **(website)** means it comes from the unfinished website working copy. **(proposed)** means no source has it, I suggest it, and Brad decides. Open decisions are listed in `../CONFLICTS.md`.

## Before you make anything visual (six lines)

1. Colours come only from section 1. A colour that is not in the table is wrong.
2. Fonts come only from section 2c, for where you are working. Never copy a PP font file anywhere without a confirmed permission.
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

### 2a. Three separate questions (kept apart on purpose)

| Question | Answer today | Evidence |
|---|---|---|
| Was a font pack bought? | Yes, by Brad. Pangram Pangram pack, `PPF Fonts - v7.8`, in `/Users/admin/Downloads/the-pangram-pangram-font/`. No receipt or licence document is in that folder (searched 28 October). The only extra file, `FSP mockup link.pdf`, is a mockup download link and says nothing about licence; its name suggests the Foundry Starter Pack, which is not proof of the plan. | Folder listing; `CE-S106-DOCSYSTEM-20261012-a91c/background/LICENCE_AND_SOURCES.md` |
| Were the fonts selected? | Yes. On 12 October Brad approved option A: PP Frama Regular for headings, PP Neue Montreal Regular for reading text, Medium for emphasis (D112). Italic is in the pack. | `CE-S102-FOUNDATIONS/APPROVAL_RECORD.md` line 6 |
| Is each use permitted? | Not confirmed for any production use. The plan bought is unknown and the earlier record says embedding and sharing have conditions. I could not re-read the live licence on 28 October (the foundry's site refused the request). | `LICENCE_AND_SOURCES.md`, bullets 3 to 6 |

One record disagrees. The style guide you designated on 28 October names Satoshi Medium and Instrument Sans (`GUIDE_TEXT.md`, page 3), and the website working copy uses them. They were adopted on 10 to 11 October while the Pangram fonts were unavailable; you bought the pack and chose the PP pair on 12 October. Your instruction of 28 October says the PP pair is the pairing for the website and media. This draft follows that instruction and the 12 October approval. The guide v1.0 stays unchanged; this specification supersedes its font choice only if you accept it (conflict 4).

### 2b. The brand fonts (selected)

| Role | Font | File in the pack (read in place, not copied) |
|---|---|---|
| Headings | PP Frama Regular, weight 400 | `Frama/web/PPFrama-Regular.woff2`; desktop `Frama/otf/PPFrama-Regular.otf` |
| Reading text | PP Neue Montreal Regular, weight 400 | `Neue Montreal v3.0 NEWLY ADDED/web/PPNeueMontreal-Regular.woff2` |
| Emphasis, labels, buttons | PP Neue Montreal Medium, weight 500 | `.../web/PPNeueMontreal-Medium.woff2` |
| Italic (titles, terms) | PP Neue Montreal Italic | `.../web/PPNeueMontreal-Italic.woff2` |

Only these four faces are brand fonts. The other weights and families in the pack are not part of the brand. Do not use PP Frama in bold or italic; the approval is Regular only.

Tested 28 October 2026: all four faces load in a browser and render on the review sheet. Tested on this Mac only. Not tested: how PP Frama wraps against the guide's heading sizes (the sizes below were set for Satoshi), Windows, and phone.

### 2c. Where each use stands

| Use | Font to show | Permission | What to do now |
|---|---|---|---|
| Review sheet and proofs on Brad's Mac | PP pair, read from the pack in place | Personal proofing, as earlier records already did | Allowed. |
| Website files | PP pair once permitted; today Satoshi and Instrument Sans stay | Unconfirmed: needs the web licence for the plan bought | Do not upload or copy PP files into the website. Do not restyle the website. |
| PDFs Brad makes | PP pair once permitted | Unconfirmed: embedding has conditions | Hold. A PDF today embeds Satoshi and Instrument Sans (licence confirmed). |
| Discovery form on Brad's Mac | PP pair once permitted; Helvetica Neue today | Unconfirmed for app use | The form pass links the pack in place only if Brad confirms; otherwise Arial. |
| Word, PowerPoint, editable templates | PP Frama (headings), PP Neue Montreal (reading) | Brad's decision D-DOCFONTS-316-9d2c, 29 October 2026. Word and PowerPoint name the fonts and do not carry them; font files must not go to clients until the licence is read | Built in the PP pair. Sending a file outside waits for the licence check. |
| Email | PP pair, with Arial as a hidden backup at the end of the font list | Email shows only fonts on the reader's computer | Draw and check the design in the PP pair; keep the backup font. |
| Anything given to a client, printer or designer | No font files | Unconfirmed; the pack licence is Brad's | Give the finished file, never the font. |

Fallback chain wherever the PP pair is permitted: PP Frama, then PP Neue Montreal, then the device sans-serif (headings); PP Neue Montreal, then the device sans-serif (reading). Email adds Arial as a hidden backup. The Satoshi and Instrument Sans files stay where they are and are the licensed stand-in until permission for the PP pair is confirmed; they are not part of the brand once it is.

What would unlock production use (Brad's part): the order number, the plan name and the licence terms from the Pangram account or receipt email. Then one line per use above can be changed from "unconfirmed" to "allowed", with the evidence recorded.

### 2d. Heading scale and spacing

The sizes are the guide's. They were specified for Satoshi; PP Frama is a different width, so each size is a starting rule to re-measure in the finished output.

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

None yet. Each exception needs Brad's recorded choice. Known candidates: the website staying on Satoshi and Instrument Sans until the PP licence is confirmed, the website's supporting pages in DM Sans (conflict 4), the website's pink and blue art colours, deep red for errors (conflict 7).

## 10. Not tested

PP Frama at the guide's heading sizes, the PP files on Windows and phones, the live Pangram licence terms (site refused the request), screen reader use, a printed proof, Word and Google Docs rendering, email rendering in Gmail or Outlook, the quarter-width clear space on every use, and the 6 mm print minimum.
