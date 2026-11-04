# Website mockup v13

A rebuild of the Brilliant Noise home and MakeSense pages, measured 4 November 2026 (`12_Business/Marketing/BRILLIANT_NOISE_STYLE_SPEC.md`), with Clarity Engine's logo and v12 copy cut to Brad's word limits. Our own HTML and CSS: none of their files, images, logo or copy are in this folder.

- `index.html`: hero with industry picker in the black panel, five stages, AI tools row, quiz, footer.
- `business-assessment.html`: black hero with the document fan, problem stats with bars, timeline track and email desk, six document thumbnails and duration, why now, reviews, FAQ, "Let's start." form, footer.
- `shared/site.css`: every value as a token in `:root`. Fonts: `--font-body`, `--font-head`, `--font-mono` (swap `--font-head` to PP Neue Montreal Bold in one place). Colours: `--accent`, `--ink`, `--acid`, `--bg-soft` and greys.
- `shared/site.js`: menu, tabs, document fan, mockup forms.
- Icons: Phosphor Icons 2.1.1, bold, MIT licence, inlined as an SVG sprite at the top of each page.

Open locally: double-click `index.html` (fonts load from Google Fonts), or run `python3 -m http.server` in this folder.

The reviews are made up (Brad's decision). The local files carry no marker; the published preview shows one. See `12_Business/Marketing/WEBSITE_LAUNCH_CHECKLIST.md`.
