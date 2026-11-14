Impeccable full audit, session 7 (across all media): resume Clarity Engine from 00_Governance/NEXT_SESSION.md and run session 7 of the audit.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: 6d38c35e; Checkpoints/2026-10-29-324-9d2c_AUDIT_S7_DONE.md). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 independent audit, session 7 of 7 (the last). Written 29 October 2026 (S323). Manifest: see the S323 entry in `00_Governance/PROJECT_MANIFEST.md`. Status: audit only, nothing approved. Model: Claude Opus 5.5, reasoning high, on the Mac. Plain NZ English, no em dashes, no emojis. Open every report with Done, Next, Decision needed.

## Objective

Session 7 only: the same thing used the same way everywhere. Does one rule hold on the web, in the Word file, on the slide, in the email and in the movement and picture files? Find contradictions between kit pages, the rule files, the style guides and the live work. Check tone and wording in every medium against the voice page. Then rank all findings from sessions 1 to 7 into one fix list. Read-only: change only the ledger, a session 7 findings file and the handoff files.

## Sources, in order

1. `00_Governance/NEXT_SESSION.md` (top block, by range).
2. `00_Governance/Sessions/Prompts/2026-10-29-317-9d2c_IMPECCABLE_FULL_AUDIT.md` (method, session table, "After session 7").
3. `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_LEDGER.md` and `AUDIT_S1_KIT_PAGES.md` to `AUDIT_S6_MOVEMENT_PICTURES.md`.
4. Rule files under `01_Brand_System/Current/LOGO_BRAND_KIT/`: `LOGO_RULES.md`, `MOVEMENT_RULES.md`, `HTML_EMAIL_STANDARD.md`, `SENTENCE_WRAP_RULE.md`, `IMAGES/IMAGE_STYLE_GUIDE.md`, `ICONS/ICON_REGISTER.md`, and the voice page in `KIT/`.
5. `01_Brand_System/CURRENT_DESIGN_GUIDE.md`.
6. This session's source: `00_Governance/Sessions/Prompts/2026-10-29-322-9d2c_AUDIT_S6_MOVEMENT_PICTURES.md`.

## Leads from session 6 to follow across media

- The lockup is not cleared for public use (`MASTER_FILES/README.md:3`, `LOGO_RULES.md:15`), yet sits in `EMAIL_SIGNATURE/signature.html:11`, `KIT/examples/email/newsletter.html:21`, `TEMPLATES/build_word.js:70`, `TEMPLATES/build_slides.js:48` and others. List every place, by `grep -rn ce-lockup`.
- Movement words disagree: waiting state "light up" versus dims; Sweep 2.2 s versus waiting 1.6 s; "nothing loops" versus looping previews.
- Colour: does "one gold thing per view" hold in the pictures prompts, the slides, the social pieces and the website?
- Fonts: Arial as a hidden email backup only (D-DOCFONTS-316-9d2c) versus what readers actually see (finding 5.2).

## Method notes

- Add ledger rows before looking (one row per rule checked across media). Report counts: listed, looked at, findings, not checked.
- Quote both sides of every contradiction with file and line. Search mechanically (`grep -rn`), never from memory.
- Server, if needed: port 18309 from `01_Brand_System/Current`; stop it at the end. Never `git add` `01_Brand_System/Current/fonts/` or `fonts-local/`. No helper agents unless Brad says so.

## Output

`00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S7_ACROSS_MEDIA.md` (starts "In plain words:"), the updated ledger, one ranked fix list for all seven sessions with a recommended order, normal close-out, and the next prompt: Brad reviews the fix list (approval gate). No fixes in this session.

Recommended next-session model: Claude Opus 5.5. Reasoning level: high. Reason: comparing rules across many files and ranking all findings needs careful judgement.
