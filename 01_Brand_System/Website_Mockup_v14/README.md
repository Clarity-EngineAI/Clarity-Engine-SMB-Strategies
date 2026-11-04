# Website mockup v14

v13 (the Brilliant Noise layout replica) with Brad's 4 November decisions applied. v13 stays as it was, for comparison.

- Product name: **AI Clarity Check** everywhere (was "Business Clarity Assessment").
- Copy rewritten to follow Brilliant Noise's section shapes and sentence lengths, in our words. Word limits still pass.
- FAQ as Brilliant Noise: every answer open, hairline between, no plus marks.
- Stage cards as Brilliant Noise: short name, product tag on the first card, bold opening sentence.

## The preview bar (mockup tooling, delete before launch)
`shared/preview.js` adds a bar at the bottom of both pages with four switches. Each sets one attribute on `<html>` that `site.css` reads:

| Switch | Options | Where it lives |
|---|---|---|
| Copy | Ours, BN copy | `shared/copy-bn.js` (Brilliant Noise's own copy, names swapped, DRAFT ONLY) |
| Type | Archivo, Neue Montreal | `:root[data-font="montreal"]` in `site.css` |
| Colour | Blue and acid, Tidal ink and kōwhai | `:root[data-palette="tidal"]` in `site.css` |
| Phone hero | Headline first, Picker first | `:root[data-hero="picker"]` in `site.css` (phone and tablet only) |

URL works too: `index.html?copy=bn&font=montreal&palette=tidal&hero=picker` (`bar=0` hides the bar for screenshots).

Once Brad picks, make the winners the plain `:root` values, delete the losing blocks, `preview.js` and `copy-bn.js`, and remove their two script tags from each page.

## PP Neue Montreal
Licensed. The files go in `shared/brand-fonts/` and are kept out of git by that folder's `.gitignore`. Only Regular, Medium and Italic are on hand, so Bold headings are thickened by the browser. A fair comparison needs `PPNeueMontreal-Bold.woff2`.

## Still true from v13
Reviews are made up (marker shown in the published preview only). McKinsey figures are [VERIFY]. See `12_Business/Marketing/WEBSITE_LAUNCH_CHECKLIST.md`.
