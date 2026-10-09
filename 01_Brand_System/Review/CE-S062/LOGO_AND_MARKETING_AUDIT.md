# Clarity Engine logo and marketing audit

CE-WEB-LOGO-062 | v0.1 | Review | 10 October 2026, Pacific/Auckland

Purpose: record the requested original-logo correction and locate mismatches in the marketing kit and downloads. Authority: Brad's current website correction and audit request. This does not approve the wider brand system.

## Website correction

- Source: `../../../Clarity_Engine_Transfer/01_Brand_Sources/Logomark_Black_MASTER.png`.
- Original use checked in `../../../Clarity_Engine_Transfer/01_Brand_Sources/document-template.html`: the supplied logomark sits beside the name. The template uses CSS inversion for dark surfaces.
- Website copy: `../../Website_Mockup_v3/assets/clarity-engine-logomark.png`, identical bytes to the source. No tracing, cropping, stretching or regeneration.
- All 21 current website pages use this mark beside Clarity Engine in headers and footers, including the five online guides. The home-page small mark also uses it.
- `assets/favicon.svg` embeds the same original PNG, proportionally scaled on a light backing for light and dark browser tabs. The original aspect ratio is 1987:2048. The favicon has no invented lettering.
- Website v0.1/v2 and historical snapshots remain preserved. They are not the current website.

## Corrections still needed outside the website

| Location | Finding | Required correction before release |
|---|---|---|
| `../../Brand_Kit_v3/index.html` | Presents the font-based ce roundel and lockups as proposed marketing identity | Replace identity specimens and downloads with the supplied original mark beside the name; revise the accompanying description |
| `../../Brand_Kit_v3/assets/ce-roundel-{ink,reverse,mono}.{svg,png}` | Six assets use the invented ce design | Create original-mark replacements and retain these files as historical Review assets until a recorded replacement decision |
| `../../Brand_Kit_v3/assets/ce-lockup-{ink,reverse,mono}.{svg,png}` | Six lockups use the same ce design | Replace the mark while preserving the original proportions; review name spacing and light/dark contrast |
| `../../Brand_Kit_v3/assets/social-post-specimen.{svg,png}` | Uses the name as text rather than the supplied mark/name lockup | Review the specimen against the corrected identity and new service message; not every text-only mention needs a logo |
| `../../Brand_Kit_v3/clarity-engine-marketing-brand-guide.pdf` | All eight page headers carry ce; page 2 explicitly recommends the typographic roundel; page 6 has weaker older positioning | Rebuild headers and identity guidance; align the sales example with business knowledge, voice, working rules and connections |
| `../../Website_Mockup_v3/downloads/clarity-engine-{chatgpt,claude,gemini,grok,copilot}-cheat-sheet.pdf` | All ten pages carry ce in the header | Correct all five two-page PDFs, preserve originals, render/check every revised page and update version descriptions together |
| `../../Brand_Kit_v3/source/build_assets.py` | `mark()` draws c/e; PDF headers and generated SVGs reproduce it. It can also overwrite reading pages with older copy/markup | Correct the source before rebuilding. Preserve the newer online instructions, footer/logo markup and existing booking/email links |
| `../../Brand_Kit_v3/README.md` | Describes the font-based marketing roundel as a separate identity | Replace that direction after the corrected kit is reviewed; record the original mark as the selected source |

The technical bridge references the supplied original logo, not the ce substitute. Its optional technical accents remain a separate Review proposal. Existing technical guide files were not changed.

## Marketing changes implemented on the website

- Kept “Make AI pull its weight.”
- New lead: “AI that knows your business. Sounds like you. Works your way.”
- Explained the service through business knowledge, voice, standards, reusable instructions, agreed connections, team training and continued refinement.
- Added visible Microsoft 365 and Google Workspace logos and named Outlook/Gmail, calendars, OneDrive, SharePoint, Google Drive, Teams, Xero and other business apps.
- Described connection outcomes and the scope check without claiming every provider can connect to every app. No partner, certification, measured-result or universal model-training claim.
- Updated service, pricing, about, provider pages and relevant online-guide offers. Revised metadata reflects the same positioning.

## Sources and release limits

Microsoft logo: [official Microsoft image source](https://news.microsoft.com/microsoft365_logo_horiz_c-gray_rgb/). Google Workspace logo: inline header SVG from [Google Workspace](https://workspace.google.com/), shapes unchanged. Local provenance is in `../../Website_Mockup_v3/assets/PROVENANCE.json`.

The logos are included in this local Review concept. Public use still needs the applicable permission basis checked. [Microsoft guidance](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks) and its [Microsoft 365 guidance](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/mscle/documents/presentations/FY26_Microsoft_365_trademark_guidelines.pdf) describe logo licensing and clear space. [Google guidance](https://about.google/brand-resource-center/products-and-services/) must be checked for the final use. Publicly downloadable artwork alone does not prove marketing permission. This is a release dependency, not approval of the kit or a reason to stop local revision.

Read-only PDF audit: rendered all 18 pages from six current PDFs, inspected the identity across all pages and checked the generator and artwork references. `PDF_AUDIT.json` records paths, page counts and hashes; `pdf-renders/` contains the page evidence. All PDF/artwork contents remain unchanged. This was an identity audit, not a new content, accessibility or physical-print certification.
