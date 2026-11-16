# Clarity Engine website continuation review

CE-S204-TYPEUI-20261021-b6f2. Version 1.0. Status Review. 21 October 2026, Pacific/Auckland. Brad Friis retains approval authority. Preparation and local checks are complete; external import and master-standard acceptance remain separate decisions.

## Result and purpose

A complete unchanged working copy is at `../../Website_v8_1_TypeUI_Working_Copy/`. It is a sibling of the source v8 folder, chosen after checking existing top-level brand folders. All 71 files and 4,378,504 bytes match the source. The original is unchanged. No changes were made inside either website directory, to Minimal or to a framework/configuration.

A separate 13-file Markdown package is at `../../TypeUI_v8_1_Design_Package_Review/`, with an import ZIP alongside it. It describes the actual v8.1 fonts, colour variables, spacing, responsive rules, page families, navigation, buttons, artwork, live HTML illustrations, interactions, forms and downloads. It is a continuation reference, not a generated replacement website or accepted master brand guide. The package preserves page differences rather than silently making them uniform.

## Observed choices

- Homepage loads shared style.css, retained home.css and experience.css; services adds services.css. Supporting pages retain shared DM Sans styling, with resource-specific CSS. Satoshi Medium and Instrument Sans belong to the homepage/services family.
- Cream/ink/yellow form the main palette. Lilac and green distinguish examples and cover artwork. Thermal-colour people and the notch-shaped header are defining visual elements.
- The homepage reads introduction, action, image, process anchors, then Discover/Create/Check/Use and closing action. The Create diagram and Use cover artwork are HTML/CSS constructions. Services uses its own stacked narrative, tool tabs and three-column covers.
- Shared and homepage navigation have different link sets and mobile thresholds. Section widths, corners, type sizes and spacing vary by page family. No single universal spacing scale or identical mobile breakpoint exists.
- Booking links point to the existing external destination. Enquiry/guide forms show honest unavailable-delivery feedback and do not send or save entries. Examples and cover illustrations are local presentations, not working AI integrations or downloadable client packs.

## Checks and evidence

- `checks/INITIAL_COPY.json`: SHA-256 and size of all 71 source/copied files before any package additions. The website copy itself received no additions.
- `checks/STATIC_CHECKS.json`: final source/copy fingerprints still exact; 21 HTML pages; 480 local HTML references and five CSS asset references resolve; local fragments/IDs checked; five PDFs retained.
- `checks/BROWSER_CHECKS.json`: all 21 pages at 1440 x 1000 and 390 x 844 CSS pixels in installed Google Chrome. No document-width overflow, broken images or browser page errors. Satoshi/Instrument load on homepage/services and DM Sans on supporting pages.
- Twenty full-page original/copy comparisons across homepage, services, about, pricing, contact, guides, ChatGPT setup, ChatGPT resource, one article and privacy at both sizes. Eighteen PNGs match exactly. Contact mobile differs by one RGB level in one pixel. Guides mobile differs in 186 pixels, six with channel difference above 2, maximum 11/255. Dimensions and page layout match. These tiny raster differences remain reported; exact file equality independently confirms identical implementation. No strict twenty-for-twenty pixel-equality claim.
- Visual contact-sheet inspection of those ten page pairs at both sizes plus original/copy reference checks and a separate lower-homepage/services review at both sizes. Wide/narrow hierarchy, actual artwork, typography, columns, image crops, forms and footers retained. Full-resolution screenshots saved under screenshots/. The contact sheet is an overview, not a small-text accessibility test.
- Fifteen interaction assertions pass: task click/End, reveal, cover selection, service tab click/End, local-only enquiry status and guide selection at both sizes; mobile menu/Escape; no-JavaScript examples on homepage/services. Source review covers remaining arrow/Home behaviour and no-JavaScript form protection. No real booking or external submit triggered.
- `checks/BREAKPOINT_CHECKS.json`: focused file-URL checks at 320, 768, 991, 992, 1050 and 1051 px for homepage/services. Exact results retained; does not establish every possible viewport.
- `checks/PACKAGE_CHECKS.json`: archive integrity, root SKILL.md, 13 Markdown files, safe relative archive paths and exact extracted/source bytes. Additional link/readback checks recorded at close-out.

## Accessibility concerns and inconsistencies for later review

These are observed concerns or limits, not authorised corrections:

| Observation | Why review it | Proposed next check, not an implementation instruction |
| --- | --- | --- |
| Some labels/caption/footer text is 10 to 13 px, particularly in illustrated covers and phone layouts | May be difficult for some readers | Check enlarged text and ask an intended reader to use the page before choosing any type change. |
| Navigation destinations/order and font families differ between homepage, services and supporting pages | May affect consistency and wayfinding | Decide whether those differences are intentional before a separately scoped change. Preserve current layouts now. |
| Three task/tool choices remain side by side on narrow screens, with small services tab text | Labels wrap and may need a real small-device usability check | Test touch, keyboard focus and text zoom on a phone; do not replace the interaction by assumption. |
| Most palette pairs appear legible, and focus rules are present | No comprehensive contrast, state or background-image analysis was performed | Run a separately scoped accessibility review. No WCAG conformance claimed. |
| Overlapping covers and diagram positioning are intentionally illustrative | Enlarged text or unusual font loading could alter overlap | Review at 200%/400% zoom and with assistive technology before accepting a release. Current file equality does not prove accessibility. |
| Some inherited supporting copy includes old preview/testing wording or product/service statements | The preservation request leaves those words in place; they may need later editorial/current-fact review | Obtain a copy-review scope; do not quietly rewrite source content during duplication. |

No proposed improvement was applied. Cross-browser, physical-device, screen-reader, zoom, exhaustive keyboard/focus, PDF visual/accessibility, current product-claim, load/performance, participant and TypeUI import tests were not completed. This is not a public-release assessment.

## Check limitations and corrected capture issues

The bundled Playwright package initially expected an unavailable browser binary. The existing installed Google Chrome was used instead; nothing was installed. Initial desktop homepage screenshot mismatch was a lazy-image capture timing issue. Stable capture eagerly decodes images and uses instant scrolling; the fixed homepage frame is hidden only in screenshot DOM to avoid full-page capture artefacts. Product files were unchanged. First-run comparison JSON remains retained. One small diagnostic script had a brace typo and was corrected before its result was used. The first guide-link check caught an extra parent-directory step; links were corrected and rechecked before delivery.

`AUTHORITY_AND_RIGHTS.md` details asset origins/notices and exclusions. `TYPEUI_DOCUMENTATION.md` records the current official sources, publication conflict and unknown importer limits. Local preview and Markdown are available without TypeUI installation or upload.

## Single next action

Brad reviews the [working homepage](../../../Website/Website_v8_1_TypeUI_Working_Copy/index.html), [services](../../../Website/Website_v8_1_TypeUI_Working_Copy/services.html) and [short import guide](../../../../../11_Training_and_Adoption/User_Guide/website-typeui.md). Look for a missing page/asset, an unfamiliar layout or confusing instructions. Recommendation: keep this as the v8.1 continuation starting point because it preserves the complete implementation; trade-off: TypeUI still needs the separate local website to retain artwork and behaviour. Review does not permit upload, installation, publication or a master brand standard.

## Saving review note

The general repository rule ignores ZIP files. This exact Markdown-only ZIP was fully unpacked and reviewed, then explicitly staged by its named path under the routine-saving authority. No ignore rule or configuration was changed. Image-bearing website archives remain excluded.
