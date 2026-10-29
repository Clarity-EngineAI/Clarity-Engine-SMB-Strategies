# Palette redo list: Kōwhai, pictures matched

Task CE-S338-PALETTETEST-20261029-5e1b, follow-on. 29 October 2026. Claude (Opus 5.5). Status: Approved as the plan. Nothing was recoloured.

**Decision D-REDOLIST-338-5e1b, 29 October 2026:** Brad approved in chat: "Approved: the redo list, with no pale tints anywhere (website, documents, email)." This permits step 1 to start. Each step still ends with Brad's review before the next one; the colour record is not locked until step 6.

**Done:** the list of everything that needs recolouring for option 1, in order, one step per session. Approved.
**Next:** step 1, the colour record, in a new session.
**Decision needed:** None.

## The rule every step applies

From D-HOMEPLAN-335-9d2c and D-PALETTE-338-5e1b:
- White page. No pale tints: Chalk #F8FAFD, Mist #EBF1F4 and Foam #D7F4F3 come out.
- Kōwhai gold #FCBB20 for buttons only, one per view.
- Tidal ink #051C1F for text and dark bands. Tide #005860 for links and whole sections. Slate #445D60 for supporting text. Rule #D0D9DD for lines.
- Photos matched to ink, Tide, Slate and gold. No purple.

Recommendation: apply "no pale tints" everywhere. Why: one rule is easier to keep, and the pale blue is what Brad named. Downside: documents lose their quiet panel fills, so panels use a Rule line or a Tide band instead.

## The steps

### Step 1. Rewrite the colour record

- Files: `01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/values.md`, `DIRECTION_A/kit.html`, `Current/LOGO_BRAND_KIT/KIT/03-colour.html`, `KIT/kit.css`, and the grounds list in `LOGO_BRAND_KIT/LOGO_RULES.md` (lines 62 to 64).
- Why first: every other step copies these colours. The manifest still says "Kit colour rules not yet rewritten" (D-HOMEPLAN-335-9d2c entry).
- What changes: Chalk, Mist and Foam lose their roles. The web page becomes White. Gold is buttons only.
- Check: search the five files for the three tint codes; only a "retired" note may remain. Re-run the contrast script `COLOUR_IDENTITY/TESTS/run_tests.py`.
- Gate: this changes the master standard, so Brad approves the rewritten record before step 2.
- Model: Claude Sonnet 5.5, medium.

### Step 2. Kit makers, email and the discovery form

- Files that still use a tint today: `LOGO_BRAND_KIT/TEMPLATES/build_word.js`, `TEMPLATES/build_slides.js`, `ICONS/build_icons.py`, `KIT/examples/email/newsletter.html` (7 uses), `KIT/examples/signature-preview.html`, `EMAIL_SIGNATURE/signature.html`, and the discovery form `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/style.css` (1 use).
- Then rebuild the Word and slide templates in `TEMPLATES/` (letter, setup plan, cheat sheet, slides) from the makers.
- Check: tint search returns nothing in these files. Open each rebuilt template and look at one page of each. Fonts are the kit fonts, not Arial.
- Model: Claude Sonnet 5.5, medium.

### Step 3. Website pictures

- Photos in `Website_v8_1_TypeUI_Working_Copy/assets/`: `people-together.webp`, `people-together-830.webp`, `people-checking.webp`, `business-work.webp`, `team-learning.webp`. Keep Brad's photos; recolour them into real files instead of the on-screen filter used in the test.
- Icon: `assets/icon-sun.svg` still holds old charcoal #1c1b1f. It is used once, in `index.html`. Recolour it to Tidal ink.
- Ten old-colour drawings are used nowhere (`icon-discover`, `icon-create`, `icon-test`, `icon-launch`, `hero-collage`, `hero-collage-mobile`, `discover-work`, `create-brief`, `test-together`, `launch-pack`, all `.svg`). Recommendation: leave the files, list them as retired. Deleting needs separate approval.
- Make the new pictures in a review folder first. They go onto the site with step 5.
- The six new industry pictures (CE-IMAGE-PROMPTS-20261029-c6d4) should use the same colours when they are made.
- Check: put old and new side by side; no purple left; the page needs no colour filter.
- Model: Claude Sonnet 5.5, medium.

### Step 4. Cheat sheet PDFs

- Files: the five PDFs in `Website_v8_1_TypeUI_Working_Copy/downloads/` (ChatGPT, Claude, Copilot, Gemini, Grok), dated 12 October 2026.
- Found: they come from the old kit's maker, `01_Brand_System/Brand_Kit_v3/source/build_assets.py`, which uses retired colours (lime #dfff62, blue #3448ee, coral #ff947c, charcoal #17191b). So this is a rebuild, not a colour swap.
- Recommendation: build them from the kit's cheat sheet template (`TEMPLATES/clarity-engine-cheat-sheet.docx`, rebuilt in step 2), same words.
- Check: turn each page into a picture and look; the PDF fonts list shows kit fonts; no retired colour codes.
- Model: Claude Sonnet 5.5, medium.

### Step 5. Website colours

- Files: `Website_v8_1_TypeUI_Working_Copy/style.css`, `home.css`, `services.css`, `experience.css`. Today they use the tint names 70 times (`--paper`, `--sand`, `--foam`, `--blue`, `--coral`: style.css 27, home.css 10, services.css 13, experience.css 20).
- Most of the change is the colour list on line 7 of `style.css`; the rest are pale panels that become White with a Rule line, or a Tide section.
- Also swap in the step 3 pictures.
- Gate: Brad approved the website strategy on 29 October 2026 (D-WEBSTRATEGY-20261029-4200). It permits page changes one at a time, in its R13 order, each shown to Brad first. The colour list in `style.css` changes every page at once, so it is shown to Brad as its own change. Recommendation: do it just before the home page build, so the home page is built on the right colours.
- Check: tint search returns nothing; contrast script passes; screenshots at laptop and phone width of the home page and one each of a setup, guide, blog and contact page; no sideways scroll at 390 px.
- Model: Claude Sonnet 5.5, medium.

### Step 6. Final check and sign-off

- Re-run every search and the contrast check across all the above. Codex checks the finished steps independently. Brad signs off; the colour record is then locked as a versioned standard.
- Check: one table of what was searched and what came back, kept in this folder.
- Model: Claude Sonnet 5.5, medium; Codex for the independent check.

## What does not need recolouring

- User guides (`11_Training_and_Adoption/User_Guide/`, 11 files): no colour codes or colour names. Searched 29 October 2026.
- Live document templates in `09_Document_Templates/` and `11_Training_and_Adoption/`: none use retired colours or tints. Only old evidence copies do; they stay as history.
- The logo: Kōwhai stays, so the logo files are unchanged.
- `Website_v8_2_First_Screen_Copy/`: history only since S337. Not recoloured.

## Size

Six sessions, at the top of the 4 to 6 estimate. Step 4 is bigger than expected because the PDFs need a new maker.

## Not checked

- Print, email in dark mode, projectors.
- Every website page under the new colours (step 5 checks a sample).
- How the matched photos look as real files (step 3 finds out).
- Nothing was shown to a reader.
