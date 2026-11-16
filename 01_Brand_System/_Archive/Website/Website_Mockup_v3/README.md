# Clarity Engine website, version 3.3

CE-WEB-001 | Version: 3.3 | Status: Review | 10 October 2026, Pacific/Auckland

Purpose: AI tailored to business knowledge, voice, standards and ways of working, with scoped business tool connections, team training and ongoing refinement. Audience: owners and teams of 1–30 people in Auckland and New Zealand. Owner and approval authority: Brad Friis.

Authority: Brad's current messaging, connections, original-logo correction and email-handling review requests, recorded as D68-D69. These authorise local revisions and the kit/download audit. Final content/brand adoption, live handling and publication remain separate.

Open [the home page](index.html). Local preview while running: http://127.0.0.1:8891/. Static HTML, local fonts and artwork; no framework or installation.

## Current changes

- Kept “Make AI pull its weight.” New lead: “AI that knows your business. Sounds like you. Works your way.” Replaced weak support-led positioning with business knowledge, voice, working rules and concrete setup deliverables.
- Original supplied logo beside Clarity Engine across all 21 page headers and footers, the home-page small mark and favicon. `assets/clarity-engine-logomark.png` is an exact copy of the supplied PNG; proportions preserved. The favicon embeds the original pixels on a light backing for contrast.
- Home and services explain email, calendars, files and business applications. Microsoft 365 and Google Workspace logos are sourced from official websites. Outlook, Gmail, OneDrive, SharePoint, Google Drive, Teams, Xero and other tools are named. Connections are checked and quoted for the client's actual products, plans and permissions.
- Service, pricing, about and all five provider pages explain the tailored setup and connection offer. The setup article and online-guide service offers reflect it too. Metadata follows the same message.
- Quote-only prices and Brad's real [15-minute Cal.com link](https://cal.com/brad-friis/ai-for-business) retained. No price, contract term, response-time or measured-result claim added.
- Five online guides now v0.3 Review. The downloadable two-page PDFs remain v0.1 and still carry the ce mismatch. Reading pages disclose the version difference.

## Identity audit and email review

[Logo and marketing audit](../../Review_Records/Review/CE-S062/LOGO_AND_MARKETING_AUDIT.md) records the marketing kit, six PDFs, artwork and generator corrections still needed. Website v0.1/v2, the source logo, technical guides, brand kit and all PDFs are preserved. Do not run the old brand-kit generator against this site: it can restore the ce design and older reading-page content.

[Email-handling brief](../Website_Strategy/CE-WEB-EMAIL-001.md) gives the recommended route, open decisions and activation checks. No supplier was selected or activated. The actual receiving address/mailbox provider, sender/domain, website host, access, retention and privacy contact remain unconfirmed. Requested guides and tips signup need separate handling.

## Behaviour and maintenance

- Every booking link uses the supplied Cal.com URL, including without JavaScript. `config.js` supplies the same public URL; update it and static links together if it changes.
- Enquiry and guide forms are labelled local previews. They validate but send, save and log nothing. Fields stay disabled without JavaScript. `enquiryMode`/`guideMode` are labels, not delivery switches.
- `site.js` controls the mobile menu, priority examples, booking configuration and local form previews. Provider choices use an allowlist; entered text is not inserted as HTML.
- `style.css` and `resources/resources.css` control shared layout and guide reading. Shared navigation is deliberately repeated in static HTML; update all pages together.
- `assets/PROVENANCE.json` records original and provider artwork sources. Provider branding permissions remain a public-release check, including Microsoft logo licensing. No affiliation or endorsement is claimed.
- No analytics, browser storage, cookies, external font loads, mailing list or external app connections were activated. Review indexing remains disabled. No live domain or canonical host is invented.

## Checks and limits

Repeatable check: `../Review/CE-S062/check-website.cjs`; results: `BROWSER_CHECKS.json` in that folder. Covers all 21 pages at 320, 390, 768, 1024 and 1440 px; targets, fragments, images, clipping, shared navigation, booking links, mobile menu, keyboard skip link, form preview validation, provider choice, unchecked newsletter choice, no-JavaScript behaviour, reduced motion and no external runtime requests or personal-data storage. Additional checks cover source-logo identity and proportions, header/footer coverage, favicon source and connection sections. Existing PDF/provider-asset hashes remain unchanged except the intentionally replaced favicon/provenance.

Desktop/mobile visual inspection includes home, connections, footer, services and online guide. Favicons inspected at 16 and 32 px against light/dark surroundings. All 18 pages of the six PDFs rendered for the identity audit. These are local browser and document checks, not participant, real-device, screen-reader, physical-print or full accessibility trials. No email delivery, actual account connection or booking transaction was tested.

## Versions and backup scope

Website v3.1 baseline: `7f26dc966a68ccaa98dc0d36531e244266d7c30a`. Website v3.2/site evidence: `766c2961466e2743522ea1ee82726b1ccc10da38`. Both were previously pushed and remote verified. The CE-S062 checkpoint records the v3.3 commit/push outcome separately. Do not infer full-workspace backup from website commits. Current originals are preserved locally under `../Review/CE-S062/originals/`.

## One next task

Brad reviews website v3.3 and confirms the enquiry mailbox/provider and guide/tips approach. Use the email brief to prepare the concrete service configuration proposal before activation. Correct the kit/download sources before releasing them. Wider brand approval, prices and publication remain separate.
