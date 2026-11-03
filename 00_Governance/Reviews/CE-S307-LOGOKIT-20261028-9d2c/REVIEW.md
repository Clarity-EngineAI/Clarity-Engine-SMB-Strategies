# CE-S307-LOGOKIT-20261028-9d2c review record

Status: Review. Stage 1 (audit and root cause) done 28 October 2026 by Claude (Opus 5.5). No subagents (Brad confirmed in chat). Nothing approved.

In plain words: the black SVG is sharp. The blur comes from how pages use the logo: a huge picture shrunk on the fly, the mark shown too small for its rays, and the name typed seven ways, one a fake bold.

## Outputs (all in `01_Brand_System/Current/LOGO_BRAND_KIT/`)

- `AUDIT/DEFECTS.md`: file inventory, every place used, the two failures explained, 10 ranked defects with fixes, Brad's decision, what was not checked.
- `AUDIT/AUDIT_SHEET.html`: the one sheet (sharpness tables for 1x, 2x, 3x; ray separation; enlarged renders; before and after per cause). Open from a local server so the test pictures and fonts load.
- `AUDIT/pictures/`: `s1_sharpness_sheet.png` and `c1` to `c8` before and after pictures.
- `TESTS/render.html`, `TESTS/analyse.html`, `TESTS/run_tests.sh`, `TESTS/results/` (render_1x/2x/3x.png, sharpness.json, sharpness.js), `TESTS/fixtures/TEST-ONLY_black-svg-with-viewbox.svg` (the supplied SVG with only a `viewBox` added; test use only, not a master file).

## Checks run

- SHA-256 of every logo file in the project: four unique files; all other copies identical.
- SVG structure read: 29 paths, 1212 curve commands, no `viewBox`; favicon SVG holds a 1987 x 2048 PNG (header bytes decoded).
- Headless Chrome renders at 16 to 128 px, 1x/2x/3x, compared with an 8 x 8 supersampled perfect render. Run twice; second run fixed my own measuring error (Chrome snaps image height to whole pixels).
- CSS read for every place the name appears; file and line cited in `DEFECTS.md`.
- Before and after pictures looked at for cause 1 (shrunk PNG), cause 3 (fake bold) and the sharpness sheet.

## Not checked

Real phone, real 1x monitor, Safari, Firefox, print, email programs, screen reader, a person reading it, font licences. Pictures c2, c4 to c8 were produced by script and not each opened by eye. The sharpness score is my own measure.

## Approval gate

Brad reviews Stage 1. Stage 2 (wordmark options) starts only on his go. Defect 8 update: Brad supplied the original vector (his own Schoolwide mark, rotated 90 degrees). Rotated copies are in `LOGO_BRAND_KIT/SOURCE_VECTOR/` (made by a side session; not edited here). They need Brad's approval as the master mark in Stage 3. See `AUDIT/DEFECTS.md` section 5.

## Stage 2, wordmark options (28 October 2026)

Status: Review. Done by Claude (Opus 5.5), no subagents. Nothing approved.

Outputs in `01_Brand_System/Current/LOGO_BRAND_KIT/WORDMARK_OPTIONS/`: `OPTIONS.html` (four options on white, Kōwhai, Tidal ink and black, size ladder 96 to 16 px, name at 16 to 24 px, check figures), `RECOMMENDATION.md` (D, Echo dot, with cons, why others lost, licence per option), `options.js`, `checks.html`, `run_checks.sh`, `results/`, `pictures/`.

Checks run: `run_checks.sh` measured stroke width, thinnest stroke, capital and lowercase height and ink per option against the real SVG; ray and gap widths taken from the SVG path coordinates (cited in `options.js`). Page looked at in the browser pane: four fonts loaded, no faked bold (a `strong` tag in my own page asked for 700 and was fixed to 500), option D's dot first sat on the stem and was moved up.

Not checked: real phone, real 1x monitor, Safari, Firefox, print, email programs, screen reader, a person reading it, font licences (online search failed with error 429). Option D's weight figure excludes the custom dots. `pictures/options_*.png` were made by script and not opened by eye.

## D-WORDMARK-307-9d2c: wordmark chosen (28 October 2026)

Brad's words: "3 is the winner - lock it in - lets move on!" Cut 3 on `WORDMARK_OPTIONS/ALL_FONTS.html` is PP Neue Gstaad Regular. Chosen as the typeface itself. Earlier in the same session Brad said: "Im not approving the dot - it makes it too busy and clashes with the dot in the logo mark too much." So no dot treatment, and Stage 2 options A to D and the custom round are set aside. Scope: approves the wordmark font choice only. Does not approve master files, the logo rules, the licence position or Title case as a rule (assumed from what Brad saw; to confirm). Licence terms still unknown. Not checked: phone, Safari, print, email, a person reading it. The four extra fonts Brad tried (Telegraf Bold, Valve Plain Semibold, Right Grotesk Bold, Radio Grotesk Bold) are on `ROUND2B_FONTS.html` and `ALL_FONTS.html`, not chosen.

## Stage 3 start: Brad's answers (28 October 2026)

- D-CASE-307-9d2c: Brad confirmed Title case, "Clarity Engine". Applies to the wordmark only.
- Master mark: Brad answered "Not yet" to approving `SOURCE_VECTOR/ce-logomark-black-rotated.svg` and the white copy as the master mark. They stay Review. No master logo file is built until he approves them.
- fontTools: Brad approved the install. Installed (version 4.68.0) in a private session environment, not the system Python, because macOS blocks system-wide installs (PEP 668). The next session must install it again the same way.
- Licence, Brad's words: "my partner purchased the font on my behalf. starter pack x 1 and PPF-#125085 10/11/26". Brad said to continue the build.
- Licence check (Claude, 28 October 2026, from pangrampangram.com/pages/eula section 2.8 and /products/fsp): the Pangram EULA says a logo needs a separate Logo License for each company. The Font Starter Pack plan table lists print, web and social media licences only, no logo licence. The pack is a yearly subscription (from $29 a year), lowest plan 1 website up to 5,000 page views a month. Which plan was bought is not known. Finding: on the published terms, the Starter Pack does not appear to cover Neue Gstaad in the Clarity Engine logo. Not confirmed with Pangram. The same limits may affect PP Frama and PP Neue Montreal on the website. Any file using Neue Gstaad as logo lettering stays "not safe to use" until a Logo License is bought or Pangram confirms in writing.
- Also: the order email itself was not seen, and the purchase was made by Brad's partner, so whose name the licence is in is unknown.

## D-MARKMASTER-307-9d2c: master mark approved (28 October 2026)

Brad's words: "I've checked the mark. Approve the SOURCE_VECTOR black and white files as the master mark and build the master files, marked not safe to use until the logo licence is sorted." Approves `SOURCE_VECTOR/ce-logomark-black-rotated.svg` and `ce-logomark-white-rotated.svg` as the master mark, and authorises building the master files. Every file with Neue Gstaad lettering stays "not safe to use" until the Logo Licence is settled. Does not approve the lockup spacing, the logo rules, or any file as final.


## Stage 3 second half: lockup review and logo rules (28 October 2026)

Brad's words: "there is no license with the font from Pangram. Just move on and get the wprk done please." Recorded as: no Logo Licence exists for PP Neue Gstaad. Brad chose not to wait on Pangram. Lockup files stay out of public use; the rules carry the warning in section 0. Not a licence decision: buying a Logo Licence or redrawing the name is still open.

Brad also said to move on, so the rules were written using the proposed lockup measurements (name 0.46 H, gap 0.28 H, capitals centred, minimum 32 px) without waiting for a separate yes. They stay Review until he approves.

Outputs in `01_Brand_System/Current/LOGO_BRAND_KIT/`: `MASTER_FILES/LOCKUP_REVIEW.html`, `LOGO_RULES.md`, `LOGO_CHAPTER.html` (visual chapter with 15 do and do not examples and the two real failures), `HTML_EMAIL_STANDARD.md`. `MASTER_FILES/README.md` licence line updated. No master file rebuilt, no measurement changed.

Checks run: measurements recomputed from `svg/BUILD_REPORT.txt` (capitals 0.347 H, gap 0.283 H, cap middle 157 of 314, width 4.118 H); `build_kits.py` line 208 grep returns `<b>Clarity Engine</b><br>`; both pages opened in the browser pane from port 18309 (review page 47 images, chapter 30 images, 0 broken, fonts loaded, no sideways scroll at 1200 px; chapter also at 375 px). One fix made after looking: the audit picture's "after" side used a typed Medium name, which the new rules forbid, so the chapter caption now says the master file is the real fix.

Not checked: real phone, Safari, print on paper, email apps and email dark mode, Word and PowerPoint import, a person reading the rules. Colour contrasts are quoted from `COLOUR_IDENTITY/TESTS/results.txt`, not re-run. Clear space (0.5 H), email minimum (48 px) and print minimum (10 mm) are Claude's proposals, not measured on paper or in email.

Brad asked on 28 October 2026 to remove the "Licence first" warning from the visual brand guide (`LOGO_CHAPTER.html`). Removed. The licence status stays recorded in `LOGO_RULES.md` section 0, `MASTER_FILES/README.md` and this record.

## D-LOGORULES-307-9d2c: Stage 3 approved (28 October 2026)

Brad's words: "I approve the lockup measurements and the logo rules (Stage 3). Record it and hand off Stage 4." Approves the lockup measurements (name 0.46 H, gap 0.28 H, capitals centred, minimum mark 32 px), `LOGO_RULES.md`, `LOGO_CHAPTER.html` and `HTML_EMAIL_STANDARD.md` as the logo standard, and the master files in `MASTER_FILES/`. Does not approve: public use of the lockup (no PP Neue Gstaad Logo Licence), any change to the website or form, or a pointer from `AGENTS.md` (separate approved step). Stage 4 may start.

## Stage 4, brand kit assembled (28 October 2026)

Status: Review. Done by Claude (Opus 5.5), no subagents. Nothing approved.

Outputs in `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/`: cover, idea and voice, colour, type, layout and spacing, buttons and states, applications (website, document, form, email, social), shared `kit.css`, background `README.md`. The approved `LOGO_CHAPTER.html` is linked as chapter 02, not copied or edited. Check tools: `TESTS/kit_check.js`, `TESTS/kit_check.html`.

Conflict resolved by judgement: the Stage 4 prompt says the kit "must carry the licence warning"; Brad later asked for that warning to be removed from the visual guide. Followed Brad: no warning on the visual pages; it sits in `KIT/README.md`, `LOGO_RULES.md` section 0 and `MASTER_FILES/README.md`.

Checks run: headless Chrome at 375 and 1200 px over all eight pages. Cover and six new chapters: broken images 0, text heavier than 500 0, sideways scroll 0, logo faults 0. Applications page screenshot at 1200 px looked at.

Found in the approved `LOGO_CHAPTER.html` (not edited, needs Brad's yes): its correct examples render part-pixel heights (for example 198 x 48.08) because `.stage img` sets `height:auto`, which `HTML_EMAIL_STANDARD.md` rule 4 warns against. Fix: drop `height:auto` there. It also has no link back to the kit. The other faults the checker lists there are the deliberate "do not" examples.

Not checked: real phone, Safari, Firefox, print, email apps, screen reader, a person reading it. Proposals inside the kit are listed in `KIT/README.md`.

## Approval gate

Brad reviews the kit. No change to the website, the form or any pointer file.

## Brad's Stage 4 feedback (28 October 2026)

- Logo chapter fix: Brad said "yes fix it." Done in `LOGO_CHAPTER.html`: removed `height:auto`, the parts lockup drops to 264 x 64 below 600 px, links back to the kit added. Rerun of `TESTS/kit_check.html`: the only faults left on that page are the deliberate "do not" examples.
- Kit not approved. Brad's words: "a good start - but its a bit airy fairy - some rules and nice ideas but very little tangible real examples of the rules being executed. Sort that out."
- Asked for: a rule that a sentence never starts at the end of a line and runs onto the next, with number and unit kept together; do and do not grouped apart; PowerPoint template, email signature, icons, images, movement elements; a real document example with the mark oversized and faded behind the page; colours shown in real use; an example of every common media type; an animated mark GIF for Gmail and social. Images plan: ChatGPT for photos and illustrations, an open-source icon set, the logo always from master files.
- The faded background mark conflicts with logo rules 5 and 7. Brad asked for it, so the next session writes it as a separate device with its own proposed rule for his approval.
- Next: Stage 5, `00_Governance/Sessions/Prompts/2026-10-28-308-9d2c_BRAND_KIT_V2.md`. It replaces `2026-10-28-308-9d2c_BRAND_KIT_REVIEW.md`, which is kept.

## Stage 5 Part A built (S309, 28 October 2026)

Status: REVIEW, not approved. Detail: `00_Governance/Sessions/Checkpoints/2026-10-28-309-9d2c_PART_A_BUILT.md`.
- Sentence wrap rule, tool and checker built. The checker found 222 faults in the kit before the fix and 0 after (66 runs). A deliberately bad page proves the checker still catches all three kinds.
- Three faults in my own tool were caught by its checks and fixed before close: a second run joined extra words; a joined heading made the logo chapter scroll sideways on a phone; "6." in a heading was treated as a sentence.
- Background mark written as a separate device (LOGO_RULES.md section 11), proposal only.
- 14 example pages built. PowerPoint file not built (install needs Brad's yes). Ten pages not yet looked at by eye.
- Contact details in the signature draft are unconfirmed; other examples use template fields.

## Stage 5 Part A finished (S310, 28 October 2026)

Status: REVIEW, not approved. Detail: `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/README.md`, section "Stage 5 Part A finish".
- Brad said yes to installing pptxgenjs in the scratchpad only. PowerPoint template built with nine layouts, validated, and checked slide by slide in PowerPoint for Mac.
- The ten pages not yet seen were looked at at 375 and 1200 px. Six faults found and fixed, including a contrast failure (4.12 to 1) on the kōwhai card and wrong Back and Next links on six pages.
- Brad's order (28 October 2026): Part A finish, then Part B design, then one impeccable critique over everything, then Brad reviews. The critique no longer runs before Part B.

## Word templates built (S311, 28 October 2026)

Status: REVIEW, not approved. Detail: `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/README.md`, section "Word templates".
- Three Word templates (letter, setup plan, cheat sheet) built by `LOGO_BRAND_KIT/TEMPLATES/build_word.js`, validated, and checked page by page in Word for Mac. Seven faults found on first look and fixed.
- Kit check: the three example pages "fails 0" at 375 and 1200 px; only the logo chapter's deliberate bad examples are flagged, as before. Wrap check: "TOTAL fails 0", bad page still caught (66 fails).
- Judgement call recorded: the setup plan keeps its lockup on the cover and end page only, as its "Copy this" list says, not in a header on every page.
- Part B (icons, movement, animated mark, image plan) not started. Moved to the next session at about 200,000 tokens.

## Icons built, Part B1 (S312, 28 October 2026)

Status: REVIEW, not approved. Detail: `01_Brand_System/Current/LOGO_BRAND_KIT/ICONS/ICON_REGISTER.md` and `KIT/README.md`, section "Icons, Part B1".
- Brad said yes in chat to downloading 24 Lucide icons and the licence from unpkg.com. Licence read and quoted with its date.
- 24 icons, a register, a sprite file, a build script and an Icons chapter page built and added to the kit navigation and the kit check.
- Close-out was cut short by a usage limit in S312 and finished in a follow-on session the same day.
- Not checked: real phone, Safari, Firefox, print, Office apps with the SVGs, email apps, screen reader, a person reading it.

## Animated mark options built, Part B4 (S314, 29 October 2026)

Status: REVIEW, not approved. Detail: `01_Brand_System/Current/LOGO_BRAND_KIT/MOTION/README.md`.
- Three options (Sweep, Pulse, Burst) as signature GIFs, preview GIFs and social MP4s. Only ray opacity moves; first and last GIF frames equal the master pixel for pixel. Recommendation: Sweep.
- Fault found and fixed: the S313 waiting state dimmed the centre ring. The motion check now catches it.
- The signature draft still uses the old draft GIF; swap after Brad picks. Gmail hosting waits for Brad.
- Not checked: Gmail, Outlook, Apple Mail, phones, Safari, Firefox, real social posting.

## Image plan written, Part B2 (S315, 29 October 2026)

Status: REVIEW, not approved. Files: `01_Brand_System/Current/LOGO_BRAND_KIT/IMAGES/`.
- One-page style guide, four ChatGPT prompts, a register with a 10-point brand check, an inbox folder, and an OpenAI terms record (dated quotes).
- Picture rule proposed: places and things only, no people for now. Brad decides at review.
- Not checked: no prompt run in ChatGPT yet, NZ copyright law on AI pictures, which ChatGPT plan Brad uses.
