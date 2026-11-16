# TypeUI exploration for the v11 home page

**Status:** Research note for the design stage. Nothing here is built or approved. Task CE-WEB-DESIGN-RETHINK, 4 November 2026.
**Source:** TypeUI `typeui_get_section_prompt`, design system `untitled-design-system-3`, ten targeted requests (one retried). Judged against `12_Business/Marketing/WEBSITE_STRATEGY_V2.md` sections 5, 6, 7 and 13, and `BRILLIANT_NOISE_ADAPTATION.md`.
**What approval would allow:** the patterns in "Kept for v11" can be used in the three v11 home page mockups (Design A, B and C). No generation workflow was started and no HTML was written.

## In plain words

- TypeUI gives layout recipes (columns, gaps, stacking order, button padding), not interaction or motion. None of the 30 prompts it returned has a timing, an easing or a keyboard rule. Those come from the TypeUI fundamentals files already in this folder (`.agents/skills/typeui-fundamentals/`), which are good and specific.
- Its catalogue does not have most of what our page needs. There is no accordion, no comparison toggle, no workflow sequence and no document fan. The closest matches were event schedules, generic feature grids and bento tiles, most of which are on our anti-slop list.
- What is worth taking is small and concrete: ruled lists with a fixed-width leading column, a two-tab content swap, a two-button row that never wraps, the navbar spacing rules, the dropdown's concentric radius rule, and a plain centred footer. Everything else we design ourselves.

## How to read this

- Each request lists the three prompts TypeUI returned (one main plus two variations).
- **Keep** means use the structure close to as written. **Adapt** means take named parts and rebuild them. **Reject** means nothing worth taking.
- "Fundamentals" means the TypeUI fundamentals files installed in `.agents/skills/typeui-fundamentals/` (`accessibility.md`, `ux-principles.md`, `spacing-principles.md`). Where a number comes from there rather than the section prompt, it says so.

---

## 1. Hero with an interactive side-by-side comparison panel

TypeUI did not return a comparison panel. It matched three generic heroes.

**Split Hero Section with Feature Blocks and Portrait Image** (`split-hero-section-feature-blocks-portrait-image`)
- 12-column grid at 1280px, 8/4 split, 32px column gap, height follows content (not full viewport).
- Left: heavy heading with tight tracking, paragraph, full-width divider, then two side-by-side feature blocks, each with an icon on top, title, text and an inline button (primary with trailing arrow; secondary with leading icon).
- Right: tall rounded portrait photo that grows about 30% taller than the text and bleeds about 25% to the outer edge, never into the gap. Hidden below the large breakpoint.
- **Verdict: Adapt.** The 8/4 grid and outward-only bleed suit Design A's email pair, but the icon-above-title feature blocks are an anti-slop tell.
- **Take:** 8/4 split with a 32px gap; height follows content; the right-column object may grow outward (taller, and bleeding to the page edge) but never into the gutter or over the text; below the large breakpoint, stack in reading order rather than hide (we cannot hide the comparison on phones, it is the point). Primary button with trailing arrow beside a lower-emphasis secondary, both auto-width, not full-width.

**Full-Width Hero with Overlay and Metric Row** (`full-width-hero-overlay-metric-row`)
- Full-viewport section with a 24px inset so the hero reads as a framed rounded panel over a darkened photo.
- 60px heading capped at 640px, 20px paragraph at about 75% opacity, primary button plus outlined "play video" button.
- A row of three or four big numbers with two-line labels, hidden below extra-large.
- **Verdict: Reject.** The metric row invites invented stats (copy rule 3, Fair Trading Act), and a dark overlaid stock-style photo is generic.

**Split Hero with Stats and Login Card** (`split-hero-stats-login-card`)
- 7/5 split with an optional dot or grid texture; heading, paragraph, one button, then three stat pairs (30px heavy value beside a two-line label).
- Right: an elevated login card with social sign-in buttons, inputs and fine print.
- **Verdict: Reject.** Wrong purpose (a login form), stat row invites invented numbers, and background texture is decoration without meaning.

---

## 2. Process timeline showing what happens week by week

The first wording ("process timeline section showing what happens week by week") matched nothing. The retry, "timeline section", returned event schedules.

**Tabbed Event Schedule Cards** (`tabbed-event-schedule-cards`)
- Centred heading, a row of day tabs (icon plus label, one visibly active), then eight stacked rounded session cards.
- Each card is three regions: date block (day name over a big date), details (time and place with tiny icons), content (title as a link, speaker avatars or sponsor logos).
- **Verdict: Reject.** Eight identical cards with avatars and sponsor logos is a card stack, not a story, and logos are something we cannot fill honestly.

**Two-Column Event Schedule Panel** (`two-column-event-schedule-panel`)
- Left-aligned heading and paragraph, then one large rounded panel split into two equal columns ("Morning", "Afternoon").
- Each column is a ruled list: a fixed-width time column on the left, then title, short description and a speaker row (avatar, name, role).
- **Verdict: Adapt.** The time-column-plus-content row is exactly the shape of "Week 1: we get to know your business", but two parallel columns would split one sequence in half.
- **Take:** one column only; a fixed-width leading column for the when ("Day 1", "Week 1", "Week 2", "About two weeks in"); content to the right with a medium-weight title and a short paragraph; thin rules between rows. The speaker row becomes "Who's involved: you and Brad" or "Each person on your team, about ten minutes", in text, no avatars.

**Ruled Event Schedule List** (`ruled-event-schedule-list`)
- Centred heading with a text link (trailing arrow) under it.
- A ruled band of rows, one rule above the first row and one below the last; each row is a fixed-width time label and a title on the same baseline. Time column width is constant so titles align.
- On narrow screens the time label stacks above the title, rules kept.
- **Verdict: Keep.** It is the plainest possible timeline, has no numbered strip, no icons and no cards, and suits Brilliant Noise move 4.
- **Take:** rule above the first row and below the last (a closed band); constant leading-column width so every step title lines up; time label and title share a baseline; on phones the time label sits above the title with the rules kept; one text link with a trailing arrow under the heading ("See the business assessment"). Pair it with the fuller description from the two-column variant above.

---

## 3. Feature section with a horizontal workflow sequence whose steps expand on click

TypeUI returned three static feature layouts. None is a sequence and none expands.

**Six-Block Feature Grid** (`six-block-feature-grid`)
- Left-aligned heading and paragraph, then a 3 by 2 grid of six blocks, each with a rounded-square icon container above a title and paragraph.
- **Verdict: Reject.** Identical card grid with icon tiles above headings: two items on the anti-slop list at once.

**Split Feature Section with Illustration** (`split-feature-section-illustration`)
- Large illustration on the left with "soft background forms".
- Right: heading, paragraph, then three entries in a ruled band (icon left, title, paragraph, text link with trailing arrow), closing paragraph under the bottom rule.
- **Verdict: Adapt (small part only).** The illustration is a stock-illustration risk. The ruled band of entries, each ending in a text link, is useful for the step detail.
- **Take:** in the open detail of a workflow step, use a ruled band (rule above first item, below last) for "What goes in / What comes out / Who checks / What stays private / If it's wrong", with one closing line below the bottom rule. Drop the icons.

**Two-Column Feature List with CTA** (`two-column-feature-list-cta`)
- Centred heading, two columns of three icon-plus-text rows divided by a thin full-height vertical rule, then a centred pill button with trailing arrow.
- On narrow screens the vertical rule becomes a horizontal rule.
- **Verdict: Adapt (one detail).** The six-item icon list is generic, but the rule swap is a neat responsive move.
- **Take:** a thin vertical divider between two halves that becomes a horizontal rule when stacked. Useful inside the opened step: "AI does this" on one side, "A person does this" on the other.

**Interaction for the workflow map (not from TypeUI, from fundamentals):** each step is a `button` with `aria-expanded` and `aria-controls`; Space and Enter toggle; Tab order follows the visual order left to right; state change 100 to 250ms ease-out; focus ring appears instantly (0ms), at least 2px thick, 2px offset, 3:1 contrast; respect `prefers-reduced-motion` with an instant swap. Each rating must carry a text label, never colour alone (fundamentals: colour-independent meaning). Targets at least 44 by 44px with 8px between them.

---

## 4. Content section showing layered document previews

TypeUI returned no document or page-preview layout.

**Split Intro With Stat Row** (`split-intro-stat-row`)
- Two-column band sharing a vertical centre line: heading, paragraph and a button with trailing arrow on the left; three short narrative paragraphs on the right.
- Below, a full-width row of four stat blocks (big value over label).
- **Verdict: Adapt (top band only).** The stat row invites invented numbers; the top band is a good editorial intro.
- **Take:** heading and one button on the left, a short three-paragraph explanation on the right, both columns on the same vertical centre. Use it as the lead-in to "What you get", with the document previews below it in place of the stat row.

**Two-Column Editorial Content Section** (`two-column-editorial-content-section`)
- Left: heading, three paragraphs, then two buttons side by side: secondary with a leading document icon, primary with a trailing arrow.
- Right: large illustration matched to the text height and centred on the same midpoint.
- **Verdict: Adapt.** Replace the illustration with the real document fan; the button pairing is useful.
- **Take:** the right object stretches to the text column's height and shares its midpoint; secondary button with a leading document icon ("Open a sample page") beside a primary with trailing arrow ("Book a free chat"). The document icon is the one place a leading icon earns its place, because it says what the button opens.

**Headline Bento Grid With Featured Card** (`headline-bento-grid-featured-card`)
- Headline row (heading left, paragraph right, top-aligned), then a mosaic of mixed tiles (solid colour, image with pill tag, circular arrow buttons), then a featured card with a video and hashtag pills.
- **Verdict: Reject.** Bento grids, pill tags and hashtag chips are current template tells, and there is nothing real to put in most tiles.

---

## 5. FAQ accordion section

TypeUI returned no accordion. All three are help-centre layouts.

**Searchable FAQ Topic Grid** (`searchable-faq-topic-grid`)
- Centred heading and paragraph, centred search field, then a 3 by 2 grid of topic cards (icon tile, category title, question links, "show all").
- **Verdict: Reject.** Identical card grid with icon tiles, and a search box is pointless for six objections.

**Static FAQ Answer Grid** (`static-faq-answer-grid`)
- Left-aligned heading, then one large rounded container with about 16 entries in two columns, each a question-mark icon plus bold question, then the full answer. Always open, no collapse.
- **Verdict: Adapt.** Open answers are honest and readable for five or six objections, and Brilliant Noise uses the same move. Two columns make reading order awkward, and question-mark icons add nothing.
- **Take:** answers permanently visible for the home page objections (no hiding the answer to "Is this a form?"); left-aligned heading; inline links in answers underlined at rest (fundamentals). Single column, 45 to 75 characters per line. If an accordion is still wanted for the longer list on the assessment page, build it as native `details`/`summary` or `button` with `aria-expanded`, 100 to 250ms ease-out, instant under reduced motion.

**FAQ Header Search With Link Columns** (`faq-header-search-link-columns`)
- Heading block left with search right, a full-width rule, two columns of question links under category headings, then a footer bar (support line left, compact button with leading icon right) above a rule.
- **Verdict: Adapt (footer bar only).**
- **Take:** close the objections section with a ruled bar: "Something else on your mind?" on the left, a compact "Ask Brad" button on the right, on one baseline; stacked and left-aligned on phones.

---

## 6. Testimonials section

We have no clients to quote (copy rule 6), so every testimonial layout is rejected as a testimonial. One structure is reusable for something else.

**Testimonials Carousel With Centered Header** (`testimonials-carousel-centered-header`)
- Badge pill above a centred heading, two text links, a three-up carousel of cards with five stars, title, quote and avatar, with round prev/next arrows.
- **Verdict: Reject.** Badge pill above headline, star ratings and a carousel: invented reviews and slop in one block.

**Centered Testimonials Card Grid** (`centered-testimonials-card-grid`)
- Centred header, a 3 by 3 grid of nine quote cards over a honeycomb pattern, "View more" button.
- **Verdict: Reject.** Identical card grid, decorative pattern, and nine quotes we do not have.

**Tabbed Author Testimonials Section** (`tabbed-author-testimonials-section`)
- Two columns: left is a vertical tab list (one selected, distinct background); right swaps content (large quote mark, heading, paragraphs, attribution) for the selected tab.
- **Verdict: Adapt, as a different section.** The selected-row-swaps-the-panel pattern is the right mechanism for Design A's "Same builder, two emails" or for the five stages, not for quotes.
- **Take:** a short vertical list on the left acting as a tab group (one selected, visibly different background plus a non-colour cue such as weight or a left rule); the right panel swaps to match. Use arrow keys to move between tabs and Tab to move into the panel (fundamentals keyboard parity); state change 100 to 250ms ease-out. Drop the decorative quote mark and avatars.

---

## 7. CTA section

**Alternating Three-Band CTA** (`alternating-three-band-cta`)
- Three stacked bands alternating illustration and text sides; each text side has heading, paragraphs, an icon list, a closing line and two buttons.
- States a global rule: the two buttons stay side by side on one row and never wrap.
- **Verdict: Adapt (button rule only).** Three alternating illustration bands is a template look and needs stock art.
- **Take:** the two-button row rule: solid primary plus bordered secondary on one row, never wrapping; buttons do not shrink or wrap their labels (fundamentals agrees). On the narrowest phones, stack them full width rather than squeeze them.

**Two-Column Diamond Image CTA** (`two-column-diamond-image-cta`)
- Left: two-line heading, two paragraphs, one row with a pill primary button (trailing arrow) followed by a plain text link (trailing arrow), vertically centred on one baseline.
- Right: a photo in a 45-degree rotated rounded square.
- **Verdict: Adapt.** The diamond photo is a gimmick, but the button-then-link row is the cleanest closing treatment we found, and a photo of Brad suits the closing.
- **Take:** primary button followed by a text link on the same row, small gap, items vertically centred ("Book a free 15-minute chat" then "or take the quiz"). Heading two lines at most. Use Brad's own photo in an ordinary rounded frame. Hover on the trailing arrow: nudge 2 to 4px in the arrow's direction while the button stays still (fundamentals H6); press: fill deepens, 80 to 120ms (fundamentals A1).

**Two-Column Newsletter CTA** (`two-column-newsletter-cta`)
- Left: heading, paragraph, labelled email field with a hugging one-word button on the same row, helper text. Right: two bordered benefit cards with a round check icon and title.
- States the input-plus-button row rule: the field flexes, the button never wraps below.
- **Verdict: Adapt (for the quiz or cheat-sheet sign-up, not the main CTA).**
- **Take:** input-plus-button row (field grows, button hugs a short label and stays on the line); visible label above the field; helper line underneath (for example "One email with your result. No list."). Columns top-aligned so the heading sits level with the first item opposite.

---

## 8. Marketing navbar with a single call to action

**Quad Bar Navbar With Rating Announcement Search And Secondary Nav** (`quad-bar-navbar-...`)
- Four tiers: star rating bar, announcement bar, main bar with search and login, secondary link row.
- **Verdict: Reject.** Four bars, a fake rating and e-commerce utilities; the opposite of calm.
- Shared rules worth noting are covered under the next variant.

**Centered Logo Navbar With Split Nav And CTA Actions** (`centered-logo-navbar-...`)
- One bar, 16px vertical padding, thin bottom divider, container about 1280px with 16px side padding.
- Links left (24px gap, 32px from medium up, about 14px medium weight), logo centred (about 32px tall), "Talk to sales" link plus Login and "Upgrade" buttons right. Hamburger only at 768px and below; mobile menu is a bordered panel 16px below the bar with links 12px apart.
- **Verdict: Adapt.** One bar is right, but two buttons and a centred logo work against a single clear action.
- **Take:** single bar, 16px vertical padding, thin bottom divider, 1280px container with 16px side padding. Logo left about 32px tall, three or four links (24px gap, 32px from medium up), one primary button right ("Book a free chat") at 20px by 10px padding. 16px between any text items; 8px between an icon and its label; icon glyphs 18px. Hamburger appears only at 768px and below, hidden with an explicit `@media (min-width: 768px)` rule (TypeUI warns utility classes alone leave it visible). Mobile panel 16px below the bar, links 12px apart. Links stay text-only on hover (colour change), never button-styled (fundamentals rule 8). A labelled dropdown trigger such as "Services" carries a chevron.

**Double Bar Navbar With User Utility And Nav Links** (`double-bar-navbar-...`)
- Two tiers: brand with theme toggle, notifications, avatar and logout; then a long link row with an ellipsis overflow.
- **Verdict: Reject.** Product-app chrome, not a marketing site for a sole trader.

---

## 9. Dropdown menu

All three are app filter dropdowns. The panel construction rules are the useful part.

**Scrollable User List Dropdown** (`scrollable-user-list-dropdown`)
- Primary trigger with a 16px chevron 6px after the label; a 216px panel directly under it with border, md radius and large shadow.
- Scrolling list (8px padding, about 192px tall) of avatar rows with 8px padding and a subtle hover; fixed footer with one button.
- Names never wrap; they truncate.
- **Verdict: Adapt.** Take the panel rules for a "Services" menu, drop avatars and scrolling.
- **Take:** chevron 16px, set 6px after the label; panel anchored directly beneath the trigger; rows 8px padding with a subtle hover surface; concentric radius rule (row radius = panel radius minus panel padding, for example a 16px panel with 8px rows); one-line row labels. Add from fundamentals: Escape closes and returns focus to the trigger; arrow keys move between items; open on click or Enter, not on hover alone; every row at least 44px tall on touch.

**Avatar Tag Filter Dropdown** (`avatar-tag-filter-dropdown`)
- 288px panel, 12px padding, sections for avatars, status cards, checkboxes, tag chips, priority; Reset and Apply footer.
- **Verdict: Reject.** A project-management filter; nothing fits a marketing header.

**Tabbed Filter Panel Dropdown** (`tabbed-filter-panel-dropdown`)
- 288px panel with a tab strip (brand underline on the active tab), checkbox, price and radio panels, Reset and Apply.
- **Verdict: Reject for the menu.** The underline tab treatment is noted: a connecting underline for the active tab, which fundamentals also recommends. It could serve the email comparison toggle if a tab look is chosen over the side-by-side.

**What the Services menu needs (our spec):** a short list of the five stages by name, each with one plain line under it ("Business assessment: about two weeks, from the first conversation to your setup plan"), md radius panel, 12px padding, 8px row padding, concentric row radius, no icons, no shadow heavier than the design system's large elevation.

---

## 10. Footer section

**Minimal Footer Social Bar** (`minimal-footer-social-bar`)
- One bar: copyright left, small social icons right; stacked and centred on phones.
- **Verdict: Keep (as the bottom line of the footer).**
- **Take:** copyright and NZ business detail left, LinkedIn and email icons right on one baseline; on phones, stacked. Icons need visible labels or `aria-label`, and 44px targets.

**Centered Brand Footer** (`centered-brand-footer`)
- Centred stack: logo with name, one tagline, a row of links, then copyright with extra space above.
- **Verdict: Adapt.** Calm and short, which suits a one-person business; centred text is fine here because it is three short lines.
- **Take:** logo and name, one line on what Clarity Engine is ("Person-led AI setup and training for NZ businesses of 1 to 30 people"), one row of links that wraps on phones, then the minimal bar above as the last line.

**Country Bar Language And Five Columns** (`country-bar-language-and-five-columns`)
- E-commerce footer: country list with dots, language dropdown, five link columns with uppercase headings, tinted legal band.
- **Verdict: Reject.** Far too big for our page count. One detail worth noting: legal links (Privacy, Terms) sit in their own band with the copyright 16px below.

---

## Kept for v11

1. **Ruled timeline band** (from `ruled-event-schedule-list` and `two-column-event-schedule-panel`). Rule above the first row and below the last; a constant-width leading column for "Day 1 / Week 1 / Week 2 / About two weeks in"; title on the same baseline, short paragraph under it, "who's involved" as plain text. On phones the when-label sits above the title, rules kept. No numbers in circles, no icons, no cards. **Goes in: timeline (What happens first).**
2. **8/4 hero split with outward-only growth** (from `split-hero-section-feature-blocks-portrait-image`). 32px gap; height follows content; the right-hand object (the email pair, the document fan or the builder's day) may grow taller and bleed toward the page edge but never into the gutter or over the headline; stacks in reading order below the large breakpoint instead of hiding. **Goes in: hero.**
3. **Selected-row swaps the panel** (from `tabbed-author-testimonials-section`). A short vertical list acting as a tab group, selected row marked by background plus a non-colour cue, right-hand panel swaps; arrow keys move between rows, 100 to 250ms ease-out, instant under reduced motion. Used for "generic AI" versus "their tuned setup", not for quotes. **Goes in: hero (Design A) or walkthrough (the two emails).**
4. **Step detail as a ruled band with a split** (from `split-feature-section-illustration` and `two-column-feature-list-cta`). When a workflow step opens: a ruled list of "What goes in / What comes out / Who checks / What stays private / If it's wrong", and a thin vertical divider between "AI does this" and "A person does this" that becomes a horizontal rule on phones. Steps are buttons with `aria-expanded`; rating always shown as text as well as colour. **Goes in: walkthrough.**
5. **Editorial intro with an object matched to the text height** (from `split-intro-stat-row` top band and `two-column-editorial-content-section`). Heading and button left, short explanation right, same vertical centre; the document fan stretches to the text column's height and shares its midpoint. No stat row. **Goes in: what you get.**
6. **Document button plus primary button** (from `two-column-editorial-content-section`). Secondary with a leading document icon ("Open a sample page") beside a primary with a trailing arrow. The only leading icon on the page, because it says what opens. **Goes in: what you get.**
7. **Objections answered in the open, closed by a ruled bar** (from `static-faq-answer-grid` and `faq-header-search-link-columns`). Answers visible without clicking, single column, 45 to 75 characters a line, inline links underlined; finish with a ruled bar, "Something else on your mind?" left and a compact "Ask Brad" button right. **Goes in: FAQ.**
8. **Button then text link on one row** (from `two-column-diamond-image-cta`), plus the **two-button row never wraps** rule (from `alternating-three-band-cta`). Primary "Book a free 15-minute chat" followed by "or take the quiz" as a text link, vertically centred, small gap; full width and stacked only on the narrowest phones. Arrow nudges 2 to 4px on hover; fill deepens on press in 80 to 120ms (fundamentals H6, A1). Brad's own photo in a plain rounded frame, not a diamond. **Goes in: closing.**
9. **Input-plus-button row** (from `two-column-newsletter-cta`). Visible label above, field grows, one-word button hugs its label on the same line, a helper line under it. **Goes in: closing (quiz or cheat-sheet sign-up, secondary to the free chat).**
10. **One-bar header with one button** (from `centered-logo-navbar-with-split-nav-and-cta-actions`). 16px vertical padding, thin bottom divider, 1280px container with 16px sides; logo left at about 32px; three or four text links at 24px gap (32px from medium up); one primary button at 20px by 10px padding; hamburger only at 768px and below, hidden above with an explicit media rule; mobile panel 16px below with links 12px apart. **Goes in: header.**
11. **Services dropdown construction** (from `scrollable-user-list-dropdown`). 16px chevron 6px after the label; panel directly under the trigger; 8px row padding; row radius equals panel radius minus panel padding; one-line labels; Escape closes and returns focus, arrow keys move, opens on click or Enter, not hover alone. **Goes in: header.**
12. **Calm centred footer ending in a single bar** (from `centered-brand-footer` and `minimal-footer-social-bar`). Logo and name, one line on what Clarity Engine is, one wrapping row of links, then copyright left and LinkedIn and email right on one baseline, stacked on phones, 44px icon targets with labels. **Goes in: footer.**

## Usage

- This task made 11 TypeUI section requests: the 10 listed, plus one retry for the timeline (the first wording matched nothing).
- `typeui_get_usage` at the end reported 15 requests used today, with no daily limit set. The other 4 came from earlier work today.
- No generation workflow was started. The full TypeUI responses are in the session's tool-results folder; the extracted layout text is in the session scratchpad and is not kept in the repo.
