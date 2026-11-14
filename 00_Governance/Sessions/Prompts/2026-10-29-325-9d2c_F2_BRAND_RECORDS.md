Brand records fix (F2): resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: 791045c2, 31598267; Checkpoints/2026-10-29-326-9d2c_F2_RECORDS_DONE.md). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 fixes, F2. Written 29 October 2026 (S325). Manifest: S325 entry in `00_Governance/PROJECT_MANIFEST.md`. Status: F1 done, waiting on Brad's review. Model: Claude Sonnet 5.5, reasoning high, on the Mac. Plain NZ English, no em dashes, no emojis. Open every report with Done, Next, Decision needed.

## Objective

First ask Brad whether F1 (the email signature) is reviewed and fine. Only then run F2 from `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_SUMMARY.md`: make the kit the one current brand in every record (7.1, 2.2); write the colour decision; mark `CONFLICTS.md` superseded; fix the record errors (5.1 README already fixed in S325, 6.7 already fixed, 7.4 font line).

## Decisions to follow (S325, in `00_Governance/PROJECT_SCOPE_SUMMARY.md`)

- D-ONEBRAND-325-9d2c: permits changes to AGENTS.md, `01_Brand_System/CURRENT_DESIGN_GUIDE.md` and `DESIGN_GUIDE_HISTORY.md`. Keep retained versions; never overwrite history.
- D-LOGOLICENCE-325-9d2c and D-FONTLICENCE-325-9d2c: Brad settles licences himself. Remove any "not safe to use" or "not cleared for public use" wording about the logo or fonts from rules and file comments (for example `LOGO_RULES.md` line 15 and the comment in `MASTER_FILES/svg/ce-lockup-*.svg`). Do not add licence notes anywhere. Do not mention licences to Brad.
- D-ANIMMARK-325-9d2c: Sweep. D-CONTACT-325-9d2c: m +64 22 854 9696, e brad@clarityengine.co.nz.

## Sources, in order

1. `00_Governance/NEXT_SESSION.md` top block.
2. `AUDIT_SUMMARY.md`, then `AUDIT_S7_ACROSS_MEDIA.md` (7.1, 7.4) and `AUDIT_S2_WEBSITE.md` (2.2).
3. AGENTS.md design section, `01_Brand_System/CURRENT_DESIGN_GUIDE.md`, `DESIGN_GUIDE_HISTORY.md`, `01_Brand_System/Current/` records (`values.md`, `CONFLICTS.md`, `LOGO_RULES.md`).

## Approval gate

- F2 only. F3 waits for Brad's review of F2.
- No website restyle (F4 needs website scope). No sending, publishing or installing.
- Never `git add` `01_Brand_System/Current/fonts/` or `fonts-local/`.

## Checks

- `grep -rn "Satoshi\|Instrument Sans\|ffd64e"` over AGENTS.md and the pointer files: only history lines remain, each marked retired.
- Every changed pointer resolves to a file that exists.

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: high. Reason: careful edits to a small set of record files with cross-checks.
