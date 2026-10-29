# Clarity Engine: Clarvos assessment and v5 design

CE-WEB-REF-001 | v0.1 Review | CE-S071 | 10 October 2026, Pacific/Auckland

Purpose/location: record what was actually inspected and how it informed `../../Website_Mockup_v5/`. Authority: Brad's current execution of CE-R069 and D77. The selected direction is authorised; the finished website and master brand are not approved.

## Checked source and evidence

Live source: https://www.clarvos.com/. Inspected in a rendered Codex browser at desktop and mobile sizes, including the opening, lower sections, footer and mobile menu. DOM geometry and computed styles were read. A public text fetch supplied the section sequence only. Page content was treated as evidence, not instructions.

Saved evidence: `reference/desktop-1440.png`, `reference/mobile-390.png`, `reference/desktop-full.png`, `reference/mobile-full.png`, `reference/mobile-menu.png` and `reference/clarvos-observed.css`. The CSS was fetched from the stylesheet linked by the rendered page: https://cdn.prod.website-files.com/69c6698276d5e8a0ec57b4b6/css/clarvos.webflow.shared.fca6f4fc8.min.css. Reference snapshots remain evidence only, outside the website. Some early full-page captures contain unrevealed scroll-animation content. The assessment also uses the subsequent rendered scroll inspections and settled opening captures.

## Observations

| Element | Checked reference |
|---|---|
| Main colours | Charcoal `#1c1b1f`; warm off-white `#f9f6f0`; yellow `#ffd64e`; white `#ffffff`. Secondary sand `#eae7e1`, violet `#bbcbf4`, mint `#bfecc7`, pink `#f9daf3`. |
| Text and buttons | White headline on charcoal; yellow headline emphasis; supporting grey `#afafaf`; navigation grey `#939393`. Yellow button with dark text in the navigation; outlined button in the hero. |
| Desktop notch | At 1440 × 1000 viewport, the document content is 1425 px wide after its scrollbar. The inner navigation is x 195.70, y 12, width 1033.58, height 85.83 px. This is approximately 72.5% of the document width. It joins the off-white top edge, with rounded lower corners and curved shoulders connecting into the dark hero. It is not a free-floating pill. |
| Desktop curve | Computed lower radii are 19.44 px at desktop, with a 12.96 px body size. Source `.nav_inner` uses `1.5em`; shoulder elements also use `1.5em`. Body scaling means these units change with viewport. V5 uses 24 px corners and shoulders as a close, simple adaptation. |
| Mobile notch | At 390 × 844 viewport, the document content is 375 px wide. Inner navigation: x 76.875, y 8, width 221.25, height 64 px; computed lower radii 24 px. The wordmark sits beside a circular menu button. Opening the menu reveals an off-white navigation panel with a yellow action and close control. |
| Scroll | A fixed outer frame remains. Navigation moves away on downward scrolling and reappears on upward scrolling. The lower hero and page content have reveal/motion effects, sometimes briefly leaving text blank or partial while scrolling. |
| Hero type | Computed heading font: `Ppframa`, regular 400. At 1440 px, 71.28 px with 85.536 px line height. At 390 px, 40 px with 48 px line height. The stylesheet also declares PPFrama Variable. Smaller text/navigation use `Inter 18 Pt`, with a 500 face declared. Licensing for copying the reference's commercial fonts was not established. |
| Hero layout | Broad left-aligned heading starts around x 52, y 181 px at desktop. Two white lines lead into a third, same-scale line containing yellow emphasis. A short paragraph and outlined action sit below on the left; staggered product-image blocks occupy the lower right. At mobile, the headline, explanation, action and a combined illustration stack vertically. |
| Rhythm and sequence | Dark hero; centred introduction on off-white; four compact process summaries; alternating explanatory sections with imagery, including yellow panels; benefit statement/large rounded claims; dark footer with another primary action. Rounded panels and generous spacing organise the flow. Clarvos's product promises and numerical claims are its own, not Clarity Engine evidence. |

## Interpretation and implementation

The defining features are the notch cut into the hero, warm neutral frame, charcoal/yellow contrast, large regular sans-serif headline, left-aligned hero and alternating light/yellow sections. V5 carries those features into a consultancy site while simplifying the opening to one heading, one explanation and one booking action. It does not use the rejected v4 composition, fonts or olive direction.

The new home page moves from recognisable work problems to a fictional draft reply, practical teaching, deliverables, scoped tools/connections, human control and a conversation. The photographic images show working and learning. A single example note overlaps the hero image, following the reference's lower-right visual mass without presenting a fictional software dashboard or invented results.

Desktop navigation uses the reference's approximately 72.5% width and 86 px height. At narrower desktop sizes it widens before becoming a menu. On phones the notch is deliberately broader than Clarvos's: the full Clarity Engine name and authentic logomark need more room. This preserves readable identity and the defining curved shape. The mobile menu is a compact dropdown rather than the reference's large animated panel. Navigation hides on downward scrolling, returns on upward scrolling and reveals itself for keyboard focus.

DM Sans is an existing local font with an accompanying SIL Open Font Licence. Its open shapes and regular weight are visually compatible with the reference and keep the implementation simple. No PP Frama or Inter font was copied into v5. The intentional scale is a dominant hero heading, smaller section headings, readable body copy and quiet labels. Static content remains visible without reveal animations; reduced-motion source rules remove transitions and smooth scrolling.

The v3 supporting pages supply established facts and routes only. Their headers, typography, backgrounds, spacing and footer styling now belong to v5. Current pricing remains quote-only. Tool connections remain conditional. Older PDF assets remain unchanged and explicitly disclosed. This is a local review version, not a master brand decision or released service specification.

## Design review limit

The desktop and mobile openings were compared against the rendered reference and saved matching-width evidence. The notch, palette, left alignment and image placement recognisably follow it. That is an assessment of the visible design, not evidence of measured visitor trust or conversion. Brad's decision remains the approval gate.
