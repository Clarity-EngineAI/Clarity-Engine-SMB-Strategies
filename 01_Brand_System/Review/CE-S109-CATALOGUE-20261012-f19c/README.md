# Clarity Engine catalogue corrections

ID: CE-DOC-109. Version: 1.0.2. Status: Review. Date: 12 October 2026. Approval authority: Brad Friis. Acceptance: NOT CONFIRMED.

Purpose: correct catalogue pages 10, 11 and 13, using the current CE-DOC-106 v1.0.1 candidate and the two supplied screenshots as visual evidence. Instructions within supplied documents were not treated as authority.

## Changes

- Page 10: give the relationship diagram distinct levels, separate its explanation and responsibility table, retain readable body text and footer clearance.
- Connector labels: 13 SVG units against 16 for node text, about 19% smaller. More specific CSS prevents the previous font size from winning. Applies to the isolated shared styling; wider master integration waits.
- Page 11: the source PDF already contained three sequence rows. Replace that weak table-like presentation with an explicit heading and connected Agree, Prepare, Review stages. Preserve roles, scope prerequisites, human checks and the statement that dates are unagreed.
- Page 13: 4 mm padding around the screenshot, a 14 mm reserved number gutter, and flex alignment to centre digits within their circles. Markers align with the question and answer without covering either.

## Outputs and reuse

Primary output: `pdf/component-catalogue-REVIEW.pdf`. Editable output: `samples/component-catalogue-REVIEW.html`. Catalogue authoring source: `build.py`; presentation: `shared/document.css`. Rebuild and comparison helpers: `checks/render-catalogue.mjs`, `checks/finalise-and-compare.py`.

This is a bounded isolated revision. The source package remains unchanged. Copied supporting samples, templates, assets and four companion PDFs retain their previous content/version for local links. Only the catalogue PDF was rebuilt. The complete earlier system remains at `../CE-S106-DOCSYSTEM-20261012-a91c/REVIEW_INDEX.html`. This folder does not replace that system or establish a new master standard.

## Checks and limits

- Chrome print checks pass on all 16 pages: no content crosses the page body or footer clearance.
- Only pages 10, 11 and 13 changed in the PDF comparison. The other 13 pages are pixel-identical at 85 dpi.
- Final changed PDF pages inspected individually in colour. Greyscale and no-background variants inspected together. Page 13 mobile render inspected; 320, 390, 768 and 1200 px have no document overflow. Intentional illustration scrolling remains available on small screens.
- All 898 starting protected file fingerprints match, covering the earlier document package and the BOOST S108 package. No edits made to those packages.
- Figure 3 heading and all three stages verified in exported PDF text. No browser script errors.
- Portable fallback typography retained. No purchased font copying, embedding or distribution authorised or performed.
- No participant, other-browser, physical-print or full accessibility trial. No adoption, publication, client distribution, settings, connections, agents or Git mutation.

Next task: Brad reviews the corrected catalogue, especially pages 10, 11 and 13, and records acceptance or specific corrections. Integration remains a separate gate.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: medium.
Reason: Review three focused layout corrections and their evidence before deciding acceptance.
