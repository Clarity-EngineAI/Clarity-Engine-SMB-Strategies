Impeccable full audit: resume Clarity Engine from 00_Governance/NEXT_SESSION.md and run the audit in this file.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: 6d38c35e; Checkpoints/2026-10-29-324-9d2c_AUDIT_S7_DONE.md). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 independent audit. Written 29 October 2026 (S317). Status: audit only, nothing approved. Model: Claude Sonnet 5.5, reasoning high, on the Mac (Opus 5.5 for session 7 only). Plain NZ English, no em dashes, no emojis. Open every report with Done, Next, Decision needed. This audit runs over several sessions: do one session's scope (below), then stop and hand off.

## Objective

Use the `impeccable` skill (audit and critique commands) to look at every piece of Clarity Engine design, in every medium, and record what is wrong, what is missing and what is inconsistent. Nothing is to be missed. Finding nothing in a medium is a result only if the coverage ledger (below) shows every item in it was looked at.

This is a read-only audit. Do not fix anything, redraw anything or approve anything. Fixes are a later session, after Brad has read the findings.

## Read first, in this order

1. `00_Governance/NEXT_SESSION.md` (top block only, read by range).
2. This file.
3. `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/FIXES_RECORD.md` (what was just fixed, and what was held).
4. `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/DESIGN_CRITIQUE.md` and `IMPECCABLE_SECOND_OPINION.md` (earlier findings: do not repeat them, but do check they are really fixed).
5. `01_Brand_System/CURRENT_DESIGN_GUIDE.md` and `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/README.md` (the standards the work is judged against).
6. `01_Brand_System/Current/CONSUMERS.md` and `ASSET_REGISTER.md` (what exists and who uses it).

## Fixes to confirm first (session 1)

An earlier status note listed these as "edited, not checked" or "not started". S317 made every one of them (see `FIXES_RECORD.md`), so session 1 confirms each by looking, then records it in the ledger as confirmed or still faulty. Check each at 375 and 1200 px.

| Item | Where | What to confirm |
|---|---|---|
| Critique 4, cover contents squeezed | `KIT/index.html` | Descriptions sit under each title, not one word per line |
| Critique 5, build wording and file names | `KIT/04-type.html`, `KIT/examples/signature.html`, `KIT/08-examples.html`, `KIT/examples/setup-plan.html` | No "three Brad found", no "draft by an earlier session", no file names in body text |
| Critique 11, "fonts need a backup" section | `KIT/04-type.html` | Now a note under "The four styles", not two stray lines |
| Second opinion 1, 4, 5, 6 | `KIT/07-applications.html`, `KIT/kit.css`, `KIT/examples/ex.css`, `KIT/01-idea.html`, `KIT/09-icons.html`, `KIT/10-movement.html` | Short page 07; phone menu one scrolling row; sideways scroll on scaled examples; plain rows not boxes; icons in fours; no open choice on chapter 10 |
| Critique 1, preview pictures | `KIT/08-examples.html`, `KIT/examples/thumbs/` | One picture per example, correct example, sensible crop |
| Critique 3, signature real details | `KIT/examples/signature.html`, `signature-preview.html` | Fields shown, no real phone or email |
| Critique 7, large figures | `KIT/examples/setup-plan.html` | "8 / 3 / 40" in the large figure style |
| Critique 9, repeated headline | `KIT/examples/flyer.html`, `KIT/examples/social.html` | Different message from the website |
| Critique 11, lone card and white block | `KIT/examples/colour-in-use.html`, `KIT/examples/newsletter.html` | Seventh card spans its row; no white block under the email |

Pages not yet looked at by eye after the S317 edits: `04-type.html`, the signature page, colour in use, the newsletter page, and most pages at 375 px.

## Fixed by the brand (do not critique, only check they are applied correctly)

Logo and master files, PP Frama and PP Neue Montreal (no bold, Regular and Medium and Italic only), the colour set in `01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/values.md`, "Clarity Engine" in Title case and never bold. Brad rejected Arial for documents (D-DOCFONTS-316-9d2c): Arial is allowed only as a hidden email backup. Judge whether they are used correctly, never whether they should change.

## The coverage ledger (the way nothing gets missed)

Before looking at anything, make `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_LEDGER.md`: one row per file or screen, built by listing the folders mechanically (`ls`, not memory). Columns: medium, path, how it was checked (eye at 375 px, eye at 1200 px, measured, opened in the real app, not possible), result (clean, finding with a number, not checked and why). Add rows before you start a medium, not after. A medium is finished only when every row has a result. Report the row counts (listed, looked at, findings, not checked) at the end of every session. A row marked "not possible" must say what would make it possible.

## Media and sessions

Do one session at a time. Each session ends with the ledger saved, a findings file for that session, and a handoff.

| Session | Media | Where to find them |
|---|---|---|
| 1 | The brand kit web pages: cover, chapters 01 to 10, logo chapter, 13 example pages, newsletter email page | `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/` and `../LOGO_CHAPTER.html` |
| 2 | The public website: every page, every state, forms, navigation, footer, blog pages, guides, setups, cheat sheets, downloads, privacy, contact, pricing, 404 | Current site is `01_Brand_System/Website_v8_1_TypeUI_Working_Copy` (confirm against the memory note "Website current state" and the manifest before starting). Read the older `Website_Mockup_v3` only to confirm it is not the current site. |
| 3 | The discovery form and the other web applications: every step, every error and empty state, the keyboard route, the "I don't know yet" answers, the save and resume behaviour | `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/` and any other app listed in `PROJECT_MANIFEST.md` |
| 4 | Print and office documents: the Word files (setup plan, letter, cheat sheet), the PowerPoint file (all nine layouts), the PDF cheat sheets, the A4 examples in print preview, a real print proof if one can be made | `01_Brand_System/Current/LOGO_BRAND_KIT/TEMPLATES/` and the PDFs in the website downloads folder |
| 5 | Email, social and screen backgrounds: newsletter, both signatures, social posts and banners, business card, video call background, the HTML email standard | `KIT/examples/`, `EMAIL_SIGNATURE/`, `HTML_EMAIL_STANDARD.md` |
| 6 | Movement and pictures: the animated mark (three versions), social videos, the waiting state, the reduced motion path, the image plan (style guide, prompts, register), icons (24, every ground), favicon, master logo files at every size | `MOTION/`, `IMAGES/`, `ICONS/`, `MASTER_FILES/` |
| 7 | Across all media: the same thing used the same way everywhere. Does one rule hold on the web, in the Word file, on the slide and in the email? Contradictions between kit pages, the style guide and the live work. Tone and wording in every medium against the voice page. Opus 5.5. | The ledger and the findings from sessions 1 to 6 |

## What to look for in every session

Use these as the checklist for each item, in this order:

1. Does it follow the standard it claims to follow (colour, type, spacing, logo clear space, one gold thing per view)?
2. Hierarchy, spacing, alignment and rhythm, at phone width (375 px) and desktop (1200 px) for screen work, at A4 for print work.
3. Words: plain NZ English, no jargon, no build notes, no draft or approval labels on reader pages (AGENTS.md), no em dashes.
4. Accessibility: contrast measured not guessed, tap targets 44 px, focus visible, text size, colour never the only signal, alt text, reading order, Reduce motion respected.
5. States: empty, error, loading, disabled, long text, very short text, many items, one item.
6. Does it work for the real reader (a business owner with no AI knowledge), including a person who arrives with a job and not a topic?
7. Does it do what it claims? Click, open or run it. A page that describes a behaviour is not the behaviour.
8. Anything missing: a page, state, size or medium that should exist and does not.
9. Run the `impeccable` automatic detector where the medium is HTML, and say if it ran in a reduced mode. A reduced run is an undercount, never a clean result.

## How to run each session

- Take the ledger rows first, then work through them in order. Do not start a second medium in the same session.
- Look at the real thing. A source read is not a visual check. For screens use the built-in browser at 375 and 1200 px (headless Chrome at 375 renders wider than 375). For print, open the real file and export to PDF. For Word and PowerPoint, open them in the real app.
- Measure what can be measured: contrast ratios, tap target sizes, text sizes, widths, line lengths.
- Write each finding with: the exact path and line or screen, what is wrong, why it matters to the reader, a suggested fix in one line, and how serious it is. Quote the line. Number findings per session (for example 3.12 for session 3, finding 12).
- Quote the line that would prove you wrong. If you claim something is missing, show the search and what it covered.
- No helper agents unless Brad says so in this session. Port 18309 for any local server. Never `git add` `01_Brand_System/Current/fonts/` or `fonts-local/`.

## Limits

Read-only. Change only the ledger, the session findings file and the handoff files. Never edit the kit, the website, the form, AGENTS.md, CURRENT_DESIGN_GUIDE.md or DESIGN_GUIDE_HISTORY.md. Do not approve, publish, send or install anything. Do not claim a medium is clean without a complete ledger for it.

## Output per session

- `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/AUDIT_S<n>_<MEDIUM>.md`: findings for that session, ranked, in plain words, starting "In plain words:" and one sentence.
- `AUDIT_LEDGER.md`: updated and saved.
- Normal close-out per AGENTS.md (manifest, checkpoint, next-session prompt, NEXT_SESSION.md) and the routine save under `CE-130_ROUTINE_SAVING_POLICY.md`.
- The next session's prompt is the next row of the table above, with this file's name in its Sources line.

## After session 7

Write `AUDIT_SUMMARY.md`: the findings in order of seriousness, grouped by theme, with a recommended fix order and the coverage counts for every medium. Then stop. Brad reads it and decides what is fixed.

## Approval gate

The audit changes nothing and approves nothing. Brad reads the summary, picks fixes and approves anything that needs approval.

Recommended next-session model: Claude Sonnet 5.5 (Opus 5.5 for session 7). Reasoning level: high. Reason: careful looking and measuring, with one cross-medium judgement at the end.
