# Impeccable second opinion on the brand kit

In plain words: a second, separate design review of the kit pages found 6 priority issues. Three are new compared with the first critique. Status: Review. This approves nothing and changed no kit file.

Date: 29 October 2026. Run by Claude with the impeccable skill, as two separate helper agents (design review, then automatic scan plus browser measurements). Brad asked for this run. Pages: `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/` (25 pages) plus `LOGO_CHAPTER.html`. Colours, fonts, logo and name styling are fixed by the style guide and were not critiqued.

Compare with: [DESIGN_CRITIQUE.md](DESIGN_CRITIQUE.md) (first critique, 12 findings).

## Priority issues

1. NEW. "In use" (`07-applications.html`) and "Examples" (`08-examples.html`) show the same things twice, and the cut-down samples in 07 differ from the real ones in 08. Fix: fold 07 into 08, or make 07 a short "how the parts combine" page that links out.
2. NEW, not yet seen on a real phone. Scaled A4, slide and card examples size text as a fraction of the box width (`examples/ex.css`, `.a4 .pg p` line 37 uses `3.7 * var(--u)`). In a box about 295 px wide that is about 5 px text. Fix: a scrollable full-size view or a "view full size" link on phones.
3. ALREADY FOUND (first critique #4), and confirmed by measurement. On a phone the cover contents descriptions are 56 px wide, one word per line (`index.html` line 23, `grid-template-columns:56px 1fr` on three items).
4. NEW. The top menu has 10 links and no phone treatment (`kit.css` lines 47 to 48 only wrap it), so it takes about three rows above every heading. The small tap targets in it also measured under 44 px on every page (for example "Idea" 26 by 22 px).
5. NEW. The kit breaks its own rules. `05-layout.html` line 113 says no more than two panels on a screen, but `01-idea.html` shows four together. It says to use only the spacing scale, but `07-applications.html` line 15 uses `20px 24px`.
6. NEW (icon wall and decision placement). The 24 icons sit in one ungrouped grid (`09-icons.html`), and chapter 10 ends on an open three-way choice with no "what next" (`10-movement.html` lines 170 and 248). Fix: group the icons in fours, move the open choice to the review record.

## Also found

- No page scrolls sideways on desktop or phone. No clipped text. No missing images (two logo-chapter images that looked broken are lazy-loaded and do exist).
- Strengths: the "Copy this" lists, button states shown in words not just colour, and the Back/Next paging.
- Thinking question: people arrive with a job ("make a flyer"), but the kit is arranged by topic. A "start with the job" route would suit them better.
- Small: the Arial in `LOGO_CHAPTER.html` line 134 matches the known Arial fault (D-DOCFONTS-316-9d2c).

## Not checked

- The automatic scan ran in a reduced mode (four of its parser parts are missing), so its few hits are an undercount, not a clean result.
- The design reviewer worked from the source, not from screenshots. Issue 2 needs a real phone to confirm.
- Not checked: Safari, Firefox, print, email apps, screen reader.
