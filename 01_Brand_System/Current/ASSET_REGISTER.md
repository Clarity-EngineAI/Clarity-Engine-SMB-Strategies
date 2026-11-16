# Clarity Engine asset register

Status: Review (draft). CE-S304-BRANDBASICS-20261028-9d2c. 28 October 2026. Brad has not accepted this. Nothing here changes or picks a logo: it only names the files that already exist and says what each is used for.

In plain words: there is one logo mark. It exists as a black file and a white file. Everything else is the same mark in a different wrapper, or a file that should not be used.

## Usable logo files (copied into `Current/assets/`)

Each copy is byte-identical to its original (SHA-256 checked on 28 October 2026).

| Clean name | Original path | What it is | Use | SHA-256 (first 16) |
|---|---|---|---|---|
| `assets/ce-logomark-black.svg` | `01_Brand_System/_Archive/Brand_Rules/Brand_Kit_v3/assets/CE_Logomark_Black.svg` | Black mark, vector, 913 x 941 | Current. First choice for print and documents. | cfa30f6f230c1a5a |
| `assets/ce-logomark-black.png` | `01_Brand_System/_Archive/Website/Website_v8_1_TypeUI_Working_Copy/assets/clarity-engine-logomark.png` | Black mark, picture, 1987 x 2048, see-through background | Current. Web and the discovery form. | ba0ee63a7d8480f0 |
| `assets/ce-logomark-white.png` | `01_Brand_System/_Archive/Brand_Rules/Brand_Kit_v3/assets/Clarity Engine_Logomark_White copy.png` | White mark, picture, 913 x 941, see-through background | Current. Only on charcoal or other dark backgrounds. | 5902da0525b75e06 |
| `assets/ce-favicon-website.svg` | `01_Brand_System/_Archive/Website/Website_v8_1_TypeUI_Working_Copy/assets/favicon.svg` | The website's browser-tab icon: the black mark inside a rounded square | Restricted: browser tab only. Its square uses the old paper colour #fafbf8, not warm white #f9f6f0. Needs your decision (conflict 6). | 9040c3cb71a9f99d |

The black SVG and the black PNG show the same mark. I did not open the SVG and PNG side by side pixel by pixel; the review sheet shows them together for you to judge.

## The discovery form's logo file

`02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/assets/clarity-engine-logo.png` is byte-identical to the website's `clarity-engine-logomark.png` (SHA-256 ba0ee63a7d8480f0...). So the form already uses the current black mark. This is not a conflict. It only needs the clean name when the form pass runs.

## The wordmark ("Clarity Engine" next to the mark)

No wordmark file is approved. On the website the name is live text beside the mark (`index.html` header: an image then a span). The "ce-lockup" and "ce-roundel" files are in the wrong-brand folder and stay out.

Rule in the specification: the mark plus the name typed in the brand heading font, side by side. This is a missing choice, listed as conflict 5.

## Retired: never use

| Path | Why |
|---|---|
| `01_Brand_System/_Archive/Brand_Rules/Brand_Kit_v3/assets/Wrong brand logo/` (12 files: `ce-lockup-*` and `ce-roundel-*`, ink, mono, reverse, PNG and SVG) | Brad moved these because they are the wrong brand. |
| Old kit logo generators and builders under `_Archive/Brand_Rules/Brand_Kit_v3/source/` | They can recreate the wrong lockups. Not read this session; named by Codex's plan and `CURRENT_DESIGN_GUIDE.md`. |
| `_Archive/Brand_Rules/Brand_Kit_v3/assets/social-post-specimen.png` and `.svg` | Old kit specimen, built on the old tokens. History only. |
| `_Archive/Brand_Rules/Brand_Kit_v3/assets/tokens.css` | Old colours (#17191b, #fafbf8, lime #dfff62, blue #3448ee). `Current/BS1-draft-2/BRAND_SYSTEM.md` replaces it. |

## Fonts (listed here, not copied)

Font files stay in one place each, so there is one copy to look after. The PP files must not be copied until permission is confirmed (`BS1-draft-2/BRAND_SYSTEM.md`, section 2).

| Font | Role | File | Status |
|---|---|---|---|
| PP Frama Regular | Brand headings (approved 12 October) | `/Users/admin/Downloads/the-pangram-pangram-font/PPF Fonts - v7.8/Frama/web/PPFrama-Regular.woff2` (also `otf/` and `ttf/`) | Purchased. Production use unconfirmed. Read in place through `Current/fonts-local`. |
| PP Neue Montreal Regular, Medium, Italic | Brand reading text and emphasis (approved 12 October) | `.../Neue Montreal v3.0 NEWLY ADDED/web/PPNeueMontreal-Regular.woff2`, `-Medium.woff2`, `-Italic.woff2` | Purchased. Production use unconfirmed. Read in place. |
| Satoshi Medium 500 | Current website headings; licensed stand-in | `_Archive/Website/Website_v8_1_TypeUI_Working_Copy/assets/fonts/satoshi-500.woff2`; licence `.../fonts/Satoshi-ITF-FFL.txt` | Free licence confirmed. Retired from the brand once the PP pair is permitted. |
| Instrument Sans | Current website reading text; licensed stand-in | `.../fonts/instrument-sans.ttf`; licence `.../fonts/InstrumentSans-OFL.txt` | Same. |
| DM Sans | Website supporting pages | `.../assets/dm-sans.ttf` | Unchanged for now. |
| Space Grotesk | Old kit | `.../assets/space-grotesk.ttf` | History only. |

The one working copy of the eight locked files is `Current/fonts/` (see `fonts/README.md`; kept out of git). `Current/fonts-local` is a link to the pack folder, not a copy. It exists only so the review sheet can read the fonts on Brad's Mac. Delete the link if the pack is moved.
