# Clarity Engine | Satoshi website revision scope

Asset: CE-WEB-TYPE-087-SCOPE | Version 1.0 | Status: Review
Date: 10 October 2026, Pacific/Auckland | Approval authority: Brad Friis
Purpose: define the local website revision after the heading choice, before implementation.
Location: 01_Brand_System/Review/CE-S087-SATOSHI/
Authority: D94 and [recorded heading decision](HEADING_DECISION.md). Scope approval: STATUS: NOT CONFIRMED.

## Recommended revision

Create `01_Brand_System/Website_Mockup_v7/` as a separate local copy of v6. Revise the homepage from navigation through complete numbered section 04 and its existing footer. Use Satoshi Medium 500 for headings, with Instrument Sans for ordinary copy. Correct the measured type and spacing issues, then return the rendered page for Brad's review.

This keeps the selected page composition while making the typography consistent and readable. The trade-off is a deliberate departure from the reference's PP Frama/Inter letter shapes: fresh wrapping checks are required. Do not describe Satoshi as an exact reference-font match.

The role assignments and corrective details below are proposals within this scope. Only the heading choice and Instrument Sans companion are already confirmed.

## Proposed type roles

Weight describes how thick the letters are. Width describes how narrow or wide the letters are. Keep both separate from the width of the text box.

| Role | Proposed family / weight | Width and spacing |
|---|---|---|
| Main and overview headings | Satoshi Medium 500 | Native font width; normal letter spacing |
| Overview-card headings and numbered labels | Satoshi Medium 500 | Native font width; normal letter spacing |
| Numbered-section descriptions | Satoshi Medium 500 | Preserve the reference's display-font role; check longer copy for density |
| Ordinary paragraphs and card descriptions | Instrument Sans Regular 400 | Normal width 100%; normal letter spacing |
| “Here's how we do it” prompt | Instrument Sans Medium 500 | Normal width 100% |
| Navigation, button labels and footer copy | Instrument Sans Regular 400 | Normal width 100%; visible hero button label 16/16 px |
| Existing Clarity Engine wordmark | Instrument Sans Medium 500 | Retain existing wordmark proportions and spacing; do not redesign the logo |

Use the existing unchanged official Satoshi 500 review file and Instrument Sans file, with their source records and notices. Declare Satoshi as the supplied static 500 face, not an invented variable range. Use verified Instrument weight/width ranges; prevent inherited settings or synthetic styling from changing the intended role. No system font installation, new dependency or external font service is needed for the local review.

## Correction contract

Read [C01-C12](../CE-S075/PRECISE_CORRECTIONS.md), with [CE-S076 corrections](../CE-S076/FONT_ROUTE_AND_CORRECTION_REVIEW.md) taking precedence for C06/C07/C08. The font choices above replace their old PP Frama/Inter route. [CE-S079](../CE-S079/COMPANION_PERMISSION_AND_HIERARCHY.md) explains width and weight; its old pending companion/proprietary-font questions are resolved by D92/D94.

| Item | Bounded change and required check |
|---|---|
| C01-C02 | Apply the proposed roles; remove compensating negative spacing from headings, labels and numbered descriptions. Keep wordmark styling separate. Use existing headline sizes/line heights as the starting point, then check natural wrapping. |
| C03-C05 | Correct card body type, phone labels and overview prompt using the table below. |
| C06 | Hero button visible label 16/16 px. Vertical/horizontal padding: 19.44/25.92 desktop, 24/32 tablet, 22.4/25.6 phone. Let width follow its actual Clarity Engine wording. |
| C07 | Correct card inner spacing. Overview pill heights: about 64.8 px desktop, 80 px tablet, 64 px phone. Use CE-S076's distinct tablet and phone padding; retain the corrected card padding/gaps from C07. |
| C08 | Re-measure text-box caps with Instrument Sans loaded. Hero 60ch and overview 100ch are starting rules, not promises of the old pixel widths. Numbered 01 retains 52ch desktop/tablet; 02-04 use 50ch desktop with the cap removed below desktop. Keep caps on equivalent wrappers and clamp to available space. Card paragraphs fill the corrected inner width. |
| C09-C11 | Phone hero paragraph gap 40 px. Correct numbered-pill icon/gaps while retaining 80 px tablet and 64 px phone discs. Align the overview sun inline without enlarging the heading's line box. Check the underline and surrounding gaps visually. |
| C12 | Review all six main SVG illustrations separately for internal font, text fit, row spacing and insets. Record findings and a bounded follow-up if needed. Preserve artwork files in this first revision; page-font changes do not change SVG text. |

Values below are font size / line height in CSS pixels. Desktop/tablet/phone refer to the measured 1440/768/390 px browser widths, not physical device classes.

| Corrected role | Desktop | Tablet | Phone |
|---|---|---|---|
| Card description | 16.2/22.68 | 20/28 | 18/25.2 |
| Card heading | 19.44/25.272 | 20/26 | 18/24.3 |
| Overview paragraph | 19.44/27.216 | 16/22.4 | 16/22.4 |
| Section prompt | 25.92/36.288 | 28/39.2 | 24/28.8 |

## Responsive behaviour

The saved Satoshi comparison shows hero body text at 13.824 px and card headings at 13.824 px at 1024 px wide. The hero heading changes from 50.688 px at 1024 to 80 px at 768 because of an existing breakpoint. These are saved comparison observations, not fresh measurements in this session.

Include a narrow responsive correction: keep reading text at least 16 px, avoid an abrupt enlargement of the hero as the screen narrows, and retain the existing desktop/phone hierarchy where it fits. Check both sides of 480, 768 and 992 px, plus 320, 390, 1024 and 1440 px. Record any size, line-height or breakpoint adjustment in the revision report. Do not shrink the font width, tighten letters or add copy to force the old line counts. Do not use fixed section heights to conceal wrapping.

This responsive adjustment is a new proposal informed by the saved Satoshi evidence, not an already approved reference measurement.

## Output and preservation

- Proposed page: `01_Brand_System/Website_Mockup_v7/index.html` with its own homepage styles, scripts, assets and supporting routes copied from v6. Scope font overrides to the homepage so supporting pages keep their existing design.
- Proposed evidence: `01_Brand_System/Review/CE-S088-SATOSHI-REVISION/`, subject to a fresh ID/path collision check. Include revision report, loaded-font/size/width measurements, screenshots, C01-C12 results and preservation checks.
- Preserve v6, earlier font comparisons, all business copy, original logo, main graphics, working navigation, supporting pages and PDF bytes. No content expansion, pricing changes, new sections or added marketing claims.
- Discovery packs, generator, BOOST approval, monthly PDFs and document standards stay on their separate paths. No publication, email activation, external client change, installation/settings, agents or Git mutation is included. Check applicable font redistribution terms before any later public repository or release step.

## Acceptance checks and approval

After scope authority, implement locally and check actual loaded fonts, weights and Instrument width; wrapping, overflow, images, button fit, navigation, keyboard focus, mobile menu and existing links. Capture navigation, hero, overview and sections 01-04 at matched widths. Inspect the rendered result and SVGs separately. Check contrast and zoom/reflow; state any accessibility or physical-device checks that remain unrun. Preserve existing functionality and record deliberate differences from the reference.

Return the revision as Review. A technical pass does not approve the design. Brad's visual acceptance, broader master-brand adoption and publication remain separate decisions.

**One next task:** Brad reviews or amends this bounded v7 scope. Approval would authorise this local implementation and its checks only. It would not approve the finished result in advance.

No revised website or new browser/visual check was produced during scope preparation.
