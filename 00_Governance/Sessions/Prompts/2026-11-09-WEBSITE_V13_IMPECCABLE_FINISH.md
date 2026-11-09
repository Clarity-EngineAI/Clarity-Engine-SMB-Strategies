Website v13 through Impeccable: resume Clarity Engine from 00_Governance/Sessions/Prompts/2026-11-09-WEBSITE_V13_IMPECCABLE_FINISH.md, then do only this task.

Written 9 November 2026, 2:25 PM NZDT. Task CE-WEB-V13-DOCSTYLE-20261107, status In progress (Review when finished). Checkpoint: `00_Governance/Sessions/Checkpoints/2026-11-09-WEBSITE_V13_STARTED.md`. Previous session ran low on context.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: finishing a restyle against PRODUCT.md, DESIGN.md and the locked document style, with Impeccable's quality floor, needs careful visual judgement.

## Objective

Finish v13 (the v12 home page in the document style, with the placeholder enquiry animation placed) and give Brad one compare page to sign off. Brad is behind schedule: finish fast, no extra scope. After sign-off, work returns to the main form, guides and training.

## Brad's instructions (must follow)

- Run the whole process through the Impeccable skill (`/Users/admin/.agents/skills/impeccable/SKILL.md`). Brad, 9 November 2026: "that is the brief and request". Run `scripts/impeccable context --target 01_Brand_System/Website_Mockup_v13_Document_Style/index.html` once, read `DESIGN.md` in full, read `reference/craft-floor.md` before any edit, then `reference/polish.md` for the final pass.
- Never underline or highlight text decoratively (Brad: "AI slop"). Now in AGENTS.md, Design and quality.
- The animation is a placeholder Brad accepted to move on ("average"). Do not redesign it.

## State now

- `01_Brand_System/Website_Mockup_v13_Document_Style/` exists: copy of v12 (no shots). `index.html`: animation iframe in the empty picture slot of "Fitted to your business. Careful with your clients." (beside "People decide"); direction comment updated. `site.js`: animation counts as a gold button for the header rule; height listener. `assets/enquiry-animation.html`: copy of v5 with font paths fixed and the "Example workflow" and "Illustrative workflow" labels removed. v5 originals untouched.
- `site.css` restyled: mint/lilac/yellow tokens; white instead of Tide bands (class names kept); yellow 4 px line under section headings and the proof title; proof panel white with Rule border; switch in ink; paper without shadow or radius; square corners; selection yellow; focus ring ink; "when" labels as mint small-capital bands; Tide left only on links and the "Fit with checks" chip; headline underline and mark underlines removed.
- Checked so far at 1440 px: no sideways scroll; animation 1305 x 573 px in the column; labels gone; brand fonts load.

## Fix first (found by Impeccable context and craft floor, not yet fixed)

1. Remove the stage number tiles (`.stages` counter and `.row-name::before`). PRODUCT.md rule 11 and DESIGN.md: the five stages never appear as a numbered 1 to 5 strip. Restore a non-numbered treatment.
2. `.notes` has a 4 px yellow left border: craft floor bans coloured left borders above 1 px on lists. Replace (for example a yellow "Good to know" label band only if no new words are needed; otherwise plain).
3. The animation copy shows an eyebrow "Blinds sales & installation" above its heading. Craft floor bans eyebrows. Remove it in the v13 copy only (`assets/enquiry-animation.html`, `p.eyebrow`).
4. Leftover v12 keyframe `underline` and its `.paper mark` animation rule in `site.css`: delete.
5. Check the yellow heading lines against Brad's underline rule. They are the document style's topic-heading line (benchmark), drawn as a full-width border under the heading block, not under words. If in any doubt, ask Brad with one screenshot before keeping them.

## Then

- Phone check 375 px (render in a 375 px iframe with headless Chrome; the browser panel screenshot crops), 768 and 1440 px.
- Scripted contrast check of every visible text node: 0 below 4.5 to 1.
- One gold button per view, including the animation's "Approve and send" in scene 4.
- Reduced motion: the animation starts paused.
- Each fill colour has one meaning (list them in README).
- Screenshots of v12 and v13 at 1440 and 375 px in `Website_Mockup_v13_Document_Style/shots/`.
- Update `Website_Mockup_v13_Document_Style/README.md` (what changed from v12, checks, not tested). Leave SPEC.md and COPY_CHANGES.md as copied.
- Build `01_Brand_System/Website_Mockup_v13_Compare/index.html` (folder exists, empty): v12 and v13 side by side at the same scroll points.

## Rules

Mockup only. Never edit v12 or the v5 originals. No publication, hosting, pricing, form wiring or brand-kit edits. Colours only from `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`; fonts PP Object Sans Bold (headings) and PP Neue Montreal; licensed fonts never committed. NZ English, no em dashes, no reader-facing "draft" or "example" words. Take `.git/clarity-engine-save.lock` before shared records.

## Approval gate

Show Brad the compare page with Done / Next / Decision needed. Ask: keep v13's colours for the website, keep v12, or adjust. Approval permits a separate task to update the brand kit and DESIGN.md. It does not permit publication.

## Close-out

Manifest, checkpoint, successor prompt, NEXT_SESSION_MANIFEST, NEXT_SESSION, FIND_IT (add the compare page), then a CE-130 save on `claude/website-rethink-20261104`. Do not save `v5/frames/`, `video-source/`, `__pycache__/` or font files.
