# Clarity Engine checks

Before any change, state the single requested edit and confirm it applies to `Website_v8_1_TypeUI_Working_Copy`.

## Design reviews

Use the impeccable skill for every design review: `audit` for technical quality, `distill` to strip what is not needed, `polish` for the final pass, `harden` for errors, edge cases and long content. Pick the ones the job needs (Brad, 29 October 2026). A review records findings; changing the site needs a separate go-ahead.

## Brand checks

1. Colours: only the kit values in [colors.md](colors.md). Search the changed files for retired values (#ffd64e, #1c1b1f, #f9f6f0, #cec8f4, #eac13c, #363636). None should appear.
2. One kōwhai moment per view: at desktop and 375 px, scroll the page and count gold buttons, bands and panels in each screen. Never two.
3. Fonts: PP Frama for headings at 400, PP Neue Montreal for text. The browser reports the brand fonts loaded, not Arial.
4. Logo: kit SVG lockup, black on light and white on dark, at least 32 px tall, no invert filter.
5. Corners 4 px, with one written exception: the desktop header notch keeps its 24 px curved lower corners (D-AUDITFIX-333-9d2c). No new shadows, gradients, glass or side bars.

## Page checks

1. After the edit, inspect at 1440 by 1000 and 375 by 812 CSS pixels. Also 320 px and sizes around any affected breakpoint. Check line breaks, crops, spacing, the menu and long content.
2. Keyboard: Skip link, Menu and Escape, task and tool tabs with arrows, Home and End, the reveal, cover choices and any affected form. Focus ring visible: Tide on light, Kōwhai on dark.
3. Tap sizes: buttons and fields at least 48 px tall, stand-alone links at least 44 px.
4. When shared styles or scripts change, check a setup page, a resource sheet, a blog article, guides, pricing and contact. Keep all five PDFs and nested links.
5. No sideways scroll, all local links, images and fonts load, no new browser errors, no real form submission or booking.
6. No-JavaScript examples stay readable; reduced motion and print still work. A browser read-through is not a screen-reader or reader test.
7. Record observed problems separately from proposed fixes. Ask before a redesign, font change, tool install, upload or publication.

## Package history

The first package described the v8.1 look and was imported into TypeUI as "Clarity Engine Imported" on 21 October 2026. It is kept unchanged in `01_Brand_System/_Archive/Website/TypeUI_v8_1_Design_Package_Review/`. This local copy was rewritten to the current kit on 29 October 2026 (S332). The online TypeUI copy still holds the v8.1 text until Brad approves an upload.
