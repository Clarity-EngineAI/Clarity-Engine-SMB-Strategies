# Clarity Engine navigation

## One menu

Every page has the same menu, in this order: Services, Pricing, Free guides, Blog, About, then the "Let's talk" button (ink, `.button.small`, cal.com booking). The current page carries `aria-current="page"`. Nested blog, setup and resource pages use relative paths. Keep this one menu; do not add page-specific menus.

## Header

The header is positioned absolutely, not sticky. A Chalk notch joins the top page edge. Shared desktop row: 72.5% wide, maximum 1180 px, minimum height 86 px, 16 px 25 px padding, 24 px lower corners. Narrower screens tighten it; at the phone breakpoint the row is `calc(100% - 88px)` wide, 68 px tall with 4 px lower corners. The homepage keeps viewport-derived values. Logo sizes are in [brand.md](../brand.md).

## Mobile menu

The shared Menu button appears at 1050 px and below; the homepage at 991 px and below. JavaScript toggles `.open` and `aria-expanded`, updates the accessible name, closes on link activation, and closes with Escape while returning focus to the Menu button. Without JavaScript the links stay reachable through the fallback CSS.

## Skip link and in-page links

Skip to content shows on focus, in Kōwhai, and targets `#main`. Homepage process links jump to Discover, Create, Check and Use. Services links jump to Setup, Connections and Team. Keep the IDs and scroll offsets.

## Footers

Supporting pages use the Tidal ink footer with the white lockup and 4 px corners. The homepage keeps its light inline footer with Contact, Blog and Privacy. Resource sheets keep their compact header and footer. Focus rings in dark footers are Kōwhai.
