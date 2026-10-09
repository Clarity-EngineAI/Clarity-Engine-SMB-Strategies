# Clarity Engine website, version 3.2

Asset: CE-WEB-001 | Version: 3.2 | Status: Review | Date: 10 October 2026, Pacific/Auckland

Purpose: business AI setup, teaching and support for owners and teams of 1–30 people in Auckland and New Zealand. Owner and approval authority: Brad Friis. D67 authorises the website revisions and GitHub commits. Final copy, brand adoption and publication remain separate.

Open [the home page](index.html). This is a static website with local fonts and images, no framework and no installation. The local preview uses `http://127.0.0.1:8891/` while its server is running.

## Versions on GitHub

Before editing, all 38 files of website v3.1 were committed and pushed to the private repository. Local and remote `main` matched `7f26dc966a68ccaa98dc0d36531e244266d7c30a`. That commit preserves the earlier website, five PDFs and provider artwork. This is website coverage, not a claim that the wider project is backed up.

## What changed

- Clearer home-page explanation of the audience, setup, teaching and continued support, plus three labelled fictional work examples.
- Dedicated [Services](services.html), [Pricing](pricing.html), [Free guides](guides.html), [About](about.html) and [Contact](contact.html) pages. Shared navigation across all 21 HTML pages.
- Quote-only pricing, as Brad requested. Initial setup, monthly support and other costs are explained separately. No proposed prices, contract term, response-time promise or checkout is offered.
- Five provider pages now identify product scope and show a complete fictional example with an expected result and a check.
- Online guides add clearer starting steps, defined `/brief`, `/check` and `/shorten` labels, and distinct advanced instructions. These are chat instructions, not built-in commands, permanent memory or access controls. The five two-page PDFs remain unchanged v0.1 references; online pages disclose the difference.
- Each article adds a worked fictional example and one relevant next step. Sample labels remain visible.
- Guide email preview carries the selected provider into one shared form. It requests email only and offers the proposed newsletter separately with an unchecked choice. Direct reading and PDF downloads remain available.

## Booking and form behaviour

Every booking link uses [Brad’s Cal.com page](https://cal.com/brad-friis/ai-for-business). The destination returned HTTP 200 and displayed “Clarity Engine AI for Business chat”, Brad Friis and 15 minutes. No appointment was booked. Native HTML links work without JavaScript; `config.js` also supplies the same public URL. If it changes, update the configuration and static booking links together. All links open a new tab with `noopener noreferrer`; no calendar widget is embedded.

Enquiry and guide forms are explicitly labelled previews. They validate locally and report that nothing has been sent or saved. They do not collect subscribers, send messages, log entries or store personal information. Fields stay disabled if JavaScript is unavailable. On mobile, navigation remains available without JavaScript. Fonts and icons are served locally; no analytics, cookies or browser storage are added.

Before live forms are enabled, confirm the recipient, delivery service, privacy contact, access and retention. Requested guides and newsletter consent need separate handling. Real delivery needs server-side validation, spam controls, safe errors and success/failure tests. No secrets belong in public configuration. No service has been installed or activated.

## Files and maintenance

- `index.html`, the five root pages, `setups/`, `blog/`, `resources/` and `privacy.html`: static page content. Shared header markup is repeated deliberately; update all pages together when navigation changes.
- `style.css`: shared typography, layout, responsive widths, keyboard focus and reduced motion. `resources/resources.css`: online-guide reading styles.
- `site.js`: mobile navigation, home priorities, booking configuration and local form previews. Provider parameters use a fixed allowlist; entered text is never inserted as HTML.
- `config.js`: public booking URL and preview-mode labels only. The labels do not activate delivery.
- `assets/`: local fonts, licences, provider artwork and source provenance. Artwork is unchanged. Check final public use against provider guidance before publication.
- `downloads/`: five unchanged two-page provider PDFs.

## Checks and remaining limits

Repeatable check: `../Review/CE-S061/check-website.cjs`. Results and screenshots: `../Review/CE-S061/`.

Passed: all 21 HTML pages at 320, 390, 768, 1024 and 1440 px; images, text clipping and overflow; local targets and fragments; unique titles and H1s; structured-data parsing; exact booking links and safe attributes; mobile menu and Escape; keyboard skip link; home priority controls; form validation, honest preview status and safe handling of entered text; provider selection and unchecked newsletter choice; no-JavaScript booking, navigation and disabled form controls; reduced motion; no unexpected external runtime requests, browser errors or personal-data storage. Baseline hashes confirm all PDFs and artwork remain unchanged.

Visual checks cover desktop and mobile home, guide selection/request, quote layout, service page and representative provider/online guide. These are local browser checks, not real-device, screen-reader, full accessibility or participant trials. No email delivery, newsletter activation, PDF rebuild, provider-account configuration or booking transaction was tested.

Review indexing remains disabled through `robots.txt` and page-level `noindex,nofollow`. No domain, canonical host or search result is invented. Release needs a real domain, reviewed copy and privacy details, actual form handling, appropriate logo use, final checks and publication authority.

## One next task

Brad reviews website v3.2. Record requested corrections and decide the real enquiry/guide email handling before any delivery activation or publication. Commercial numbers remain separate Review proposals; they are not offered on this site.
