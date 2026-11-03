> **User decision, 10 October 2026:** This visual direction was rejected by Brad for messy opening hierarchy and competing font sizes. Its recommendation is superseded. Preserve these historical build notes; do not continue this design. The new-session reference is https://www.clarvos.com/. Read CE-R069. No website code changed after the stop.

# Clarity Engine website, version four

- Asset: CE-WEB-001, website v4.0.
- Status: REVIEW. Design, wording and palette adoption: NOT CONFIRMED.
- Date: 10 October 2026, Pacific/Auckland.
- Authority: Brad's fourth-version request, recorded as D76 / CE-S069.
- Purpose: a clearer route from familiar business problems to a Clarity Engine conversation.

## Open the two colour studies

- [Muted olive](index.html), the recommended direction.
- [Bright green comparison](lime.html), the same layout and copy.

Open either HTML file in a browser. All fonts and artwork are local. During browser checks, the site was served locally. No website was published.

The footer offers both colours. With JavaScript, the colour carries through local HTML links. Without JavaScript, each entry file retains its own colour, while other pages use the olive default. The colour choice is never stored.

## What changed

- Centred section headings, followed by a short explanation and then supporting information. Earlier right-hand introduction columns and the tilted hero board are removed from the new home page.
- Warm paper, charcoal and muted olive. The bright green study uses smaller areas of colour than v3, including buttons, an underline and the example background.
- Baskervville headings and Commissioner body text replace the earlier fonts. Fonts are self-hosted; source URLs, fingerprints and included OFL licences are in `assets/V4_FONT_PROVENANCE.json`.
- A deliberate reading sequence: recognise the problem, see a worked example, understand the service, consider connections, understand human control, explore resources, resolve questions, book an introduction.
- Three switchable, fictional before-and-after examples. These are authored illustrations, not live model outputs, client testimonials or measured results.
- Supporting services, pricing, provider, about, contact and article pages use the same typography, palette and centred openings. Long reading guides retain left-aligned instructional text.
- A separate contact page holds the enquiry preview. The home page finishes with one booking action and a contact-page alternative.

## How the files work together

`style.css` retains the copied v3 layout foundation. `design.css` supplies the v4 typography, palettes, centred layout and responsive refinements. `palette.js` applies an allowed colour choice and carries it between pages. `examples.js` changes the home-page illustration using fixed text. `site.js` and `config.js` retain the existing menu, exact booking URL and local form-preview behaviour.

To revise the home-page wording, update both `index.html` and `lime.html` together. They are standalone entry files for convenient comparison. Shared navigation remains repeated in static pages; update it consistently. Avoid running the older kit generator against this site because it can restore earlier identity/content.

## Preserved behaviour and boundaries

- Original Clarity Engine logo and Brad's supplied Cal.com booking address retained.
- Prices remain quote-only. Connections depend on actual products, plans and permissions.
- Enquiry and guide forms validate locally but send, save and log nothing. Controls stay disabled without JavaScript.
- No analytics, cookies, mailing-list service or external runtime font requests.
- Review indexing stays disabled. No live domain or canonical address invented.
- Earlier website versions, kit, monthly series and existing downloadable PDFs remain unchanged. The PDFs retain the previously recorded identity/content mismatch and need their separate correction before release. They are not version-four designs.
- No provider delivery certification, final commercial terms, privacy activation or publication approval follows from this build.

## Checks and next review

Evidence and repeatable checks: `../Review/CE-S069/`.

22 HTML pages, two colours and five viewport widths were checked for loading, missing targets/fragments, clipping, imagery, typography, navigation and booking links. Interaction checks cover examples, colour changes, mobile menu, skip link, no-JavaScript behaviour, reduced motion, local-only forms and no browser storage. Text contrast was checked computationally across both palettes. Desktop/mobile visual review covers the home, services, pricing, guides, about, contact, ChatGPT setup, reading guide and one article. Preservation fingerprints cover 92 earlier asset files.

These are local browser checks, not a real-device, screen-reader or complete accessibility audit. No visitor/conversion study, participant trial, live booking transaction, email delivery or provider-account connection was tested. Premium appearance and persuasive effect remain matters for review, not proven outcomes.

One next task: Brad reviews the two colour studies and the visitor journey. Record any chosen direction and requested refinements before adoption or publication. The owner-form review under CE-S068 and monthly PDF review under CE-S067 remain pending separately.
