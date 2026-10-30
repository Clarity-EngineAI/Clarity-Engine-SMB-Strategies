# Clarity Engine | Shared editorial design rules

Use the accepted design family for newsletters, reference guides and workbooks. Keep each page easy to read and each page part useful.

## What stays consistent

Charcoal headings and text, mostly white pages, selective soft colour, the existing Clarity Engine logo and typography. Use yellow behind a useful labelled reminder or action. Never use yellow text or yellow headings. Keep generous space around the main message.

The [five accepted reference pages](../../../Approved_Library/Editorial_Design_v1.0/README.md) show the visual direction. The measurements below separate values observed in that sample from the proposed reusable rules. The proposed rules need exact approval; they are not all covered by the earlier visual sign-off.

## Colour roles

| Colour | Exact value | Use |
| --- | --- | --- |
| Charcoal | #1c1b1f | Main text, headings, meaningful icon strokes and arrows. |
| White | #ffffff | Main page and reading area. |
| Warm white | #f9f6f0 | Source notes or example backgrounds. |
| Yellow | #ffd64e | Selective labelled attention panels and occasional step backgrounds. Charcoal text. |
| Mint | #c5e5cb | Helpful notes, worked results, page numbers and selected icon backgrounds. |
| Pale purple | #cec8f4 | Reference headers, quote rules and selected icon backgrounds. |
| Secondary text | #55525b | Captions and supporting information on light backgrounds. |
| Fine rule | #d5d1d6 | Decorative separators, never the sole boundary needed to understand or complete a task. |

The main six colours and supporting values are observed in sample.css. Their reusable roles here are proposed. Use words and labels as well as colour. Check all actual text/background pairs at 4.5:1 minimum; check essential graphic boundaries at 3:1. These are proposed conservative screen checks, not print certification. See [text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [essential graphic contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html). Do not use the fine rule for essential checkboxes or writing boundaries without checking contrast. Check greyscale as well as colour.

## Typography

Keep Satoshi Medium 500 for the brand/title/headings. Keep Instrument Sans at full width for body text, lists, captions and tables. Do not condense type or quietly use another font to fit a page. Confirm exact font supply and PDF use rights before embedding, converting or packaging font software.

Observed sample values use CSS pixels on a 794 × 1123 page. The point values below are proposed PDF starting rules at a 1:1 CSS print scale; 4 CSS pixels equal 3 points. A point is a print size unit. Verify actual final PDF sizes before acceptance.

| Role | Observed sample | Proposed PDF rule |
| --- | --- | --- |
| Newsletter title | 49px / 1.08 | 36.75pt, 39.69pt line spacing. |
| Guide/workbook title | 44px / 1.15 | 33pt, 37.95pt line spacing. |
| Main reading text | 20px / 31px | 15pt, 23.25pt line spacing. |
| Opening sentence | 20–21px / 1.5 | 15.75pt, 23.625pt line spacing; use 15pt for guide/workbook. |
| Newsletter article | 18px / 28.44px | 13.5pt, 21.33pt line spacing. |
| Newsletter sidebar | 17px / 26.35px | 12.75pt, 19.7625pt line spacing. |
| Section heading | 22–28px depending on role | 18.75pt newsletter article; 16.5pt sidebar; 21pt main guide section. |
| Quote | 24px / 1.32 newsletter | 18pt, 23.76pt line spacing. |
| Table body | 17–18px | 13.5pt, 19.575pt line spacing. |
| Captions | 14px / 1.5 | 10.5pt, 15.75pt line spacing. |
| Footer/small labels | 11–12px | Minimum 9pt, 12.6pt line spacing. This increases the smallest sample text. |

Sizes are role-specific starting rules for this family, not a promise that one size fits every audience or medium. Keep one document title, then section and subsection headings in a logical order. If text does not fit, add space/pages or revise wording with content-owner agreement. Do not cut supplied facts or reduce type to make a fixed page count.

## Page and spacing rules

Observed: portrait page 794 × 1123 CSS pixels, 56px side padding, 44px top padding, 70px bottom padding. The newsletter uses a 1.55:1 article/sidebar ratio and 34px gap. Its image is 682 × 226px. These are source measurements, not an automatic print layout.

Proposed print rules: A4 portrait, 210 × 297mm. Side margins 15mm. Running header occupies y=12–23mm. First-page title begins no earlier than y=38mm. Continuation body begins at y=28mm. Main content ends by y=269mm; footer rule at y=275mm, footer content ends by y=288mm. Keep at least 6mm between main content and footer. Keep those zones free even when the footer business name wraps to two lines. More space is acceptable. Page count is calculated from content, never fixed to five.

Use a small spacing set: 2, 4, 6, 8 and 12mm. Use 4mm between related paragraphs, 8mm before sections and 6mm inside notes as starting rules. Align text and images to the same 180mm reading width. Newsletter lead article/sidebar uses approximately 104/67mm columns with a 9mm gap. Long articles continue in a single full-width reading column on later pages; the sidebar follows the lead article section in the reading order. This continuation arrangement is proposed and must be shown in the newsletter proof.

Keep a heading with at least two lines of its following text. Keep captions with their image and short notes with the paragraph they explain. Let long notes or tables continue with clear repeated labels. Never clip content using a fixed-height page with hidden overflow. A row taller than a page must continue with its row label and full text or hold for explicit editorial restructuring. Do not drop cells. No page scale-down to fit.

## Page parts

| Part | Reusable rule |
| --- | --- |
| Brand/header | Existing logo proportions and Clarity Engine name. Sample logo box 34 × 36px, wordmark text 22px, gap 10px. Proposed minimum logo clear space 3mm. Keep the original artwork unchanged; no redraw or recolour. Right label identifies document/section. |
| Footer | Clarity Engine, optional checked business name, computed page number/total. Sample client name only is not evidence of general personalisation. No private source paths or internal approval labels. |
| Image/caption | Preserve aspect ratio unless an explicit crop/focal point is supplied. Keep people and meaningful details visible. Default newsletter landscape crop approximately 3:1. Portrait images use a contained inset, not a forced wide crop. Meaningful description accompanies informative images; decorative images have no repeated spoken description. Put captions below the image if an overlay would cover information. |
| Icons | Existing own SVG line family, 24-unit drawing grid, 1.8-unit stroke, rounded joins/caps. Sample displayed icons 22–29px. Proposed normal display 6mm, badge 10mm. Pair meaningful icons with words; hide decorative repetition from assistive reading. No mixed third-party icon styles. |
| Attention panel | Yellow background, charcoal text, short visible label such as “Check this”. Use for one useful action or caution, not decoration on every page. Suggested 6mm padding, 4mm icon gap. |
| Note/source/result | Warm source note, mint helpful result/note, purple reference accent. Include a clear label. State uncertainty beside affected content. A source note never establishes permission. |
| Quote | Short supported quotation or editorial pull-quote, purple left rule, charcoal text. Attribution only where sourced/authorised; never invent a client endorsement. |
| Table/reference row | Clear heading cells, readable text, aligned columns; repeat headings on continuation pages. No colour-only state. Use genuine table structure in accessible output, not a screenshot. |
| Arrow/flowchart | Own SVG, supported connections and labelled choices, readable at final size. Supply an equivalent ordered text explanation. Keep diagram text searchable or provide the complete equivalent as live text. Do not shrink a large map; divide it at a meaningful labelled boundary. |
| Exercise | Workbook only: purpose, small example, numbered actions, enough space, check and expected result. Default line pitch 8.5mm; two lines for a short choice, five for a short brief, more when the task needs it. Writing space is not an interactive PDF field. |
| Links/navigation | Descriptive underlined links. A longer document gets section bookmarks and, when useful, a linked contents section. Internal targets belong to the current output. Do not link to sample guide/workbook pages absent from a standalone newsletter. |

Charts, product screenshots, landscape pages and interactive fillable fields have no accepted production pattern yet. Specify their source, purpose, accessibility and check scope before adding them. Do not invent measurements or product behaviour to fill a design slot.

## Use without a facilitator

The opening tells the reader what the document helps them do. Explain an unfamiliar word once, beside its use. Use everyday NZ English. Newsletter and guide copy need no answer spaces. Workbook instructions follow “Do this → Check this → Expected result” and include “I don't know yet” where an answer may be unknown. In a client teaching pack, establish business, experience, people, existing tools, protected information and setup before choosing familiar work. Do not copy those discovery questions onto every editorial page.

[Content structures](TEMPLATE_SPEC_v0.1_Review.md). [First-build checks](NEWSLETTER_BUILD_SCOPE_v0.1_Review.md). [Background](BACKGROUND.md). [Back to review](REVIEW.md).
