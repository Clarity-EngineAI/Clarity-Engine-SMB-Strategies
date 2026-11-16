# Clarity Engine website v6

CE-WEB-001 | Version 6.0 | Review | 10 October 2026, Pacific/Auckland | Approval authority: Brad Friis

A complete separate local build, following the rendered Clarvos home page from its opening through the complete numbered 04 section. It ends with a simple Clarity Engine footer. Earlier versions remain unchanged.

Open `index.html` in a browser. No installation or build step is needed. The current local preview uses http://127.0.0.1:8896/. To restart it from this directory, run `python3 -m http.server 8896 --bind 127.0.0.1` and open that address.

The new home page has the curved navigation, three-line desktop headline, layered hero collage, compact process overview and four large illustrated sections. `home.css` controls that page's measured geometry and responsive layout. `style.css` retains the established supporting-page styling. `site.js` provides simple menu behaviour and local form previews. `config.js` holds the public booking URL. No scroll animation or moving navigation is used.

All 21 supporting/home routes and five PDFs remain available. Seven links to removed home sections now lead to the appropriate supporting pages. The PDFs retain their older visual design and separate review caveat. Prices remain quote-only. Connections depend on accounts, plans and agreed permissions. Forms are local previews and do not send or save entries.

The authentic logo, local licensed DM Sans font and existing generated illustrative photographs are retained. Six new SVG compositions reproduce the reference's graphic structures with fictional Clarity Engine examples. Sources are documented in `assets/PROVENANCE.json`.

Review evidence: `../Review/CE-S073/REFERENCE_BOUNDARY_AND_COMPARISON.md`, `CHECKS_AND_LIMITS.md`, matching desktop/mobile comparisons and five-width screenshots. Remaining differences are the replacement font, longer wordmark and some mobile wrapping/section proportions. No full accessibility or real-device certification is claimed.

One next task: Brad reviews the rendered result. Website and brand adoption remain unapproved. Publication and live forms require separate authority.
