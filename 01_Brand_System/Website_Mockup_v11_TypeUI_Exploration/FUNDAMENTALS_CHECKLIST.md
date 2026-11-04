# Fundamentals Acceptance Checklist: Marketing Home Page

Scope: static HTML/CSS/vanilla JS marketing home page. Use it to build, then to audit each mockup. Every line is pass/fail. Values are quoted from `.agents/skills/typeui-fundamentals/`; the source file is in brackets. App, dashboard and e-commerce rules are left out.

Precedence: the active design system wins on concrete values; these fundamentals win on structure; accessibility overrides both [SKILL.md]. Where a design-system token clashes with a line below, flag it for review rather than silently picking one [SKILL.md].

## 1. Accessibility
### Contrast
- [ ] Normal text (< 18pt regular, < 14pt bold) on its background: ≥ 4.5:1 (AAA target 7:1) [accessibility.md]
- [ ] Large text (≥ 24px regular, or ≥ 18.5px bold): ≥ 3:1 (AAA target 4.5:1) [accessibility.md]
- [ ] Ratios are computed, not eyeballed, and never rounded up: 4.499:1 fails 4.5:1 [accessibility.md]
- [ ] Text over images or gradients is tested at the worst-case pixel, with a scrim, text-shadow or solid backing where needed [accessibility.md]
- [ ] Muted/subtle text, link text and placeholder text all ≥ 4.5:1 on every background they sit on [accessibility.md]
- [ ] Button label on button fill ≥ 4.5:1 in every state (default, hover, active, focus, disabled, selected) [ux-principles.md]
- [ ] Disabled text/labels ≥ 3:1 (still perceivable, even though WCAG exempts them) [accessibility.md]
- [ ] Non-text UI (button borders, input borders, toggle tracks, meaningful icon strokes, chart marks, informational SVG) ≥ 3:1 against adjacent colours [accessibility.md]
- [ ] Each theme (light and dark, if both ship) is recomputed separately, not assumed [accessibility.md]
- [ ] No pure #FFFFFF body text on pure #000000; use near-white (#E6E6E6 to #F5F5F5) on near-black (#0A0A0A to #1A1A1A) [accessibility.md]
- [ ] Contrast fixes shift the failing token along its own hue; no foreign colours introduced [accessibility.md]
### Non-colour cues
- [ ] Every colour-coded meaning also has an icon, text label, pattern, shape, position, weight change or underline [accessibility.md]
- [ ] Inline content links (`p a`, `li a`, `td a`) are underlined at rest [accessibility.md]
- [ ] Links in `nav`, `header`, `footer` and any `.btn` are NOT underlined, and inherit a colour that passes on their own background [accessibility.md]
- [ ] Any two colours that encode different meanings differ by ≥ 3:1 between themselves (safety net only, not the strategy) [accessibility.md]
- [ ] Required/error form fields are never marked by colour alone (failure F81); add "(required)" text or an error icon [accessibility.md]
- [ ] Page passes a protanopia, deuteranopia and tritanopia simulator check with no meaning lost [accessibility.md]
### Focus
- [ ] `:focus-visible` ring on every interactive element: ≥ 2px thick (2-3px recommended), ≥ 2px offset [accessibility.md] [ux-principles.md]
- [ ] Focus ring ≥ 3:1 against both the component surface and the page background [accessibility.md]
- [ ] Focus ring appears instantly: 0ms transition, never animated [accessibility.md]
- [ ] Focus ring is identical across all controls and survives hover, active and selected styles [accessibility.md]
- [ ] No `outline: none` / `outline: 0` without a custom replacement [accessibility.md]
- [ ] Focus is never hidden under the sticky header or any overlay (SC 2.4.11) [accessibility.md]
### Keyboard
- [ ] Every interactive element reachable with Tab / Shift+Tab, in visual reading order [accessibility.md]
- [ ] Buttons activate on Space and Enter; links on Enter [accessibility.md]
- [ ] No `tabindex` > 0 [accessibility.md]
- [ ] No keyboard traps, except an intentional trap inside an open modal/menu that returns focus to the trigger on close [accessibility.md]
- [ ] Every hover-only interaction (menus, tooltips, reveal-on-hover) has a click/tap and focus equivalent [accessibility.md] [ui-principles.md]
- [ ] Hover/focus-triggered content is dismissible with Escape, hoverable, and persistent (SC 1.4.13) [accessibility.md]
- [ ] No `pointer-events: none` used as a stand-in for `disabled` [accessibility.md]
- [ ] Skip link ("Skip to main content") is the first focusable element, visible on focus, targets `<main>`, not hidden with `display: none` [accessibility.md]
### Target sizes
- [ ] Every button, link, checkbox and control ≥ 44 × 44px on touch, achieved with padding, not text size [accessibility.md]
- [ ] ≥ 8px spacing between adjacent interactive targets [accessibility.md]
- [ ] Nothing below 24 × 24px anywhere (WCAG 2.2 SC 2.5.8 hard fail) [accessibility.md]
- [ ] Icon-only controls under 24px have an expanded hit area via padding [accessibility.md]
### Motion safety
- [ ] All animations, transitions and parallax respect `prefers-reduced-motion: reduce` [accessibility.md]
- [ ] Reduced motion: transforms dropped, colour changes instant or ≤ 50ms [ux-principles.md]
- [ ] Every animation has a static end state; content is fully usable with motion off [accessibility.md]
- [ ] Nothing flashes more than 3 times per second; nothing strobes [accessibility.md]
- [ ] Anything that auto-moves for more than 5 seconds (carousel, marquee, ticker) has pause/stop/hide [accessibility.md]
- [ ] Body copy is never animated [accessibility.md]
### Landmarks and headings
- [ ] `<header>`, `<nav>`, `<main>`, `<footer>` (plus `<section>`/`<aside>` as used) are present [accessibility.md]
- [ ] Multiple `<nav>` elements are labelled (e.g. `aria-label="Main"`, `aria-label="Footer"`) [accessibility.md]
- [ ] Exactly one `<h1>` (the hero); heading levels never skip [accessibility.md] [typography-principles.md]
- [ ] Real `<h1>`-`<h6>` elements, never styled `<div>`/`<span>` [accessibility.md]
- [ ] `<button>` for actions, `<a>` for navigation; no `div role="button"` [accessibility.md]
- [ ] Every form input has an associated `<label>` (`aria-label` only as fallback) [accessibility.md]
- [ ] Every icon-only button has an accessible name, matching any visible label [ux-principles.md]
### Alt text
- [ ] Every non-decorative image and icon has alternative text [ui-principles.md]
- [ ] Information conveyed by colour inside an image is included in its alt text (failure F13) [accessibility.md]
### Resize and reflow
- [ ] Text resizes to 200% with no loss of content or function; test at 200% zoom on a 1280px viewport [accessibility.md]
- [ ] No horizontal scroll at 320 CSS px width (exceptions: tables, maps, diagrams, video) [accessibility.md]
- [ ] Font sizes in `rem`/`em`, not `px`, for body text [accessibility.md]
- [ ] Viewport meta does not set `maximum-scale=1.0` or otherwise disable zoom [accessibility.md]
- [ ] Images use `max-width: 100%` and `height: auto` [accessibility.md]
- [ ] No fixed `height` on text containers; layout survives line-height 1.5×, paragraph spacing 2×, letter spacing 0.12×, word spacing 0.16× the font size (SC 1.4.12) [accessibility.md]

## 2. Typography
### Size floors
- [ ] Body paragraphs, all readable headings and button labels ≥ 16px [typography-principles.md]
- [ ] Section support text (feature descriptions, FAQ answers, captions, trust-band labels, testimonial roles) ≥ 14px [typography-principles.md]
- [ ] Sub-14px only on true micro UI (badges, pill labels, timestamp chips); badges 11-13px [typography-principles.md]
- [ ] Web body set at 16-18px; when unsure between 14px and 16px, choose 16px [typography-principles.md]
- [ ] CSS scan finds no `12px`, `13px`, `0.75rem` or `0.8125rem` on body copy, headings or buttons [typography-principles.md]
### Line-height
- [ ] Body copy 1.4-1.6 (1.5-1.6 sweet spot) [typography-principles.md]
- [ ] Display headings (hero `<h1>`, major section `<h2>`, any heading ≥ ~28px): `line-height: 1` [typography-principles.md]
- [ ] Smaller headings (`<h3>`-`<h6>`) that wrap: 1.1-1.25 [typography-principles.md]
- [ ] UI labels and buttons 1.0-1.2; multi-line captions 1.4 [typography-principles.md]
### Measure
- [ ] Desktop body 45-75 characters per line, enforced with `max-width: 65ch` (60-65 ideal) [typography-principles.md]
- [ ] Mobile body 30-45 characters per line acceptable [typography-principles.md]
- [ ] No line over 90 characters; none under ~30 [typography-principles.md]
### Families and weights
- [ ] 1 family (2 with justification); never 3+ (a 3rd only for code mono) [typography-principles.md]
- [ ] 2-4 weights per family declared (e.g. 400/500/600/700) [typography-principles.md]
- [ ] Body at 400 or 500; 600+ reserved for headings, emphasis, key labels [typography-principles.md]
- [ ] No Thin/Light (100-300) below 18px; no Black (900) below 24px [typography-principles.md]
- [ ] `font-display: swap`, subset, critical faces preloaded, metric-matched fallback stack [typography-principles.md]
### Scale
- [ ] One modular ratio documented as a token; 1.25 (Major Third) or 1.333 (Perfect Fourth) suit marketing; 1.5 or 1.618 for high-contrast hero [typography-principles.md]
- [ ] Every size traceable to base × ratio^n; no off-scale one-offs [typography-principles.md]
- [ ] Headings use `clamp()` (e.g. h1 `clamp(2.25rem, 5vw, 4.5rem)`); no raw `vw` without clamp [typography-principles.md]
- [ ] 3-4 hierarchy levels per surface; one dominant element; squint test at ~25% passes [typography-principles.md]
- [ ] Hierarchy carried by at least two signals (size + weight, or size + colour) [typography-principles.md]
### Heading roles
- [ ] Hero `<h1>`: clamp ~36-72px, `line-height: 1`, `margin-bottom: 32px`, unique on the page [typography-principles.md]
- [ ] Every major section opens with `<h2>`: clamp ~28-44px, `line-height: 1`, `margin-bottom: 32px` [typography-principles.md]
- [ ] Sub-section `<h3>` ~22-32px, only inside an `<h2>` section [typography-principles.md]
- [ ] Display sizes (≥ 30px) used only for the hero `<h1>` and section-opening `<h2>`s [typography-principles.md]
- [ ] Card/tile titles ≤ 20px (16-20px), tagged `<h4>` or lower inside repeating components [typography-principles.md]
- [ ] FAQ/accordion questions 16-18px [typography-principles.md]
- [ ] Footer column titles 16px (14px only if uppercase + tracking), `<h4>`/`<h5>` [typography-principles.md]
- [ ] Stat numerals and slogans are `<p>`/`<span>`, not headings [typography-principles.md]
### Detail
- [ ] Display headline tracking -0.01em to -0.03em; ALL CAPS labels +0.05em to +0.15em; body tracking untouched [typography-principles.md]
- [ ] ALL CAPS only for labels of ≤ 2 words; never multi-word buttons [typography-principles.md] [ui-principles.md]
- [ ] Sentence case for buttons, links, labels and microcopy [typography-principles.md]
- [ ] Body left-aligned ragged-right; centre only headlines and ≤ 2-line callouts; no justify without `hyphens: auto` [typography-principles.md]
- [ ] `text-wrap: balance` on headings, `text-wrap: pretty` on long paragraphs; no widows in hero copy [typography-principles.md]
- [ ] Button labels never underlined in any state [typography-principles.md]
- [ ] Animated headline type-on ≤ ~600ms, with a static fallback [typography-principles.md]
### Numerals
- [ ] `font-variant-numeric: tabular-nums` on any tabular or aligned figures (pricing rows, stat comparisons) [typography-principles.md]

## 3. Spacing
### Base unit and scale
- [ ] Every margin, padding and gap is a multiple of 4px: 4, 8, 12, 16, 20, 24, 32, 48, 64, 96 [spacing-principles.md]
- [ ] No off-grid values such as `13px`, `17px`, `22px` [spacing-principles.md]
- [ ] At least three visibly distinct tiers (tight / default / loose) in every section [spacing-principles.md]
### Tier map
- [ ] Micro (icon to label inside a control): 4-8px; icon to label in buttons/links 8px [spacing-principles.md]
- [ ] Tight (within a group, label to field): 8-12px; label to input 4-8px [spacing-principles.md]
- [ ] Default (related siblings, labelled button gap): 16px [spacing-principles.md]
- [ ] Medium (card grid gap, block to block): 24-32px [spacing-principles.md]
- [ ] Loose (section header area to section content): 48-64px [spacing-principles.md]
- [ ] Section vertical padding: 96px+ desktop, 24px+ mobile [spacing-principles.md]
### Grouping and proximity
- [ ] Outer padding of any group > inner gap between its children [spacing-principles.md]
- [ ] Between-group spacing exceeds within-group spacing (typically a 2× ratio) [ux-principles.md]
- [ ] Every label sits closer to its own field than to the next field (e.g. 8px label/field, 24px to next label) [spacing-principles.md]
- [ ] Icon-only cluster gaps 4px; cluster to a labelled control 16px [spacing-principles.md]
- [ ] No divider/border where proximity already groups [spacing-principles.md] [ui-principles.md]
- [ ] Sibling spacing via `gap` on flex/grid parents; no `<br>` stacks or empty divs [spacing-principles.md]
### Headings and copy
- [ ] Any heading immediately followed by a paragraph has `margin-bottom: 32px` on the heading (not margin-top on the paragraph) [spacing-principles.md]
- [ ] Paragraph to paragraph ≈ one body font-size (typically 16px), always tighter than heading to paragraph [spacing-principles.md]
- [ ] Heading to paragraph (32px) tighter than section to section [spacing-principles.md]
### Surfaces
- [ ] Card padding 16-24px; image to title 12-16px; title to body 32px; body to CTA 16px; card to card 24-32px [spacing-principles.md]
- [ ] Primary nav link gap 24px (32px from medium breakpoint up) [spacing-principles.md]
- [ ] Horizontal padding in buttons/inputs ≈ font size (16px at 16px type) [spacing-principles.md]
### Section rhythm
- [ ] Section padding equal top and bottom at every breakpoint [spacing-principles.md]
- [ ] Mobile shrinks section padding but keeps tier ratios (tight still tighter than loose) [spacing-principles.md]
- [ ] Sticky/fixed nav: hero `padding-top = navbarOuterHeight + 96px`, recomputed per breakpoint, using the taller initial nav height [ui-principles.md]
- [ ] `scroll-padding-top ≥ navbarOuterHeight` on `html` [ui-principles.md]
- [ ] Inner content of every section and the navbar capped at one shared 1280px max-width; backgrounds may bleed full width [ui-principles.md]
- [ ] Narrow components (FAQ accordion, reading column, form card) get their own smaller max-width nested inside the 1280px container [ui-principles.md]

## 4. UI
### Hierarchy
- [ ] One primary action per surface, visually dominant; identifiable in under 1 second [ux-principles.md] [ui-principles.md]
- [ ] Primary CTA is the only element in full-strength brand colour; secondaries muted, accents lightest [ui-principles.md]
- [ ] ≤ 2 visually emphasised items per zone [ux-principles.md]
- [ ] One alignment direction per zone; content edges snap to a shared vertical guide [ui-principles.md]
### Buttons
- [ ] Primary = solid high-contrast fill; secondary = outline/low-contrast; tertiary = link style [ui-principles.md]
- [ ] Labels stay on one line: `white-space: nowrap` [ui-principles.md]
- [ ] Buttons never shrink: `flex-shrink: 0`, `min-width: fit-content` / `width: max-content`; shorten copy or reflow instead [ui-principles.md]
- [ ] Adjacent buttons share height, vertical padding, horizontal padding token, font size and border width (width may differ) [ui-principles.md]
- [ ] All buttons use the design-system base size token; no one-off sizes [ui-principles.md]
- [ ] Input + button rows (e.g. email + subscribe) match total height exactly [ui-principles.md]
- [ ] Verb-first, specific labels; no "OK", "Next", "Submit", "Click here" [ui-principles.md] [ux-principles.md]
- [ ] Navigation links are text-styled (colour change on hover/active plus `:focus-visible`), never given button fills, padding blocks or shadows [ux-principles.md]
- [ ] Five core states wired on every button: default, hover, active, focus, disabled [ux-principles.md]
- [ ] Hover: at most two palette techniques, 100-150ms, `ease`/`ease-out`, `cursor: pointer`, no meaning change on hover [ux-principles.md]
- [ ] Active: firmer than hover, 80-120ms; at most two techniques; scale-down 2-4% (0.96-0.98) must not push out of its cell [ux-principles.md]
- [ ] Active direction continues hover (hover lifts, active presses; hover darkens, active darkens further); no fill inversion on the primary CTA [ux-principles.md]
- [ ] Disabled: muted, ~40-60% opacity, `cursor: not-allowed`, inline reason; primary CTA on a marketing page is never disabled [ux-principles.md]
- [ ] Loading (forms): button disabled, `aria-busy="true"`, same width as default; no loading state for actions under 100ms [ux-principles.md]
### Cards and surfaces
- [ ] Each card holds one conceptual unit; no unrelated CTA inside [ux-principles.md]
- [ ] Badges are inline and content-sized; never `width: 100%` or full-row [ui-principles.md]
- [ ] Real icons from one library (e.g. Lucide, Heroicons, Phosphor); no emoji or bare glyph stand-ins [ui-principles.md]
- [ ] Mockups/illustrations are custom, on-palette SVG; no grey boxes, broken images or placeholder services [ui-principles.md]
- [ ] Inset (non-background) videos sit in a rounded, framed container with a design-system shadow [ui-principles.md]
- [ ] Inputs on same-hue surfaces get a lighter/darker fill and border so they are visible at rest [ui-principles.md]
### Radius (concentric rule)
- [ ] Nested radius computed: `innerRadius = outerRadius − padding` (e.g. 24 / 8 → 16; 36 / 12 → 24; 16 / 4 → 12) [ui-principles.md]
- [ ] Parent radius never copied onto a padded child; with uneven padding use the smallest inset [ui-principles.md]
### Borders and shadows
- [ ] Prefer spacing, background change or shadow over borders [ui-principles.md]
- [ ] One light source (from above) for every shadow on the page [ui-principles.md]
- [ ] Elevation maps to meaning: flat content; small shadow for cards/buttons; medium for dropdowns/sticky header; large for modals [ui-principles.md]
- [ ] Hover lift (H2) 0 to 4-8px offset; brand glow (H7) at 20-30% opacity; tint overlay (H4) 4-8% [ux-principles.md]
### Dropdown, disclosure, accordion
- [ ] Menus open on click/tap and focus, not hover only [ui-principles.md]
- [ ] Revealed content dismisses with Escape and stays while the pointer is over it [accessibility.md]
- [ ] Disclosure signals that more exists (chevron/expand icon or "Show more"); chevrons are real icons [ui-principles.md]
- [ ] Primary actions and essentials are never hidden behind disclosure [ui-principles.md]
- [ ] No dropdown for 3-5 options; use radio cards or tabs [ui-principles.md]
- [ ] Any native `<select>`: `appearance: none`, custom chevron at the icon inset (e.g. 12px), trailing padding ≈ 2.5rem, `color-scheme: dark` on dark surfaces [ui-principles.md]
### Tabs
- [ ] Tabs follow WAI-ARIA Authoring Practices keyboard behaviour [ui-principles.md]
- [ ] Active tab carries a connecting underline/indicator bar, not colour alone [ux-principles.md]
### Toggles and selected states
- [ ] Toggles only for settings that take immediate effect; checkboxes when a separate action confirms [ui-principles.md]
- [ ] Selected state is filled/inverted, persists until toggled off, uses `aria-pressed` or `aria-checked` [ux-principles.md]
- [ ] Selected toggle transition 100-200ms `ease-out` [ux-principles.md]

## 5. UX
### Feedback
- [ ] Every action produces feedback; no silent failures [ui-principles.md]
- [ ] Acknowledge input within 100ms; complete or show progress within 400ms [ux-principles.md]
- [ ] Under 100ms: no loading state; 100ms to 1s: spinner; over 1s: determinate progress with a label [ux-principles.md]
- [ ] Skeletons, not spinners, for content of predictable shape [ui-principles.md]
- [ ] Success: checkmark + past-tense label ("Sent", "Subscribed"), held 1.5-3 seconds, announced via `aria-live="polite"` [ux-principles.md]
### Recovery
- [ ] Errors say what went wrong and what to do next, in blameless plain language [ui-principles.md] [ux-principles.md]
- [ ] Error state uses colour + icon + text; the button returns to clickable for retry [ux-principles.md]
- [ ] Error text over ~3 words sits beside the button, not inside it [ux-principles.md]
- [ ] Forms never auto-clear on validation error; entered data is kept [ux-principles.md]
- [ ] Blocking errors use `role="alert"`/`aria-live="assertive"`; recoverable ones `polite` [ux-principles.md]
- [ ] No flow ends on an error or a dead end; the last frame has a clear next action [ux-principles.md]
### Motion timing and easing
- [ ] State transitions 100-250ms with `ease-out` [accessibility.md]
- [ ] Button transitions 100-200ms (under 100ms is missed, over 200ms feels sluggish) [ux-principles.md]
- [ ] Default to hover 100-150ms ease-out; hover to active 80-120ms ease-out; any to focus 0ms [ux-principles.md]
- [ ] Loading to success 200-300ms ease-in-out; loading to error 150-250ms ease-out; default to disabled 150ms ease [ux-principles.md]
- [ ] One easing family site-wide (`ease-out` for state-in, `ease-in` for state-out) [ux-principles.md]
- [ ] Animate only opacity, transform, background and border; never width, height, top/left [ux-principles.md]
- [ ] At most two property changes per transition [ux-principles.md]
- [ ] One orchestrated entrance sequence per page load at most [accessibility.md]
- [ ] Motion only for entrance, feedback or transition; decorative motion near the CTA removed [ui-principles.md] [ux-principles.md]
### Scroll behaviour
- [ ] Anchor links land with the heading visible below the sticky nav (`scroll-padding-top`) [ui-principles.md]
- [ ] Native scroll behaviour preserved; no scroll-jacking [ux-principles.md]
- [ ] No auto-advancing focus or scroll without user intent [ux-principles.md]
- [ ] Parallax and scroll-reveal have a reduced-motion fallback; scroll-to-reveal has a keyboard alternative [accessibility.md]
### Forms
- [ ] Single-column layout; bordered fields, not underline-only [ui-principles.md]
- [ ] Mark optional fields, not required ones; required/error never by colour alone [ui-principles.md] [accessibility.md]
- [ ] Inline validation after blur, not before the user finishes typing [ux-principles.md]
- [ ] Accept reasonable formats (phone with or without spaces, mixed-case email) and normalise silently [ux-principles.md]
- [ ] Placeholder shows format ("e.g. name@company.co.nz") but never replaces the label [ux-principles.md] [accessibility.md]
- [ ] Weight order: entered data darkest, then label, then placeholder (placeholder still ≥ 4.5:1) [ui-principles.md] [accessibility.md]
- [ ] Mobile input font size large enough to prevent auto-zoom on focus [ui-principles.md]
- [ ] No more than 8 fields without grouping; no marketing consent preselected [ux-principles.md]
### CTA rules
- [ ] One primary CTA per surface; landing page has one primary and one secondary [ux-principles.md]
- [ ] ≤ 5 options at any decision point; one recommended path highlighted [ux-principles.md]
- [ ] Primary placed on the right of a horizontal pair (LTR) and at the bottom of a stack [ui-principles.md]
- [ ] Page leads with the most important content and closes with a clear single CTA; CTA never buried mid-page [ux-principles.md]
- [ ] Top-level nav 5-7 items, with the key action at the end [ux-principles.md]
- [ ] Conventions kept: logo top-left, primary nav top, contact and legal in the footer [ui-principles.md] [ux-principles.md]
- [ ] Primary copy in plain language at a 6th-8th grade reading level; paragraphs ≤ 4 lines before a break or grouping [ux-principles.md]
- [ ] No dark patterns: no fake scarcity, confirmshaming or preselected opt-ins [ux-principles.md]
