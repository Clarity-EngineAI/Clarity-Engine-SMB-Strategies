# Website mockup v14

v13 (the Brilliant Noise layout replica) with Brad's 4 November decisions applied. v13 stays as it was, for comparison.

- Fonts: Archivo and Geist Mono (Brad's pick). Colours: Tidal ink and kōwhai (Brad's pick), as the `:root` tokens in `shared/site.css`.
- Phone hero: headline first (Brad's pick).
- Product name: **AI Clarity Check** everywhere (was "Business Clarity Assessment").
- Stage names, menu and "Book a free chat" stay as decided in `12_Business/Marketing/TERMS_TO_DECIDE.md`.
- Copy follows Brilliant Noise's section shapes and sentence lengths, in our words. Word limits pass.
- New home section "What gets set up": six setup items and a setup record, from `WEBSITE_STRATEGY_V2.md`, stage 2.
- FAQ as Brilliant Noise: every answer open, hairline between, no plus marks.

## Pages
- `index.html`, `business-assessment.html` (AI Clarity Check).
- `pricing.html`: layout from Brilliant Noise's services page. Hero with a quote page (no figures), one pillar per stage with "what changes the quote", how a quote works, money questions, close.
- `about.html`: layout from Brilliant Noise's about page. Hero with Brad's photo, a marked placeholder for Brad's story, "What we stand by" (four draft principles), where we work, close.
- `contact.html`: layout from Brilliant Noise's contact page. Booking first, details, a short note form (preview only).

## Copy switch (mockup tooling, delete before launch)
`shared/preview.js` adds a small bar with one switch: our copy, or `shared/copy-bn.js` (Brilliant Noise's own copy with the names swapped, DRAFT ONLY, never to ship). `?copy=bn` in the URL does the same; `?bar=0` hides the bar. Before launch, delete both files and their two script tags in each page.

## Still true from v13
Reviews are made up (marker shown in the published preview only). McKinsey figures are [VERIFY]. See `12_Business/Marketing/WEBSITE_LAUNCH_CHECKLIST.md`.
