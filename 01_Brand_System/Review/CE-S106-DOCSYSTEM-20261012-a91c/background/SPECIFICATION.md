# Clarity Engine document system specification

Asset: CE-DOC-106 | Version: 1.0.1 | Status: Review | 12 October 2026, Pacific/Auckland.
Owner and approval authority: Brad Friis. Local scope authority: current complete-document-system brief, copied in USER_BRIEF.txt. Adoption evidence: NOT CONFIRMED.

## Direction and source priority

Use the current website’s charcoal, warm paper, yellow, lilac and pink, adapted to reading. Use D112’s selected pairing, not the older Inter Tight proposal or v8’s legacy DM Sans declaration. Website v8 remains a checked visual source, not an approved document standard. D112 and the latest logo hold forbid replacement, recolour and reversal. Original source features are reconciled in SOURCE_COMPONENT_MAP.md; none is silently dropped.

## Page geometry and reading grid

A4 portrait: 210 × 297 mm. A4 landscape: 297 × 210 mm. Both: top inset 14 mm, bottom inset 12 mm, sides 18 mm. Content width 174 mm portrait, 261 mm landscape. Header minimum 12 mm including 4 mm bottom padding; 9 mm gap to body. Footer 4 mm top inset after rule, 7 mm margin above; its body boundary is checked before export. Header/footer remain in the safe area. No bleed or crop marks. No guaranteed duplex recto openings.

Portrait two-column grid: (174 - 8)/2 = 83 mm each, 8 mm gutter. Landscape: (261 - 8)/2 = 126.5 mm. Three columns: 52.67 mm portrait or 81.67 mm landscape with two 8 mm gutters. Use two columns for short comparisons and source notes; ordinary reading paragraphs stay single-column, maximum 70ch. On narrow screens columns stack in source reading order.

Shared spacing scale: 2, 4, 6, 8, 12, 18 mm. Specific optical gaps (1, 3, 5, 7, 9, 10, 15 mm) are defined in component rules and may not be invented ad hoc. Main text 11 pt = 14.67 CSS px, 16.5 pt leading = 22 px. Small-screen body 16 px minimum. H1 28 pt = 37.33 px; H2 20 pt = 26.67 px; H3 14 pt = 18.67 px. Cover 42 pt = 56 px. Do not copy website display sizes into documents.

## Colour roles and permitted pairings

| Role | Exact value | Permitted use / pairing | Working example |
|---|---|---|---|
| Main text, links, connectors | #1c1b1f | On white, paper, yellow, lilac, pink or sand. Links underlined; yellow #ffd64e hover and keyboard-focus background on screen, dark text and visible focus outline. | All pages, diagrams, actions |
| Secondary text | #555057 | On white or warm paper only. | Subtitle, caption, footer |
| Paper / working surface | #f9f6f0 / #ffffff | Covers / printed reading pages. | Catalogue cover, report |
| Decorative rule | #d4d0c8 | Separation only. Never sole field boundary. | Header/footer and row rules |
| Meaningful boundary | #77717b | On white/paper; focus uses charcoal. | Answer fields and help |
| Cover / section / key finding | #ffd64e | Charcoal text and borders. Optional short highlighted phrase. | Cover block, section opener, finding |
| Table header / selected diagram / speech | #bbcbf4 | Charcoal text, outline and labelled meaning. | Catalogue pp6,8,10 |
| Supporting quote/image note | #f9daf3 | Charcoal text; optional accent only. | Permitted variant; swatch p4 |
| Quiet supporting surface | #eae7e1 | Charcoal text, limited supporting area. | Screen surrounds; neutral note |
| Dark inset | #1c1b1f | White #ffffff main and paper #f9f6f0 supporting text. Black logo in separate light header. | Catalogue cover |
| Genuine digital action | #ffd64e | Charcoal label/border; white secondary action. | Catalogue p15, workbook p4 |

Palette specimens use a 5 mm colour chip with a .3 mm meaningful boundary, 2 mm gap to the dark label, 4 mm cell padding and three columns. Labels and hex values remain dark on white even when printing without backgrounds. Eyebrows are charcoal words plus a yellow rule. Key findings use charcoal on yellow; supporting notes may use a rule only. Diagram action nodes are white, decision nodes yellow and selected/review nodes lilac, with named meaning. Connectors are charcoal. Quotes use charcoal type and rule; optional pink supporting note. Use colour at important openings or decisions, not as a quota. Keep long body text, references and answer fields white. No green, gradients, glass or decorative icons are introduced.

RGB hex values are the digital master. PDFs are RGB, not press-certified CMYK. Converting RGB to ink values depends on paper, press and the printer’s colour profile; there is no truthful universal CMYK equivalent. For commercial print, ask the printer to proof the conversion without changing the digital master. For office print, white paper, readable dark labels and borders survive missing backgrounds. Greyscale may merge yellow/lilac/pink; words, shape and labels must retain meaning. Physical print not performed.

## Logo and typography evidence

Authoritative mark: Clarity_Engine_Transfer/01_Brand_Sources/Logomark_Black_MASTER.png. Candidate copy is byte-identical. Current website mark is checked against it. No cropping, rotation, opacity change, recolour, filter inversion or replacement artwork. The former decorative iris bleed and reversed dark marks are held under D112. Rule-dot motif remains as a small decorative separator; it is not a new logo.

D112 selects PP Frama Regular 400, version 1.000; PP Neue Montreal Regular 400 / Medium 500 / genuine Italic 400, version 2.700. Folder label v3.0 is not the binary version. FONT_AUDIT_CURRENT.json rechecks exact TTF names/weights/cmap/technical embedding flags and WOFF2 fingerprints. All tested Māori macrons and punctuation are present. fsType=0 is technical information, not licence permission.

Portable outputs deliberately request Helvetica Neue/Arial, without purchased fonts or network font services. The separate LOCAL_FONT_PROOF.html reads original supplied WOFF2 files in place. It is local proofing only and is not a portable deliverable. Browser font records name the faces actually used. No purchased font binary is installed, copied, subsetted or embedded into a PDF by this package.

Purchase-specific licence scope remains unconfirmed: licensee, order/tier/date, applicable accepted terms, active term and project allocation, document subsetting, offline editable HTML and client redistribution. Current foundry Starter Pack offers plan-limited commercial uses; it is inaccurate to declare all pack fonts personal-only. General EULA embedding/distribution conditions do not establish this purchase’s entitlement. Hold only affected font embedding/copying/distribution. Check LICENCE_AND_SOURCES.md for checked official references and precise limits.

## Production, reuse and validation

The existing Discovery_Pack_Tool production route is HTML, with browser PDF export; its document.css and pack.mjs are source evidence. This candidate provides the same HTML/PDF route without changing that builder or its interface. Four editable template HTML sources inherit shared/document.css and shared/document.js. build.py provides reusable page(), table(), field(), step(), call() and diagram source functions; the examples and catalogue inherit those functions. The shared stylesheet and runtime are versioned once. No framework or dependency was installed.

Use templates as complete family starting points; retain only components the content needs. Fill {{business.name}}, {{business.owner_name}}, {{business.systems}}, {{project.name}} and the additional {{document.date}} from checked answers. Replace neutral planning/sample content with supported business content. Do not leave sample claims in a real report. Keep background handling and permissions separate from the reader’s minimum action instructions. The client remains recipient, Clarity Engine remains preparer. No client logo without explicit authority.

Reports: optional cover, contents when substantial, finding/evidence/decision, sources and index only if useful. Workbooks: compact first page, business/experience/people/tools/privacy/setup before task; Do this / Check this / Expected result; answer space and help. Quick guide: one purpose, ordered actions, check and help. Landscape comparison: common criteria and a written recommendation. Quotes/invoices/commercial terms require their own content and approval checks; this package supplies visual rules only.

Editorial pages use deliberate fixed compositions. They do not automatically paginate arbitrary long content. Overflow must fail the build review. Flowing long tables use native repeated thead; editorial continuations reconstruct the header/caption with matching columns. Long rows must be rewritten into meaningful smaller records. Do not set overflow:hidden or reduce type to make content fit. Changed content needs rebuilt PDF inspection and updated contents/index numbers.

Images: prefer editable SVG for diagrams; photo target 300 ppi at placed size (150 ppi only with recorded exception); screenshots target at least 2 pixels per CSS pixel at capture size and readable labels at output size. Current 1536 px photographic-style artwork is above 200 ppi across 174 mm, below 300; it demonstrates treatment and is not certified photo production. Record source, date, rights and caption. No essential message relies on pixels alone. Catalogue image specimens use three rows with 50 mm caption rails, 8 mm gutters and 116 mm visuals, 6 mm row gaps, 5 mm top padding and .3 mm rules. Rows stack caption then visual below 820 px. The image-row illustration keeps a 480 px drawing, 15 px labels, a keyboard-scrollable region and visible scrolling help. The photograph, screenshot and editable illustration retain separate figure numbers and sources. Narrow-screen diagrams retain a 640 px drawing with a keyboard-focusable scroll region and complete written equivalent; labels are not scaled into tiny text. Dark screen covers adapt to paper with dark text in PDF/print.

Every PDF gets checked page count, A4 size, extractable text/macrons, fonts, page bounds, actual outline targets, internal annotations and relative external file links. Browser checks cover assets, overflow, 320/390/768/1200 px, keyboard actions, visible help, download result, offline/moved package and font unavailability. Automated checks cannot judge composition, image crop, phrase clarity, logical reading order or appropriate permission; human visual/source inspection remains mandatory. Chromium-generated PDF tags are not a PDF/UA certification.

## Adoption and amendments

1. Brad reviews REVIEW_INDEX.html, complete catalogue, samples, specification and limits. Record acceptance or specific corrections, date, exact version, scope and evidence in ADOPTION_RECORD.md. Default remains Review.
2. Accepting this candidate does not change the website, approved masters, live builder, client documents or publication state. Each integration needs bounded authority and comparison with current target fingerprints. Preserve originals and concurrent edits.
3. Before branded font distribution, record the purchase-specific evidence and permitted embedding method. Rebuild all affected outputs, rerun font/wrapping/page-number tests and inspect every page. Do not convert the fallback silently into the final brand font.
4. Versions use major.minor.patch. Major changes break template structure or roles; minor adds components; patch corrects a defect without changing the contract. Keep a changelog, tested browser/export version, affected outputs and approval scope. A rewrite returns to Review unless Brad explicitly approves it.
5. An exception records document, rule, reason, owner, scope, expiry/review date and approval evidence. Accessibility, truthfulness, permission and human authority are not waived by a visual exception. No exception is auto-approved.
6. Later tools may validate version tags and component CSS usage; this candidate’s validator flags divergence and missing files. It does not enforce styling across unconverted documents. Update all affected templates in a bounded integration, then compare and inspect.

## Component catalogue contract

All entries below inherit these rules. Their own geometry and behaviour override only explicitly named defaults. The editable examples are the source HTML plus shared implementation, not flattened screenshots.

**G1.** All profile dimensions use print units. CSS screen conversion: 1 pt = 1.3333 CSS px; 1 mm = 3.7795 CSS px at 96 dpi. Screen layout below 820 px reflows to one column with 20 px sides and at least 16 px body text. Physical display size varies.

**G2.** Charcoal #1c1b1f on white #ffffff, paper #f9f6f0, yellow #ffd64e, lilac #bbcbf4, pink #f9daf3 or sand #eae7e1. Secondary #555057 on white/paper. Rules #d4d0c8 decorative only; #77717b for meaningful control boundaries. No lime, gradients, glass or decorative icons.

**G3.** One shared document.css and document.js; source sections use semantic headings/lists/tables/labels. Main text 11 pt/16.5 pt. h1-h3 selected Frama 400; body Montreal 400; strong Montreal 500; em genuine Montreal Italic 400. Portable package explicitly uses Helvetica Neue/Arial and is not final branded font adoption.

**G4.** No clipping, line clamping or ellipsis. Long editorial content requires a new designed page. The render validator checks body/footer overlap, page bounds, missing assets and link targets. Adding content can change pagination; rebuild and inspect every affected PDF page.

**G5.** Keep headings with two following lines; widows/orphans three; short figures/callouts stay together. Fixed editorial pages have deliberate breaks. Shared validation flags overflow instead of silently cutting content. Tables use their additional row rules.

**G6.** Meaning must survive greyscale, backgrounds disabled, no JavaScript and no hover. Essential image/diagram information has a written equivalent; charts have data tables. Keyboard focus must be visible. Screen-reader and PDF/UA conformance require separate human/tool checks; browser tags alone are insufficient.

**G7.** HTML is the editable production source. Chromium exports selectable-text PDFs; postprocessing adds checked outline and relative cross-document links. PDF/print removes script-only buttons and preserves instructions. No Word, Google Docs, Canva, InDesign or slide template fidelity is claimed; no DOCX file or Office testing is part of this HTML/PDF route.

**G8.** Candidate CE-DOC-106 v1.0.1 remains Review. User brief authorises local design/build/testing only. Brad Friis approves adoption. Original masters unchanged; no client distribution/publication. All reusable profile fields use established placeholders; sample numbers are neutral planning inputs, not BOOST evidence.

### C01. Cover page

- **Purpose:** Orient a longer report and name the recipient.
- **Simpler option:** Use a compact first page for a short guide.
- **Exact rules:** 42 pt/44.52 pt Regular heading; 155 mm title width; 8 mm after title; 13 pt/18.85 pt subtitle; 12 mm before metadata. Warm paper or dark inset with a separate light logo header.
- **Short and long content:** Allow four title lines; move extra detail to subtitle. Never clip. If still crowded, create a compact first page.
- **Page breaks and overflow:** Keep entire composition on one page; no decorative logo crop.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .cover, .cover h1, .cover-meta
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 1](../samples/component-catalogue-REVIEW.html#cat-cover).

### C02. Compact first page

- **Purpose:** Start a practical document immediately.
- **Simpler option:** Use a cover only when recipient and context need their own page.
- **Exact rules:** 28 pt/31.36 pt title; 9 pt uppercase eyebrow; 4 mm after eyebrow; 5 mm after title; 13 pt/18.85 pt introduction with 8 mm after.
- **Short and long content:** Wrap title up to four lines; introduction at most three sentences.
- **Page breaks and overflow:** Keep title, introduction and first body paragraph together.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .page-title, .eyebrow, .lede
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 5](../samples/component-catalogue-REVIEW.html#cat-compact).

### C03. Section opener

- **Purpose:** Mark a substantial new part.
- **Simpler option:** Use a normal section heading for short sections.
- **Exact rules:** 70 pt/70 pt section number; 36 pt/43.2 pt heading; light yellow surface; unchanged black logo directly on the page, with no boxed background or extra inset; 15 mm before section note.
- **Short and long content:** Number is one or two digits; title three lines maximum.
- **Page breaks and overflow:** Own page; omit when it creates a mostly redundant separator.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .opener, .section-number
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 16](../samples/component-catalogue-REVIEW.html#cat-opener).

### C04. Landscape page

- **Purpose:** Give wide comparisons readable columns.
- **Simpler option:** Split a narrow table or use prose first.
- **Exact rules:** 297 × 210 mm; 18 mm sides; 261 mm content; 14 mm top/12 mm bottom; same type as portrait.
- **Short and long content:** Wide content remains readable; long content continues on another landscape page.
- **Page breaks and overflow:** Whole document is landscape in the tested comparison; mixed orientation is defined by named @page but untested as a final mixed document.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .page.landscape
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 2](../samples/component-catalogue-REVIEW.html#cat-pages).

### C05. Logo placement

- **Purpose:** Make the document recognisable.
- **Simpler option:** Use the unchanged standalone mark with separate brand text when artwork cannot fit.
- **Exact rules:** Original PNG bytes, 1987 × 2048 px; width 10 mm, automatic height 10.307 mm; 2.65 mm name gap follows website arrangement; 4 mm clearspace around identity group; no less than 8 mm standalone mark.
- **Short and long content:** Never wrap the name; header may wrap its separate running title.
- **Page breaks and overflow:** Keep on light surface; dark inset never includes a reversed logo. No new lockup artwork or type decision.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .brand, .brand img
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 5](../samples/component-catalogue-REVIEW.html#cat-compact).

### C06. Document title

- **Purpose:** State the purpose.
- **Simpler option:** Shorten the title before reducing type.
- **Exact rules:** 28 pt/31.36 pt Regular; -0.025em tracking; 165 mm maximum; 5 mm below.
- **Short and long content:** Up to four lines; subtitle takes secondary information.
- **Page breaks and overflow:** Keep with introduction and two body lines.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** h1, .page-title
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 3](../samples/component-catalogue-REVIEW.html#cat-type).

### C07. Subtitle and introduction

- **Purpose:** Explain what the reader will do.
- **Simpler option:** Use one plain sentence for familiar work.
- **Exact rules:** 13 pt/18.85 pt Regular; secondary on white/paper; 62ch maximum; 8 mm below.
- **Short and long content:** One to three sentences; longer explanation becomes body text.
- **Page breaks and overflow:** Keep with title, allow following body on next page only after a meaningful introduction.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .lede
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 3](../samples/component-catalogue-REVIEW.html#cat-type).

### C08. Eyebrow

- **Purpose:** Name the document purpose or section.
- **Simpler option:** Omit when the heading already says enough.
- **Exact rules:** 9 pt/13.5 pt Medium, uppercase, +0.08em; yellow 8 × 1.6 mm rule, 3 mm gap; 4 mm below.
- **Short and long content:** Two short words to one short line; two lines maximum.
- **Page breaks and overflow:** Keep with following title; the yellow rule is decorative and labelled words remain readable without it.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .eyebrow
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 5](../samples/component-catalogue-REVIEW.html#cat-compact).

### C09. Heading hierarchy

- **Purpose:** Show reading order.
- **Simpler option:** Use three levels for most documents.
- **Exact rules:** H1 28/31.36 pt; H2 20/24 pt; H3 14/18.2 pt Frama 400. H4 11/15.4 pt Montreal 500; H5/H6 10/14 pt 500, H6 underlined. H2 8 mm above/3 below; H3 6/2; H4-H6 4/2.
- **Short and long content:** Do not skip levels. H5/H6 reserved for technical appendices; never shrink essential content below 11 pt.
- **Page breaks and overflow:** break-after:avoid; keep with at least two lines. A heading must not be the last visible item on a page.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** h1–h6
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 3](../samples/component-catalogue-REVIEW.html#cat-type).

### C10. Paragraphs

- **Purpose:** Carry the explanation.
- **Simpler option:** A short list helps genuinely parallel actions.
- **Exact rules:** 11 pt/16.5 pt Regular; charcoal; 70ch maximum; 3 mm between paragraphs; no first-line indent.
- **Short and long content:** Allow natural wrapping; split long subjects into clear paragraphs.
- **Page breaks and overflow:** orphans:3; widows:3; editorial pages fail export validation if they overflow. No hidden overflow.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** p
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 3](../samples/component-catalogue-REVIEW.html#cat-type).

### C11. Emphasis

- **Purpose:** Make one important phrase easier to find.
- **Simpler option:** Rewrite the sentence when most of it needs emphasis.
- **Exact rules:** Montreal Medium 500 for strong; genuine Italic 400 for em; short yellow highlight with charcoal text and 0.12em side padding. No synthetic weights or italics.
- **Short and long content:** Short phrases; never mark whole paragraphs.
- **Page breaks and overflow:** Keep phrase in reading order; colour does not replace words.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** strong, em, mark
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 3](../samples/component-catalogue-REVIEW.html#cat-type).

### C12. Lists

- **Purpose:** Group related points or ordered actions.
- **Simpler option:** Use a sentence for one item.
- **Exact rules:** 11/16.5 pt; 6 mm list inset, 1 mm item inset; 2 mm item spacing.
- **Short and long content:** One action per item; avoid nested lists deeper than two levels.
- **Page breaks and overflow:** A long item can flow with three-line widow/orphan rule; do not keep a whole long list on one page.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** ul, ol, li
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 3](../samples/component-catalogue-REVIEW.html#cat-type).

### C13. Checklists

- **Purpose:** Record independent checks.
- **Simpler option:** Use numbers when order matters.
- **Exact rules:** 4 × 4 mm empty boxes; .3 mm charcoal border; 8 mm text inset; body type and item spacing.
- **Short and long content:** Wrap beside the box, never underneath it.
- **Page breaks and overflow:** Split between items; a tick records a check, never permission.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .checklist
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 3](../samples/component-catalogue-REVIEW.html#cat-type).

### C14. Header and running title

- **Purpose:** Identify the document on every page.
- **Simpler option:** Omit redundant metadata.
- **Exact rules:** 12 mm minimum header; .3 mm rule; 4 mm bottom padding; 9 mm gap to content; running title 9 pt/12.6 pt, right aligned, max 70 mm.
- **Short and long content:** Running title two lines maximum; manually use a shorter meaningful title.
- **Page breaks and overflow:** Header does not split; separate from body in HTML and PDF tag tree.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .page-header, .running
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 5](../samples/component-catalogue-REVIEW.html#cat-compact).

### C15. Footer, dates and numbering

- **Purpose:** Identify the copy and page.
- **Simpler option:** Only add handling language with an agreed purpose.
- **Exact rules:** 9 pt/12.6 pt; .3 mm rule; 4 mm top padding; 7 mm margin above; full date in NZ English; tabular page number right.
- **Short and long content:** Three short groups; long document titles use shortened family name.
- **Page breaks and overflow:** Physical page numbers count the cover as 1 and match contents/index/bookmarks. No automatic blank recto pages.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .page-footer, .number
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 5](../samples/component-catalogue-REVIEW.html#cat-compact).

### C16. Contents

- **Purpose:** Navigate a substantial document.
- **Simpler option:** A short guide needs headings.
- **Exact rules:** 11/16.5 pt; 4 mm row padding, .3 mm bottom rule; page number right. Compact variant 2 mm row padding for catalogue only.
- **Short and long content:** One entry per main section; abbreviate titles only with clear equivalent wording.
- **Page breaks and overflow:** Split contents at row boundaries; generate/update numbers from source page order and verify against PDF.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .toc, .toc.compact
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 7](../samples/component-catalogue-REVIEW.html#cat-navigation).

### C17. PDF bookmarks and internal navigation

- **Purpose:** Let a PDF reader jump to a section.
- **Simpler option:** Use headings alone in a one-page guide.
- **Exact rules:** Top bookmark is document title; one child per designed page, labelled by first meaningful title. Named destinations preserve internal anchors.
- **Short and long content:** No empty labels; no one-bookmark-per-paragraph noise.
- **Page breaks and overflow:** Rebuilt PDF outline and link destinations must resolve to actual pages. Browser-generated tags are checked structurally, not certified.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** page id; PDF outline
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 7](../samples/component-catalogue-REVIEW.html#cat-navigation).

### C18. Alphabetical index

- **Purpose:** Find recurring subjects in a reference document.
- **Simpler option:** Use contents for a short linear report.
- **Exact rules:** 11/16.5 pt; two equal columns, 10 mm gap; 3 mm between entries; alphabetical labels; page links underlined.
- **Short and long content:** Use concise terms and “see” cross-references when useful; regenerate after pagination.
- **Page breaks and overflow:** Entry stays together; collapses to one column on phones.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .index-list
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 7](../samples/component-catalogue-REVIEW.html#cat-navigation).

### C19. References and citations

- **Purpose:** Let the reader check support.
- **Simpler option:** Use one nearby source link when enough.
- **Exact rules:** Inline numeric [n] in body; full reference author, title, date and usable location; 11 pt for needed evidence, 9 pt only supplemental detail; 4 mm list gap.
- **Short and long content:** Wrap long URLs and titles with overflow-wrap:anywhere; use descriptive link text.
- **Page breaks and overflow:** Split between references; a very long reference may flow with widows/orphans. No invented external citations.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .references; source table; inline [n]
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 7](../samples/component-catalogue-REVIEW.html#cat-navigation).

### C20. Footnotes

- **Purpose:** Keep brief supporting detail nearby.
- **Simpler option:** Put instructions and material limits in body text.
- **Exact rules:** 9 pt/13.05 pt; .3 mm top rule; 3 mm top padding; 7 mm above; numbered superscript and return link.
- **Short and long content:** One or two brief notes per page; turn long notes into an appendix.
- **Page breaks and overflow:** Keep note on the same designed page as its reference; automated flowing footnote layout is unsupported.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .footnotes, sup a
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 7](../samples/component-catalogue-REVIEW.html#cat-navigation).

### C21. Glossary

- **Purpose:** Explain recurring unfamiliar words.
- **Simpler option:** Explain a word at first use if it appears once.
- **Exact rules:** 11/16.5 pt; term 500; 4 mm above term; 1 mm below term to definition; no indent.
- **Short and long content:** Definitions use everyday language.
- **Page breaks and overflow:** Keep each term with its definition; long definitions become ordinary body paragraphs.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .glossary
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 7](../samples/component-catalogue-REVIEW.html#cat-navigation).

### C22. Appendices

- **Purpose:** Hold detailed evidence without blocking the main argument.
- **Simpler option:** A short note belongs beside its claim.
- **Exact rules:** Letter + useful title; same header/body/footer as report; own page when substantial.
- **Short and long content:** Link from the claim to appendix and back where useful.
- **Page breaks and overflow:** Count in continuous page numbering and contents; glossary/index may follow.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** normal .page with appendix title
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 7](../samples/component-catalogue-REVIEW.html#cat-navigation).

### C23. Descriptive links

- **Purpose:** Take the reader to useful material.
- **Simpler option:** Write the instruction in full on paper.
- **Exact rules:** Charcoal underline with 3 px offset; yellow #ffd64e hover and keyboard-focus background on screen; 2 px hover underline; 3 px focus outline with 4 px offset.
- **Short and long content:** Wrap long text/URLs; never “click here”; indicate external destination in wording if needed.
- **Page breaks and overflow:** PDF links are checked; cross-document file links rewritten relative for portability. Paper gives title/page or written route.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** a
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 15](../samples/component-catalogue-REVIEW.html#cat-digital).

### C24. Digital action buttons

- **Purpose:** Perform printing, local answer download or navigation.
- **Simpler option:** Use a text link for routine navigation.
- **Exact rules:** 16 px Medium; minimum 48 px height; 10 × 18 px padding; 1 px charcoal border; 6 px radius; yellow primary, white secondary.
- **Short and long content:** Wrap label naturally; never truncate.
- **Page breaks and overflow:** Real HTML actions only. Print hides script buttons; linked buttons become underlined text. No sending or external write buttons.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .button, [data-print], [data-download-answers]
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 15](../samples/component-catalogue-REVIEW.html#cat-digital).

### C25. Speech bubble

- **Purpose:** Show a named speaker’s short words.
- **Simpler option:** Use an ordinary quote without a conversation.
- **Exact rules:** Lilac; .3 mm charcoal border; 4 mm corners except square lower-left; 5 mm inset; 135 mm max; speaker 9 pt Medium; body 11 pt; 6 mm surrounding gap.
- **Short and long content:** Long speech becomes ordinary attributed paragraphs; no fixed height.
- **Page breaks and overflow:** Keep speaker, bubble and first lines together; identify speaker in words.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .speech
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 6](../samples/component-catalogue-REVIEW.html#cat-callouts).

### C26. Quotation

- **Purpose:** Give exact checked wording a distinct voice.
- **Simpler option:** Paraphrase when wording adds little.
- **Exact rules:** 18 pt/24.3 pt Frama Regular; 1 mm charcoal left rule; 6 mm left inset; 6 mm above/below; attribution 9 pt with 3 mm gap. Optional pink supporting note.
- **Short and long content:** Keep short; long quotations become body paragraphs with attribution.
- **Page breaks and overflow:** Keep quote/attribution together; ensure permission and source before use.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .quote
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 6](../samples/component-catalogue-REVIEW.html#cat-callouts).

### C27. Tip

- **Purpose:** Offer brief useful advice.
- **Simpler option:** Use plain body text for routine explanation.
- **Exact rules:** Body 11/16.5 pt; Medium label; 1 mm boundary-colour left rule; 5 mm left inset, 2 mm vertical; 6 mm around.
- **Short and long content:** Two sentences preferred; longer content becomes a normal subsection.
- **Page breaks and overflow:** Keep together when short; no essential information in icon or colour.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .callout.tip
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 6](../samples/component-catalogue-REVIEW.html#cat-callouts).

### C28. Caution

- **Purpose:** Prevent a specific mistake and give the safe action.
- **Simpler option:** Use a sentence when the risk is routine.
- **Exact rules:** White, .3 mm charcoal border with 1 mm left edge; 4 × 5 mm inset; 11 pt body and Medium label.
- **Short and long content:** State what to avoid and what to do. Long cautions become a section.
- **Page breaks and overflow:** Keep label and action together. Not a legal/security sign-off.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .callout.caution
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 6](../samples/component-catalogue-REVIEW.html#cat-callouts).

### C29. Decision callout

- **Purpose:** Ask a named authorised person to decide.
- **Simpler option:** Use a question when no special attention is needed.
- **Exact rules:** Yellow with charcoal text; .3 mm charcoal border; 5 mm inset; body 11 pt; label Medium.
- **Short and long content:** Name action/authority; include unknowns. More than four lines becomes a decision section.
- **Page breaks and overflow:** Keep together; written status distinguishes prepared work from actual approval.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .callout.decision
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 6](../samples/component-catalogue-REVIEW.html#cat-callouts).

### C30. Next-action callout

- **Purpose:** Name the reader’s next useful step.
- **Simpler option:** End with a plain sentence when enough.
- **Exact rules:** 1 mm charcoal top rule; 4 mm gap below rule; no left rule; 11 pt body; Medium label.
- **Short and long content:** One action with who/when if known; unknown date stated.
- **Page breaks and overflow:** Keep on same page as preceding finding where possible; no automatic commitments.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .callout.next
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 6](../samples/component-catalogue-REVIEW.html#cat-callouts).

### C31. Tooltip and visible help

- **Purpose:** Explain a term at the point of use.
- **Simpler option:** Use visible help only on small touch screens.
- **Exact rules:** 11 pt help; optional tooltip 65 mm wide, 4 mm inset, .3 mm border, white; visible equivalent 3 mm below; help summary minimum 44 px height.
- **Short and long content:** Keep optional popup short; long explanation in visible detail section.
- **Page breaks and overflow:** Focus and hover reveal; Escape dismisses; hoverable content; always-visible equivalent survives PDF/print and no JavaScript. PDF/print hides tooltip.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .tooltip-trigger, .help, .visible-help
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 15](../samples/component-catalogue-REVIEW.html#cat-digital).

### C32. Relationship diagram

- **Purpose:** Show named parts and the meaning of connections.
- **Simpler option:** Use one sentence for a simple relationship.
- **Exact rules:** Editable SVG viewBox 640 × 240; labels 16 px in SVG, displayed at about 12.3 pt across portrait; node .3 mm equivalent charcoal edge, white/lilac fills; 1.8 unit connector; arrow 6 units; labels horizontal.
- **Short and long content:** Maximum two lines per node; split large diagrams into named views.
- **Page breaks and overflow:** Keep with caption and full text equivalent. Arrows mean stated direction, never imply a live connection.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. Do not rely on SVG tags alone; use adjacent full text.
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .diagram; assets/information-path.svg
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 10](../samples/component-catalogue-REVIEW.html#cat-relationship).

### C33. Branching flowchart

- **Purpose:** Show actions, decisions and stops.
- **Simpler option:** Use numbered steps without a branch.
- **Exact rules:** 640 × 320 viewBox; action rectangles with 3 unit radius; decision diamond; Yes / No / Unknown labels; 16 px labels and 15 px connector labels; charcoal connectors, yellow decision, lilac review.
- **Short and long content:** Question at most two lines; longer content in nearby explanation.
- **Page breaks and overflow:** Every branch and return stated in words; no crossed arrows; keep complete chart and caption on one page.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. Do not rely on SVG tags alone; use adjacent full text.
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .diagram flow specimen
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 11](../samples/component-catalogue-REVIEW.html#cat-flow).

### C34. Responsibility map

- **Purpose:** Show actions, hand-offs and authority.
- **Simpler option:** Use a two-column list for one role.
- **Exact rules:** 11/16.5 pt; table cell inset 3 mm; shared rules; 20/40/40 column proportions; each row one action stage.
- **Short and long content:** Wrap roles in cells; more than four roles uses landscape.
- **Page breaks and overflow:** Repeat headers; separate doing, checking and authorising; text remains selectable.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** table with named role columns
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 10](../samples/component-catalogue-REVIEW.html#cat-relationship).

### C35. Timeline

- **Purpose:** Show ordered milestones and dependencies.
- **Simpler option:** Use a list if order is the only useful fact.
- **Exact rules:** Three columns 25 mm / remaining / 35 mm; 4 mm gaps and row padding; .3 mm top rules; body 11 pt; stage Medium.
- **Short and long content:** Dates wrap; unknown dates say “Date not agreed”.
- **Page breaks and overflow:** Split between stages; on phones stack stage, owner/dependency and date. Equal spacing is not time unless explicitly stated.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .timeline
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 11](../samples/component-catalogue-REVIEW.html#cat-flow).

### C36. Charts and source data

- **Purpose:** Show a pattern in checked or stated planning values.
- **Simpler option:** Use the data table alone for exact values.
- **Exact rules:** Bar labels 38 mm; value 15 mm; 4 mm gaps; bars 9 mm high, .3 mm charcoal outline; zero baseline; 0–20 minute scale in specimen; lilac/yellow fills, values directly labelled.
- **Short and long content:** For many categories use a separate page or table. Do not narrow labels or abbreviate units silently.
- **Page breaks and overflow:** Keep chart with source table and explanation; CSS bars editable. Line-chart conventions specified but no line-chart implementation promised.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. Do not rely on SVG tags alone; use adjacent full text.
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .bar-chart, .bar-row
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 12](../samples/component-catalogue-REVIEW.html#cat-chart).

### C37. Tables

- **Purpose:** Compare like information.
- **Simpler option:** Use prose for one or two facts.
- **Exact rules:** 11/15.95 pt; 3 mm cell inset; .5 mm top rule; .3 mm header bottom and body rules; lilac header; left text/right numeric; fixed column proportions from component data.
- **Short and long content:** Wrap long text; numeric columns use tabular figures; split width or use landscape before shrinking.
- **Page breaks and overflow:** thead repeats in flowing table; rows stay together if they fit. Editorial multi-page tables repeat their headers and continuation caption explicitly.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** table, thead, th, td
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 8](../samples/component-catalogue-REVIEW.html#cat-table).

### C38. Long tables and repeated headers

- **Purpose:** Carry a comparison over pages.
- **Simpler option:** Shorten or separate topics before using a very long table.
- **Exact rules:** Same table geometry; continuation title and same column widths; repeated header via thead for flowing output.
- **Short and long content:** Oversize row must be split into meaningful shorter rows before release.
- **Page breaks and overflow:** Flow stress specimen proves browser repeated headers. Fixed pages require deliberate row chunks plus overflow validator; not an automatic arbitrary-content pagination engine.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** table(), checks/long-table-flow.html
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 9](../samples/component-catalogue-REVIEW.html#cat-table-continued).

### C39. Numeric comparisons

- **Purpose:** Compare quantities without visual ambiguity.
- **Simpler option:** Write one figure in prose.
- **Exact rules:** Right aligned; font-variant-numeric:tabular-nums; units in header or repeated consistently; same decimals for money; totals labelled.
- **Short and long content:** Use full amounts, avoid truncation. Unknown differs from zero.
- **Page breaks and overflow:** Do not split a number/unit pair; totals must match checked source data.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .numeric
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 9](../samples/component-catalogue-REVIEW.html#cat-table-continued).

### C40. Photographs

- **Purpose:** Show a relevant real subject with permission.
- **Simpler option:** Omit an image with no useful meaning.
- **Exact rules:** Default full-width frame 62 mm high; catalogue image rows use a 50 mm caption rail, 8 mm gutter and 116 mm image column; photo height 50 mm, object-position 50% 42%; object-fit:cover only with checked crop; 300 pixels/inch target for photo print; minimum 150 with recorded exception.
- **Short and long content:** Preserve faces/important details; no stretching; move to separate page if caption is long.
- **Page breaks and overflow:** Keep with caption/credit/alt text. Specimen uses existing generated photographic-style artwork; a rights-cleared real-client photograph is not supplied or claimed.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .figure .photo
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 13](../samples/component-catalogue-REVIEW.html#cat-images).

### C41. Illustrations

- **Purpose:** Explain an idea visually.
- **Simpler option:** Use a diagram when a named relationship is the point.
- **Exact rules:** Full content width or 116 mm catalogue image column; automatic height; small specimen has a 640 × 180 viewBox with 20 px labels; below 820 px its 480 px drawing keeps 15 px labels inside a keyboard-scrollable region; .3 mm border only when edge needs definition; 3 mm caption gap.
- **Short and long content:** Editable SVG for useful relationships; no decorative copy of the logo.
- **Page breaks and overflow:** Retain source, credit and text equivalent; external source assets need rights check.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .figure, SVG asset
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 13](../samples/component-catalogue-REVIEW.html#cat-images).

### C42. Screenshots and annotations

- **Purpose:** Show where to act.
- **Simpler option:** Use written steps if the interface is simple or unstable.
- **Exact rules:** Screenshot captured at 2× pixel density, placed in a 116 mm image column beside a 50 mm caption rail and 8 mm gutter; .3 mm charcoal border; annotations 8 mm circles, .4 mm border, yellow fill; 11 pt Medium labels; retain sharp readable crop.
- **Short and long content:** Numbered points match written instructions; crop to needed context.
- **Page breaks and overflow:** Keep with caption/steps; screen capture date and version in background; no private names, notifications or credentials.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .annotated, .annotation
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 13](../samples/component-catalogue-REVIEW.html#cat-images).

### C43. Captions and image credits

- **Purpose:** Explain a figure and let the reader check origin.
- **Simpler option:** Use body text when it is an instruction.
- **Exact rules:** 9 pt/13.05 pt secondary; 3 mm after figure or its short description; catalogue image rows align captions on the left beside their image; “Figure n. What it shows. Source.” Essential captions use .essential 11 pt.
- **Short and long content:** Wrap naturally; long credit goes to linked references with short credit beside image.
- **Page breaks and overflow:** Keep with figure; never encode essential facts solely in the image.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .caption
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 13](../samples/component-catalogue-REVIEW.html#cat-images).

### C44. Worked examples

- **Purpose:** Show input, result and check.
- **Simpler option:** Give a short example answer beside a question.
- **Exact rules:** 11 pt body; Medium Input / Result / Check labels; shared 5 mm left inset when callout used.
- **Short and long content:** Example remains separate from answer fields; never prefill a real answer.
- **Page breaks and overflow:** Neutral content provenance held internally; no made-up client facts, testimonials or claims.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .callout.tip and normal paragraphs
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 14](../samples/component-catalogue-REVIEW.html#cat-training).

### C45. Training steps

- **Purpose:** Help a beginner act and check the result.
- **Simpler option:** Use a checklist for independent checks.
- **Exact rules:** 11 mm number column + 4 mm gap; 20 pt number; 14 pt heading; body 11 pt; .3 mm top rule; 5 mm vertical padding.
- **Short and long content:** One task per step, explicit Do this / Check this / Expected result; include stop/help route.
- **Page breaks and overflow:** Keep each short step together; split a long step into substeps rather than overflow.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .step
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 14](../samples/component-catalogue-REVIEW.html#cat-training).

### C46. Answer spaces

- **Purpose:** Make written or typed responses possible.
- **Simpler option:** A checkbox is enough for a true completion check.
- **Exact rules:** 11 pt/16.5 pt; full width; 3 mm inset; .3 mm boundary + .5 mm bottom; 18 mm min height, 30 mm long variant.
- **Short and long content:** Textarea grows by user resize on screen; long typed content needs export check and extra space/pages.
- **Page breaks and overflow:** Printed answer spaces are blank; workbook text download preserves full typed content. Printing arbitrary overflowing textarea answers is not promised.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .answer
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 14](../samples/component-catalogue-REVIEW.html#cat-training).

### C47. Document form fields

- **Purpose:** Capture a response with visible help.
- **Simpler option:** Use plain answer space when a choice is not constrained.
- **Exact rules:** 11 pt labels Medium; help 11 pt Regular; 4 mm above; select min 12 mm; radio/check controls 18 px; 48 px buttons.
- **Short and long content:** Include “I don’t know yet”; no assumed answer, no passwords; visible labels and help.
- **Page breaks and overflow:** HTML editable; PDF has print spaces only, no AcroForm. Values not automatically saved; download actual workbook answers to local text and verify reopened copy.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** label.field, textarea, input, select
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 14](../samples/component-catalogue-REVIEW.html#cat-training).

### C48. Rule and dot motif

- **Purpose:** Retain a small original identity detail without clutter.
- **Simpler option:** Use a plain rule for repeated separation.
- **Exact rules:** Maximum width 52 mm; .3 mm rule; 1.8 mm charcoal dot; 3 mm gap; 7 mm above/below.
- **Short and long content:** One per compact opening or cover, not every paragraph.
- **Page breaks and overflow:** Decorative, aria-hidden; do not detach/recolour/alter the actual logo artwork.
- **Accessibility:** Inherits G6; semantic reading order, useful labels and equivalent text are required. 
- **Formats:** Inherits G1 and G7; inspect PDF/print and narrow-screen behaviour after changes.
- **Shared implementation:** .rule-dot
- **Editable source:** shared/document.css; build.py; templates/*.html
- **Working example:** [Catalogue page 5](../samples/component-catalogue-REVIEW.html#cat-compact).

