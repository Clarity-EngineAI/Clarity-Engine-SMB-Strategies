# Clarity Engine buttons and links

Shared `.button` is an inline flex pill: 99 px radius, 1 px transparent border, 28 px gap, 15 px 25 px padding, 16 px/1.3 text at 500, minimum height 50 px. Yellow default has ink text; hover is #eac13c. `.dark` has ink background, white text and #363636 hover. `.outline` has transparent background, white text, #afafaf border and white/ink hover. `.small` uses 14 px text, minimum 46 px height and 12 px 23 px padding. Retain selector-specific navigation overrides.

The homepage hero booking link uses the existing yellow default after Brad approved that single variant change on 21 October 2026. Its wording, dimensions, position and destination remain as before. Other outline buttons retain their existing style.

Homepage inherited buttons use Instrument 400, 16 px/1 text and viewport-derived padding on desktop. At 991 px and below the homepage button uses 24 px 32 px padding; below 480 px 22.4 px 25.6 px. More specific experience rules set hero and closing padding. Do not force all buttons to shared dimensions.

Task and tool choices are 4 px rectangles with a 1 px border and selected lilac state. Homepage task minimum height is 50 px on desktop and 58 px at 600 px and below. Tool tabs keep a 50 px minimum, with smaller phone padding. Cover selectors are bordered pills, minimum 44 px, with ink/white selected state.

Preserve underlined text links and their underline offset. Booking anchors retain the existing cal.com URL, open a new tab and use `noopener noreferrer`. Do not click bookings as part of automated tests or invent a new booking service. Preserve focus-visible outlines, accessible names, selected/pressed/expanded attributes and visible feedback. Concerns belong in background review before corrections are scoped.
