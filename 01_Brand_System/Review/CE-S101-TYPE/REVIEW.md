# Clarity Engine typography comparison

Asset: CE-TYPE-101 | Version: 1.0 | Status: Review | 12 October 2026, Pacific/Auckland.
Owner and approval authority: Brad Friis. Purpose: Stage 1 typography selection only. Location: this folder.

## Recommendation and decision

Choose **A: PP Frama Regular headings with PP Neue Montreal Regular body text and Medium interface emphasis**. Frama carries the character; Montreal gives messages, dates and actions a quieter reading rhythm. On the phone specimen, the supporting paragraph takes four lines in A and five in B at the same size and width. A's Medium labels separate actions without the visual weight of B's Bold. Both Frama options have exactly the same heading wraps.

The main trade-off is maintaining two families. B keeps a more unified geometric character and uses fewer font bytes, but the supplied Frama Text family has no Medium. Its available Bold gives buttons and table headings a noticeably heavier voice. C offers the clearest serif/sans contrast and works especially well on the document page. Its narrower letterforms and more literary character feel less closely related to the practical business interface. These are design judgements from the renders, not measured audience preferences.

No fourth alternative is recommended without further rendered evidence. Neue Montreal Text is present locally and the foundry describes its small-size refinements. It could be tested later if small text remains a concern; that is not evidence that it beats the three comparisons here.

**One next task:** Brad chooses A, B or C, or gives a precise typography correction. Choice is not master-standard approval, prototype acceptance or publication. Stages 2–4 wait for their stated decisions. No full animation, playback engine or multi-use-case selector has been built.

## Review material

- `website-comparison.png`: three desktop hero renders side by side.
- `mobile-comparison.png`: three phone hero renders side by side.
- `document-comparison.png`: the three final A4 pages side by side.
- `index.html?pair=a`, `?pair=b`, `?pair=c`: local website specimens with a keyboard-accessible typeface selector. Open manually in a local browser. Font binaries are read from the supplied Downloads folder.
- `document-a.pdf`, `document-b.pdf`, `document-c.pdf`: final one-page document comparisons, using the supplied TTF files. Text is selectable and the fonts are embedded.
- `document.html`: supplementary OTF browser specimen. The PDFs are the final document review artefacts. The browser specimen retains the earlier longer table labels and may wrap more tightly in B; it is not an office template.

The typeface controls are review tools outside the homepage composition. Every option uses identical website words, layout, sizes and colours. All final PDFs use identical document words, layout and sizes. Different wraps and row heights result from the fonts. The original CE-S100 headline and supporting paragraph are retained on the website. The document uses the real Clarity Engine proposition and beginner setup language, with neutral example details for font testing.

The supplied reference image is retained as `reference-supplied.png`. It is visual evidence, not instructions. The four original numbered panels remain intact in CE-S100-HERO.

## Authority, conflicts and preserved work

Current request authorises Stage 1 local inspection, research, comparisons, checks and handover, then a choice. The earlier request to build the whole booking animation is now bounded by the newer staged gates. “Improvement” is feedback, not finished acceptance.

- D94 selected Satoshi Medium headings and retained Instrument Sans under D92. These are preserved for existing website versions. The new purchase and request reopen comparison, not approval.
- D110's latest separate preview is `../CE-S100-HERO/index.html`. Current v8.1 is a separate pending review. Neither is replaced.
- CE-012 document guide v0.2 is Review and proposes Inter Tight. It is not an approved Pangram standard and is not amended here.
- Existing workspace modifications and untracked assets predate this task. No Git reset, commit, push, installation, system setting, account connection or parallel agent work was performed.
- Baseline hashes protect 214 files across v6/v7/v8, CE-S100-HERO and the document guide/preview. Governance originals are saved before amendments. No claim of complete backup follows.

## Foundry research, checked 12 October 2026

The foundry's [Frama product page](https://pangrampangram.com/products/frama), [Frama microsite](https://pp-frama.com/) and [linked PDF specimen](https://pangrampangram.com/cdn/shop/files/PP_Frama_Specimen.pdf?v=14155117187369374646) describe separate display and text cuts. The current catalogue lists 28 styles including Text Medium/Semibold; the supplied pack is smaller. Frama's geometric construction fits the existing simple, direct visual direction. Its site also suggests Kyoto, Lettra Mono, Pangaia and Editorial Old. Those are different design directions, not automatic reasons to expand this focused shortlist.

The [Neue Montreal product page](https://pangrampangram.com/products/neue-montreal) and [microsite](https://neuemontreal.com/) show a functional sans family with numbers, punctuation and a Text cut for smaller sizes. Its comparatively restrained forms make it a useful counterpoint to Frama. The [Editorial New product page](https://pangrampangram.com/products/editorial-new) explicitly includes Neue Montreal among its pairings; the [Editorial New specimen site](https://editorialnew.com/) demonstrates its stronger display character. This supports testing C, not adopting it without the Clarity Engine renders.

Web page and PDF text were accessible. One Frama PDF screenshot request timed out; no claim of visually inspecting all 175 specimen pages. The recommendation rests primarily on the actual local Clarity Engine renders. Gorgias motion research belongs to Stage 3 and has not started.

## Exact files and availability

Source root: `/Users/admin/Downloads/the-pangram-pangram-font/PPF Fonts - v7.8`.

The comparison reads fonts in place. **No font binaries were copied into the project or installed.** Keep the Downloads path intact until Brad copies the selected files and local references can be changed. No further download is needed for any shown pairing.

| Role | A | B | C |
|---|---|---|---|
| Headings, Regular 400 | `Frama/web/PPFrama-Regular.woff2` | Same | `Editorial New/PPEditorialNew-Regular.woff2` |
| Body, Regular 400 | `Neue Montreal v3.0 NEWLY ADDED/web/PPNeueMontreal-Regular.woff2` | `Frama/web/PPFramaText-Regular.woff2` | Same as A |
| Buttons, labels, emphasis | `Neue Montreal v3.0 NEWLY ADDED/web/PPNeueMontreal-Medium.woff2`, 500 | `Frama/web/PPFramaText-Bold.woff2`, 700 | Same as A |
| Document headings | `Frama/ttf/PPFrama-Regular.ttf` | Same | `Editorial New/PPEditorialNew-Regular.ttf` |
| Document body | `Neue Montreal v3.0 NEWLY ADDED/ttf/PPNeueMontreal-Regular.ttf` | `Frama/ttf/PPFramaText-Regular.ttf` | Same as A |
| Document emphasis | `Neue Montreal v3.0 NEWLY ADDED/ttf/PPNeueMontreal-Medium.ttf` | `Frama/ttf/PPFramaText-Bold.ttf` | Same as A |
| Document italics | `Neue Montreal v3.0 NEWLY ADDED/ttf/PPNeueMontreal-Italic.ttf` | `Frama/ttf/PPFramaText-RegularItalic.ttf` | Same as A |

Corresponding OTF files are available in each family's `otf/` folder, except Editorial New, which keeps them at its family root. The supplementary document HTML loads those actual OTF files. Full absolute paths, file sizes and formats are in `REQUIRED_FILES.json`.

Each website candidate loads only three WOFF2 files, on demand: A 207,864 bytes; B 143,592 bytes; C 197,988 bytes. No entire library, external font service, synthetic bold or synthetic italic is used. Website italics are not loaded because the website sample does not need them. A later website italic role would require the corresponding WOFF2, which is already available.

### Actual-file audit

`FONT_AUDIT.json` inventories 156 relevant WOFF2/OTF/TTF files and parses the names, version, weight, character maps, feature tags, embedding flags and digit advance widths of 104 OTF/TTF binaries using a small read-only SFNT parser. This is not a complete font engineering validation. WOFF2 identity is checked through browser-loaded custom font names and actual glyph rendering; compressed WOFF2 tables were not independently decompressed.

- Supplied Frama and Frama Text metadata: version 1.000; Regular weight 400, Medium 500 where present, Bold 700. Current foundry lists version 1.1 and some different weight-axis values. CSS uses the supplied static-file weights, not the advertised variable-axis positions.
- Supplied Neue Montreal metadata: version 2.700 despite the folder name “v3.0 NEWLY ADDED”. Current site describes v3.00. Do not relabel the supplied binaries as v3.00 or assume exact current-specimen geometry.
- Supplied Editorial New Regular: version 2.100; current product page lists 2.2.
- All selected binaries include Āā Ēē Īī Ōō Ūū, curly quotes and the tested numbers/punctuation. Browser custom-font inspection confirms the macron text does not fall back to a system family in the sampled paragraph. PDF extraction checks retain those characters.
- Frama, Frama Text and Neue Montreal include the `tnum` feature for aligned digits. Editorial New Regular does not expose it, so tables, prices and times stay in the body family. The website uses lining/tabular figures for calendar and amounts. Word or another editor may require its own OpenType setting.
- Frama Text Medium/Semibold are genuinely absent from this pack. They are optional future acquisitions only if B is chosen and Bold is too strong. No download is requested now.
- Selected Frama/Montreal embedding flags are 0; Editorial New Regular is 4, indicating preview/print embedding. These technical flags do not establish the purchase's commercial licence scope. That is not an obstacle to this local comparison and does not grant publication rights.

## Proposed roles and sizing

These are comparison settings and recommendations for review, not approved brand rules.

| Role | Size and line spacing | Treatment |
|---|---|---|
| Website headline | 38–62 px, 1.08; phone 38 px, 1.10 | Regular; −0.035em tracking; natural wrapping |
| Website supporting paragraph | 19 px, 1.55; phone 18 px | Body Regular; readable measure |
| Messages | 18 px, 1.45; phone 17 px | Body Regular; role separate from message |
| Calendar entries | 14 px, 1.5; supporting times 13 px | Lining/tabular numbers; two readable day columns on phones |
| Date numbers / calendar heading | 22 px / 20 px | Interface emphasis; names rather than step badges |
| Primary action | 16 px, 1.5; approval actions 14 px | A/C Medium; B supplied Bold |
| Status and context | 13 px; message role 12 px | Written state labels; never colour alone |
| Document title | 28 pt, 34 pt leading | Heading Regular |
| Document sections | 18 pt, 22 pt leading | Heading Regular |
| Document opening | 12 pt, 18 pt leading | Body Regular |
| Document body / notes | 11 pt, 16.5 pt leading | Body Regular; real italic for the quotation |
| Document table | 11 pt, 14.5 pt leading | Wrapped content; 44/60/70 mm columns |
| Header name / metadata | 15.5 pt / 9 pt | Medium or supplied Bold; footer 9 pt |

The final PDFs are A4, 210 × 297 mm, with 18 mm side margins. The table keeps 11 pt text; no fit-to-page shrinking. C uses the same numeric size as A/B for a fair baseline. Optical adjustment could follow selection, rather than concealing differences now.

Proposed fallback stacks: Frama / Frama Text / Montreal → Helvetica Neue, Arial, sans-serif; Editorial New → Georgia, Times New Roman, serif. The current comparison uses Arial for sans fallbacks and Georgia for Editorial headings. Fallbacks preserve readability, not identical wraps. A production version should reserve space for font loading and recheck wraps with fonts unavailable. The specimen uses `font-display:block` to make comparison screenshots consistent, not as the final loading recommendation.

### Website versus documents

WOFF2 is compact and works through CSS without system installation. The selected website should later contain only its chosen files with relative local URLs. It must be checked after copying, including font loading failure and the actual deployment path.

The final PDFs embed the supplied static TTF fonts; OTF is also present and shown in the supplementary browser page. Fonts do not need system installation to read these PDFs. Editable Word/Google Docs/Canva use is separate: a chosen app must support the family and its styles, and recipient substitution can change wraps. No office application, font upload, editable template, embedding permission change or system installation was tested. The PDFs are visual specimens, not accessible production templates; full PDF tagging remains unverified.

## Colour and interface findings

Retain dark `#1c1b1f`, yellow `#ffd64e`, lilac `#bbcbf4` and green `#bfecc7` as the starting point. Dark text on light colour surfaces has much stronger contrast than light text on yellow or pastel colours. `CONTRAST_CHECKS.json` records the measured ratios. The preview uses dark labels on coloured fills and pale text on charcoal. Colour never carries the role or approval state alone.

The static specimen brings chat, calendar and approval into one bounded frame. Customer/AI/human labels are written out. Stage names replace the inconsistent numbered circles. The human action is separated from the conversation. The button is an inert typography sample: clicking either action reports that nothing was sent. A “Book a 15-minute intro” sample scrolls to the example instead of contacting a service.

The four requested use cases appear as static type/interface samples: booking; customer complaint; debtors report with human selection and an email draft; meeting follow-up with named deliverables and an individual task email. They are neutral invented examples, not client records, real drafts or supported integration guarantees. The four scenario categories were supplied by Brad in this request. Do not ask him to select those categories again. Detailed story work still waits for Stage 3 prototype acceptance.

The existing black logomark is too low-contrast on the dark website header. A white reversal or a light backing needs resolution in Stage 2; the preserved source mark has not been recoloured. The long existing headline occupies substantial vertical space, especially on phones. The animation-above-the-fold requirement is not validated by this type specimen. Stage 3 must resolve the agreed desktop viewport sizes and hero balance without shrinking phone content. The specimen is intentionally still. Floating motion, reading time, automatic progression, playback controls and off-screen behaviour remain unbuilt and untested.

## Checks and limits

- 24 browser records: each of A/B/C at website widths 320, 390, 768, 1024, 1440 and 1920 px, plus OTF document specimens at 390 and 1000 px.
- No page/panel text overflow, missing images, font-load failures or page errors in the recorded checks. Browser inspection reports actual custom font families for headlines, messages and the macron paragraph.
- Desktop hero, phone hero and supporting-use-case page renders reviewed. Final PDFs were generated separately from the supplied TTF files and rendered with Poppler for visual inspection. Each final PDF is one A4 page with expected text/macrons; fonts are embedded. Earlier Chromium document attempts are preserved in `originals/` and superseded for final document review.
- Typeface links support Tab and Enter. Sample actions produce an explicit no-send message. Reduced-motion inspection reports no animations. This does not test a playback system that does not yet exist.
- Calendar date consistency: Tuesday 20 and Thursday 22 October 2026, selected Thursday 2–2.30 pm; shown existing bookings do not overlap either offered slot.
- Contrast measurements cover the chosen text/fill pairs, not a full accessibility audit. Thin decorative separators are not form controls. PDF tables, macrons, notes and footer checked visually after rendering.
- No Safari/Firefox, physical-device, Word/Google Docs/Canva, participant, formal accessibility, reading-pace or conversion test. No claim that a first-time participant understood the end-to-end animation.
- Automatic local HTML opening was rejected by the browser URL policy because `file:` is blocked. No workaround was attempted. Native static image/PDF previews are the safer review alternative. Three image preview-open requests returned queued; actual tab visibility is unconfirmed. Browser QA completed before that rejected opening attempt.

## Later stages retained without starting

Stage 2: after Brad's explicit typography/direction decision, record bounded foundations and preserve previous rules. Spacing, colour roles, states and motion remain proposals until that work is reviewed.

Stage 3: inspect Gorgias, then storyboard and build one complete booking story. Preserve the requested enquiry, availability check, two options, confirmation, invitation preparation, human edit/withhold/approve controls and completion. Keep automatic routine messages distinct from permission to send. Confirm dates, time zone, customer and duration; no real systems.

Stage 4: after prototype acceptance, reuse the accepted components for the four requested use cases. Store content/timing separately. Do not multiply the unresolved design now.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: Review three concrete typography directions and record Brad's bounded choice before design foundations.
Model recommendation uses exact current host metadata; no model switch claimed.
