# Brand kit review fixes: record

In plain words: the fixes Brad asked for from both critiques are made, except the ones that need his yes. Status: Review. Nothing is approved.

Task CE-S307-LOGOKIT-20261028-9d2c, Session S317, 29 October 2026. Claude (Sonnet 5.5), no helper agents. Sources: [DESIGN_CRITIQUE.md](DESIGN_CRITIQUE.md) (12 findings) and [IMPECCABLE_SECOND_OPINION.md](IMPECCABLE_SECOND_OPINION.md) (6 issues). Kit folder: `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/`.

## Fixed

| Source | What changed |
|---|---|
| Second opinion 1 | `07-applications.html` rewritten as a short "how the parts combine" page that links to the examples. The duplicate samples are gone. |
| Second opinion 2 | On phones the A4, slide, video and banner examples keep a readable size inside a box that scrolls sideways, with a hint line (`examples/ex.css`). Not yet seen on a real phone. |
| Second opinion 3, critique 4 | Cover contents descriptions now sit under each title: 255 px wide at 375 px (was 56). Measured. |
| Second opinion 4 | Top menu on phones is one row that scrolls sideways. Every link is 44 px tall (`kit.css`). Measured at 375 px. Side effect: the current page can sit off screen in the strip. |
| Second opinion 5 | The two-panel rule is now kept on `01-idea.html` (side by side voices), `04-type.html` (four styles) and the animated mark section of `10-movement.html`: plain ruled rows instead of boxes. The `20px 24px` spacing sample is gone with the old page 07. Other panels remain on 06, 09 and 10 (see below). |
| Second opinion 6 | The 24 icons sit in six groups of four. The open three-way animated mark choice no longer appears on chapter 10 (it stays below, as an open decision). |
| Critique 1 | `08-examples.html` shows a small picture beside every example (`examples/thumbs/`, made from the examples themselves). |
| Critique 3 | `examples/signature.html` now previews `examples/signature-preview.html`, which shows fields (`{{clarity.name}}`, `{{clarity.role}}`, `{{clarity.phone}}`, `{{clarity.email}}`). `EMAIL_SIGNATURE/signature.html` is unchanged. |
| Critique 5 | Build notes out of reader pages: "Wrong: the three Brad found", the signature "draft by an earlier session" line, and two file names in body text. |
| Critique 7 | Setup plan "What we heard" figures use the large figure style (a style rule in the page was being overridden). |
| Critique 9 | The flyer and the LinkedIn banner no longer repeat the website headline. |
| Critique 11 | Colour in use: seventh card spans its row. Newsletter: preview frames trimmed to the email's height. Type page: the two stray lines folded into "The four styles". |

## Held, and why

| Item | Why held |
|---|---|
| Critique 2: empty picture slots | Needs Brad's approval of the image plan first. |
| Critique 5 (logo chapter section 7) and 6 (menu and footer on `LOGO_CHAPTER.html`) | The logo chapter is approved. Needs Brad's yes. |
| Second opinion small item: Arial in `LOGO_CHAPTER.html` line 134 | Same approved file. Needs Brad's yes. |
| Critique 3: real phone and email in the signature | Brad confirms the details. Until then the kit shows fields. |
| Critique 8, 10, 12 | Watch items: need a real filled plan, a real LinkedIn page, and the pictures. |
| Second opinion thinking question: a "start with the job" route | Design choice for Brad. Not built. |
| Animated mark: sweep, pulse or burst | Brad's choice. Recommended: Sweep. Open. |

## Checks run (29 October 2026)

- `TESTS/kit_check.html` in headless Chrome at 375 and 1200 px, 48 runs: broken images 0, text heavier than 500 0, sideways scroll none, logo faults 0 on every page except the logo chapter's deliberate bad examples.
- `TESTS/wrap_check.html` after the sentence tool: TOTAL fails 0, negative control caught (66 fails on the bad fixture).
- Looked at in the built-in browser at 375 px: the cover, page 07 and page 08; measured at 375 px: nav tap targets, cover contents widths, scaled A4 box. Looked at at 1200 px: page 08.
- Also looked at at 1200 px: pages 01 (found the voice comparison wrapping to three columns, fixed to two after the look, not looked at again), 09 and 10. Flyer headline checked in a thumbnail only.
- Not looked at by eye after the edits: page 04, the signature page, the colour-in-use grid, the newsletter page, and any page at 375 px other than the cover, 07 and 08. The kit check only proves no broken images, no sideways scroll and logo rules.

## Not checked

Real phone, Safari, Firefox, print, email apps, screen reader, the PowerPoint and Word files (not touched), a person reading the kit.

## Still to do

An independent full audit across every medium: see `00_Governance/Sessions/Prompts/2026-10-29-317-9d2c_IMPECCABLE_FULL_AUDIT.md`.
