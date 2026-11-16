# Clarity Engine navigation

The header is positioned absolutely, not sticky. A cream notch joins the top page edge; pseudo-elements form curved shoulders. Shared desktop row is 72.5% wide, maximum 1180 px, minimum height 86 px, 16 px 25 px padding and 24 px lower corners. Homepage keeps viewport-derived values and its own max-width rules. Preserve the frame and shoulders.

The homepage has Services, About, Free guides, Pricing and a booking action. Supporting pages also include Articles and Contact and have a different order. Keep the existing links on each page. Do not silently unify them. Preserve relative paths on nested setup, resource and blog routes.

The shared mobile menu appears at 1050 px and below; homepage at 991 px and below. JavaScript toggles `.open` and `aria-expanded`, updates the accessible name, closes on link activation, and closes with Escape while returning focus to the menu button. Keep this behaviour. Without JavaScript, navigation stays available through the fallback CSS.

The Skip to content link becomes visible on focus and targets `#main`. Preserve its position, focus style and main target. Homepage process links jump to Discover, Create, Check and Use. Services links jump to Setup, Connections and Team. Preserve IDs and scroll offsets.

Homepage light footer has brand, copyright/location and Contact, Articles, Privacy. Supporting pages use the existing dark footer; resource sheets have their compact resource header/footer. Keep these page-specific patterns.
