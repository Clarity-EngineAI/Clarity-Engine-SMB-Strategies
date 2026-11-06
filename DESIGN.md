---
name: Clarity Engine website
description: Warm light on a clean white page. Sea-teal ink, one deep gold button, large confident type.
colors:
  white: "#FFFFFF"
  rule: "#D0D9DD"
  tidal-ink: "#051C1F"
  slate: "#445D60"
  kowhai-gold: "#FCBB20"
  kowhai-pressed: "#E5A700"
  tide: "#005860"
  deep-red: "#8D1B19"
  leaf: "#276438"
typography:
  display:
    fontFamily: "PP Object Sans, Helvetica Neue, Arial, sans-serif"
    fontSize: "5.5rem"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "-0.025em"
  headline:
    fontFamily: "PP Object Sans, Helvetica Neue, Arial, sans-serif"
    fontSize: "3.5rem"
    fontWeight: 700
    lineHeight: 1.06
    letterSpacing: "-0.025em"
  statement:
    fontFamily: "PP Object Sans, Helvetica Neue, Arial, sans-serif"
    fontSize: "2rem"
    fontWeight: 700
    lineHeight: 1.2
  title:
    fontFamily: "PP Neue Montreal, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.375rem"
    fontWeight: 500
    lineHeight: 1.3
  lead:
    fontFamily: "PP Neue Montreal, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.3125rem"
    fontWeight: 400
    lineHeight: 1.5
  body:
    fontFamily: "PP Neue Montreal, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: "PP Neue Montreal, Helvetica Neue, Arial, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 500
    lineHeight: 1.4
rounded:
  sharp: "2px"
  paper: "3px"
  panel: "6px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "48px"
  section: "144px"
components:
  button-primary:
    backgroundColor: "{colors.kowhai-gold}"
    textColor: "{colors.tidal-ink}"
    rounded: "{rounded.sharp}"
    padding: "0 24px"
    height: "52px"
  button-primary-hover:
    backgroundColor: "{colors.kowhai-pressed}"
  button-header:
    backgroundColor: "{colors.white}"
    textColor: "{colors.tidal-ink}"
    rounded: "{rounded.sharp}"
    height: "44px"
  link:
    textColor: "{colors.tide}"
---

# Design System: Clarity Engine website

Status: Review. Drafted 6 November 2026 from the brand kit and the v12 mockup. Updated 6 November 2026, 9:10 PM, with Brad's answers (see Open for Brad). It restates recorded decisions and adds none. Brad has not approved this file as a master standard. Never pick colours, fonts or logos beyond what is written here.

Source of truth: [CURRENT_DESIGN_GUIDE.md](01_Brand_System/CURRENT_DESIGN_GUIDE.md), the kit in `01_Brand_System/Current/` (D-ONEBRAND-325-9d2c). If this file disagrees with the kit, the kit wins. Retired and never to be built from: style guide v1.0 (Satoshi, Instrument Sans, #ffd64e yellow), the `Website_v8_1_TypeUI_Working_Copy` colours, fonts and logo, and `Brand_Kit_v3/assets/Wrong brand logo`. Product facts and voice are in [PRODUCT.md](PRODUCT.md).

Heading font, settled 6 November 2026: PP Object Sans Bold for all website headings (D-HEADFONT-OBJECT-20261106, [FONT_DECISION.md](01_Brand_System/Current/FONT_DECISION.md)). It replaces PP Neue Montreal Medium (4 November) and the PP Frama the v12 mockup used before.

## Overview

**Creative North Star: "Plain Paper, Real Work"** (chosen by Brad in chat, 6 November 2026). The page is built from things a business owner already knows: documents on paper, real trade jobs, and a person to talk to. Every section should feel like a useful sheet laid on the desk, not a sales screen. The colour idea line stays the kit's "Warm light on a clean white page" ([values.md](01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/values.md)).

A clean white page with large, confident type and a lot of room. Sea-teal ink does the quiet work. One deep gold button per view is the only warm moment. The feel is calm, practical and adult, like a capable friend who knows the tools, never hype. The ownable part is the white page and sea-teal ink around the gold, not the gold alone.

**Key Characteristics:**
- White page, no pale tints, no gradients, no glass.
- Very large headlines that scale smoothly from phone to desktop.
- Square-cornered buttons and a 4 px Tide rule where a section changes.
- Gold is rare and always paired with dark ink.
- Pictures are Brad's own.

## Colors

A sea-teal and white palette with a single deep gold accent. Direction A, Kōwhai, is Approved and current (D-COLOURREC-338-5e1b). Nine colours.

### Primary
- **Tidal Ink** (#051C1F): text, headings and dark bands. A deep sea-green black, never neutral black.
- **Tide** (#005860): links, secondary actions, the focus ring, and whole sections with white text.

### Secondary
- **Kōwhai Gold** (#FCBB20): buttons only, one per view. Not a band, panel, heading or text.
- **Kōwhai Pressed** (#E5A700): primary button hover and pressed.

### Neutral
- **White** (#FFFFFF): the page, cards, inputs.
- **Slate** (#445D60): supporting text, text-box borders, disabled text.
- **Rule** (#D0D9DD): lines and dividers only.

### Status
- **Deep Red** (#8D1B19): Problem. Red words, a 2 px red border and the word "Problem".
- **Leaf** (#276438): Done. Green words and the word "Done".

### Named Rules
**The One Gold Rule.** One Kōwhai button per view. Never two. No Kōwhai bands, panels, text or thin lines. Gold on white is 1.7 to 1, so it always carries Tidal ink.
**The No Pale Tints Rule.** The web page has no pale fills. Hover and selected row use a Tide line (a 4 px bar on the left), not a fill. A quiet notice is white with a Rule border, a 4 px Tide left bar and a written label. Disabled is a dashed Slate border with Slate text. A panel that must stand out is a whole Tide section or a Tidal ink band.
**The Four Colour Rule.** At most four colours on a screen: White, Tidal ink, Tide and Kōwhai. Slate and Rule are ink shades. Status colours appear only inside their chips, always with their word.
**The Proportion Rule.** By area: White 78%, Tidal ink 12%, Kōwhai 7%, Tide and states 3%. Whole Tide sections may need a higher Tide share; the number is not set (open for Brad).

Retired in every role: Chalk #F8FAFD, Mist #EBF1F4, Foam #D7F4F3, and from v1.0 the yellow #ffd64e, charcoal #1c1b1f, warm white #f9f6f0, pale purple #cec8f4.

Exception (documents only): lilac #cec8f4, mint #c5e5cb, yellow #ffd64e and pale grey #ebe9ef are approved for guides, checklists, setup plans and documents, plus one website mockup test (D-GUIDESTYLE-20261104). Do not spread them across the site.

## Typography

**Display and Heading Font:** PP Object Sans Bold (700), with Helvetica Neue and Arial as the hidden fallback.
**Body Font:** PP Neue Montreal Regular (400).
**Label Font:** PP Neue Montreal Medium (500). Italic (400) for titles and terms.

**Character:** Wide, round and solid headings that read like good signage, over a calm, plain reading face. Display type is slightly tight (about -0.025 em) and very large; reading text is generous and easy. Large paragraphs stay in the reading font.

The fonts are locked (D-FONTS-LOCKED-304-9d2c, D-HEADFONT-OBJECT-20261106) and bought; the licence terms are still to be checked before anything goes live. Files load from `01_Brand_System/Current/fonts/web/`, which is kept out of git. Do not substitute other fonts. Do not use the Arial fallback for design. Only Brad changes fonts, by a new recorded decision.

### Hierarchy
Sizes shown at 1440 px / 375 px and scaled with CSS `clamp()`.
- **Display** (Object Sans 700, 88 / 44 px, line 1.0): the first-screen headline only. Up to 14 words.
- **Headline** (Object Sans 700, 56 / 34 px, line 1.06): section headings.
- **Statement** (Object Sans 700, 32 / 24 px, line 1.2): big single lines in bands. A large paragraph at this size uses the reading font.
- **Title** (500, 22 / 20 px, line 1.3): sub-headings.
- **Lead** (400, 21 / 18 px, line 1.5): the opening paragraph of a section.
- **Body** (400, 18 / 17 px, line 1.55): reading text, 60 to 70 characters per line.
- **Label** (500, 15 px, line 1.4): buttons, labels, small text.

### Named Rules
**The Headline Budget Rule.** Headline up to 14 words, one paragraph up to 40 words, one action per section.
**The More Space Above Rule.** More space above a heading than below it.

## Layout

A 12-column grid, content maximum 1320 px, gutter 24 px. Side margin is 20 px at 375, 40 px at 768 and 60 px from 1200. Phones use 4 columns and everything stacks in reading order, text first. Check every page at 375, 768 and 1440 px.

Spacing scale: 4, 8, 12, 16, 24, 32, 48, 64, 96, 144 px. Section padding is 144 px top and bottom at 1440 and 64 px at 375. A 4 px full-width Tide rule marks where a section changes.

Five section layouts only; every section uses one:
1. **Split.** Text in 6 columns, proof in 6.
2. **Statement band.** Full-width Tide or Tidal ink band. Big heading in 8 columns; a short paragraph and one action in 4.
3. **Ruled list.** Heading and one paragraph in 4 columns on the left; ruled rows in 8 on the right.
4. **Switch panel.** Heading above, a two-way or step switch, then one panel that changes.
5. **Picture.** One wide photo with a short caption line.

The five stages must never appear as a numbered 1-2-3-4-5 strip (strategy v2, section 3). Numbered steps are only for things really done in order, three to six of them.

## Elevation & Depth

Flat by default. Depth comes from white against Tidal ink or Tide bands, Rule lines and the Tide section rule, not from shadows. The one exception in the mockup is a soft drop shadow under a "paper" sample document placed on a dark panel (`0 18px 40px -24px rgba(0,0,0,0.6)`), which makes the sample read as a real sheet. No other shadows, blurs or glass.

## Shapes

Square and restrained. Buttons have a 2 px corner and a 2 px Tidal ink border. Sample paper has a 3 px corner. The large dark proof panel has a 6 px corner. Photographs have a 3 px corner. Status chips have a 2 px corner. No pills, no large rounded cards, no decorative icons.

## Components

### Buttons
- **Shape:** 2 px corners, 2 px border, 52 px minimum height, 24 px side padding, label text (15 px, Medium).
- **Primary:** Kōwhai Gold fill, Tidal ink text, with a small arrow that moves 3 px on hover. Only one per view.
- **Hover:** Kōwhai Pressed. Colour changes only, 150 to 160 ms.
- **Header button:** outlined (transparent, Tidal ink border, 44 px) while the first-screen gold button is on screen. It turns gold once that button has scrolled out of view, so there is never a second gold button.
- **Secondary:** Tide or outlined.

### Links
Tide. Focus ring on every interactive element: 3 px Tide outline with a 3 px offset (white on dark bands).

### Ruled rows and lists
Hairline Rule dividers, a short title, one line of description. No card boxes.

### Status chips
2 px corner, the status word always shown with the colour, as in Problem and Done. The AI-fit rating chips on the builder walkthrough follow the same rule: white, a 2 px border and text in one colour (Good fit Leaf, Fit with checks Tide, Keep it human Tidal ink, Use your software Slate), plus a small shape so colour never carries the meaning alone.

### Large figures and pull quotes
One to three large figures per view, each true and checkable with its words beside it. A pull quote is only a line repeated from the same page, or a real person's words with permission and name. Never invented.

### Switch panel
A two-way switch in a 2 px bordered group on the dark panel, one panel changes below it. Used for the two emails and the builder walkthrough.

### Logo
Black mark on white; white mark on Tidal ink or Tide. Never on a Kōwhai ground. Rules: [LOGO_RULES.md](01_Brand_System/Current/LOGO_BRAND_KIT/LOGO_RULES.md). Masters: [MASTER_FILES](01_Brand_System/Current/LOGO_BRAND_KIT/MASTER_FILES/README.md). The animated mark is Sweep (D-ANIMMARK-325-9d2c).

### Motion
Gentle only. Blocks fade and rise 16 px over 400 ms, once. Hover and focus change colour only. A waiting state appears only for waits over 1 second. Honour `prefers-reduced-motion`, and pages must work fully without script. Rules: [MOVEMENT_RULES.md](01_Brand_System/Current/LOGO_BRAND_KIT/MOVEMENT_RULES.md) (Review, not approved).

### Pictures
Brad's own photographs. Rules: `01_Brand_System/Current/LOGO_BRAND_KIT/IMAGES/IMAGE_STYLE_GUIDE.md`. Until a picture is approved, leave an empty frame.

## Do's and Don'ts

### Do:
- **Do** use one idea and one action per section, and one of the five layouts.
- **Do** keep text dark on a white or light ground, and pair every status colour with its word.
- **Do** keep generous white space and let large type do the work.
- **Do** use the 4 px Tide rule at section changes.
- **Do** check at 375, 768 and 1440 px, with keyboard focus visible and reduced motion honoured.
- **Do** take structure from reference sites (white page, one strong colour, big headline, square buttons) and never their words, names or colours.

### Don't:
- **Don't** use pale tints, gradients, glass effects, glowing orbs, decorative icons or card grids.
- **Don't** put two gold buttons in a view, or use gold as a band, panel, heading, text or thin line.
- **Don't** use the retired colours, Satoshi, Instrument Sans, or the Arial fallback in documents.
- **Don't** let colour alone carry meaning.
- **Don't** show the five stages as a numbered strip.
- **Don't** make a trades-brand look with large gold areas or stripes.
- **Don't** use stock photos of people pointing at screens.
- **Don't** put the logo on a Kōwhai ground.
- **Don't** build from the retired v1.0 guide or the old kit's colour tokens.

## Open for Brad

Brad's answers, 6 November 2026, 9:10 PM, in chat:
- This file and PRODUCT.md: "adhere to them but also be innovative and suggest any ideas that will improve it." Work to both files; suggestions go to Brad, not into the files. Status stays Review because Brad has not said "approved".
- Heading font: "show me both in the v12 page and also add a new font to compare." After comparing seven fonts (`Website_Mockup_v12/heading-fonts.html`), Brad chose PP Object Sans Bold for all website headings (10:10 PM). The page switches used for comparing were removed.
- North Star name: after Claude's feedback and options, Brad chose "Plain Paper, Real Work" (9:55 PM).
- COPY_CHANGES items 25 and 26: Brad kept both.

Still open:
1. Approve this file as a standard.
2. Decided 6 November 2026, 10:10 PM: website headings PP Object Sans Bold (D-HEADFONT-OBJECT-20261106). History: 9:55 PM: Brad said "all three look the same"; the Mac had dropped the font setting when opening the tabs, so all three showed Frama. Tabs corrected; still open. 10:05 PM, Brad on Neue Montreal Medium: "a little 'fancy' and not as relatable as another font might provide. for docs this font works well". Not a recorded font decision yet. Four friendlier Pangram fonts added to a one-page comparison, `01_Brand_System/Website_Mockup_v12/heading-fonts.html` (Object Sans, Pangram Sans, Pangram Sans Rounded, Pier Sans; none are brand fonts, web licence not checked).
3. The Tide share for whole Tide sections.
4. Decided 6 November 2026: North Star "Plain Paper, Real Work" (Brad, chat).
5. Older documents and kit pages still use the old style: [CONSUMERS.md](01_Brand_System/Current/CONSUMERS.md).
6. Fixed 6 November 2026, 9:40 PM: the builder walkthrough's rating chips now follow the status chip rule (white, 2 px coloured border, the word), not the document colours.
