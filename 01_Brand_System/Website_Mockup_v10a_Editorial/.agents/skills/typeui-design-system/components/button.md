# Clarity Engine buttons and links

Kit rules: `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/06-buttons.html`. Each view has one gold button: the thing we hope the person does next. Everything else is quieter.

## Kinds

- **Main** (`.button`): Kōwhai `--yellow` with ink words, PP Neue Montreal Medium 500, 16 px, 4 px corners (`--r`), 1 px transparent border, padding 13 px 23 px, minimum height 50 px. Hover and pressed `--kowhai-pressed`. One per view.
- **Main on gold or in the menu** (`.button.dark`): Tidal ink with white words; hover Slate. Use it on a kōwhai band so the band stays the only gold thing. The header's "Let's talk" button is ink.
- **Second choice on dark** (`.button.outline`): no fill, white words, 1 px `--on-dark` border. Hover white fill, ink words.
- **Second choice on light** (kit): outline in Slate, no fill. Use beside a main button.
- **Text link**: Tide, underlined. For back, skip, read more and everything else.
- **Small** (`.button.small`): 14 px words, 12 px 23 px padding, minimum height 46 px.

## Rules for every control

- Buttons and fields at least 48 px tall. A link that stands on its own at least 44 px tall. A link inside a sentence is exempt. Note: `.button.small` is 46 px today, 2 px under the kit rule.
- A 3 px focus ring: Tide on light, Kōwhai on Tidal ink.
- Say what happens on the button: "Book a chat", "Let's talk".
- A button that does not work yet looks unavailable and says why nearby.
- Booking links keep the existing cal.com address, open a new tab and use `noopener noreferrer`. Never click a booking in automated tests.

Task and tool choices are 4 px rectangles with a 1 px border; minimum 50 px tall on desktop, 58 px at 600 px and below. Cover selectors are bordered, at least 44 px, with an ink and white selected state. Keep selected, pressed and expanded attributes and visible feedback.
