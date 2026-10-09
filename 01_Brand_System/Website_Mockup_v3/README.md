# Clarity Engine website, version 3

Asset: CE-WEB-001 | Version: 3.1 | Status: Review | Date: 10 October 2026, Pacific/Auckland

Purpose: a distinct, conversion-focused website concept for small and medium business owners in Auckland and across New Zealand. Authority: Brad Friis’s current website request, recorded under D64 and extended under D65. Owner/approval authority: Brad Friis. Final website copy, identity and brand adoption: NOT CONFIRMED.

Open [the website](index.html). Local preview: http://127.0.0.1:8767/ while its server is running. All pages, fonts and provider icons are local and also work offline. Versions [0.1](../Website_Mockup_v0.1/index.html) and [2](../Website_Mockup_v2/index.html) are preserved unchanged.

## Direction and content

- Independent visual direction, deliberately outside the document-template guide: vivid lime, near-black, electric blue and restrained coral; Space Grotesk headlines and DM Sans body copy; generous editorial spacing; typographic blog covers and a proposed CE monogram. This concept does not adopt new master brand standards.
- Performance-led message: “Make AI pull its weight.” The offer is business optimisation through better work, stronger processes and useful knowledge. No fabricated testimonials, measured savings, case results, credentials or prices.
- Home page: business-priority selector, five setup offers, practical four-stage process, handover explanation, About Clarity Engine/Brad, articles, FAQs and enquiry form.
- Five distinct service pages: ChatGPT, Claude, Gemini, Grok and Copilot. Each has a business-specific pitch, three opportunities to discuss, scope/training/handover explanation and booking calls to action. Account features and licence details remain discovery questions. This is marketing scope, not verified provider implementation readiness.
- Blog index and three full mock articles: AI setup in Auckland; choosing among the five tools; writing a useful business brief. All are visibly labelled sample content and are not client evidence.
- Privacy review notice. Eleven HTML pages in total.

## Booking and enquiries: current state

The exact Cal.com URL and enquiry recipient/service were requested in chat and have not been supplied. No destination was invented. The website is not published.

`config.js` has one public `bookingUrl` field. When set to an HTTPS URL on `cal.com`, every booking button opens it in a new tab with safe link attributes. No calendar scripts or booking data are collected by this site. Without the URL, booking buttons show an honest preview dialog with enquiry fallback. A synthetic URL was used only in the browser test to verify configuration; it is not saved in the website and no appointment was made.

The enquiry form has required name, work email, business, message and consent, optional provider selection, length limits, native email validation and whitespace checks. It does not send, save, log or render entered text as HTML. A valid submission explicitly says it has not been sent. There is no delivery endpoint, email composer or fake success message. No browser storage, cookies or analytics are used. Form controls remain disabled until the local-only submit handler is installed, so disabling JavaScript cannot cause a default browser submission.

To activate enquiries, confirm the recipient, actual delivery service, privacy contact and retention arrangements. Implement delivery with server-side validation, spam protection/rate limits, safe errors and a verified success state; do not put secrets into public configuration. Update the review privacy notice to match the real service and test successful/failed delivery before launch. Do not reuse preview-only validation as production protection.

## Structure and maintenance

- `index.html`, `setups/*.html`, `blog/*.html`, `privacy.html`: readable static content; no framework or installation.
- `style.css`: shared layout, colour, locally hosted fonts, responsive widths, focus and reduced-motion rules.
- `site.js`: mobile navigation, three business priorities, booking configuration/dialog and local form checks. Native controls plus explicit dialog Tab wrapping and focus return.
- `config.js`: public booking configuration only; no secrets.
- `assets/`: provider icons, proposed favicon, local fonts, font licences and `PROVENANCE.json` with original source URLs.

The proposed CE mark is typographic, not a replacement for an approved identity. Provider artwork is unchanged and used for identification beneath the Clarity Engine brand. Footer disclaims affiliation/endorsement. Assets remain the property of their owners; check final public use against current provider guidance before release.

## Search foundations and limits

Unique titles and descriptions on every page; plain HTML text; semantic sections, one H1 per page, linked provider pages and blog articles; natural Auckland/New Zealand service references; Organization/OfferCatalog and Service JSON-LD reflecting visible content; basic Open Graph text metadata. No fake address, rating, founding date, phone, certifications or domain.

This is a review concept, so `robots.txt` and page-level `noindex,nofollow` deliberately prevent indexing. Publication must set the real domain, canonical URLs and sitemap, replace review content/notices, then enable crawling as part of the approved release. No sitemap uses an invented host. No search ranking, AI citation, lead or conversion result is promised or measured.

Current official guidance checked on 10 October 2026:
- [Google: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features): normal SEO fundamentals, useful readable content and accurate structured data remain relevant; no special AI files or markup are required.
- [Google: structured data](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data).
- [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/bing-webmaster-guidelines-30fba23a): discovery, indexing and content quality across search/Copilot experiences.
- [OpenAI design guidelines](https://openai.com/brand/), [Google Brand Resource Center](https://about.google/intl/us_en/brand-resource-center/), [Google Gemini design](https://design.google/library/gemini-ai-visual-design). Official product-page icons were also checked for Gemini, Grok, Claude and Copilot. OpenAI/ChatGPT direct HTML retrieval was blocked; the checked web guideline and official CDN icon were available. No full trademark clearance is claimed.

## Checks

Evidence: [browser results](../Review/CE-S057/BROWSER_CHECKS.json), [repeatable check](../Review/CE-S057/check-website.cjs), screenshots and close-out check in `../Review/CE-S057/`.

Passed: JavaScript syntax; local HTTP; all eleven pages at 320/390/1440 px; home at 320/390/640/768/880/1024/1440 px; images/font loading, overflow and clipped-text checks; all links/fragments; unique H1 and descriptions; JSON parsing; business-priority changes and keyboard activation; skip link; FAQ; mobile navigation and Escape; booking preview, close/Escape/focus return/Tab loop; safe configured Cal.com URL wiring; invalid/valid enquiry preview and no HTML injection; no browser storage or external runtime requests; reduced motion and readable content with JavaScript disabled. A final security check also added a disabled-by-default form fieldset to prevent default GET submission without JavaScript. Native modal focus initially moved outside the controls during an extended Tab check; explicit wrapping was added and the check repeated.

Visually inspected: desktop first screen/full page, mobile first screen and full-page rhythm, mobile priority selector/provider list/form, complete representative provider and article pages. Full mobile screenshot is heavily reduced when displayed; the key sections were also inspected at readable size.

Unverified: live Cal.com destination, real enquiry delivery, real devices, actual browser zoom, screen reader, full accessibility audit, search indexing, rankings, participant understanding and business outcomes. A read-through is not a participant trial.

## Provider downloads and marketing kit, CE-S059

Five two-page PDFs in `downloads/`, each linked on the matching `setups/` page. Matching reading/copying pages are in `resources/`. They cover app controls, ordinary-language instructions, context handovers and prompting/checking habits. All remain Review. Provider details and exact source links are recorded in `../Review/CE-S059/RESEARCH_NOTES.md`.

The separate [marketing brand kit](../Brand_Kit_v3/index.html) includes an eight-page guide, editable artwork and a technical connection proposal. The two existing CE-012 technical guides remain unchanged. Editable provider copy and the rebuild script are in `../Brand_Kit_v3/source/`.

Final checks: `../Review/CE-S059/ASSET_CHECKS.json` and `BROWSER_CHECKS.json`. Six PDFs/18 pages checked/rendered/visually inspected; 322 local targets checked before adding these documentation links; ten provider/reading pages tested at 320/390/1440 px; all five downloads exercised with mouse, keyboard and JavaScript disabled. Font embedding, source-link annotations, PDF text bounds and used reading-colour pairs passed. The original 33-file snapshot remains intact. Prior CE-S057 checks apply to unchanged interactions, not a fresh full-site regression audit. No provider account, physical print, screen-reader/PDF reading-order, participant, live booking or enquiry delivery test.

## One next task

Brad reviews the five sheets, marketing guide/artwork and separate technical accents, recording accepted scope or revisions. Website v3.1 and all new assets remain Review; final brand adoption/publication stays separate. Cal.com URL and real enquiry handling remain unresolved. No CE-013 production or client action follows automatically.
