---
name: "untitled-design-system-3"
description: "Clarity Engine Imported design skill for AI coding agents."
metadata:
  author: typeui.sh
  source: workspace-importer
  projectName: "Clarity Engine v8.1 website continuation"
  projectLogoUrl: ""
  importSource: "Manual TypeUI setup"
  primaryColorReference: "#ffd64e"
  surfaceColorReference: "#f9f6f0"
  textColorReference: "#1c1b1f"
  typographyScale: "Satoshi Medium 500 headings and Instrument Sans body on homepage/services; DM Sans supporting pages. Preserve components/typography.md."
  spacingScale: "Preserve existing page-specific px/vw spacing and breakpoints in components/layout.md; no universal grid conversion."
  radiusScale: "Preserve source 4/5/7/8/24px corners and 50/99px pills by component; see components/surfaces.md."
---
# Clarity Engine website continuation

Use the existing v8.1 website as the visual and functional starting point. This package describes the observed website. It does not select a master brand standard or authorise work beyond the user's specific request.

## Start here

1. Open the existing local working folder `01_Brand_System/Website_v8_1_TypeUI_Working_Copy/` in the Clarity Engine workspace. It contains the complete website. This Markdown ZIP contains design instructions only.
2. Read the page's HTML, styles and scripts before editing. Keep the original `01_Brand_System/Website_Mockup_v8/` untouched.
3. Use the page map and component files below. Preserve source order, selectors, relative links, local fonts, pictures, downloads and behaviour.
4. Make only the requested change inside the working copy. Compare the changed page with the saved baseline at 1440 and 390 CSS pixels, then check nearby screen sizes and relevant controls.

## Design character

Warm cream canvas, near-black panels, sunny yellow emphasis, quiet lilac and green supporting surfaces. Large medium-weight headings, restrained borders, generous vertical spacing, a cream notched navigation area and abstract thermal-colour people. Homepage chapters introduce one idea before its example. Preserve the existing artwork and purposeful section shapes.

Continue the existing HTML, CSS and plain JavaScript. Retain the cascade: shared `style.css`, then page-specific files. The homepage needs both `home-v7` and `home-v8` body classes. Do not remove an older selector merely because its name contains v7. Use the exact source for values not listed here.

## Read by subject

- [Brand and artwork](brand.md)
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

## Continuation rules

Preserve the original page composition, title line breaks, image crops, human-check messages, consent choices, scope boundaries and truthful messages about unavailable features. Keep Clarity Engine branding and NZ English. Never substitute Minimal or another TypeUI theme, generate replacement artwork, standardise all pages into one template, add a framework, install a tool or change settings without separate authority.

Observed inconsistencies and proposed improvements belong in the local background review. They are not instructions to redesign. If a new request conflicts with a preservation rule, explain the conflict and obtain scope for that change. Uploading, design-system publication, website publication and later installation each need their own authority.

## Local preservation boundary

Installed locally on 21 October 2026 under Brad's explicit setup permission. The TypeUI importer added generic metadata that conflicted with v8.1; the local references above are corrected against the real website. The imported body and 12 supporting Markdown files were compared with the prepared package. Remote workspace identity and package ID are retained. No online edits or publication took place.

Read the copied site's AGENTS.md and TYPEUI_SETUP.md. Setup added guidance only and left all 71 pre-existing website files unchanged at that point. Brad approved one later change on 21 October 2026: the copied homepage hero booking link now uses the existing yellow primary variant. All other runtime files remain unchanged. The original website is untouched. Future TypeUI defaults, section templates, cleanup suggestions and fundamentals are review inputs within the user's requested scope, not permission to restyle the baseline. Record accessibility findings and seek scope for fixes; do not claim conformance or suppress a real problem. Do not automatically refresh this package: a new pull may restore generic metadata and must be compared before adoption.

The paths beginning `01_Brand_System/` in the imported documents are workspace-root references. This copied directory is the website project root; `index.html`, styles, assets and downloads are relative to it. Do not create a nested second website.

## Critical Rules

- **Brand color precedence:** When `brand.md` is available, color tokens from `brand.md` overwrite same-name tokens in `colors.md`.

## Module Index

### Foundation (read first for any UI work)
- [brand.md](brand.md) | Brand
- [colors.md](colors.md) | Color
- [components/typography.md](components/typography.md) | Typography
- [components/layout.md](components/layout.md) | Layout

### Components
- [components/button.md](components/button.md) | Button
- [components/content.md](components/content.md) | Content
- [pages.md](pages.md) | Pages
- [assets.md](assets.md) | Assets
- [checks.md](checks.md) | Checks
- [components/examples.md](components/examples.md) | Examples
- [components/surfaces.md](components/surfaces.md) | Surfaces
- [components/navigation.md](components/navigation.md) | Navigation