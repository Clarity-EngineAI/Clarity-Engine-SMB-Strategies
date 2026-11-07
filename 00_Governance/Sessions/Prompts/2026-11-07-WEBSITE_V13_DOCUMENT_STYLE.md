Website in the document style: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-07-WEBSITE_V13_DOCUMENT_STYLE.md, then do only this task.

Written 7 November 2026, 12:55 PM NZDT. Manifest version: PROJECT_MANIFEST.md entry of 7 November 2026, 12:50 PM (document style locked). Task CE-WEB-V13-DOCSTYLE-20261107. Status: Not started.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: restyling a finished page into a different colour system while keeping its layout, contrast and one-button rules needs careful visual judgement.

Runs alongside the workflow diagram session. Different files; no shared-file writes except the close-out records, which need the save lock (see Rules).

## Objective

Show Brad the v12 home page in the document style. Today v12 uses Kōwhai gold and whole Tide (teal) sections. Brad wants to see it with the lilac, mint, yellow and pale grey style used in the AI policy. If he approves, the brand kit is updated to match in a later task.

Brad, 7 November 2026: "For now the website is connected to the kowhai green teal colour - I want to see a mockup where this colour style has been applied."

## Approvals and authority

- D-DOCSTYLE-MASTER-20261107: the document style overrules all other branding rules for forms, documents and diagrams. The website is not yet included.
- This task authorises one new mockup folder. It does not change v12, the brand kit, the colour record or anything live.

## Read first, in this order

1. `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` (colours, their single meanings, rules).
2. The benchmark: `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/example/AI_POLICY_EXAMPLE_BUILDER_v0.1_Review.html`. Open it in a browser and look at it before coding.
3. `01_Brand_System/Website_Mockup_v12/README.md`, `SPEC.md`, `index.html`, `site.css`.
4. `PRODUCT.md` and `DESIGN.md` at the project root (Impeccable context).
5. Earlier attempt at the same idea, for lessons only: `00_Governance/Sessions/Prompts/2026-11-04-WEBSITE_MOCKUP_V9_LIVELY_COLOURS.md` and `01_Brand_System/Website_Mockup_v9*/`.

## Task

1. Copy `01_Brand_System/Website_Mockup_v12/` to `01_Brand_System/Website_Mockup_v13_Document_Style/`. Never edit v12.
2. Change colour and block styling only. Same words, sections, order, photos, links and fonts (PP Object Sans Bold headings, PP Neue Montreal text, per D-HEADFONT-OBJECT-20261106).
3. Apply the benchmark's look:
   - White page. Square corners. Rule #D0D9DD borders.
   - Section headings carry a 4 px yellow #ffd64e line, as the topic headings do in the benchmark.
   - Numbered items (steps, stages, offers) use mint and lilac number tiles, alternating.
   - Small-capital label bands keep one meaning each: mint "do", yellow "good to know", lilac "ask or write down", pale grey "who must agree".
   - Replace the whole Tide sections with white sections built from these parts. Tidal ink stays for text and may stay for one dark band if the page needs weight; say why if kept.
   - Kōwhai gold #FCBB20 stays for the one main button per view. Tide #005860 stays for links only.
4. State the plan in five lines or fewer before writing CSS: which v12 parts become which document parts.
5. Build a side-by-side page `01_Brand_System/Website_Mockup_v13_Compare/index.html` showing v12 and v13 at the same scroll points.

## Rules

- Colours only from `GUIDE_AND_DOCUMENT_STYLE.md`. Never pick new ones. Text always dark on a pale fill.
- Mockup only. No publication, hosting, pricing, form wiring or brand-kit edits.
- No reader-facing "mockup", "draft" or "sample" words. NZ English, no em dashes, no emojis.
- Avoid card soup: not every block becomes a bordered box. Use bands and tiles where the benchmark would.
- Licensed fonts load from `01_Brand_System/Current/fonts/web/` and are never committed.
- Close-out records (manifest, NEXT_SESSION files, FIND_IT) are shared with the diagram session. Take `.git/clarity-engine-save.lock` before writing them and re-read each file first. If the lock is held, wait or write your rows to the checkpoint and say so.

## Checks

- No sideways scroll at 1440 and 375 px.
- Scripted contrast check of every visible text node: 0 below 4.5 to 1 at both widths.
- One gold button per view.
- Each fill colour used for one meaning only (list each use).
- Screenshots of v12 and v13 at 1440 and 375 px in `v13_Document_Style/shots/`.
- The benchmark and v13 look like one family when opened side by side.

## Output

`01_Brand_System/Website_Mockup_v13_Document_Style/` (page, `README.md` with checks and what is not tested, `shots/`) and `01_Brand_System/Website_Mockup_v13_Compare/index.html`.

## Next action and approval gate

Show Brad the compare page with Done / Next / Decision needed. Ask: keep v13's colours for the website, keep v12, or adjust. Approval of v13 permits a separate task to update the brand kit (`COLOUR_IDENTITY/DIRECTION_A/values.md`, `CURRENT_DESIGN_GUIDE.md`, `DESIGN.md`). It does not permit publication.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, FIND_IT, then a CE-130 save on a `claude/` branch.
