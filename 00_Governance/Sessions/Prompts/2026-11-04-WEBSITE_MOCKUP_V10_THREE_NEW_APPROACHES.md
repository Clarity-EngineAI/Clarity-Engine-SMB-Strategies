Three new website mockup approaches: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Model: Claude Sonnet 5.5, high reasoning. Reason: three structurally different layouts of an existing page, with visual checks.
Machine: Mac.
Task: CE-WEB-MOCKUP-V10-THREE. Status: Not started. Replaces CE-WEB-MOCKUP-V9-THREE, which Brad rejected on 4 November 2026 ("none of these").

In plain words: Brad saw v9a Balanced, v9b Light and v9c Bold and wants none of them. Brad gave no reason. All three were the same page structure with a different amount of dark and different swatch placement, so the next three must differ in layout, not only in colour. Do not reuse them.

Do not ask Brad why before starting. If he volunteers a reason, use it. Do not build on `v9a`, `v9b` or `v9c`; they stay as history.

Start here:
- `01_Brand_System/Website_Mockup_v9/` (v9 base: home and services with `v9.css`). Copy this, not v9a/b/c.
- `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` (colours and rules, D-GUIDESTYLE-20261104).
- `01_Brand_System/Website_Mockup_v9_Compare/index.html` and the three folders, to see what to avoid.
- Read only: `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/`.

Output: three folders, each a copy of `Website_Mockup_v9/` with its own `v9.css` (and extra CSS/HTML structure only if a layout needs it; words and order must not change). Home and services only; other pages stay copies:

1. `Website_Mockup_v10a_Editorial/`: a printed-page feel. White throughout, large ink headings, thin rules between chapters, generous margins, text in a narrow column with labels hanging in the left margin. Colour appears only inside the worked examples (the task sheet, the brief, the check, the books), where it carries the meaning. No dark chapters; the footer and hero stay as they are.
2. `Website_Mockup_v10b_Rail/`: a sticky left rail on desktop that lists Discover, Create, Check, Use and follows the reader, with the active chapter shown on a lilac tile. Chapters sit to the right in two columns (heading and label left, content right). Pale grey for the rail and quiet panels; mint marks the chosen item; yellow marks the one thing worth knowing per chapter. At phone width the rail becomes a short horizontal strip. Dark only in the "Looks right" stage and footer.
3. `Website_Mockup_v10c_Tiles/`: a tile layout. Each chapter is a grid of tiles of different sizes (large, medium, small) rather than one long text block plus a box. Mix tile fills: white with border, pale grey, ink, and only a few small lilac, mint or yellow tiles (no tile bigger than a third of its row). Strong, clear grid with equal gutters.

Make sure the three differ from each other and from v9a, v9b and v9c in block layout: reading column, rail, and tiles. The test: cover the colours and the three should still look like three different pages.

Fixed rules (from Brad; do not break in any version):
- Same words, same pages, same section order, same journey and calls to action. Colour and block layout only.
- Keep Brad's photos and the full-width people picture. No giant logo mark or "sun" background. No large orange or gold fields. No numbered 1, 2, 3, 4 step strips.
- Brad's earlier feedback: less solid lilac and green backgrounds; like the setup plan, with swatches of purple and light green on white and yellow on dark. Still true.
- Dark text on lilac #cec8f4, mint #c5e5cb, yellow #ffd64e and pale grey #ebe9ef. On dark ink #051C1F, text is white and accents are yellow. Kōwhai #FCBB20 on buttons only, one main button a view.
- Colour has one meaning each (lilac: questions and labels; mint: do this and chosen; yellow: worth knowing; grey: gaps and who agrees).
- A button must not repeat the heading directly below it.
- Fonts and logo unchanged. No new fonts, no invented facts or prices.
- Keep the mockup unlabelled in the reader's view (AGENTS.md); record that these are mockups in each folder README and the manifest.

Checks:
1. Look at each version, home and services, at desktop width and at 375 px wide. No sideways scroll.
2. Contrast: scripted check of every visible text against its fill, AA 4.5 to 1, desktop and 375 px. (The last session used a small script that walked all text nodes and computed the ratio against the nearest solid background; rebuild it, and delete it afterwards.)
3. Images load; every local link returns 200; click the tabs and buttons that change content.
4. Run the design assessment skills (impeccable: audit, distill, polish, harden) on each version BEFORE showing Brad. They were not run on v9.
5. Make `01_Brand_System/Website_Mockup_v10_Compare/index.html`: three cards, one short plain line each on what is different, Home and Services links for each. Also send Brad full-length home page pictures of the three.

Update `FIND_IT.md` (one line for the new comparison page), `00_Governance/PROJECT_MANIFEST.md`, a checkpoint and `NEXT_SESSION.md` at close-out. Save routinely on a `claude/` branch per `CE-130_ROUTINE_SAVING_POLICY.md`; commit only these folders and records.

Approval gate: Brad picks one version (or a mix). Picking approves the look for the mockup only. Then the chosen version is applied to the remaining pages (separate task).

Next action after this task: Brad chooses a version.
Recommended next-session model: Claude Sonnet 5.5. Reasoning level: high.
