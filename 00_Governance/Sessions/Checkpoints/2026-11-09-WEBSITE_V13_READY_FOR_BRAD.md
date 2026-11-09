# Checkpoint: website v13 finished through Impeccable, ready for Brad

9 November 2026, 3:15 PM NZDT. Task CE-WEB-V13-DOCSTYLE-20261107, Review. Writer: Claude (Cursor). Prompt followed: `00_Governance/Sessions/Prompts/2026-11-09-WEBSITE_V13_IMPECCABLE_FINISH.md`. Successor: `00_Governance/Sessions/Prompts/2026-11-09-WEBSITE_V13_DECISION.md`.

## How it ran

Impeccable 4.8.0: `impeccable context` run once (PRODUCT.md inlined, DESIGN.md read in full), `reference/craft-floor.md` read before edits, `reference/polish.md` for the final pass. No stored critique for v13 (`critique-storage latest` exit 2), so the pass was independent.

## Done

- Fix list from the previous session, all five:
  1. Stage number tiles removed. Stage names now sit on lilac label bands, never numbered (PRODUCT.md rule 11).
  2. The 4 px yellow left border on the reply notes removed; notes are plain.
  3. Eyebrow "Blinds sales & installation" removed from the v13 animation copy only.
  4. Leftover `underline` keyframe and its mark animation deleted.
  5. Yellow heading lines removed from every heading and the proof title. Reason: Brad's "AI slop" remark came straight after he saw the "Fitted to your business" screenshot, where that line was the visible decoration, and AGENTS.md now bans bars "under headings". The documents keep their yellow topic line; this applies to the website only.
- Also from the craft floor and Brad's rule: growing hover underlines (menu, tool names) and the yellow hover underline in the builder walkthrough replaced by plain underlines; link underlines plain; the hero proof panel's outer box removed (box inside a box), now an open column with an ink rule; `text-wrap: pretty` on paragraphs; dead `mark` index in `site.js` removed.
- Checks (headless Chrome 156): no sideways scroll at 1440, 768, 375 px; 0 text nodes below 4.5 to 1 (page and animation, all three widths); never more than one gold button in view; reduced motion starts the animation paused; reply switch works; brand fonts load.
- Screenshots in `01_Brand_System/Website_Mockup_v13_Document_Style/shots/`: v12 and v13 at 1440 and 375 px.
- README rewritten (changes, colour meanings, checks, not tested).
- Compare page `01_Brand_System/Website_Mockup_v13_Compare/index.html`: each section of v12 and v13 side by side, desktop and phone, cut from the screenshots at measured section tops. Opens by double-click.

## Not done or not tested

Safari, Firefox, Edge, real phones, full keyboard run, screen reader, no-JavaScript view, browser console. The animation's heading font (PP Frama) differs from the page headings (PP Object Sans); left because the animation is a placeholder not to be redesigned. The animation's own fills (lilac, mint, yellow tiles) do not follow the page's one-meaning rule.

## Approval needed

Brad: keep v13's look for the website, keep v12, or adjust. Approval permits a separate task to update the brand kit and DESIGN.md. It does not permit publication.

## Save receipt

See the commit that carries this file on `claude/website-rethink-20261104`. Local only: font files; v5 `frames/`, `video-source/`, `__pycache__/`.
