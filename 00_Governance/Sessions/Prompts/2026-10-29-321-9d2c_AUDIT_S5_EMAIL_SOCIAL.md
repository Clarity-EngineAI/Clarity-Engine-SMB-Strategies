Impeccable full audit, session 5 (email, social and screen backgrounds): resume Clarity Engine from 00_Governance/NEXT_SESSION.md and run session 5 of the audit.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: 315a9efe; Checkpoints/2026-10-29-322-9d2c_AUDIT_S5_DONE.md). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 independent audit, session 5 of 7. Written 29 October 2026 (S321). Status: audit only, nothing approved. Model: Claude Sonnet 5.5, reasoning high, on the Mac (Mail and a browser must open the emails). Plain NZ English, no em dashes, no emojis. Open every report with Done, Next, Decision needed.

## Objective

Do session 5 only: the newsletter email, both email signatures, the social posts and banners, the business card, the video call background, and the HTML email standard. Follow the method in `00_Governance/Sessions/Prompts/2026-10-29-317-9d2c_IMPECCABLE_FULL_AUDIT.md`. Read-only: change only the ledger, the session findings file and the handoff files.

## Sources, in order

1. `00_Governance/NEXT_SESSION.md` (top block, by range).
2. `00_Governance/Sessions/Prompts/2026-10-29-317-9d2c_IMPECCABLE_FULL_AUDIT.md` (method, checklist, limits, session table).
3. `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_LEDGER.md` (add rows after "Counts, session 4", before you look at anything) and `AUDIT_S4_PRINT.md`.
4. `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/examples/` (newsletter, `email/`, signature, signature-preview, social, business-card, video-background), `EMAIL_SIGNATURE/`, `HTML_EMAIL_STANDARD.md`. List them with `ls` first.
5. `01_Brand_System/CURRENT_DESIGN_GUIDE.md`; D-DOCFONTS-316-9d2c (brand fonts in documents, no Arial). Emails are the one place a named fallback font is expected; check what the standard says rather than flagging it on sight.
6. This session's source: `00_Governance/Sessions/Prompts/2026-10-29-320-9d2c_AUDIT_S4_PRINT.md`.

## What sessions 1 to 4 learned that helps here

- The browser pane strips styles from files opened from disk. Serve HTML on port 18309 (`python3 -m http.server 18309 --bind 127.0.0.1` from `01_Brand_System/Current`), and stop it at the end.
- Shared phone rules in `KIT/examples/ex.css` print a "Swipe sideways" hint (finding 4.1). Social and banner pieces use the same box; check whether the hint shows in any exported or screenshot version.
- Fonts not installed on a reader's computer get swapped quietly (finding 4.4). For email, check what a reader sees without the brand fonts: that is the normal case.
- A long-running app may not see newly installed fonts. Restart it before judging fonts.
- Read fonts and sizes mechanically, then look by eye. A source read is not a visual check.
- Same faults to look for: Arial or Helvetica where the brand fonts belong, internal codes in reader text, build and draft labels, "a example" grammar, file paths in alt text (finding 4.5), curly-brace placeholders with no guide (4.8).
- Sending a test email is outward-facing: ask Brad first. Opening a saved email file locally is fine.
- Never `git add` `01_Brand_System/Current/fonts/` or `fonts-local/`. No helper agents unless Brad says so.

## Output

`00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S5_EMAIL_SOCIAL.md` (starts "In plain words:"), the updated `AUDIT_LEDGER.md` with row counts (listed, looked at, findings, not checked), normal close-out, and the session 6 prompt (movement and pictures).

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: high. Reason: careful looking at emails and social pieces in their real apps, no building.
