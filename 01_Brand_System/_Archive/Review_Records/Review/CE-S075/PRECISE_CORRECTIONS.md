# Clarity Engine: v6 font and spacing corrections

CE-WEB-TYPE-075 | Version 1.0 | Review | 10 October 2026, Pacific/Auckland

Purpose: record the differences between website v6 and Brad's selected Clarvos example. Authority: current review request, D83. This is a correction specification for review, not an implemented revision or an approved master brand standard.

## Finding

Brad's criticism is supported. V6 matches several outer section dimensions but does not match the reference typography. It uses one page font where the reference uses two, adds negative letter spacing, changes some text sizes and changes inner padding. The SVG illustrations introduce a third font, Arial.

The earlier CE-S073 statement about matching sizes was incomplete. Matching headline size and section height does not establish matching type, text width, line breaks or internal spacing. Technical layout passes did not establish visual fidelity.

## Basis and measurement limits

- Visually reviewed saved CE-S073 hero, overview and all four numbered desktop comparisons; phone hero, overview and all numbered sections. Also read the source styles and prior boundary/check records.
- Checked [Clarvos](https://www.clarvos.com/) and the unchanged local v6 preview. Read browser-computed styles at 1440, 768 and 390 px, each 1000 px high. Content widths were 1425, 753 and 375 px respectively. Both pages used the same controlled preview tab. Font loading reported complete.
- Exact transcribed values, selectors and limitations: [MEASUREMENTS.json](MEASUREMENTS.json). Each geometry pair is reference first, v6 second. Font sizes and spacing below are CSS pixels, not screenshot pixels.
- Live Clarvos animates split text and currently shows a different hero action from the saved comparison. Animated child positions/heights and live button widths are unsuitable as acceptance targets. Saved comparisons remain the content/composition reference. Use computed typography and source rules for the corrections below.
- Some saved full-page captures hide the scrollbar or place the fixed reference navigation over later sections. The saved hero comparisons omit the reference navigation at the top. Recapture navigation separately before judging it. Do not reproduce those capture artefacts.

## Required correction register

All corrections remain proposed until Brad records the next scoped instruction. Size pairs mean font size / line height. Letter spacing means the space added between letters.

| ID | Part and location | Observed v6 | Reference target and correction |
|---|---|---|---|
| C01 | Page font roles, `style.css`, `home.css` | DM Sans inherited throughout | Use a permitted PP Frama regular asset for hero/overview headings, process-pill labels, numbered labels and numbered-section descriptive copy. Use the matching Inter face for hero/overview body copy, small card descriptions, section prompt and controls. The reference numbered descriptions use PP Frama even though they look like body copy. Do not replace everything with Inter. |
| C02 | Heading and process letter spacing, `home.css` | Hero: -3.2076 px desktop, -3.6 px tablet, -2 px phone. Overview: -1.134, -2.4, -1.6 px. Process labels/descriptions also tightened | Reference computed letter spacing is `normal` for all these roles. Remove the compensating negative spacing after the font route is settled. Retain regular weight 400. Keep hero sizes 71.28/85.536, 80/96, 40/48 and overview sizes 45.36/54.432, 48/57.6, 32/38.4 at desktop/tablet/phone. These sizes already match. |
| C03 | Small overview-card descriptions, `.process-card p` | Desktop 14.58/21.87; tablet 18/26.1; phone 16/23.2 | Inter: desktop 16.2/22.68; tablet 20/28; phone 18/25.2. Desktop text is 10% undersized; phone text is about 11% undersized. This visibly weakens the card hierarchy. |
| C04 | Overview-card labels, `.process-card h3` | Desktop 19.44/25.272; tablet 20/26; phone 20/26 | PP Frama, normal letter spacing: retain desktop/tablet sizes; phone becomes 18/24.3. Phone labels are too large while their descriptions are too small. |
| C05 | Tablet introduction, `.overview-copy`, `.how-label` | Overview body 20/28. Prompt 24/33.6, weight 400 | At 768 px: overview body becomes Inter 16/22.4; prompt becomes Inter 28/39.2, weight 500. At desktop retain prompt 25.92/36.288 but change weight to 500. At phone retain 24 px prompt size, change line height 33.6 to 28.8 and weight to 500. |
| C06 | Hero action, `.v6-hero-copy .button` | Desktop 19.44/27.216; tablet/phone 18/25.2. Padding desktop 18.144 × 28.512; tablet/phone 16 × 24 | Reference control text is Inter 12.96/12.96 desktop and 16/16 tablet/phone. Padding, vertical × horizontal: desktop 19.44 × 25.92; tablet 24 × 32; phone 22.4 × 25.6. Match type and padding; allow width to follow the approved Clarity Engine label. Do not force the shorter reference label's width. |
| C07 | Overview-card internal spacing, `.process-card`, its heading and icon | Desktop horizontal card padding 23.328; pill vertical padding 10.368. Tablet/phone icon 40, pill 56 high, internal gap 14 | Desktop horizontal card padding becomes 37.26; pill padding becomes 12.96 top/right/bottom and 19.44 left. Desktop icon stays 38.88; pill height becomes 64.8. Tablet/phone icon becomes 48; pill padding 8 top/right/bottom and 24 left; gap becomes 20; pill height becomes 64. At tablet change card content gap 24 to 20.8. Retain phone card gap 16. Restore reference stack gap 21 rather than 20 at tablet/phone. |
| C08 | Text-block widths, `.v6-hero-copy`, `.overview-copy`, `.process-copy>p`, `.process-card p` | Desktop hero body 479.52; overview body 842.39. Tablet first numbered description 689 wide. Card paragraphs shrink to their text width | Desktop reference hero body is 487.52 wide (`60ch` in the reference's inherited Inter context); overview is 812.53 (`100ch`). Tablet numbered description is capped at 521.63 (`52ch` in inherited 16 px Inter context), rather than filling 689. Preserve the cap across numbered descriptions, clamped to available space. Phone width 343 and desktop first description about 422.5 already match. Small card paragraphs should fill their corrected inner width: 210.8 desktop, 256 tablet, 208 phone. `ch` is a font-dependent unit, so measure after loading the permitted face and keep it on the equivalent wrapper. |
| C09 | Phone hero spacing, `.v6-hero-copy` | 32 px padding above the paragraph | Reference has 40 px. Increase this gap by 8 px. Preserve hero start y 160, left inset 32 and 48 px line height at 390 px. Review total hero height after font, copy and control corrections; do not use a fixed height to conceal changed wrapping. |
| C10 | Numbered-section pills, `.process-tag`, its icon | Phone/tablet icon 40/48; internal gap 18 at both widths; tablet line height 27 | Reference icon 48 at both widths; internal gap 20 at both widths. Tablet text line height becomes 26. Retain phone 64 px number disc/pill height and 32 px label-to-description gap. Desktop 64.8 px disc, 25.92 px description gap and outer square-art geometry already match. |
| C11 | Overview sun and underline, `.clear-word` | A 44 px padded image in an inline-flex wrapper. Its line box increases the heading block | Reference phone sun is 44.8 px and sits inline with the heading using baseline adjustment. Reproduce that inline alignment rather than enlarging the heading line box. Preserve the 38.4 px phone heading line height and existing 48 px block gap. Do not subtract section padding to hide the extra line-box height. |
| C12 | Illustration text, six main `assets/*.svg` files | All explicitly specify `Arial,sans-serif`; an HTML font change will not reach them | Review illustration headings, small labels, row spacing and inset text against the saved graphic examples separately. Use a permitted, portable font treatment inside each SVG and check actual image rendering. Reference artwork is raster evidence, so its exact internal font cannot be established from page CSS. No invented font identity or unsupported exact size is proposed here. |

## Font route and order of work

Recommendation: use the reference's two font roles, with a permitted PP Frama webfont and the matching Inter face, then correct C02-C11. Reason: those shapes and font widths control the wrapping and visual rhythm. Trade-off: the exact font route requires a permitted asset and licence evidence; an alternative needs a fresh comparison and explicit acceptance as a visual deviation.

CE-S073 records that PP Frama reuse permission was not established. This session found no PP Frama asset in the relevant brand area. It did not acquire a font, establish a licence or select another substitute. Inter Tight mentioned in the separate document-style task is not evidence that the website reference uses Inter Tight.

Order after scoped authority: settle the permitted font route; assign font roles; remove negative spacing; correct sizes/inner spacing/widths; then recheck line breaks and section rhythm. The hero was previously lengthened to force three desktop lines and seven phone lines. Reassess its footprint after the correct font; do not add more words merely to preserve line counts. Keep Clarity Engine facts and the authentic longer wordmark. Master brand adoption is separate.

## Verification for the subsequent correction

1. Confirm the actual loaded font assets and their permitted use. Check every role against `MEASUREMENTS.json` at 1440, 768 and 390 px.
2. Capture reference and implementation at the same viewport, scrollbar state, zoom and settled scroll position. Inspect navigation, hero, overview and all four numbered sections. Compare inner spacing as well as outer boundaries.
3. Check 320 and 1024 px after the font change. Retest overflow, wrapping, button fit, keyboard controls and graphics affected by it. Let differing copy wrap naturally; record meaningful deviations.
4. Inspect SVG text independently. Preserve checked business facts, all major graphics, the boundary through complete 04, simple footer, original logo, supporting routes and PDF bytes.
5. Return the revised result for Brad's visual review. A technical pass alone does not clear this correction register.

## Status and next task

Review complete; corrections recorded. V6 and CE-S073 evidence remain unchanged. No revised render is claimed. Outer desktop boundaries matching the reference remain useful evidence, but are insufficient for acceptance.

One next task: Brad reviews C01-C12 and confirms the permitted font route and scoped local correction instruction. The request in this session was to review and record corrections. Finished design/content/master brand and publication/live handling remain separate gates.
