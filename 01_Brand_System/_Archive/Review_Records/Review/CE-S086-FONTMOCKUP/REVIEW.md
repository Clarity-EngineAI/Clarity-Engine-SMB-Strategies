# Clarity Engine | Three complete heading-font mock-ups

Asset: CE-WEB-TYPE-086-FONTMOCKUP | Version 1.0 | Status: Review
Date: 10 October 2026, Pacific/Auckland | Approval authority: Brad Friis
Purpose: compare three actual heading fonts on the existing homepage before choosing the heading and defining a revision.
Location: 01_Brand_System/Review/CE-S086-FONTMOCKUP/

## Authority and outcome

Brad asked to see Clash Display Medium 500, Cabinet Grotesk and Satoshi in a real page with the font hierarchy, and to choose the heading before defining the revision. This authorises isolated comparison copies. It does not select a font or authorise changes to the existing website.

Open START_HERE.html. The font menu changes the real text throughout the complete homepage. “Show type sizes” labels main headings (H1), section headings (H2), smaller headings (H3) and body copy with their current size, line height and weight. Previewing a font does not record approval. The individual files are clash-display.html, cabinet-grotesk.html and satoshi.html.

All three use the same v6 content, page layout, colours, artwork, spacing and heading weight 500. Instrument Sans is the previously confirmed companion, used at 400 for body copy and buttons. Existing wordmark treatment retained in Instrument Sans 500. Artwork-internal text remains as in the existing illustrations. These choices make a controlled comparison; they do not approve the full role mapping or existing spacing.

Assistant recommendation: Clash Display Medium 500. It gives the large headings the strongest character here. Cabinet Grotesk feels softer; Satoshi is quieter. These are design judgements, not participant evidence. Brad's heading choice remains NOT CONFIRMED.

## Measured hierarchy

Values are CSS pixels. Line height is the distance between text lines. All heading rows use the compared font at 500. Sizes scale with the existing page geometry.

| Role | Desktop, 1440 px | Page preview, 1024 px | Phone, 390 px | Family / weight |
|---|---|---|---|---|
| Main heading H1 | 71.28 / 85.54 | 50.69 / 60.83 | 40 / 48 | Candidate / 500 |
| Overview heading H2 | 45.36 / 54.43 | 32.26 / 38.71 | 32 / 38.4 | Candidate / 500 |
| Overview labels H3 | 19.44 / 25.27 | 13.82 / 17.97 | 20 / 26 | Candidate / 500 |
| Hero body | 19.44 / 27.22 | 13.82 / 19.35 | 16 / 22.4 | Instrument Sans / 400 |
| Hero button | 19.44 / 27.22 | 13.82 / 19.35 | 18 / 25.2 | Instrument Sans / 400 |

The comparison preserves the existing long heading lines and tight letter spacing. These are not newly recommended production settings. Choosing a family comes first. Later scope can address wrapping, spacing and the earlier C01-C12 correction evidence.

## Sources and files

- Source page: 01_Brand_System/Website_Mockup_v6/index.html, style.css, home.css and existing assets. Baseline protected in PRESERVATION_BASELINE.json.
- Official unmodified 500 webfonts obtained directly using the [Fontshare API](https://www.fontshare.com/), one family per request. See FONT_SOURCES.json and sources/*.css for exact asset URLs and SHA-256 hashes.
- Family sources: [Clash Display](https://www.fontshare.com/fonts/clash-display), [Cabinet Grotesk](https://www.fontshare.com/fonts/cabinet-grotesk), [Satoshi](https://www.fontshare.com/fonts/satoshi).
- [ITF Free Font License](https://www.fontshare.com/licenses/itf-ffl) rendered and read on 10 October 2026; version 2.0, 17 August 2026. Sections 01-03 cover ordinary website/self-hosting uses and restrictions. Official files kept unchanged for private local review. Do not distribute font binaries through a public repository or offer editable third-party font generation without checking the applicable terms. No system installation or font conversion.
- Instrument Sans source and retained OFL notice: ../CE-S084-TYPE500/review-fonts/InstrumentSans-variable.ttf and InstrumentSans-OFL.txt.
- Browser evidence: BROWSER_CHECKS.json; desktop/phone full-page PNGs; each *-opening.png; each *-page.jpg. Inline carousel uses actual rendered page images, not simulated font substitutes. INLINE_PREVIEW.html and INLINE_CHECKS.json check its rendering. Editable inspection is in START_HERE.html.

## Checks and limits

Fifteen page/width combinations: three families at 1440, 1024, 768, 390 and 320 px. Required fonts loaded, heading 500/body 400 observed, no horizontal overflow, broken image or page error. No external browser requests. Font picker, size labels and mobile menu worked. The first run exposed a preview-script omission and a transient image-load check; corrected in task-owned files and checks rerun. Existing website files unchanged.

Manually inspected all three desktop opening/overview images, Cabinet Grotesk full-page image and the corrected mobile page. This is a local Chrome check, not a physical-device, screen-reader, participant or complete accessibility audit. Font CSS and actual browser loading verified; independent binary name/axis inspection was unavailable because the existing Python environments lacked fontTools. No installation was performed. No final font, website or brand approval; no publication, settings change, external action, agents, commit/push or backup claim.

One next task: Brad reviews the mock-ups and chooses the heading font. Only after that choice should a bounded website revision be defined. The other chat's D91/C01-C08 setup-content agreement task is preserved. Shared font records were reconciled only after rereading its latest save; manifest v1.80/context v0.81. No overwrite of its task or approvals.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: Record the heading choice from the real-page comparison before defining the website revision.
