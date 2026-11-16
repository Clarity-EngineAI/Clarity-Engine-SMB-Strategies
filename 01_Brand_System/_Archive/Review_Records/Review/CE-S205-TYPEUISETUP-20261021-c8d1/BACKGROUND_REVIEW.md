# Clarity Engine TypeUI setup and design check

CE-S205-TYPEUISETUP-20261021-c8d1. Version 1.0 Review. 21 October 2026, Pacific/Auckland. Local setup and preservation checks COMPLETE. This is a website continuation setup, not a master brand standard or public release.

## Result

TypeUI guidance is installed only inside `../../Website_v8_1_TypeUI_Working_Copy/`. There are 24 added instruction/metadata files: 15 design files, six fundamentals files with their MIT notice, a scoped AGENTS.md and a short TYPEUI_SETUP.md. All 71 existing website files remain byte-for-byte identical to the source v8.1 website. The original Website_Mockup_v8 and Minimal were not edited. No website styles, text, fonts, images, scripts, downloads or configuration changed. No cloud changes, installation outside the copy, new framework or publication.

The installed directories are `.agents/skills/typeui-design-system/` and `.agents/skills/typeui-fundamentals/` beneath the copied website. The authoritative parent project and user-level skill/configuration directories received no TypeUI installation. No .claude target was installed. Future separate project work should open the copied website folder and start a new turn so local guidance can be discovered; the scoped AGENTS.md links it directly. The assistant also read the relevant installed guidance directly during this setup. Automatic skill activation in a fresh chat was not exercised.

## Import discrepancy found and resolved locally

Twelve supporting Markdown files returned by TypeUI match the prepared ZIP exactly. TypeUI rewrote the entry file's front matter and appended a critical-rule/module index section. The imported metadata incorrectly described near-black/white default colours, Inter-style typography, a 4 px spacing grid and generic 6/8/12 px corners. These contradict the actual cream/yellow/ink palette, Satoshi/Instrument/DM Sans families and page-specific spacing/corners.

The local entry file now names the observed source values and links the precise modules. Remote project/package identifiers remain unchanged. A local preservation boundary explains the current authority, correct workspace-root path interpretation and the risk that a fresh package pull could restore generic defaults. A stale sentence saying the package was never uploaded was corrected in local checks.md to distinguish Brad's import, verified retrieval and untested generation. The online package, original prepared ZIP and its source Markdown remain unchanged. No cloud edit or publish was needed or performed.

Generic principles such as 1.0 heading leading, mandatory 32 px heading margins, a four-point grid or automatic concentric corners can change this existing design. The copied site's AGENTS.md makes Brad's preservation instruction explicit and directs genuine accessibility concerns into review before fixes are scoped. It does not claim accessibility conformance or allow a failing feature to be released. No generate/variation/cleanup workflow was started. Existing small-label and other accessibility concerns remain in S204 background notes; no proposed improvement was silently applied.

## Checks completed

- `checks/BASELINE.json`: all 71 source/copy files identical before setup; shared-file fingerprints captured under the owned saving lock.
- `checks/IMPORT_COMPARISON.json`: exact comparison of the 13 prepared Markdown sources against delivered TypeUI files, with entry-file differences retained. Original full payload/diff stay in local-evidence/.
- `checks/INSTALLATION.json`: correct workspace/package selection, explicit project paths, delivered/installed fingerprints and local adjustments.
- `checks/PRESERVATION.json` and `checks/INSTALLED_FILES.json`: original and 71 existing copied files unchanged; exactly 24 permitted local additions; no remaining generic metadata; linked local modules resolve. No new nested website or runtime dependency.
- `checks/BROWSER_CHECKS.json`: all 21 pages at 1440 x 1000 and 390 x 844 CSS pixels in installed Google Chrome, no sideways page scrolling, broken images or browser page errors. Eight original/copy full-page PNG comparisons across homepage, services, pricing and ChatGPT resource at both sizes are byte-for-byte exact. Screenshots/contact sheet were visually inspected for the retained artwork, hierarchy and layout. All 15 selected interaction/fallback assertions pass: tabs/click/End, reveal, cover selection, services choices, guide choice, truthful local-only enquiry status, mobile menu/Escape and no-JavaScript examples. Existing source unchanged is also independently checked by SHA-256.
- Screenshot-only DOM used eager image decoding, instant scroll and hidden fixed homepage frame for capture stability. No product files changed. All external browser requests were blocked during HTTP tests; no real booking or external submission.
- `checks/REMOTE_SCOPE.json`: Clarity package metadata unchanged; Minimal still has its prior package update timestamp and was not a tool target. These read-only observations do not assert a full account history audit.
- Practical guide now starts with one simple action: open the working homepage and tell the assistant one requested change. Its contents entry and new links checked. Handover routes/version and final source-preservation check completed before saving; see final check record.

## Limits

No website redesign or new feature was used as an installation test. The eight screenshots prove unchanged rendering for the sampled pages/sizes, not that a future AI edit will preserve the design automatically. No fresh-chat automatic skill activation, generation/finalisation flow, complete accessibility/contrast audit, intended-reader trial, physical-device/cross-browser/PDF review or public-release acceptance. No change to the TypeUI online generic metadata; compare before any refresh. The local package is deliberately corrected and will differ from a fresh raw MCP delivery.

## Reuse opportunity

The import added conflicting defaults even though the supporting modules were exact. Extend the existing website-continuation checklist: compare generated entry metadata as well as component files, then preserve source fingerprints and rendered pairs. Keep the recorded local correction across refreshes. This is an improvement to the current checklist, not a new skill build.

## Single next action

Brad names one small website change and the page it belongs to. The assistant then works only within that express scope using the copied site and installed guidance. Recommendation: start with one small change because it is easy to inspect; trade-off: larger redesigns need a separate brief. Nothing is waiting for publication or master-brand approval within this completed setup.

[Open the working homepage](../../../Website/Website_v8_1_TypeUI_Working_Copy/index.html). [Read the short user guide](../../../../../11_Training_and_Adoption/User_Guide/website-typeui.md).
