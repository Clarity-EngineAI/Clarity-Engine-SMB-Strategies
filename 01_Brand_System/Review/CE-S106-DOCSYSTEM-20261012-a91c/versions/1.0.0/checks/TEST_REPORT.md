# Clarity Engine document system checks

CE-DOC-106 v1.0.0 | Review | 12 October 2026.

## Completed

- Five rebuilt PDFs: 11-page report, four-page workbook, one-page quick guide, two-page landscape guide and 16-page catalogue. All 34 pages individually rendered and visually inspected. See VISUAL_REVIEW.md.
- Chrome 155.0.8059.39 via Playwright on this Mac; HTML/browser print to PDF; pypdf normalises bookmarks/relative links; Poppler renders the final PDF bytes. HTML and PDF are the implemented formats.
- All final editorial pages fit with no detected body/footer overlap. Five documents at 320, 390, 768 and 1200 px have no horizontal page overflow. All four reusable templates fit with required placeholders present.
- Four actual PP Frama/PP Neue Montreal faces render in the separate local proof. All 16 proof pages fit and were visually inspected. Portable output actually renders Helvetica Neue, Medium and genuine Italic. Arial was forced independently through all 16 catalogue pages without overflow. Blocking purchased fonts still leaves the fallback readable.
- All PDF page counts, A4 geometry, extractable text, footer sequence, outline destinations, internal links, file targets, embedded fallback fonts and Māori proof are checked. Tags are present, without a conformance claim. PDF-to-PDF file links remain relative; the Appendix link includes #page=10. Viewer handling of external file links/page fragments varies.
- A 60-row table flows over five pages, with all rows retained and column headers repeated on every page. Editorial continuation also repeats caption/columns. A long cover title fits; deliberately excessive content is detected rather than hidden. Long references and macrons appear in the final catalogue/report.
- Keyboard focus, tooltip focus/Escape, visible help, closed-help print expansion, real browser print action and downloaded/reopened workbook answers pass. No JavaScript still leaves essential help visible. Diagrams retain 15–16 px label source sizing in focusable mobile scroll regions with full written equivalents.
- The five portable samples load offline from a moved temporary folder with assets and internal anchors intact. No external resources are requested. The local selected-font proof intentionally depends on the original font paths and is excluded from portable claims.
- Greyscale and background-disabled PDFs are rendered for all 34 pages. All retain the same extractable text. Contact sheets and selected detailed pages are inspected in print-review/. Contrast ratios are computed for every permitted text pairing and meaningful field boundary in FINAL_VERIFICATION.json.
- Source inspection covers eight rendered source views and relevant source text. The component register contains 48 complete profiles; the original-template map explicitly accounts for all 116 original class/source pairs, including held logo reversal/crop treatments. Requested additions are separately identified.
- The authoritative black logo is byte-identical and its placed proportions are preserved. No purchased font binaries are copied, installed or embedded. Original/shared asset fingerprints are compared before close-out; see FINAL_VERIFICATION.json. Existing concurrent discovery correction records are preserved.

## Corrections made during checks

Mobile styles initially affected PDF composition; the screen-only media rule fixed it. Overfull paragraphs/comparisons were shortened and the reading size retained. Diagram parent widths, a connector label, standalone SVG styles and screenshot crop were corrected. Repeated native table headings were verified after adding the heading break rule. Duplicate diagram marker IDs were made unique. Palette chips were separated from dark labels after background-disabled review exposed white-on-white labels. Every affected export was rebuilt and inspected. Test-script selector mistakes were corrected and rerun; earlier failed evidence was replaced by the complete final results.

## Limits

No physical print, printer colour conversion, Safari/Firefox, physical mobile device, participant trial, screen-reader/reading-order audit or full accessibility/PDF-UA certification. PDF tags alone are insufficient. No Word, Google Docs, Canva, InDesign or fillable PDF forms are implemented. These PDFs provide printed answer spaces. Arbitrarily long typed answers are preserved in the local text download; printing all textarea content needs separate pagination. Fixed editorial compositions require a new page when content grows. No client distribution, standard adoption, master replacement or publication is approved.

Purchase-specific font entitlement remains NOT CONFIRMED. The local proof reads the supplied files in place; only affected copying, embedding and redistribution wait. Foundry terms and the exact missing evidence are recorded in background/LICENCE_AND_SOURCES.md. Current general terms are not proof of a particular purchase.

## Reproduce and review

Use README.md in the parent folder. Run validate-package.py after rebuilding, then visually inspect changed pages and update VISUAL_REVIEW.md. Detailed machine records: BROWSER_RESULTS.json, EXTENDED_RESULTS.json, PDF_RESULTS.json and FINAL_VERIFICATION.json. PACKAGE_HASHES.json records reviewed output bytes. Governance readback is separate in governance/LOCK_AND_READBACK.json.

One next task: Brad reviews the complete document system and records acceptance or specific corrections.
