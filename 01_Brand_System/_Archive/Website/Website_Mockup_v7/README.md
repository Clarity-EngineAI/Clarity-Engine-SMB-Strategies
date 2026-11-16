# Clarity Engine website v7

CE-WEB-001 | Version 7.0 | Status: Review | 11 October 2026, Pacific/Auckland
Approval authority: Brad Friis. Local implementation authorised by D103; finished visual acceptance remains separate.

Open `index.html` in a browser. The page works directly from this folder and needs no installation or build step. For a local server, run `python3 -m http.server 8767 --bind 127.0.0.1` from this folder, then open `http://127.0.0.1:8767/`. The temporary checking server is stopped at close-out.

`home.css` applies only to the homepage. It assigns Satoshi Medium 500 to headings, numbered labels and numbered descriptions; Instrument Sans to ordinary copy and controls. The overview prompt and existing wordmark use Instrument Sans Medium 500. Local font files and notices are in `assets/fonts/`; source records are in `assets/fonts/PROVENANCE.json`.

Text widths are set on Instrument Sans wrappers so their character-based limits stay separate from the larger Satoshi text. Headings grow smoothly with the browser width. Reading text stays at least 16 px. The hero artwork participates in the page layout, so text wrapping can increase the section height without covering the artwork. No fixed section height conceals extra lines.

V6 is preserved. All supporting pages, shared styling, scripts, artwork, logo and five PDFs are byte-identical copies of v6. Supporting pages keep DM Sans. Existing copy and link destinations are unchanged. Existing supporting-page copy findings from TEAMREVIEW remain on their separate correction path. Forms retain their local-only behaviour and do not send or save entries.

Review report, source checks, measurements, screenshots and six-illustration findings: `../Review/CE-S094-V7/REVISION_REPORT.md`.

One next task: Brad visually reviews v7 and records acceptance or specific corrections. Artwork changes, master-brand adoption, document/monthly styling, operational use and publication retain separate gates. This build is a deliberate Satoshi/Instrument interpretation of the selected composition, not an exact PP Frama/Inter font match.
