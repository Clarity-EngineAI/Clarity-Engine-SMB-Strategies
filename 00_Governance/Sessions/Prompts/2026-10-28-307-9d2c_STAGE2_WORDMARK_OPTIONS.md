Wordmark options: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 2. Manifest v4.44. Status: Stage 1 accepted by Brad in chat 28 October 2026 (D-LOGOAUDIT-307-9d2c). Stage 2 authorised to start. Model: Claude Opus 5.5, reasoning high, Mac. Plain NZ English, no em dashes, no emojis; open the report with Done, Next, Decision needed.

Objective: three to four genuinely different wordmark and lockup directions, shown beside the real mark, Brad picks one. Follow "Stage 2" in the full prompt `00_Governance/Sessions/Prompts/2026-10-28-307-9d2c_LOGO_WORDMARK_BRAND_KIT.md` (rules, banned fonts, Pangram pack folder, licence notes, outputs in `01_Brand_System/Current/LOGO_BRAND_KIT/WORDMARK_OPTIONS/`).

Read first: `01_Brand_System/Current/LOGO_BRAND_KIT/AUDIT/DEFECTS.md` (Stage 1 findings), then `AUDIT/AUDIT_SHEET.html` from a local server.

Carry from Stage 1:
- Show the mark from `01_Brand_System/Current/LOGO_BRAND_KIT/SOURCE_VECTOR/ce-logomark-black-rotated.svg` (and the white one), the original vector Brad supplied, with whole-pixel width and height; never the 1987 px PNG. It is Review until Brad approves it as master; do not edit that folder.
- The rays merge below about 64 screen pixels. Show small sizes honestly and note the minimum size.
- Never use `<b>` or a weight that is not loaded; no faked bold.
- Reuse `TESTS/run_tests.sh` and `analyse.html` methods for checks. Use your own local server port (8765 and 8791 are used by other programs).

Approvals: Kōwhai approved in chat (not written up). PP Frama and PP Neue Montreal locked. Nothing else approved.
Blockers: none for Stage 2. Defect 8 is answered by the original vector; its approval as master belongs to Stage 3.
Constraints: never redraw, recolour or simplify the mark; never edit the website, form, `AGENTS.md`, `CURRENT_DESIGN_GUIDE.md`, `DESIGN_GUIDE_HISTORY.md`; never `git add` `01_Brand_System/Current/fonts/` or `fonts-local/`; no subagents unless Brad says so.
Checks: ray thickness and optical weight against the name, x-height, spacing, 16 to 24 px legibility, licence needs per option.
Approval gate: Brad picks a direction. Then Stage 3.
Recommended next-session model: Claude Opus 5.5. Reasoning level: high. Reason: type and logo judgement every later file depends on.
