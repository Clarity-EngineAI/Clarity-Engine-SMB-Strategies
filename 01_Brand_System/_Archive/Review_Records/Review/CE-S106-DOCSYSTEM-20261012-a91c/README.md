# Clarity Engine reusable document system

CE-DOC-106 | Version 1.0.1 | Review | 12 October 2026. Approval authority: Brad Friis. No adoption, publication, client distribution or shared-master replacement has occurred.

Start with [the review index](REVIEW_INDEX.html). The package uses one shared style file and small reusable page/component functions. This keeps corrections in one place. The maintenance cost is rebuilding and inspecting affected pages when content, fonts or styles change. No new framework is needed or installed.

## Edit a document

1. Copy this whole folder to an agreed work location. Keep the `assets`, `shared`, `templates`, `samples` and `pdf` folders together. A single HTML file without its shared assets is not standalone.
2. Open the appropriate `templates/*-TEMPLATE-REVIEW.html` source in your existing text editor. HTML is the editable source, which describes the document structure. A PDF is the reading copy.
3. Replace `{{business.name}}`, `{{business.owner_name}}`, `{{business.systems}}`, `{{project.name}}` and `{{document.date}}` with checked answers. Use the business’s actual date. Replace neutral sample wording and planning inputs with supported content. Remove sections that do not help the reader.
4. Keep the shared stylesheet link and page/header/body/footer structure. For reusable changes edit `build.py` content/functions and `shared/document.css`, then rebuild. Template sources are real editable HTML, not Office templates.
5. Open the file locally. Check the words, long answers, links and page breaks. Add a page before shrinking reading text. When a question is unanswered, preserve the gap.
6. Rebuild PDFs with the checked route, inspect every page and update contents/index references. Record the version, checks and decision before any integration or distribution.

## Build and check locally

Use the already available bundled Python and Playwright runtime, installed Chrome and Poppler. No installation or settings change is required. From the project root:

```sh
/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 01_Brand_System/Review/CE-S106-DOCSYSTEM-20261012-a91c/build.py
/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 01_Brand_System/Review/CE-S106-DOCSYSTEM-20261012-a91c/write-background.py
node 01_Brand_System/Review/CE-S106-DOCSYSTEM-20261012-a91c/checks/render-and-check.mjs
/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 01_Brand_System/Review/CE-S106-DOCSYSTEM-20261012-a91c/checks/finalise-pdfs.py
node 01_Brand_System/Review/CE-S106-DOCSYSTEM-20261012-a91c/checks/extended-checks.mjs
node 01_Brand_System/Review/CE-S106-DOCSYSTEM-20261012-a91c/checks/revision-checks.mjs
/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 01_Brand_System/Review/CE-S106-DOCSYSTEM-20261012-a91c/checks/prepare-print-review.py
/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 01_Brand_System/Review/CE-S106-DOCSYSTEM-20261012-a91c/checks/validate-package.py
```

These authoring checks rebuild files inside this candidate. They do not change the live Discovery_Pack_Tool, site, accounts or master standards. Paths point to this checked Mac. Moving the package preserves reading/editing assets; authoring scripts and the local purchased-font proof need their runtime/source paths updated on another machine. The portable HTML/PDFs do not load purchased fonts or an online font service.

For a casual reading export, the HTML print button opens the browser print dialogue. The checked PDF route additionally normalises bookmarks and relative cross-document links. Those final PDFs are in `pdf/`. Browser print alone is not a promise of identical navigation in every PDF viewer.

## What is deliberately separate

- `background/LOCAL_FONT_PROOF.html` reads the existing purchased WOFF2 files in Downloads. It is local proof only. Do not copy those binaries into the package or export/distribute the proof until rights are recorded.
- Portable files explicitly use Helvetica Neue, then Arial/sans-serif. Their wrapping and PDFs were tested independently. This is a named fallback, not a change to the selected brand fonts.
- Workbook answers stay in the tab until the person downloads the local text file. Download, reopen and check it. No account connection, online storage, automatic saving or sending occurs. Long typed answers are safe in text download; arbitrary long textarea printing needs separate layout work.
- PDFs contain printed answer spaces, not fillable PDF fields. No Word, Google Docs, Canva or InDesign template or format consistency has been built or claimed.
- Figures use editable text/SVG/CSS source. The photographic frame uses existing generated artwork; no rights-cleared photo of a real client was supplied.
- `checks` contains neutral stress material and evidence; it is not part of a client pack. `background` holds provenance, statuses, source mapping and approval records.

v1.0.0 is preserved in versions/1.0.0/. v1.0.1 addresses the three catalogue corrections recorded in background/revisions/CE-S107-DOCREFINE-20261012-bb53/.

One next task: Brad reviews the complete document system and records acceptance or specific corrections.
