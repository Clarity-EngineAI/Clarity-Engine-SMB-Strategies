Brand kit review fixes: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: PROJECT_MANIFEST.md:172-174; NEXT_SESSION_MANIFEST.md:2192). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 review. Manifest v4.56. Status: whole kit REVIEW, not approved. Model: Claude Sonnet 5.5, reasoning high, Mac. Plain NZ English, no em dashes, no emojis. Open every report with Done, Next, Decision needed.

## Objective

Apply only the critique findings Brad picked, then re-run the kit checks. If Brad has not picked yet, stop and ask him (one question, recommended path first).

## Carried decisions

- Brad rejected Arial for documents (D-DOCFONTS-316-9d2c). The brand fonts rebuild (`00_Governance/Sessions/Prompts/2026-10-29-316-9d2c_BRAND_FONTS_IN_DOCUMENTS.md`) runs before this session. Check it is finished before editing any example page.
- Locked: logo and master files, fonts, colours, Title case of the name, the name never bold.
- `LOGO_CHAPTER.html` is approved: findings 5 (section 7) and 6 change it only with Brad's yes.
- Brad still to decide at review: which findings to fix, approve the image plan, pick the animated mark (recommended Sweep), confirm signature contact details.

## Sources

`00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/DESIGN_CRITIQUE.md` (findings), `00_Governance/Sessions/Checkpoints/2026-10-29-316-9d2c_DESIGN_CRITIQUE_DONE.md`, `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/README.md`.

## Limits

Change only files the picked findings name. Never redraw or recolour the mark; never edit the website, the form, AGENTS.md, CURRENT_DESIGN_GUIDE.md or DESIGN_GUIDE_HISTORY.md; never git add `01_Brand_System/Current/fonts/` or `fonts-local/`; no subagents unless Brad says so; port 18309. Headless Chrome at 375 px renders wider than 375: use the built-in browser at 375 px for phone checks.

## Checks

`TESTS/kit_check.html` (375 and 1200 px) and `TESTS/wrap_check.html` after the fixes; look at each changed page by eye at both widths.

## Approval gate

Fixes stay Review. Brad approves the kit as a whole after this.

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: high. Reason: small, listed edits to a finished kit plus its checks.
