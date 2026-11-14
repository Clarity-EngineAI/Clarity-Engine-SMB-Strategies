Kit and templates fix (F3): resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: 0c8c4e24; Checkpoints/2026-10-29-327-9d2c_F3A_KIT_DONE.md). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 fixes, F3. Written 29 October 2026 (S326). Manifest: S326 entry in `00_Governance/PROJECT_MANIFEST.md`. Status: F2 done, waiting on Brad's review. Model: Claude Sonnet 5.5, reasoning high, on the Mac. Plain NZ English, no em dashes, no emojis. Open every report with Done, Next, Decision needed.

## Objective

Brad confirmed F2 (brand records) fine in chat on 29 October 2026 and asked for F3. Run F3 from `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_SUMMARY.md` (line starting "F3. Kit and templates"). F3 is large: before starting, give Brad the size in the shape "About N files, about N minutes, helpers: yes/no. Go?" and split it into two sessions if it will not fit.

## Decisions to follow

- D-ONEBRAND-325-9d2c: the kit in `01_Brand_System/Current/` is the one current brand. Start at `01_Brand_System/CURRENT_DESIGN_GUIDE.md`.
- D-LOGOLICENCE-325-9d2c, D-FONTLICENCE-325-9d2c: Brad settles licences. Add no licence notes. Do not raise licences with Brad.
- D-ANIMMARK-325-9d2c: Sweep. D-CONTACT-325-9d2c: m +64 22 854 9696, e brad@clarityengine.co.nz.

## Sources, in order

1. `00_Governance/NEXT_SESSION.md` top block.
2. `AUDIT_SUMMARY.md` F3 line, then each named finding in `AUDIT_S1` to `AUDIT_S7` in the same folder.
3. `01_Brand_System/CURRENT_DESIGN_GUIDE.md` and the records it links.

## Approval gate

- F3 only. F4 (website restyle) needs website scope from Brad.
- No sending, publishing or installing.
- Never `git add` `01_Brand_System/Current/fonts/` or `fonts-local/`.

## Checks

- Each fixed finding re-checked the way the audit found it (print preview for 4.1, Word for 4.3, 375 px for phone layouts).
- Kit check script `kit_check.js` and wrap check still pass.

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: high. Reason: many bounded fixes to known kit and template files.
