Three website mockup versions: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Model: Claude Sonnet 5.5, high reasoning. Reason: three careful visual variations of an existing structure; no new architecture.
Machine: Mac.
Task: CE-WEB-MOCKUP-V9-THREE. Status: Not started. Builds on CE-WEB-MOCKUP-V9-COLOUR (Review).

In plain words: Brad liked the direction of the v9 mockup (white and dark sections, yellow on the dark, lilac and mint as small swatches on white, like the setup plan) and wants three different versions to choose from. Deliver three. Do not touch the live or working website.

Start here:
- `01_Brand_System/Website_Mockup_v9/` (home and services already restyled; `v9.css` holds all the colour; `README.md` lists what changed).
- `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md` (colours and rules, approved D-GUIDESTYLE-20261104).
- Reference look: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-CARD-CHATGPT-BUSINESS-20261104/sample/CE-DEMO-03/outputs/CE-DEMO-03_chatgpt-1.2_setup-plan.html` (on branch `claude/form-platforms-chatgpt-20261030`, commit 4a6c267d).
- Read only: `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/`.

Output: three folders, each a copy of `Website_Mockup_v9/` with its own `v9.css` (home and services only; other pages stay copies):
- `Website_Mockup_v9a_Balanced/`: the current v9 look, kept as the baseline. Roughly half white, half dark sections.
- `Website_Mockup_v9b_Light/`: mostly white. Dark only on the footer and one short band. Lilac, mint and yellow as swatches: label tiles, card edges, number tiles, the books. Calm, lots of white space.
- `Website_Mockup_v9c_Bold/`: dark-led. Most sections dark ink with yellow headings and lines; white bordered boxes carry the lilac and mint swatches. Strongest contrast.
Make them different in block layout as well as colour amount (for example card edges against tiles against banded rows), so Brad is choosing between real alternatives, not three shades of one.

Fixed rules (from Brad; do not break in any version):
- Same words, same pages, same section order, same journey and calls to action. Colour and block layout only.
- Keep Brad's photos and the full-width people picture. No giant logo mark or "sun" background. No large orange or gold fields. No numbered 1, 2, 3, 4 step strips.
- Dark text on lilac #cec8f4, mint #c5e5cb, yellow #ffd64e and pale grey #ebe9ef. On dark ink #051C1F, text is white and accents are yellow. Kōwhai #FCBB20 on buttons only, one main button a view.
- Colour has one meaning each (lilac: questions and labels; mint: do this and chosen; yellow: worth knowing; grey: gaps and who agrees).
- A button must not repeat the heading directly below it.
- Fonts and logo unchanged. No new fonts, no invented facts or prices.
- Keep the mockup unlabelled in the reader's view (AGENTS.md); record that these are mockups in each folder README and the manifest.
- Brad's feedback so far: less solid lilac and green backgrounds; more like the setup plan, with light and dark sections, yellow on the dark, swatches of purple and light green on the white.

Checks:
1. Open each version at desktop width and at 375 px wide and look at both, home and services. Confirm no sideways scroll.
2. Record contrast of text on every fill used (white on ink, yellow on ink, ink on each light colour), AA 4.5 to 1.
3. Click every image, link and button on the two pages; none broken.
4. Run the design assessment skills (audit, distill, polish, harden) on each before showing Brad. These were not run on v9.
5. Make one comparison page, `01_Brand_System/Website_Mockup_v9_Compare/index.html`, with the three versions side by side (links and a short plain line each on what is different), so Brad can open all three from one place.

Update `FIND_IT.md` (one line for the comparison page), `00_Governance/PROJECT_MANIFEST.md`, the checkpoint and `NEXT_SESSION.md` at close-out. Save routinely on a `claude/` branch per `CE-130_ROUTINE_SAVING_POLICY.md`; commit only these folders and records.

Approval gate: Brad picks one version (or a mix). Picking approves the look for the mockup only; it does not approve changing the website or publication. Then the chosen version is applied to the remaining pages (separate task).

Next action after this task: Brad chooses a version.
Recommended next-session model: Claude Sonnet 5.5. Reasoning level: high.
