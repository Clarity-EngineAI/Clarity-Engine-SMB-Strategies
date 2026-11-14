Audit fix review and safety fixes: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: c9eaf9d5, 2f3cae89; Checkpoints/2026-10-29-325-9d2c_F1_SAFETY_DONE.md). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 close. Written 29 October 2026 (S324). Manifest: see the S324 entry in `00_Governance/PROJECT_MANIFEST.md`. Status: audit closed, nothing approved. Model: Claude Sonnet 5.5, reasoning high, on the Mac. Plain NZ English, no em dashes, no emojis. Open every report with Done, Next, Decision needed.

## Objective

Brad confirmed the recommended path in chat on 29 October 2026 (D-AUDITORDER-324-9d2c): decisions D1 to D5 first, then fix sessions F1 to F6 in order. This permits F1 only after D1 to D5 are answered; each later fix session still needs his review of the one before. Do not ask him to confirm the order again.

1. Show Brad `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_SUMMARY.md` and get his answer on decisions D1 to D5. Record each answer with a decision ID in the manifest and `00_Governance/PROJECT_SCOPE_SUMMARY.md`.
2. Only after D1 to D5 are answered: run F1 (safety first) as listed in the summary. Nothing else.

## Sources, in order

1. `00_Governance/NEXT_SESSION.md` (top block).
2. `AUDIT_SUMMARY.md`, then `AUDIT_S7_ACROSS_MEDIA.md`, then the session files it links, only for the findings F1 touches (5.1, 6.1, 6.2, 7.2, 4.4, 2.20, 3.15, 6.7).
3. `01_Brand_System/Current/LOGO_BRAND_KIT/LOGO_RULES.md`, `MOTION/README.md`, `EMAIL_SIGNATURE/`, `TEMPLATES/build_word.js`, `TEMPLATES/build_slides.js`.

## Approval gate

- Brad's confirmation of the order permits F1 only. Each later fix session needs his review of the one before.
- Changing AGENTS.md, `CURRENT_DESIGN_GUIDE.md` or `DESIGN_GUIDE_HISTORY.md` (F2) needs Brad's explicit yes on D1.
- Saving the website and form folders to git (part of F1) needs Brad's yes on what to include; never `git add` `01_Brand_System/Current/fonts/` or `fonts-local/`.
- No sending, publishing or installing.

## Checks

- After switching templates to the mark only: `grep -rn ce-lockup` over `EMAIL_SIGNATURE/`, `KIT/examples/email/`, `TEMPLATES/` returns 0 hits outside comments; rebuild Word and slides and open them.
- After the Burst script fix: frame counts per option match their length; brightness per frame shows no second dip.

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: high. Reason: a short review with Brad, then bounded fixes to known files.
