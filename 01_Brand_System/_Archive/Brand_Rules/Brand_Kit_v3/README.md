# Clarity Engine marketing brand kit

CE-BRAND-V3 | v0.1 | Review | 10 October 2026, Pacific/Auckland

Purpose: create consistent sales and advertising materials from the preferred website v3 direction. Owner and approval authority: Brad Friis. Authority to draft/check: D65 and the current resume request. Final identity, messaging, artwork and master-standard adoption: NOT CONFIRMED.

Open [the review kit](index.html), [the eight-page guide](clarity-engine-marketing-brand-guide.pdf) or [the separate technical connection proposal](TECHNICAL_BRIDGE.html). Local preview, while running: http://127.0.0.1:8769/Brand_Kit_v3/. Files also open directly without a server. Website downloads are in the matching provider pages under `../Website_Mockup_v3/setups/`.

## Included

- Five provider-specific, two-page A4 cheat sheets: ChatGPT, Claude, Gemini, Grok and Copilot. They begin with business/account/privacy checks, distinguish app controls from typed instructions, give a fictional task prompt, useful follow-ups, context/handover habits, checking steps and official source links.
- Five readable HTML versions under `../Website_Mockup_v3/resources/`, with selectable text and section navigation. The matching provider pages each have a PDF download and online-reading link.
- An eight-page sales/advertising guide covering identity, colour, type, graphics, voice, applications and production checks. All rules are proposals. Website v3 is an input, not an adopted master standard.
- `assets/ce-lockup-{ink,reverse,mono}.{svg,png}` and matching roundels; editable social-post specimen; CSS colour tokens; local heading/body fonts with their SIL Open Font Licence notices.
- `TECHNICAL_BRIDGE.html`: separate recommendation/specimen. Retains the supplied technical mark, system-font review fallback, white A4, 18 mm sides and 11 pt reading text. Proposes only a decorative lime section marker and optional blue underlined links. Neither existing technical guide file is edited. CE-013 remains Backlog.

The new marketing roundel/lockups are font-based artwork derived from the v3 treatment. SVG embeds the heading font so the shape is portable in tested browsers; PNG offers a placement fallback. Other design applications may handle embedded SVG fonts differently. Import and proof before relying on them. They do not replace the supplied technical identity.

## Editing and rebuilding

`source/provider-sheets.json` holds editable provider copy and source links. `source/build_assets.py` holds the guide content, vector drawing and PDF/page generation. It uses ReportLab and the bundled local fonts; no new framework or installation. This keeps one source for each PDF and matching reading page, with a small maintenance cost: rerun and recheck both when a provider changes.

The build script regenerates six PDFs, five reading pages and SVG artwork, and updates only the marked download section of each provider page plus its appended CSS. It does not change the technical bridge or kit index. Edit those HTML files directly. Follow the PDF skill's operation marker instruction before authoring. Use the bundled Python interpreter, then `Review/CE-S059/check-assets.py` for static/PDF checks and renders. `check-downloads.cjs` also exports PNG artwork from the SVGs and checks live local downloads. It expects local site servers at ports 8767 (website root) and 8769 (`01_Brand_System/` root). Do not publish just to test.

The final reading/command body is 11 pt; fields/fallback text 10 pt and source/footer metadata 8-9 pt. PDFs contain selectable text and embedded fonts, but are not verified tagged accessible PDFs. Use the HTML versions for a reflowing reading alternative.

## Sources, checks and limits

Inputs: manifest D04/D28-D31/D64-D65; v3 CSS, graphics and local fonts; CE-012 technical guide v0.2 and preview. Official provider support: links inside each sheet, with research record at `../Review/CE-S059/RESEARCH_NOTES.md`. New layout/identity guidance is original proposed design advice, not provider approval.

Evidence: `../Review/CE-S059/ASSET_CHECKS.json`, `BROWSER_CHECKS.json`, final PNG renders/spreads and website/specimen screenshots. Six PDFs, 18 A4 pages; source-link annotations, selectable text, font embedding, text bounds, local targets and used colour pairs checked. Every rendered page visually inspected. Browser checks cover ten revised/new pages at 320, 390 and 1440 px, kit/specimen at the same widths, actual five-provider downloads, keyboard download activation and no-JavaScript downloads. A narrow specimen overflow and an early PDF overrun were corrected before the final checks. Colour pairs used for reading text have calculated contrast at least 4.5:1; this is not an accessibility audit.

Both technical guide files match the CE-S058 hashes. All 33 original snapshot copies match their recorded hashes. Website v0.1/v2 were not edited. Current original v3.0 remains recoverable in the preserved snapshot; website v3.1 is the new Review extension.

Not verified: logged-in provider accounts/features, client suitability, participant understanding, physical print, full accessibility/PDF reading order, trademark clearance, real devices, actual browser zoom, live Cal.com or enquiry delivery. The form remains an unsent/unsaved preview. Booking URL and enquiry handling are unresolved. No publication, final brand adoption, account/settings changes, installation, automation, agents, client actions, commit/push or backup claim.

## One next task

Brad reviews the five sheets, guide, exact artwork and technical accents. Record what is accepted and what needs revision. Keep all assets Review until explicit approval. Approval of marketing assets does not automatically approve the separate CE-012 technical rules or CE-013 production.
