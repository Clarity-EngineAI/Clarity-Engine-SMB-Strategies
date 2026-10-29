# Clarity Engine website font route and correction review

CE-WEB-TYPE-076 | Version 1.0 | Review | 10 October 2026, Pacific/Auckland

Purpose: settle the recommended font route and check C01-C12 before implementation. Authority: Brad's current review request, D84. Brad approves the route and any later implementation. Route approval: STATUS: NOT CONFIRMED. Website v6 remains unchanged and Review.

Use this review with [C01-C12](../CE-S075/PRECISE_CORRECTIONS.md). The clarifications below replace the proposed C06 desktop label size, C07 tablet pill dimensions and C08 shared width cap. The original register and measurements remain preserved as evidence.

## Recommended font route

Use **static PP Frama Regular** for the main headings, overview-card labels, numbered labels and numbered descriptions. Use **Inter 18pt Regular** for ordinary paragraphs, small card descriptions and controls, plus **Inter 18pt Medium** for “Here's how we do it”. These are the reference's two font roles. Keep the authentic Clarity Engine logo and wordmark treatment separate.

The saved reference CSS identifies `PPFrama-Regular.woff2` at CSS weight 400, `Inter_18pt-Regular.ttf` at 400 and `Inter_18pt-Medium.woff2` at 500. It also declares a PP Frama variable face, but the measured roles declare the static `Ppframa` family. A variable font contains several weights or other adjustable designs in one file. Its default appearance need not match a named static file.

Prefer permitted static assets with the corresponding names and style. The current [Frama catalogue](https://pangrampangram.com/products/frama) lists both Display and Text designs and labels Regular as 370. Do not substitute the Text cut or assume a variable weight of 400 reproduces the reference's static Regular. Confirm the supplied file's identity, version and rendered appearance before declaring a match.

Inter is free under the [SIL Open Font Licence](https://raw.githubusercontent.com/rsms/inter/master/LICENSE.txt), including embedding and redistribution subject to its conditions. Retain its copyright and licence when bundling files. Use an official Inter distribution; verify the 18pt design rather than substituting Inter Tight. If only a variable asset is available, fix its optical-size setting to the intended design and compare it before acceptance. Optical size changes letter shapes for different reading sizes. The [Inter project](https://rsms.me/inter/) confirms separate text/display designs and an optical-size range.

### Permission and maintenance

The checked [Pangram Pangram licence](https://pangrampangram.com/pages/eula) requires website coverage by domain or subdomain and monthly page views. Its general licence term is one year with renewal. Use the terms attached to any actual purchase or existing entitlement; those were not available here. Confirm the licensee, Regular style, permitted local development, target domain coverage, view allowance and expiry. No price is quoted because an applicable package has not been established.

The [foundry FAQ](https://pangrampangram.com/pages/faq) permits personal testing and proofing while excluding commercial use from its free offer. This does not establish permission for this business project. Obtain the permitted files through the foundry or an existing entitlement. Reference-site files are identity evidence only. Do not copy or hotlink them as the project's font supply. Font use in illustrations, a logo or documents may need different coverage; do not extend website permission to those uses automatically.

Recommendation: retain the exact-font route because Brad requested fidelity to this example. The cost is licence administration and any applicable renewal. After authority, keep the permitted webfont files with the site, so rendering does not depend on a separate font service. System-wide installation is unnecessary. Check permitted repository distribution before adding proprietary font files to Git.

If Brad chooses to avoid that cost, review a named free alternative as a deliberate design change. No substitute has been selected or visually accepted. Do not silently keep DM Sans, replace all roles with Inter, or claim a substitute matches PP Frama.

## Corrections reviewed

| Item | Review result | Instruction for a later authorised revision |
|---|---|---|
| C01 | Clarify asset identity | Use the two roles above with verified permitted files. Exact glyph identity remains to be checked after loading those files. |
| C02 | Retain | Remove the negative spacing from the specified headings, labels and numbered descriptions after assigning fonts. Keep matching headline sizes and line heights. Do not apply this as a blanket wordmark change. |
| C03 | Retain | Correct card body size/line height to 16.2/22.68 desktop, 20/28 tablet and 18/25.2 phone. |
| C04 | Retain | Phone card labels become 18/24.3; retain desktop/tablet sizes, with normal letter spacing. |
| C05 | Retain | Tablet overview body becomes 16/22.4. Section prompt uses Medium 500 with the recorded sizes and line heights. |
| C06 | Correct desktop label target | Actual label is 16/16 at all three measured widths. Preserve the separately measured padding below. |
| C07 | Correct tablet pill target | Tablet overview pills are 80 px high; phone pills are 64 px. Use the distinct padding below. |
| C08 | Correct per-section width scope | Only numbered 01 retains the 52ch cap at tablet. Other descriptions have different limits, as shown below. |
| C09 | Retain | Phone hero paragraph gap becomes 40 px. Review natural wrapping and height after the type changes. |
| C10 | Clarify tablet height | Retain the existing 80 px tablet number disc and pill. Change the gap to 20 px and tablet line height to 26 px. Phone disc/pill remains 64 px with a 48 px icon. |
| C11 | Retain with visual check | Restore inline sun alignment without enlarging the heading line box. Source uses 1.4em width, giving 44.8 px with the phone heading, and vertical margin adjustment. Check the actual line breaks. |
| C12 | Separate review required | Six SVG illustrations declare Arial independently. Review labels, line spacing and insets separately; this item is not a finished numeric replacement specification. |

### C06 label and outer button

The earlier measurement selected the link element. Its child label has a separate minimum size. At desktop the parent is 12.96/12.96, but the visible label is **16/16**. At tablet and phone both are 16/16. This distinction is confirmed by saved CSS and fresh browser measurements.

| Browser width | Visible label size and line height | Padding top/bottom | Padding left/right |
|---|---|---|---|
| 1440 px | 16/16 px | 19.44 px | 25.92 px |
| 768 px | 16/16 px | 24 px | 32 px |
| 390 px | 16/16 px | 22.4 px | 25.6 px |

Keep padding independent of the label size. Changing the label to 16 px and applying 1.5em padding to that same element would produce the wrong desktop padding. Let width follow the Clarity Engine label. The live reference label can change through an experiment; its exact width remains unsuitable as an acceptance target.

### C07 overview pill dimensions

| Browser width | Icon diameter | Pill gap | Padding top/right/bottom/left | Pill height |
|---|---|---|---|---|
| 1440 px | 38.88 px | 16.2 px | 12.96 / 12.96 / 12.96 / 19.44 px | About 64.8 px |
| 768 px | 48 px | 20 px | 16 / 16 / 16 / 24 px | 80 px |
| 390 px | 48 px | 20 px | 8 / 8 / 8 / 24 px | 64 px |

The old C07 combined tablet and phone padding. Correct that distinction while retaining its card padding, content gap and stack-gap instructions. The reference tablet rule keeps 1em vertical padding; the phone rule reduces it to 0.5em.

### C08 numbered descriptions

The reference puts its width limit on an Inter wrapper around PP Frama text. `ch` measures the width of the zero character in the wrapper's font. Putting the limit directly on larger PP Frama text would change its width.

| Section | Desktop cap at 1440 px | Actual width at 768 px | Actual width at 390 px |
|---|---|---|---|
| 01 | 52ch, about 422.52 px | 521.625 px, capped at 52ch | 343 px, limited by available space |
| 02 | 50ch, about 406.27 px | 625 px, cap removed | 295 px, cap removed |
| 03 | 50ch, about 406.27 px | 689 px, cap removed | 343 px, cap removed |
| 04 | 50ch, about 406.27 px | 625 px, cap removed | 295 px, cap removed |

Preserve these distinct rules. The old instruction to keep 52ch across all four descriptions was an unsupported generalisation from the first element. Recheck 03's desktop width as well as 01's tablet cap. Keep the remaining hero, overview and card paragraph width instructions from C08, measuring after font loading. These dimensions are observations at the named widths, not fixed dimensions for every screen.

## Proposed implementation scope

After Brad confirms the font route, permitted assets and local correction instruction:

1. Preserve v6 and create a separate revision. Assign font roles first, then apply C02-C11 with this review's overrides. Keep content unchanged unless Brad separately requests a copy revision.
2. Review C12's six illustrations as a separate typography pass within the agreed scope. An SVG shown as an image will not inherit the page font. Choose a permitted portable treatment and inspect the actual images. Converting text to paths can preserve its shapes, but does not remove licence requirements and makes later text edits harder. Preserve editable originals and useful image descriptions.
3. Check loaded faces, styles and resulting line breaks at 1440, 768 and 390 px, then check 320 and 1024 px for wrapping, overflow, buttons, keyboard use and artwork. Compare under equal viewport, zoom, scrollbar and settled scroll conditions. Inspect navigation separately from prior capture artefacts.
4. Keep checked facts, quote-only prices, the authentic logo, all routes/PDFs, conditional connection wording, graphics through complete 04, simple footer and booking URL `https://cal.com/brad-friis/ai-for-business`.
5. Return the revision for Brad's visual review. Implementation permission does not approve the finished design, master brand or live release.

## Evidence and remaining decision

Evidence: [focused measurements](FOCUSED_MEASUREMENTS.json), preserved [30 paired observations](../CE-S075/MEASUREMENTS.json), saved reference HTML/CSS in `../CE-S073/reference/` and the phone overview comparison in `../CE-S073/comparisons/overview-390.jpg`. Browser checks covered the label/parent, overview pills and all four numbered-description wrappers; this was not a new full-site comparison. Font loading reported complete; independent glyph identity was not established. Website tests were not repeated because the implementation is unchanged.

The font specification is now specific enough for a decision. Permission to use PP Frama for Clarity Engine remains unestablished, and no font was acquired or installed. Brad was asked whether an existing licence and asset location are available, or whether to review a free alternative. No answer is recorded in this close-out.

One next task: Brad reviews this corrected specification and confirms the font route and permitted asset evidence. Scope the subsequent local revision at that decision. Exact-font implementation waits for that evidence; no implementation follows from this review alone.
