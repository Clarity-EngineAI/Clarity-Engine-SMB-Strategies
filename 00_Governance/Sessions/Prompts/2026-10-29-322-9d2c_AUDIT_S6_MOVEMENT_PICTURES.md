Impeccable full audit, session 6 (movement and pictures): resume Clarity Engine from 00_Governance/NEXT_SESSION.md and run session 6 of the audit.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: e851fc00; Checkpoints/2026-10-29-323-9d2c_AUDIT_S6_DONE.md). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 independent audit, session 6 of 7. Written 29 October 2026 (S322). Status: audit only, nothing approved. Model: Claude Sonnet 5.5, reasoning high, on the Mac. Plain NZ English, no em dashes, no emojis. Open every report with Done, Next, Decision needed.

## Objective

Do session 6 only: the animated mark (three versions, signature GIFs, preview GIFs, social videos), the waiting state, the reduced motion path, the image plan (style guide, prompts, register, inbox), the 24 icons on every ground, the favicon, and the master logo files at every size. Follow the method in `00_Governance/Sessions/Prompts/2026-10-29-317-9d2c_IMPECCABLE_FULL_AUDIT.md`. Read-only: change only the ledger, the session findings file and the handoff files.

## Sources, in order

1. `00_Governance/NEXT_SESSION.md` (top block, by range).
2. `00_Governance/Sessions/Prompts/2026-10-29-317-9d2c_IMPECCABLE_FULL_AUDIT.md` (method, checklist, limits, session table).
3. `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_LEDGER.md` (add rows after "Counts, session 5", before you look at anything) and `AUDIT_S5_EMAIL_SOCIAL.md`.
4. `01_Brand_System/Current/LOGO_BRAND_KIT/` folders `MOTION/`, `IMAGES/`, `ICONS/`, `MASTER_FILES/`, plus `MOVEMENT_RULES.md`, `KIT/motion.js` and `KIT/10-movement.html`. List them with `ls` first.
5. `01_Brand_System/CURRENT_DESIGN_GUIDE.md`.
6. This session's source: `00_Governance/Sessions/Prompts/2026-10-29-321-9d2c_AUDIT_S5_EMAIL_SOCIAL.md`.

## What sessions 1 to 5 learned that helps here

- Serve HTML on port 18309 (`python3 -m http.server 18309 --bind 127.0.0.1` from `01_Brand_System/Current`) and stop it at the end. The browser pane strips styles from files opened from disk.
- No Python image library is installed. Use `ffprobe` and `ffmpeg` (in `/opt/homebrew/bin`) to count frames, read loop flags (`xxd -p file.gif | grep -o 4e45545343415045322e300301....`, last four hex digits: 0000 means loop forever) and tile frames into one picture to look at.
- Finding 5.1: `MOTION/README.md` says the draft `ce-mark-animated-240.gif` has a blank first frame, but frame 0 decoded as the full mark in S322. Check the README's other claims the same way, including `check_results.txt`.
- `MOVEMENT_RULES.md:34`: "Nothing loops except the waiting state." Check every GIF and video against it.
- Reduced motion was never checked (session 1 row 42, `KIT/motion.js`): try the DevTools emulation tool (`mcp__chrome-devtools__emulate`) or read `motion.js` and its `prefers-reduced-motion` rule.
- Read sizes and colours mechanically, then look by eye. A source read is not a visual check.
- Same faults to look for: internal codes and build notes in reader text, "a example" grammar, file paths in alt text, unconfirmed approval wording.
- Never `git add` `01_Brand_System/Current/fonts/` or `fonts-local/`. No helper agents unless Brad says so. Do not run any ChatGPT image prompt (that is outward-facing and needs Brad).

## Output

`00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S6_MOVEMENT_PICTURES.md` (starts "In plain words:"), the updated `AUDIT_LEDGER.md` with row counts (listed, looked at, findings, not checked), normal close-out, and the session 7 prompt (across all media, Opus 5.5).

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: high. Reason: frame-by-frame and size-by-size checks of finished files, no building.
