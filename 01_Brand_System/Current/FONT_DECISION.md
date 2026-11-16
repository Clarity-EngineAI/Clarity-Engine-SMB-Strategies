# Clarity Engine fonts: locked

Decision D-FONTS-LOCKED-304-9d2c. Locked by Brad Friis in chat on 28 October 2026. Task CE-S304-BRANDBASICS-20261028-9d2c.

Updated 6 November 2026, 10:10 PM: website headings are now PP Object Sans Bold (last section, D-HEADFONT-OBJECT-20261106).

Brad's words: "I accept and confirm the fonts are PP Frama Regular for headings, PP Neue Montreal Regular for reading text - lock this in."

## What is locked

| Role | Font | Weight |
|---|---|---|
| Headings | PP Frama | Regular (400) only |
| Reading text | PP Neue Montreal | Regular (400) |
| Emphasis, labels, buttons | PP Neue Montreal | Medium (500) |
| Italic (titles, terms) | PP Neue Montreal | Italic (400) |

Documents, templates and slides use the PP fonts (see "Documents use the brand fonts" below, 29 October 2026). Email lists Arial only as a hidden backup font.

This matches Brad's 12 October approval (D112, `01_Brand_System/_Archive/Review_Records/Review/CE-S102-FOUNDATIONS/APPROVAL_RECORD.md` line 6) and replaces Satoshi Medium and Instrument Sans as the brand fonts. Satoshi and Instrument Sans are retired (D-ONEBRAND-325-9d2c, 29 October 2026). The existing website still shows them until its restyle. Web and print style guide v1.0 is retired and kept unchanged as history.

## Working copy (added 28 October 2026)

On Brad's word that he purchased the pack, the eight locked files were copied once into `fonts/` (four web, four desktop; SHA-256 matches the originals). See `fonts/README.md`. Kept out of git.

## Changing it

Only Brad changes this, by a new recorded decision. Later specifications carry this table unchanged.

Files: `/Users/admin/Downloads/the-pangram-pangram-font/PPF Fonts - v7.8/Frama/web/PPFrama-Regular.woff2`; `.../Neue Montreal v3.0 NEWLY ADDED/web/PPNeueMontreal-Regular.woff2`, `-Medium.woff2`, `-Italic.woff2`. Detail and use-by-use table: `BS1-draft-2/BRAND_SYSTEM.md`, section 2.

## Documents use the brand fonts, not Arial (added 29 October 2026)

Decision D-DOCFONTS-316-9d2c. Brad Friis in chat, 29 October 2026: "I DO NOT want arial as the font for documents! it should follow the style guide!" Then: "Confirm the recommended path: rebuild all documents and templates in PP Frama and PP Neue Montreal. I will send the Pangram licence details separately."

This replaced the earlier Arial fallback rule for documents, templates, slides, the business card and the kit's examples. They use PP Frama for headings and PP Neue Montreal for reading text, as in the table above.

Still true:
- Email apps only show fonts already on the reader's computer. Email keeps a hidden backup font in its font list; the design is drawn in the PP pair.
- Web and print style guide v1.0 (which names Satoshi and Instrument Sans) is retired and kept unchanged as history (D-ONEBRAND-325-9d2c).

## Headings change to PP Neue Montreal Medium (added 4 November 2026)

Decision D-HEADFONT-20261104. Brad Friis in chat, 4 November 2026, after comparing PP Frama with three PP Neue Montreal settings on the same headings (`01_Brand_System/_Archive/Website/Website_Mockup_v11/heading-fonts.html`): PP Frama "feels off, too fancy and not solid enough"; chose "Neue Montreal Medium".

- Headings: PP Neue Montreal Medium (500), letter-spacing about -0.03 em at display sizes.
- Reading text, labels, buttons and italic: unchanged (PP Neue Montreal Regular, Medium, Italic).
- PP Frama is no longer the heading font. Existing documents and the kit keep Frama until each is moved, one task each.
- Scope confirmed so far: website mockups. Whether documents and the brand kit follow is still Brad's call.

## Website headings change to PP Object Sans Bold (added 6 November 2026, 10:10 PM)

Decision D-HEADFONT-OBJECT-20261106. Brad Friis in chat, 6 November 2026, after comparing seven heading fonts on the v12 home page (`01_Brand_System/_Archive/Website/Website_Mockup_v12/heading-fonts.html`, then the full page). On PP Neue Montreal Medium: "a little 'fancy' and not as relatable as another font might provide. for docs this font works well". He shortlisted PP Object Sans Bold, viewed it across the whole page, and chose "Yes, Object Sans Bold for all website headings".

- Website headings: PP Object Sans Bold (700), letter-spacing about -0.025 em at display sizes. Replaces D-HEADFONT-20261104 for the website.
- Website reading text, labels, buttons and italic: unchanged (PP Neue Montreal Regular, Medium, Italic). Paragraphs set large stay in PP Neue Montreal.
- Documents: not changed by this decision. Brad said Neue Montreal "works well" for documents; the document heading font is still his call (documents and the kit keep Frama until each is moved).
- Added to the working copy: `fonts/web/PPObjectSans-Bold.woff2` only (SHA-256 matches the pack original). This is a fifth web face, an exception to the "four web faces only" rule in `fonts/README.md`, made by this decision.
- Licence: same open item as the other fonts. Check the Pangram licence covers website use before anything goes live.
