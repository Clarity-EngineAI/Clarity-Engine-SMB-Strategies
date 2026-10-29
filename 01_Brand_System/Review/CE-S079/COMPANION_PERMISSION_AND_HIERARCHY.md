# Clarity Engine companion and typography evidence

CE-WEB-TYPE-079 | Version 1.0 | Review | 10 October 2026, Pacific/Auckland

Purpose: verify the companion proposal, font permission position and detailed width/weight evidence before scoping a website revision. Authority: Brad's current request, recorded as D88. PP Frama Regular remains selected under D86. This review does not choose the companion, establish proprietary entitlement or implement a revision.

## Decision position

- PP Frama Regular: selected. Supplied file identity and permitted use: STATUS: NOT CONFIRMED.
- Instrument Sans: recommended companion. Brad's choice: STATUS: NOT CONFIRMED.
- Revision scope: pending those inputs. V6 remains unchanged and Review.

Brad was asked whether to choose Instrument Sans or compare it with Manrope, and where the PP Frama files and permission evidence are held. No answer was available at this checkpoint. The heading-face choice was not asked again.

## Font width and weight

Width controls how narrow or wide the letters are. Weight controls their thickness. Text-block width controls wrapping; letter spacing controls the gap between letters. These are separate settings and need separate records.

The [official Instrument Sans metadata](https://raw.githubusercontent.com/google/fonts/main/ofl/instrumentsans/METADATA.pb) identifies `wdth` 75–100 and `wght` 400–700. Its [build configuration](https://raw.githubusercontent.com/Instrument/instrument-sans/master/sources/config.yaml) names Normal width as 100, Regular weight as 400 and Medium as 500. The upstream README mistakenly repeats `wdth` for its weight row; do not copy that label into CSS. The source configuration and metadata distinguish the axes. Text snapshots are saved in `sources/`; no font binary was acquired.

Recommended starting point if Instrument Sans is selected: normal width 100% for all its roles, Regular 400 for ordinary copy and Medium 500 for the section prompt. Medium 500 for controls is a separate design recommendation from CE-S077; the measured reference controls use Regular 400. Keep this distinction visible during selection and comparison. No condensed setting has been selected or measured. The trade-off in changing width or weight is changed letter shapes, text widths and line breaks.

For a later permitted variable asset, declare only its verified supported ranges. Prefer `font-stretch: 100%` and per-role `font-weight` values, with `font-variation-settings: normal`, so an inherited low-level variation setting cannot lock all roles to the same weight. [CSS documentation](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-stretch) maps normal width to 100%; [variation settings documentation](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-variation-settings) explains low-level axis controls. If low-level settings are needed, record both width and weight per role and test them. Do not use horizontal scaling, negative letter spacing or narrower text boxes to disguise the wrong font width. Disable synthetic styling when checking actual loaded faces. A static file must not be declared as a variable range.

The saved Clarvos CSS registers static `PPFrama-Regular.woff2` as `Ppframa`, CSS weight 400. It separately registers a variable family, which the measured heading roles do not select. No `font-stretch`, `font-variation-settings`, `font-optical-sizing` or `scaleX` declaration was found in that saved stylesheet. This supports retaining the static face's natural width; it does not establish the axes or glyphs in a future supplied file.

The [current Frama catalogue](https://pangrampangram.com/products/frama) distinguishes Display and Text cuts and labels Regular as 370. Its version is 1.1. Keep that design label separate from the reference's CSS alias of 400. Do not replace the selected static face with Text Regular or set a variable font to 400 and claim equivalence. Inspect the permitted file's names, version, weight and any variation axes first. PP Frama width/variable settings remain file-dependent.

## Detailed hierarchy evidence

Sizes below are font size / line height in CSS pixels, observed at the three named browser widths. They are reference values, carried from CE-S075 with CE-S076's visible-button-label correction, rather than a newly rendered or approved design. Companion assignments remain proposed. All these roles use normal letter spacing in the reference.

| Role | Font role | Width | Weight | 1440 px | 768 px | 390 px |
|---|---|---|---|---|---|---|
| Hero heading | PP Frama Regular | Native static | 400 static alias* | 71.28/85.536 | 80/96 | 40/48 |
| Hero paragraph | Instrument Sans | 100% | 400 | 19.44/27.216 | 16/22.4 | 16/22.4 |
| Hero button label | Instrument Sans | 100% | 500 proposed** | 16/16 | 16/16 | 16/16 |
| Overview heading | PP Frama Regular | Native static | 400 static alias* | 45.36/54.432 | 48/57.6 | 32/38.4 |
| Overview paragraph | Instrument Sans | 100% | 400 | 19.44/27.216 | 16/22.4 | 16/22.4 |
| Section prompt | Instrument Sans | 100% | 500 | 25.92/36.288 | 28/39.2 | 24/28.8 |
| Overview card label | PP Frama Regular | Native static | 400 static alias* | 19.44/25.272 | 20/26 | 18/24.3 |
| Overview card description | Instrument Sans | 100% | 400 | 16.2/22.68 | 20/28 | 18/25.2 |
| Numbered section label | PP Frama Regular | Native static | 400 static alias* | 19.44/25.272 | 20/26 | 18/24.3 |
| Numbered section description | PP Frama Regular | Native static | 400 static alias* | 19.44/25.272 | 20/26 | 18/24.3 |

* PP Frama 400 means the reference's static-face CSS registration. The supplied face and mapping still need verification; it is not a confirmed variable `wght` value. ** Control 500 is proposed; reference control weight is 400. The section prompt's 500 is measured. The hero's tablet size exceeding its desktop size is an observed breakpoint result, not a new scaling rule. Preserve fluid behaviour when scope is agreed.

The machine-readable record [HIERARCHY_EVIDENCE.json](HIERARCHY_EVIDENCE.json) retains the existing selectors, source values and proposed settings separately. Numbered descriptions use PP Frama despite looking like ordinary body text. The authentic logo/wordmark is separate. Navigation, supporting pages and footer have not been independently assigned a new hierarchy here.

## Text-block widths

CE-S076 remains the authority for corrected C06/C07/C08 details. The reference puts character-based caps on Inter wrappers around some PP Frama text. `ch` depends on the wrapper font's zero-character width, not the visible paragraph's face alone.

| Text block | Recorded reference limit | Interpretation before revision scope |
|---|---|---|
| Hero paragraph | 60ch; about 487.52 px at 1440 | Measure again with the selected companion on the equivalent wrapper. |
| Overview paragraph | 100ch; about 812.53 px at 1440 | Same font-dependent limitation. |
| Numbered 01 | 52ch desktop and tablet; about 422.52/521.625 px | Retain this distinct rule as evidence; later comparison must confirm wrapping. |
| Numbered 02–04 | 50ch desktop; tablet/phone cap removed | Do not generalise 01's tablet cap across all sections. |
| Small card descriptions | Available corrected inner width; about 210.8/256/208 px | Follow card geometry, rather than shrinking to the text's intrinsic width. |

These measurements do not select a condensed font width. Avoid loading hidden Inter solely to preserve old `ch` measurements. Keep letter width, wrapper width, line height and padding distinct. Changing the companion intentionally departs from exact reference typography and requires new measurements after permitted fonts load. C12 illustration text remains separate: the six SVG images declare Arial and do not inherit page fonts.

## Permission evidence

Instrument Sans has a verified supply route under the [SIL Open Font Licence 1.1](https://raw.githubusercontent.com/google/fonts/main/ofl/instrumentsans/OFL.txt), subject to its conditions and retained notices. This establishes a supply route, not Brad's design acceptance. No binary was downloaded or installed.

No PP Frama or Instrument Sans binary was found in the current workspace font search. Files and entitlements outside this workspace, accounts and archives were not searched. Reference font URLs identify the face; they do not supply permission to copy or hotlink it.

For PP Frama, the next evidence needs the file path and a non-sensitive permission pointer covering the licensee, supplied style/version and intended local development/web use. Sensitive receipts can remain outside the reusable library. Public use also needs applicable domain/view/term coverage; illustration, logo, document and repository redistribution uses need their own applicable coverage.

The [foundry FAQ](https://pangrampangram.com/pages/faq) limits free trials to personal/non-commercial use while including examples of testing and proofing. It does not settle this Clarity Engine business use. It also distinguishes company licence terms from individual/freelancer terms. The [general EULA](https://pangrampangram.com/pages/eula) states a one-year period and chosen-weight coverage. Resolve applicable terms from the actual entitlement or written foundry clarification, rather than assuming every licensee has the same renewal term. No purchase or contact with the foundry was made.

## Checks and remaining action

Read the current decisions and routed review evidence; checked saved reference CSS and all 30 typography records; applied the earlier visible-label correction in the evidence table; verified official Instrument metadata/configuration/licence and current foundry pages. Direct source reads recovered the configuration after two guessed designspace URLs failed. Earlier combined tool outputs were truncated; routed source sections were recovered through smaller reads. Initial manifest/context root-path guesses were absent; authoritative routed paths were used.

Prior CE-S077 fingerprints: 177 of 179 matched. Two security documents already differed before this work: `03_Security/CE-005_CLIENT_PRIVACY_DRAFT.md` and `03_Security/CE-005_DISCOVERY_HANDLING_DRAFT.md`. Their current content was preserved, not reconciled or overwritten. This is a separate-work mismatch, not typography evidence. Exact hashes are in [PRIOR_CHECKPOINT_DRIFT.json](PRIOR_CHECKPOINT_DRIFT.json). Current preservation and close-out checks are recorded separately.

No paired font render, new visual acceptance, supplied-file axis/glyph verification, full-site retest or remote-backup claim. No website, prior review, security or discovery edit. No agents, settings/installations, spending, sending, deletion, publication or commit/push.

One next task: Brad resolves the companion choice and supplies PP Frama files/permission evidence. Then review those inputs and record a bounded revision scope. Scope and implementation remain pending; final visual acceptance, master-brand adoption and live release are separate.


## Shared workspace reconciliation

Another chat completed the BOOST-use approval as CE-S078/D87 and updated the shared manifest to v1.74/context v0.75 during this review. Its decision, prompt, checkpoint and checks were read and preserved. The two earlier security hash differences correspond to separately updated files; this task does not change their content or approval. A session-number collision was caught before overwriting the existing prompt. This task's new review folder and preliminary checkpoint were moved from the unused typography CE-S078 paths to CE-S079, with current metadata corrected. No existing BOOST record was renamed or replaced. Current governance snapshots are retained in originals/PRE_CLOSEOUT_v1.74. D88 records this task; manifest v1.75/context v0.76 retain D87 and the separate BOOST handling next step.
