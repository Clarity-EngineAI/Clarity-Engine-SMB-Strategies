# Website v12 home page (last attempt)

Task CE-WEB-V12-LAST-ATTEMPT. Status: Review, Gate 1 (header, screen 1, screen 2 only). Mockup folder only. Nothing live.

## Open it (double-click works, no server needed)
- Header 1: `index.html` (the team question first, from 6 Nov 2026)
- Header 2: `index.html#header-2` (the earlier order)

Headings are PP Object Sans Bold (Brad, 6 Nov 2026, D-HEADFONT-OBJECT-20261106); reading text PP Neue Montreal. The font switches used for comparing (`?type=`) were removed. The comparison Brad chose from: `heading-fonts.html` (screenshots `shots/heading-font-1.png` to `-7.png`, older `shots/fonts-*.png`).

Fonts load from `../Current/fonts/web/` (kept out of git, so they show on this Mac only).

## Files
- `SPEC.md`: grid, type scale, spacing, colour budget, the five section layouts, section order.
- `COPY_CHANGES.md`: every word change from v11.
- `index.html`, `site.css`, `site.js`: the page. Plain HTML, CSS and JS for Cloudflare later.
- `shots/gate1-*.png`: screenshots at 1440 and 375, both font sets, both headers.
- `assets/`: copied from v11 (Grok left out).

## Checks run at Gate 1
- No sideways scroll at 1440 and 375 (page width equals window width in all 8 shots).
- One gold button per view: 1 at the top, 1 after scrolling 1200 px (the header button turns gold once the first one has gone).
- Text on the Tide band computes as white; the softer first sentence is about 5 to 1 contrast.
- No em dashes; no Grok; no "sample, mockup, draft, placeholder" in the page.

## Not done or not tested yet
- Rest of the page (Gate 2). Tool links and menu links point to pages not built in v12.
- Safari, Firefox, Edge, real phones, keyboard run-through, no-JS view, reduced motion (Gate 3).
- impeccable audit, distill, polish, harden (Gate 3).
