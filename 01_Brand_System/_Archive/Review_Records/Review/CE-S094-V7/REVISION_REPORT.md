# Clarity Engine | Homepage v7 revision

Asset: CE-WEB-TYPE-094 | Version 1.0 | Status: Review
Session: CE-S094-V7 / CE-R094-V7 | Date: 11 October 2026, Pacific/Auckland
Authority: D103, Brad Friis. Purpose: internal implementation and review evidence.
Location: `01_Brand_System/Review/CE-S094-V7/`. Website: `01_Brand_System/Website_Mockup_v7/`.

## Outcome and recommendation

The bounded local v7 homepage is complete. Return it for Brad's visual review. C01-C11 and the approved responsive correction are implemented; C12 is inspected with artwork unchanged. Technical checks pass. This does not approve the finished design, master brand or publication.

Open [the homepage](../../../Website/Website_Mockup_v7/index.html). It works directly from the folder without installation. [Desktop hero](screenshots/matched-hero-1440.png), [phone hero](screenshots/matched-hero-390.png), [overview](screenshots/matched-overview-1440.png), [phone overview](screenshots/matched-overview-390.png), [desktop sections 01-04](screenshots/sections-sheet-1440.png) and [phone sections 01-04](screenshots/sections-sheet-390.png) are saved for review. The browser-open request was queued by the app, not confirmed as a visible tab. The temporary checking server is stopped at close-out; direct file opening remains available.

## What changed and how it works

- A separate copy of v6 preserves earlier work. Only `index.html`, `home.css` and the internal `README.md` differ from the copied files; local font assets/notices/provenance are added.
- Homepage styles assign Satoshi Medium 500 to headings, card labels, numbered labels and numbered descriptions. Instrument Sans Regular 400 handles ordinary copy, navigation, controls and footer text. The overview prompt and wordmark use Instrument Sans Medium 500. The existing wordmark spacing and logo proportions are retained.
- The Instrument font file supports width 75-100 and weight 400-700. CSS declares those ranges and uses width 100%, normal variation settings and no synthetic styling. Satoshi is declared only as static 500; its WOFF2 directory has no variable-font `fvar` table. Browser inspection confirms custom Satoshi Medium and Instrument Sans faces actually render the selected roles, including Medium for the prompt.
- Negative heading/label/description spacing is removed. Paragraph widths are set on Instrument Sans wrappers, separate from the larger Satoshi paragraphs. This preserves the intended character-based caps without forcing the old Inter pixel widths.
- The hero illustration now participates in layout with a desktop overlap margin between columns. It keeps the layered composition while allowing the hero height to grow with wrapped text. All section height floors were removed; content and artwork determine height. No fixed height conceals wrapping.
- Reading text has a 16 px minimum. Navigation and footer text are 16 px. The desktop navigation widens below 1200 px to accommodate those readable labels. Hero headings use a continuous scale through 480, 768 and 992 px, retaining 40/48 at 390 px and 71.28/85.536 at 1440 px. The retained 320 px size is 36/43.2.
- A 320 px no-JavaScript check exposed an 8 px overflow from the navigation's decorative shoulders. Narrow fallback navigation now leaves enough room for them. No script changes were needed.

## Correction register

| Item | Result and evidence |
|---|---|
| C01 | Implemented. All approved font roles, actual custom faces, 400/500 weights and 100% Instrument width checked. Font notices/source records retained. |
| C02 | Implemented. Normal spacing for headings, card and numbered labels and descriptions; wordmark spacing remains separate. Desktop/phone headline sizes retained; tablet changes recorded below. |
| C03 | Implemented. Card descriptions: 16.2/22.68 desktop, 20/28 tablet, 18/25.2 phone. Inner paragraph width fills the card. |
| C04 | Implemented. Card labels: 19.44/25.272 desktop, 20/26 tablet, 18/24.3 phone. |
| C05 | Implemented. Overview body 19.44/27.216, 16/22.4, 16/22.4; Medium prompt 25.92/36.288, 28/39.2, 24/28.8. |
| C06 | Implemented. Visible hero action 16/16 at every checked width. Exact vertical/horizontal padding 19.44/25.92 desktop, 24/32 tablet, 22.4/25.6 phone. Width follows its unchanged wording. Border adds 2 px to total height. |
| C07 | Implemented. Desktop horizontal card padding 37.26 px and pill padding 12.96/12.96/12.96/19.44. Tablet/phone icon 48 px, gap 20 px; tablet pill 80 px, phone 64 px. Tablet content gap 20.8 px, phone 16 px; stacked-card gap 21 px. |
| C08 | Implemented. Hero 60ch and overview 100ch in Instrument wrappers. Numbered 01 uses 52ch at desktop/tablet; 02-04 use 50ch desktop, uncapped below 992. All clamp to available width. New pixel widths below. |
| C09 | Implemented. Phone hero body gap 40 px. At 390 px the hero starts at y160 with 32 px left inset and 48 px heading line height. Height follows natural copy/artwork. |
| C10 | Implemented. Numbered-pill gap 20 px and icon 48 px on tablet/phone; tablet number disc/pill 80 px with 26 px label line height; phone disc/pill 64 px and 32 px paragraph gap. Desktop dimensions retained. |
| C11 | Implemented and visually inspected. Sun is inline at 1.4em with negative vertical margins; it does not enlarge the heading's line box. At 390 px, three lines occupy about 115.17 px at 38.4 px line height. Underline and 48 px following gap retained. |
| C12 | Inspection complete, amendment not performed. Six SVGs preserve Arial and their original bytes. Findings and bounded follow-up below. |

The automated correction record checks sizes, line heights, padding, pill heights, font width/variation/synthesis, normal spacing and hero continuity. It is available in [CORRECTION_CHECKS.json](CORRECTION_CHECKS.json).

## Measurements and deliberate differences

Fresh Chrome measurements used a 1000 px viewport height. Seventeen widths were checked: 320, 360, 390, 479, 480, 481, 720, 767, 768, 769, 991, 992, 993, 1024, 1200, 1440 and 1600 px. Natural Chrome layout uses the full width here. A second pass reserved a 15 px scrollbar gutter for comparison with the saved CE-S075/076 measurements. This gutter was a checking-only style, not added to the delivered page.

| Browser width | Matched content width | Hero size / line height | Overview pill height | Hero / overview / numbered 01 / 02 / 03 / 04 text caps, px |
|---|---|---|---|---|
| 1440 | 1425 | 71.280 / 85.536 | 64.78 | 517.88 / 863.12 / 448.83 / 431.56 / 431.56 / 431.56 |
| 768 | 753 | 49.384 / 59.261 | 80.00 | 639.36 / 705.00 / 554.11 / 625.00 / 689.00 / 625.00 |
| 390 | 375 | 40.000 / 48.000 | 64.00 | 311.00 / 327.00 / 343.00 / 295.00 / 343.00 / 295.00 |

The card paragraph widths in the matched pass are 210.80 px desktop, 256 px tablet and 208 px phone. Native no-gutter desktop cards have 214.17 px inner width. The difference comes from the scrollbar state, not a type adjustment.

Hero sizes around breakpoints: 479/480 = 40/40 px; 767/768 = 49.351/49.384 px; 991/992 = 56.650/56.683 px. At 1024 the heading is 57.725/69.270 rather than the old 50.688 px size. At 768 it is 49.384/59.261 rather than 80/96. Body text remains 16 px at 1024 rather than the old 13.824 px. These are deliberate approved responsive corrections, not reference measurements.

Satoshi and Instrument Sans intentionally differ from PP Frama and Inter. New natural wrapping and content heights are accepted as implementation differences pending Brad's visual review. No copy was added to restore old line counts. Saved reference overview and phone process images were inspected alongside the v7 composition; no fresh live-reference capture or exact-font fidelity is claimed.

## Six-illustration inspection

Each SVG was rendered independently, checked for text outside its view box, then inspected with the page renders. Native row spacing and insets show no evident text collision in these captures. The automated check covers outer text bounds, not every internal container.

| Illustration | Result / remaining issue |
|---|---|
| Hero collage | Native heading/row labels fit. Arial remains separate from page fonts. Small labels are 11 px before display scaling. |
| Phone hero collage | Native blocks fit; several labels shrink to about 5-6 px when the illustration is displayed on a 390 px phone viewport. Existing bottom example wording remains. |
| Discover work | Six rows and badges fit at native size; 10 px supporting text shrinks to about 6-7 px on phones. |
| Create brief | Row labels and briefing blocks fit; 11 px supporting text shrinks on phones. Existing example/status wording remains. |
| Check together | Heading and review rows fit; 10 px supporting text shrinks on phones. Existing review-example wording remains. |
| Launch pack | Three document columns and lower rows fit; 10 px supporting text shrinks on phones. |

Suggested bounded follow-up, requiring its own authority: simplify small-screen artwork labels, agree a portable internal font treatment, review retained example/status wording against the reader-facing presentation rule, then recheck all six compositions at actual display sizes. Preserve business meaning and human checks. This suggestion is not permission to edit artwork. Full text is not available as accessible HTML within these images; existing alternative descriptions give only summaries.

See [ARTWORK_CHECKS.json](ARTWORK_CHECKS.json) and [six native renders](artwork/all-six.png). C12 remains an artwork limitation, not an unreported font fix.

## Checks and preservation

- Browser: 17 natural-width checks; no horizontal content overflow, hero body/artwork or heading/artwork overlap, unloaded intended fonts, broken images, failed requests, external page requests or script errors.
- Keyboard: skip link reaches main content; Enter opens the menu, Tab reaches Services, Escape closes it and returns focus at 320, 390, 480, 768 and 991 px. Services navigation works. No-JavaScript navigation is visible at 320 px with no overflow. Direct-file opening loads both new fonts, opens the menu and reaches a supporting route.
- Links: all local homepage destinations return 200. All 21 HTML routes have one main heading, unique IDs and existing local references/fragments. External booking destinations were inspected in markup but not followed or submitted.
- Contrast: tested homepage text combinations exceed 4.5:1; checked focus colours exceed 3:1. Dark-hero keyboard focus uses yellow. This is a limited colour check, not a complete accessibility assessment.
- Reflow: 720 and 360 px layouts cover the available widths corresponding to 200% and 400% zoom on a 1440 px screen without horizontal content overflow. Actual browser zoom controls, separate text-only enlargement, assistive technology, other browser engines and physical devices were not tested.
- Preservation: 189 protected v6/prior-font/correction files match the starting fingerprints. All original artwork/logo/PDF bytes, supporting HTML, shared stylesheet, scripts and configuration are identical in the v7 copy. Homepage text, IDs and destinations match v6. Five PDFs preserved. No source drift found in the protected set.
- No subagents, Git mutations, external client changes, publication, email activation, installation, account/settings changes or backup claim. The font-analysis package was unavailable; built-in TTF/WOFF2 table readers verified axes/static identity instead. Some initial combined reads were truncated; required current scope/approval/correction sections were recovered by narrower reads.

Evidence: [browser record](BROWSER_CHECKS.json), [static/preservation/contrast record](STATIC_CHECKS.json), [font inspection](FONT_INSPECTION.json), [font provenance](../../../Website/Website_Mockup_v7/assets/fonts/PROVENANCE.json), [direct-file check](DIRECT_FILE_CHECK.json) and [baseline](BASELINE.json). Supporting-page TEAMREVIEW copy findings are preserved, not silently amended within this typography scope. Actual privacy/participant checks and D87 requirements remain on their separate paths.

## One next task and approval gate

Brad visually reviews v7 and records acceptance or specific corrections. No scope reapproval is needed. Finished visual acceptance, artwork amendments, master-brand adoption, document/monthly styling, operational use and publication remain separate. P2-P7 wait for stage authority; API remains BLOCKED. No dependent implementation starts from this report alone.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: Assess the rendered revision and any requested corrections while preserving the approved scope and original assets.
Recommendation only; no model switch. Exact name and medium support checked in host tool metadata and [official OpenAI documentation](https://developers.openai.com/api/docs/models/gpt-6.1-sol), accessed 11 October 2026.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
