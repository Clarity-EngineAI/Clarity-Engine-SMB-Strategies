# Clarity Engine design guide history

Updated 9 November 2026, 7:30 PM NZDT: website v13 row added.

[Open the current guide](CURRENT_DESIGN_GUIDE.md).

This is a source-led progression, not a claim that every past proposal was approved. Earlier guides and accepted references remain at their original locations. The current PDF has its own immutable version folder.

| Date | Step | What changed and how it was treated | Retained source |
| --- | --- | --- | --- |
| 10 October 2026 | CE-012 document style v0.2 | Earlier light A4 document proposal, including Inter Tight and 11 pt reading text. Retained as historical Review, not current guidance. | [Earlier document rules](CE-012_DOCUMENT_STYLE_GUIDE.md) and [visual preview](CE-012_DOCUMENT_STYLE_PREVIEW.html). |
| 10 October 2026 | Marketing brand kit v3 v0.1 | Earlier website-v3-based identity, sales and advertising proposal. Retained as historical Review. The PDF was already named “OLD” when this history was made. | [Earlier PDF](<Brand_Kit_v3/OLD - clarity-engine-marketing-brand-guide.pdf>) and [original kit record](Brand_Kit_v3/README.md). |
| 21 October 2026 | Website v8.1 continuation reference | Records Satoshi Medium, Instrument Sans, charcoal, warm white and yellow, with existing differences between website page families. Observed website specification, not blanket master approval. Retired 29 October 2026. | [Website brand reference](TypeUI_v8_1_Design_Package_Review/brand.md), [colours](TypeUI_v8_1_Design_Package_Review/colors.md), [type](TypeUI_v8_1_Design_Package_Review/components/typography.md) and [layout](TypeUI_v8_1_Design_Package_Review/components/layout.md). |
| 24 October 2026 | S247 website-to-document analysis | Proposed carrying the website identity into lighter print pages. Later direct feedback ruled out yellow document text and headings. | [Analysis](Review/CE-S247-BRANDKIT-20261024-c41e/WEBSITE_TO_DOCUMENT_MAP_v0.1_Review.md) and [colour feedback](Review/CE-S247-BRANDKIT-20261024-c41e/continuations/2026-10-24-d62b-coordination/COLOUR_FEEDBACK_RECORD.md). |
| 24–25 October 2026 | Purpose-led editorial design, S250 to S251 | Newsletter, guide and workbook layouts gained useful images, icons, tables, flowcharts and selected mint/purple/yellow backgrounds. Brad accepted the shown direction on 25 October. This remains a supporting visual reference. | [Accepted five-page reference](../Approved_Library/Editorial_Design_v1.0/README.md) and [approval](../00_Governance/Reviews/CE-S251-EDITORIAL-ACCEPTANCE-20261025-b7e2/APPROVAL_RECORD.md). Earlier S249 and withdrawn S250 proposals remain in their review folders, not accepted alternatives. |
| 25 October 2026 | S252 detailed editorial rules v0.1 | Set out precise colour roles, larger role-specific type, A4 spacing, page parts and checks. Full original specification remains a separate Review record; the current PDF selects and describes its starting rules. | [Detailed source rules](../09_Document_Templates/Review/CE-S252-EDITORIAL-SPEC-20261025-c6d9/DESIGN_GUIDE_v0.1_Review.md). |
| 28 October 2026 | Web and print guide v1.0, retired 29 October 2026 | Combined the current web specification and accepted editorial direction in one nine-page reference. Brad designated this exact PDF as the current project design guide and asked for an easy progression and rewind trail. | [Current version](../Approved_Library/Web_and_Print_Style_Guide_v1.0/README.md) and [decision](../00_Governance/Reviews/CE-DESIGN-CURRENT-20261028-b83e/DECISION.md). |
| 29 October 2026 | Brand kit in `Current/`, CURRENT | Brad confirmed the kit as the one current brand and retired guide v1.0 (D-ONEBRAND-325-9d2c). Colours: Direction A, Kōwhai. Fonts: PP Frama and PP Neue Montreal. Logo, movement (Sweep) and email standards from the logo kit. All rows above are retired history. | [Current entry point](CURRENT_DESIGN_GUIDE.md), [colours](Current/COLOUR_IDENTITY/DIRECTION_A/values.md), [fonts](Current/FONT_DECISION.md), [logo rules](Current/LOGO_BRAND_KIT/LOGO_RULES.md) and [decision](../00_Governance/PROJECT_SCOPE_SUMMARY.md). |
| 7 November 2026 | Guide and document style locked as overruling style, CURRENT | Brad: the document style (lilac, mint, yellow, pale grey labels on white) overrules all other branding rules for forms, documents and diagrams (D-DOCSTYLE-MASTER-20261107). Benchmark: the B1 AI policy example. Website stays on Kōwhai and Tide pending a mockup; brand kit updated only if Brad approves it. | [Guide and document style](Current/GUIDE_AND_DOCUMENT_STYLE.md) and [benchmark](../09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/example/AI_POLICY_EXAMPLE_BUILDER_v0.1_Review.html). |
| 9 November 2026 | Website follows the document style (v13), CURRENT for the website | Brad kept v13's look for the website (D-WEBV13-LOOK-20261109). White sections replace v12's Tide bands; lilac stage labels, mint time labels, Tide for links only, ink focus ring, square corners, no shadows, no yellow heading line. Brand kit website records updated (CE-BRANDKIT-V13-20261109): `CURRENT_DESIGN_GUIDE.md`, a website section added to `values.md` (no colour value changed), `DESIGN.md` rewritten with v12's rules kept in a Superseded section. Documents and `GUIDE_AND_DOCUMENT_STYLE.md` unchanged. **Rewind to v12:** Brad decides; the v12 page is unchanged in `Website_Mockup_v12/`; restore the three records from git as copies (`DESIGN.md` at cf844a90, `CURRENT_DESIGN_GUIDE.md` at f254492f, `values.md` at 65a56bad), then add a new row here. Do not reset history. | [v13 home page](Website_Mockup_v13_Document_Style/index.html), [v13 notes](Website_Mockup_v13_Document_Style/README.md), [v12 home page](Website_Mockup_v12/index.html), [compare page](Website_Mockup_v13_Compare/index.html), [website colours](Current/COLOUR_IDENTITY/DIRECTION_A/values.md#website-from-9-november-2026) and [decision checkpoint](../00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_KEPT.md). |

## Compare before changing

1. Open the current PDF and the earlier source above.
2. Compare only the affected areas, such as fonts, colour roles or print spacing. Earlier proposals can contain conflicting rules.
3. Check the recorded approval scope. A retained proposal does not become approved because it is available.

## Return to an earlier version

1. Brad identifies the exact earlier file and decides which rules should apply again. If it was only a proposal, approval is part of that decision.
2. Preserve the current version. Make the selected earlier version available as an unchanged versioned copy and verify it against the retained original.
3. Update CURRENT_DESIGN_GUIDE.md and the approved-library entry point, then add a dated history entry linking the decision and both versions.
4. Update the assistant instructions, project source map and practical guide. Any changes to existing website or template implementations need their own scope.
5. Check links and fingerprints. Do not delete files, reset Git history or automatically roll back the website.

This is a reversible guide-selection process. It does not restore an entire application or guarantee an off-device backup. Exact retained-file hashes are recorded with [this change’s checks](../00_Governance/Reviews/CE-DESIGN-CURRENT-20261028-b83e/CHECKS.json).

## 28 October 2026 | Source clarification and verified recovery snapshot

Brad identified the accurate PDF inside Brand_Kit_v3 and the latest unfinished v8.1 working website. The PDF is identical to current guide v1.0, so there is no new design version. His already segregated wrong logos remain in place and are not current assets. The old kit’s lime/blue tokens are historical.

[The private recovery snapshot](../00_Governance/Reviews/CE-BRAND-RECOVERY-20261028-c62a/RECOVERY_RESULT.md) was uploaded to the existing restricted Drive library, freshly downloaded and all 156 source files restored and matched. It includes the complete named working website as a preserved reference, not a finished release. The archive retains earlier source documents and wrong-logo files with explicit roles. It is not a complete project backup. [Next consolidation proposal](../00_Governance/Reviews/CE-BRAND-RECOVERY-20261028-c62a/BRAND_SYSTEM_PLAN.md).
