---
name: Clarity Engine website
description: Plain paper on a white page. Ink text, lilac and mint label bands, one deep gold button, large confident type.
colors:
  white: "#FFFFFF"
  rule: "#D0D9DD"
  tidal-ink: "#051C1F"
  slate: "#445D60"
  kowhai-gold: "#FCBB20"
  kowhai-pressed: "#E5A700"
  tide: "#005860"
  lilac: "#cec8f4"
  mint: "#c5e5cb"
  yellow: "#ffd64e"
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
  label-band:
    fontFamily: "PP Neue Montreal, Helvetica Neue, Arial, sans-serif"
    fontSize: "0.78rem"
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: "0.07em"
    textTransform: "uppercase"
rounded:
  square: "0"
  chip: "2px"
  frame: "3px"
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
    rounded: "{rounded.square}"
    padding: "0 24px"
    height: "52px"
  button-primary-hover:
    backgroundColor: "{colors.kowhai-pressed}"
  button-header:
    backgroundColor: "transparent"
    textColor: "{colors.tidal-ink}"
    rounded: "{rounded.square}"
    height: "44px"
  label-stage:
    backgroundColor: "{colors.lilac}"
    textColor: "{colors.tidal-ink}"
  label-time:
    backgroundColor: "{colors.mint}"
    textColor: "{colors.tidal-ink}"
  link:
    textColor: "{colors.tide}"
---

# Design System: Clarity Engine website

Status: Review. Drafted 6 November 2026 from the brand kit and the v12 mockup. Rewritten 9 November 2026, 7:30 PM NZDT (CE-BRANDKIT-V13-20261109) to describe the v13 home page, which Brad kept for the website (D-WEBV13-LOOK-20261109). It restates recorded decisions and adds none. Brad has not approved this file as a master standard. Never pick colours, fonts or logos beyond what is written here.

Source of truth: [CURRENT_DESIGN_GUIDE.md](01_Brand_System/CURRENT_DESIGN_GUIDE.md), the kit in `01_Brand_System/Current/` (D-ONEBRAND-325-9d2c). The website follows the [guide and document style](01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md) as shown in the [v13 home page](01_Brand_System/Website_Mockup_v13_Document_Style/index.html) and its [`site.css`](01_Brand_System/Website_Mockup_v13_Document_Style/site.css). Website colour roles: [values.md, website section](01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/values.md#website-from-9-november-2026). If this file disagrees with those, they win. Retired and never to be built from: style guide v1.0 (Satoshi, Instrument Sans), the `Website_v8_1_TypeUI_Working_Copy` colours, fonts and logo, `_Archive/Brand_Rules/Brand_Kit_v3/assets/Wrong brand logo`, and v12's Tide bands (kept as history below). Product facts and voice are in [PRODUCT.md](PRODUCT.md).

Heading font, settled 6 November 2026: PP Object Sans Bold for all website headings (D-HEADFONT-OBJECT-20261106, [FONT_DECISION.md](01_Brand_System/Current/FONT_DECISION.md)). Documents keep their own heading font.

## Overview

**Creative North Star: "Plain Paper, Real Work"** (chosen by Brad in chat, 6 November 2026). The page is built from things a business owner already knows: documents on paper, real trade jobs, and people to talk to. Every section should feel like a useful sheet laid on the desk, not a sales screen. Since 9 November 2026 the website looks like Clarity Engine's own documents: white paper, ink text, light label bands.

A clean white page with large, confident type and a lot of room. Sections turn on a quiet hairline. Lilac and mint appear only as small label bands, each with one meaning. One deep gold button per view is the only warm moment. The feel is calm, practical and adult, like a capable team who know the tools, never hype.

**Key Characteristics:**
- White sections all the way down. The only dark band is the footer.
- Very large headlines that scale smoothly from phone to desktop.
- Square corners, no shadows, no gradients, no glass.
- Lilac names a stage, mint labels a step in time. Fill the label band only.
- Gold is rare and always paired with dark ink.
- No lines under headings and no decorative underlines.
- Pictures are Brad's own.

## Colors

The document style on a white page, with a single deep gold accent. Direction A, Kōwhai, stays the colour set (D-COLOURREC-338-5e1b); the document colours lilac, mint and yellow are added for the website (D-DOCSTYLE-MASTER-20261107, D-WEBV13-LOOK-20261109).

### Primary
- **Tidal Ink** (#051C1F): all text and headings, the 2 px rule above and below lists, the selected switch tab, the focus ring, and the footer band.
- **White** (#FFFFFF): every section and the inside of the sample email.

### Label bands
- **Lilac** (#cec8f4): the name of a stage of the service. Never numbered.
- **Mint** (#c5e5cb): a step in time ("Free chat", "Week one").
- **Yellow** (#ffd64e): text selection only. Not a heading line.

### Accent
- **Kōwhai Gold** (#FCBB20): buttons only, one per view. Not a band, panel, heading or text.
- **Kōwhai Pressed** (#E5A700): primary button hover.
- **Tide** (#005860): link text, with a plain underline, and the "Fit with checks" chip. Nothing else.

### Neutral
- **Slate** (#445D60): supporting text and notes, the "Use your software" chip.
- **Rule** (#D0D9DD): 1 px lines where sections turn, under the header, between rows and around the sample email.

### Status
- **Deep Red** (#8D1B19): Problem. Red words, a 2 px red border and the word "Problem". Not on the home page.
- **Leaf** (#276438): Done, and the "Good fit" chip, always with its word.

### Named Rules
**The One Gold Rule.** One Kōwhai button per view. Never two. No Kōwhai bands, panels, text or thin lines. Gold on white is 1.7 to 1, so it always carries Tidal ink.
**The One Meaning Rule.** Each fill keeps one meaning across the site. Lilac is a stage, mint is a step in time, yellow is selection. Never mint for a stage or lilac for a time.
**The Label Band Rule.** Fill only the label band, in small capitals with dark text. The content beside or under it stays on white. Never white text on lilac, mint or yellow.
**The No Decoration Rule.** No line under a heading, no highlighter bar, no self-underlining words, no growing underline on hover (Brad, 9 November 2026: "AI slop"). Links keep a plain 1 px underline that thickens to 2 px on hover. Documents keep their yellow topic line; the website does not.

The enquiry animation (placeholder) keeps its own colours as Brad accepted it: lilac, mint and yellow number tiles, a yellow "Human in the loop" bar and a mint "Time available" tag. It does not set the rule for the page.

Retired in every role: Chalk #F8FAFD, Mist #EBF1F4, Foam #D7F4F3, and from v1.0 the charcoal #1c1b1f and warm white #f9f6f0.

## Typography

**Display and Heading Font:** PP Object Sans Bold (700), with Helvetica Neue and Arial as the hidden fallback.
**Body Font:** PP Neue Montreal Regular (400).
**Label Font:** PP Neue Montreal Medium (500). Italic (400) for titles and terms.

**Character:** Wide, round and solid headings that read like good signage, over a calm, plain reading face. Display type is slightly tight (about -0.025 em) and very large; reading text is generous and easy. Large paragraphs stay in the reading font.

The fonts are locked (D-FONTS-LOCKED-304-9d2c, D-HEADFONT-OBJECT-20261106) and bought; the licence terms are still to be checked before anything goes live. Files load from `01_Brand_System/Current/fonts/web/`, which is kept out of git. Do not substitute other fonts. Do not use the Arial fallback for design. Only Brad changes fonts, by a new recorded decision.

### Hierarchy
Sizes shown at 1440 px / 375 px and scaled with CSS `clamp()`.
- **Display** (Object Sans 700, 88 / 44 px, line 1.0): the first-screen headline only. Up to 14 words. Header 1's longer headline uses 64 / 36 px, line 1.04.
- **Headline** (Object Sans 700, 56 / 34 px, line 1.06): section headings.
- **Statement** (Object Sans 700, 32 / 24 px, line 1.2): big single lines and fragments. A large paragraph at this size uses the reading font.
- **Stage line** (Object Sans 700, 24 / 20 px, line 1.25): the line beside each stage band in "First safe. Then useful." (10 November 2026, audit finding 2).
- **Title** (500, 22 / 20 px, line 1.3): sub-headings and questions.
- **Lead** (400, 21 / 18 px, line 1.5): the opening paragraph of a section, and the side text in a statement band.
- **Body** (400, 18 / 17 px, line 1.55): reading text, 60 to 70 characters per line.
- **Label** (500, 15 px, line 1.4): buttons, links, small text.
- **Label band** (500, 12.5 px, capitals, 0.07 em spacing, line 1.3): lilac and mint bands.

### Named Rules
**The Headline Budget Rule.** Headline up to 14 words, one paragraph up to 40 words, one action per section.
**The More Space Above Rule.** More space above a heading than below it.

## Layout

A 12-column grid, content maximum 1320 px, gutter 24 px. Side margin is 20 px at 375, about 32 px at 768 and 60 px from about 1430. Phones stack everything in reading order, text first. Check every page at 375, 768 and 1440 px.

Spacing scale: 4, 8, 12, 16, 24, 32, 48, 64, 96, 144 px. Section padding is 144 px top and bottom at 1440 and 64 px at 375. A 1 px Rule line marks where a section turns. The header is white with a 1 px Rule line under it and stays at the top.

Five section layouts only; every section uses one:
1. **Split.** Text in 6 columns, proof in 6. The proof is an open column with a 2 px ink rule on top, so the sample email is the only box.
2. **Statement band.** A white section with a Rule line on top. Big heading in 8 columns; a short paragraph or ruled fragments and one action in 4.
3. **Ruled list.** Heading and one paragraph in 4 columns on the left (sticky on desktop); rows in 7 on the right between 2 px ink rules, with 1 px Rule lines between rows. Stages carry a lilac band, timeline rows a mint band.
4. **Switch panel.** Heading above, a two-way switch, then one panel that changes. The builder walkthrough is a Ruled list with the switch in its left column: the steps stay put and only what happens at each step changes, so the two views line up row for row.
5. **Picture.** One wide picture with four short points under a 2 px ink rule. The enquiry animation fills the picture slot until a picture is approved.

The five stages must never appear as a numbered 1-2-3-4-5 strip (strategy v2, section 3; PRODUCT.md rule 11). Numbered steps are only for things really done in order, three to six of them.

## Elevation & Depth

Flat. Depth comes from rules: a 2 px ink rule to open a list or column, 1 px Rule lines between rows and sections, and the ink footer. No shadows, blurs or glass anywhere.

## Shapes

Square. Buttons, switches, the sample email and photographs have square corners. Status chips have a 2 px corner. An empty picture frame has a 3 px corner. No pills, no rounded cards, no decorative icons.

## Components

### Buttons
- **Shape:** square, 2 px border, 52 px minimum height, 24 px side padding, label text (15 px, Medium).
- **Primary:** Kōwhai Gold fill, Tidal ink text, with a small arrow that moves 3 px on hover. Only one per view.
- **Hover:** Kōwhai Pressed. Colour changes only, 160 ms.
- **Header button:** outlined in ink (44 px) while the first-screen gold button or the animation is on screen; fills ink on hover. It turns gold once that button has scrolled out of view, so there is never a second gold button.

### Links
Tide text, Medium, with a plain 1 px underline that thickens to 2 px on hover. Menu and footer links underline on hover only. Focus ring on every interactive element: 3 px Tidal ink outline with a 3 px offset (white in the footer). Text selection is yellow with ink text.

### Label bands
A light fill behind a short label in small capitals, dark text. Lilac for a stage name, mint for a step in time. Only the band is filled.

### Ruled rows and lists
Hairline Rule dividers between 2 px ink rules, a short title, one line of description. No card boxes.

### Status chips
2 px corner, white, a 2 px border and text in one colour, the status word always shown, plus a small shape so colour never carries the meaning alone. Builder walkthrough ratings: Good fit Leaf (filled circle), Fit with checks Tide (half circle), Human only Tidal ink (open circle), Use your software Slate (square).

### Large figures and pull quotes
One to three large figures per view, each true and checkable with its words beside it. A pull quote is only a line repeated from the same page, or a real person's words with permission and name. Never invented.

### Switch panel
A two-way switch in a 1 px ink border; the chosen tab is filled ink with white text. One panel changes below it. Used for the two emails and the builder walkthrough. In the walkthrough each step gets its rating chip and one plain sentence (what AI does, who checks, what stays private); no ratings key and no fold-out detail. A short "For this builder" tally beside the list counts the ratings.

### Sample paper
The sample email is white with a 1 px Rule border, square corners and no shadow.

### Footer
A Tidal ink band with white text and the white logo. Supporting text at 72 percent white.

### Logo
Black mark on white; white mark on Tidal ink or Tide. Never on a Kōwhai ground. Rules: [LOGO_RULES.md](01_Brand_System/Current/LOGO_BRAND_KIT/LOGO_RULES.md). Masters: [MASTER_FILES](01_Brand_System/Current/LOGO_BRAND_KIT/MASTER_FILES/README.md). The animated mark is Sweep (D-ANIMMARK-325-9d2c).

### Motion
Gentle only. The sample email wipes in over 520 ms and its notes rise 6 px, once per switch. When the walkthrough switches, each step's sentence rises and its chip slides in. Hover and focus change colour only. Honour `prefers-reduced-motion` (no movement; the animation starts paused), and pages must work fully without script. Rules: [MOVEMENT_RULES.md](01_Brand_System/Current/LOGO_BRAND_KIT/MOVEMENT_RULES.md) (Review, not approved).

### Pictures
Brad's own photographs. Rules: `01_Brand_System/Current/LOGO_BRAND_KIT/IMAGES/IMAGE_STYLE_GUIDE.md`. Until a picture is approved, leave an empty frame or the accepted placeholder.

## Do's and Don'ts

### Do:
- **Do** use one idea and one action per section, and one of the five layouts.
- **Do** keep text dark on white or on a light label band, and pair every status colour with its word.
- **Do** keep generous white space and let large type do the work.
- **Do** turn sections on a 1 px Rule line and open lists with a 2 px ink rule.
- **Do** check at 375, 768 and 1440 px, with keyboard focus visible and reduced motion honoured.
- **Do** take structure from reference sites (white page, one strong colour, big headline, square buttons) and never their words, names or colours.

### Don't:
- **Don't** use Tide or ink section bands, gradients, glass effects, glowing orbs, decorative icons or card grids.
- **Don't** put a line under a heading, a highlighter bar or a decorative underline anywhere.
- **Don't** put two gold buttons in a view, or use gold as a band, panel, heading, text or thin line.
- **Don't** give a fill a second meaning, or put white text on lilac, mint or yellow.
- **Don't** use the retired colours, Satoshi, Instrument Sans, or the Arial fallback in documents.
- **Don't** let colour alone carry meaning.
- **Don't** show the five stages as a numbered strip.
- **Don't** make a trades-brand look with large gold areas or stripes.
- **Don't** use stock photos of people pointing at screens.
- **Don't** put the logo on a Kōwhai ground.
- **Don't** build from the retired v1.0 guide, the old kit's colour tokens or v12's Tide bands.

## Superseded on 9 November 2026 (v12 rules, kept as history)

These described v12 (`01_Brand_System/_Archive/Website/Website_Mockup_v12/`, unchanged). They no longer apply to the website. The full earlier file is in git at commit cf844a90.
- The No Pale Tints Rule for the web page, and the Four Colour Rule (White, Tidal ink, Tide, Kōwhai only).
- Whole Tide sections with white text, the dark proof panel, and a 4 px full-width Tide rule at section changes.
- A Tide focus ring; 2 px button corners, a 3 px paper corner and a 6 px panel corner; a soft drop shadow under the sample paper on the dark panel.
- The open question on Tide's share by area for whole Tide sections.

## Open for Brad

Brad's answers, 6 November 2026, 9:10 PM, in chat:
- This file and PRODUCT.md: "adhere to them but also be innovative and suggest any ideas that will improve it." Work to both files; suggestions go to Brad, not into the files. Status stays Review because Brad has not said "approved".
- Heading font: after comparing seven fonts (`_Archive/Website/Website_Mockup_v12/heading-fonts.html`), Brad chose PP Object Sans Bold for all website headings (10:10 PM).
- North Star name: Brad chose "Plain Paper, Real Work" (9:55 PM).
- COPY_CHANGES items 25 and 26: Brad kept both.

Brad's answers, 9 November 2026, in chat: keep v13's look for the website (D-WEBV13-LOOK-20261109); leave the first-screen gap at 1440 px; documents stay exactly as they are.

Still open:
1. Approve this file as a standard.
2. The animation's heading uses PP Frama while page headings use PP Object Sans. Left as a placeholder.
3. Older documents and kit pages still use the old style: [CONSUMERS.md](01_Brand_System/Current/CONSUMERS.md).
4. Contrast, one gold per view and sideways scroll were not rerun after the 9 November copy changes (words only).
