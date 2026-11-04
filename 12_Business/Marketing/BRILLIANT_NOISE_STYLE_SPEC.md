# Brilliant Noise style spec (measured)

**Status:** Reference for the v13 replica (CE-WEB-DESIGN-RETHINK). Measured 4 November 2026 from brilliantnoise.com/ and /makesenseassess/, Chromium at 1440x900 and 390x844, using computed styles (script: `12_Business/Marketing/bn-measure.js`).
**Use:** rebuild their system 1:1 in our own code. These are measurements of their design, not their files. Do not download or copy their HTML, CSS, images, video, logo or copy.

## Fonts (all Google Fonts, open licence, free to use)

| Role | Font | Weights used |
|---|---|---|
| Home hero headline only | Abril Fatface | 400 |
| Every other heading, body, buttons, nav | Archivo | 400, 500, 600, 700 |
| Eyebrows, stats, numbers, labels, captions, sources, form labels | Geist Mono | 400, 500, 600 |

Their CSS tokens: `--font-body: "Archivo", system-ui, sans-serif; --font-title: "Abril Fatface", Georgia, serif;`

## Type scale

Desktop at 1440 px, then phone at 390 px. Letter-spacing as measured.

| Element | Font | Desktop | Phone | Weight | Line height | Tracking |
|---|---|---|---|---|---|---|
| Home H1 (two beats, second in blue) | Abril Fatface | 50.4px | 35.2px | 400 | 1.15 | normal |
| Assessment H1 (on black) | Archivo | 64px | 40px | 700 | 1.02 | -0.03em |
| Close H2 "Let's start." | Archivo | 64px | 32px | 700 | 1.0 | -0.03em |
| Section H2, assessment page | Archivo | 44px | 32px | 600 | 1.1 | -0.02em |
| Section H2, home page | Archivo | 35.2px | 25.6px | 600 | 1.2 | normal |
| Lead-magnet H3 (home) | Archivo | 24px | 24px | 600 | 1.2 | normal |
| Card or row H3 (reasons, FAQ) | Archivo | 20px | 20px | 600 | 1.2 | normal |
| Timeline step title | Archivo | 19px | | 600 | 1.35 | normal |
| Stage card name (home, blue) | Archivo | 22.4px | 22.4px | 700 | 1.0 | normal |
| Big stat (89%) | Geist Mono | 72px | 72px | 600 | 1.0 | -0.04em |
| Price and duration values | Geist Mono | 30px | 30px | 600 | 1.2 | -0.02em |
| Testimonial quote | Archivo | 30px | | 600 | 1.2 | -0.02em |
| Hero sub on black | Archivo | 22px | 22px | 400 | 1.45 | normal |
| Hero sub on white (home) | Archivo | 17.6px | 16px | 400 | 1.6 | normal |
| Body | Archivo | 16px | 16px | 400 | 1.55 | normal |
| Nav links | Archivo | 15.2px | | 500 | 1.7 | normal |
| Buttons | Archivo | 14.4px (home), 16px (assessment) | | 600 | | normal |
| Text link with arrow, uppercase | Archivo | 13.6px | | 600 | 1.7 | 0.05em |
| Eyebrow (THE PROBLEM, DAY 1 ·) | Geist Mono, uppercase | 12px | 12px | 600 | 1.7 | 0.1em |
| Home eyebrow (HOW WE WORK) | Archivo, uppercase | 12.8px | | 600 | 1.7 | 0.12em |
| Numbered list index (01 to 06) | Geist Mono | 13px | | 600 | | normal |
| Source line, captions | Geist Mono | 12px | | 400 | 1.45 to 1.7 | normal |
| Form labels | Geist Mono, uppercase | 12px | | 600 | 1.3 | 0.1em |
| Legal footer | Archivo | 12px | | 400 | 1.7 | normal |

## Colour

| Token | Value | Use |
|---|---|---|
| bg | #FFFFFF | page |
| bg-soft | #F5F5F5 (also #F8F8F8 token) | "How it works" band |
| text | #1A1A1A (#0A0A0A on assessment) | text |
| text-2 | #374151 | supporting body on white |
| muted | #6B7280 | captions, sources, "plus VAT" |
| border | #E0E0E0 | hairlines |
| accent | #0000FF | second headline beat, buttons, eyebrows, rules, the close band |
| ink | #0A0A0A | hero band, "Why now" band, black submit button |
| on-ink text | #D6D6D6 and #C8C8C8 | body on black |
| acid | #E2FC09 | testimonials band; one highlighted word on the black hero |
| on-blue text | #DCDCFF | body in the close band |

## Layout and spacing

- Container max-width 1200px (also 940px and 1000px inner, 700px text, 450px form-adjacent). Side padding 32px on desktop.
- Space tokens: 0.5, 1, 2, 4, 8rem.
- Section padding: home 128px top and bottom; assessment 96px (hero 104/112, close 104, testimonials 88). Phone: 72px (hero 56/112).
- Header 88px tall, white at 95% opacity, hairline under it. Logo left, six nav links right.
- Corners: buttons 4px; product frames 6 to 10px; newsletter button fully rounded (30px).
- From the screenshots (not computed): no drop shadows on product frames; frames are black device-like panels on the soft grey band.
- From the screenshots: a thin blue rule under the "How it works" H2 and above the stat that carries the point (6%); grey rules above the other stats.

## Components

- **Primary button:** #0000FF fill, white text, 52px tall, padding 0 or 12px by 28px, 4px corners, Archivo 600.
- **Secondary button:** transparent, 2px #0000FF border, blue text, same size.
- **Form submit:** #0A0A0A fill, white, full width of the form, 52px.
- **Stats row:** three columns, rule above each, Geist Mono 72px number, Archivo 18px label starting with an en dash, Geist Mono 12px grey source line under the row.
- **Timeline:** ruled rows, Geist Mono blue uppercase label left ("DAY 1 ·"), bold 19px title and 16px sentence right; product panel to the right with a mono caption.
- **Deliverables:** numbered 01 to 06 in blue mono, ruled rows; PRICE and DURATION pair in mono caps over 30px mono values.
- **Why now:** black band, H2, 2 by 2 grid of titled reasons.
- **Testimonials:** acid band, mono eyebrow, two 30px quotes, round portrait, name, mono role.
- **FAQ:** H2 left column, questions and answers stacked right, no accordions.
- **Close:** blue band, 64px "Let's start." left with a paragraph; white form card right, mono labels, black submit.
- **Footer:** newsletter block first (H3, line, rounded outline Subscribe button), uppercase link list right, legal line at the bottom.

## Page lengths for reference

Home 3,933px at 1440 and 5,288px at 390. Assessment 6,418px at 1440 and 9,837px at 390.
