# Clarity Engine | Bounded website scope review

Asset: CE-WEB-TYPE-088-REVIEW | Version 1.0 | Status: Review
Date: 10 October 2026, Pacific/Auckland | Approval authority: Brad Friis
Purpose: review the saved v7 scope with the font decision settled.
Authority: current request, “Review the bounded scope with the font choice settled.” This authorises review. Scope approval: STATUS: NOT CONFIRMED.

## Recommendation

Accept [REVISION_SCOPE.md v1.0](../CE-S087-SATOSHI/REVISION_SCOPE.md) as written for one local v7 homepage revision. No scope amendment is needed before Brad's decision. Satoshi Medium 500 and Instrument Sans are settled under D94/D92; no further font selection is needed.

The scope covers navigation, hero, overview, complete numbered sections 01-04 and the existing footer. It allows font-role changes, C01-C11 corrections and narrow responsive adjustments. C12 covers inspection of the six illustrations and a recorded follow-up where needed; it does not authorise artwork edits. Supporting pages are copied for working routes, with homepage font overrides kept separate.

The main trade-off: Satoshi differs from the reference font, so line breaks and page height can change. Preserve the composition and business copy, allow natural wrapping, and record any size, line-height or breakpoint changes. Do not promise an exact font match or force the old line counts.

## Review findings

| Check | Result and supporting record |
|---|---|
| Font decision | D94 and HEADING_DECISION.md confirm Satoshi Medium 500; D92 retains Instrument Sans. Older pending font questions are historical. |
| Correction precedence | Scope correctly replaces the old font route and uses CE-S076 for C06 visible label 16/16, C07 tablet 80 px versus phone 64 px pills, and C08 section-specific width caps. CE-S075 supplies the remaining corrections. |
| Responsive need | Saved CE-S086 browser evidence reports Satoshi hero body and card headings at 13.824 px at 1024 px, with hero heading 50.688 px there versus 80 px at 768 px. The narrow readability/breakpoint correction is justified. These are prior observations, not new renders. |
| Preservation | Separate v7 copy; v6, comparisons, logo, copy, graphics, supporting pages and PDF bytes preserved. Confirm file identity during implementation, alongside working routes. |
| Test boundary | Loaded fonts/weights/width, wrapping, overflow, navigation, keyboard/menu/links, contrast and zoom/reflow are included. Check both sides of 480/768/992 px, plus 320/390/1024/1440 px. Main SVGs need separate inspection because page fonts do not reach their text. |
| Human review | Return the built page as Review. Technical checks, Brad's visual acceptance, master-brand adoption and publication remain distinct. |
| Other work | Pack P1 remains separately READY under D95. API generation remains BLOCKED. No pack or master-module dependency is changed. |

No blocking scope conflict found. The reference sizes remain starting values where the responsive rule requires adjustment; the revision report must explain differences. Exact local font ranges must be checked from the supplied assets during implementation. Existing source/notice records must travel with copied fonts. This review does not establish new redistribution rights.

## Concrete approval decision

Suggested acceptance wording:

> Approve REVISION_SCOPE.md v1.0 for the local v7 homepage revision and its checks. Return the result for my visual review.

This accepts the proposed role assignments and corrective scope. It does not approve the finished design, artwork edits, document styles, master brand or publication.

One next task: Brad accepts or amends the saved scope. Record his decision before implementation. After acceptance, check fresh output/evidence paths, then build and verify the single bounded revision.

## Checks and limits

Read the current handover, manifest header/2.1/D92-D95/CE-WEB-001/Q14/7.1, context startup, heading decision, full scope, C01-C12, CE-S076 overrides, CE-S079 width/weight explanation and dated font/browser records. Verified the existing Satoshi file against its recorded hash. New report and close-out records saved and read back; protected-file and path results in VERIFICATION.json beside this file.

No revised website, fresh browser/visual check, font-binary axis inspection, physical-device or accessibility conformance test. Initial root-level manifest/context paths were absent; authoritative library paths used. Several combined reads were truncated; relevant scope/correction/authority sections were recovered through narrower reads and structured extraction. No inaccessible required source remains.
