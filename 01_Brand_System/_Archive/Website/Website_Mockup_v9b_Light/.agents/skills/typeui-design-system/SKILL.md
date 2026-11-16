---
name: "untitled-design-system-3"
description: "Clarity Engine design skill for AI coding agents: the current brand kit (Kōwhai colours, PP Frama and PP Neue Montreal, 4 px corners) applied to the Clarity Engine website."
metadata:
  author: typeui.sh
  source: workspace-importer
  projectName: "Clarity Engine website, current brand kit"
  projectLogoUrl: ""
  importSource: "Manual TypeUI setup, updated locally 29 October 2026 (S332) to the kit in 01_Brand_System/Current/"
  primaryColorReference: "#FCBB20"
  surfaceColorReference: "#F8FAFD"
  textColorReference: "#051C1F"
  typographyScale: "PP Frama Regular 400 headings; PP Neue Montreal Regular 400 reading text, Medium 500 for buttons and labels. See components/typography.md."
  spacingScale: "Keep the existing page-specific px/vw spacing and breakpoints in components/layout.md; no new grid."
  radiusScale: "4 px (--r) on everything; 50% circles only. The desktop header notch keeps 24 px lower corners as the one written exception (D-AUDITFIX-333-9d2c). See components/surfaces.md."
---
# Clarity Engine website

The website wears the Clarity Engine brand kit. The kit is the one current brand (D-ONEBRAND-325-9d2c, 29 October 2026). Its entry point is `01_Brand_System/CURRENT_DESIGN_GUIDE.md`. Where this package and the kit disagree, the kit wins.

## Start here

1. Work in `01_Brand_System/_Archive/Website/Website_v8_1_TypeUI_Working_Copy/`. It holds the complete website. This package holds design instructions only.
2. Read the page's HTML, styles and scripts before editing. Keep `01_Brand_System/_Archive/Website/Website_Mockup_v8/` untouched.
3. Use the page map and component files below. Keep source order, selectors, relative links, local fonts, pictures, downloads and behaviour.
4. Make only the requested change. Check the changed page at 1440 and 375 CSS pixels, then nearby sizes and the controls it touches.
5. Design reviews use the impeccable skill: `audit`, `distill`, `polish` and `harden`, as the job needs (Brad, 29 October 2026).

## Design character

Warm light on a cool, clean page. Near-white Chalk page with no beige in it, deep sea-green Tidal ink for text and dark panels, quiet Mist and Foam fills, and one deep kōwhai gold moment per view. PP Frama headings at Regular weight, PP Neue Montreal reading text. Small 4 px corners, thin Rule lines, no shadows on sections, no gradients or glass. Abstract thermal-colour people pictures stay as they are. Homepage chapters introduce one idea before its example.

Continue the existing HTML, CSS and plain JavaScript. Keep the cascade: shared `style.css`, then page files. The homepage needs both `home-v7` and `home-v8` body classes. Old token names (`--yellow`, `--paper`, `--sand`, `--lime`, `--blue`, `--coral`) are kept on purpose and now hold kit values. Do not rename them as part of another change.

## Read by subject

- [Brand, logo and artwork](brand.md)
- [Colours](colors.md)
- [Typography](components/typography.md)
- [Layout and spacing](components/layout.md)
- [Buttons](components/button.md)
- [Navigation](components/navigation.md)
- [Examples and interactive artwork](components/examples.md)
- [Forms, guides and articles](components/content.md)
- [Corners, borders, shadows and motion](components/surfaces.md)
- [Every page and source dependency](pages.md)
- [Artwork and font file map](assets.md)
- [Checks before handing work back](checks.md)

## Rules that apply everywhere

- One kōwhai moment per view: one gold button, or one gold band, never two. On a gold band the button turns ink. A picture's gold touch plus a gold button counts as two (D-GOLDMOMENT-330-9d2c).
- Logo: black on light, white on Tidal ink and Tide. Never recoloured, redrawn or below 32 px tall.
- Buttons and fields at least 48 px tall; a link that stands alone at least 44 px tall.
- Every state has a word (Done, Problem, Check this), so colour is never the only signal.
- Keep human-check messages, consent choices, scope boundaries and truthful messages about features that do not work yet. NZ English.

Never substitute Minimal or another TypeUI theme, generate replacement artwork, add a framework, install a tool or change settings without separate authority. Observed problems and proposed improvements go in a background review, not straight into the site. Uploading this package to TypeUI, publishing the website and later installation each need their own approval.
