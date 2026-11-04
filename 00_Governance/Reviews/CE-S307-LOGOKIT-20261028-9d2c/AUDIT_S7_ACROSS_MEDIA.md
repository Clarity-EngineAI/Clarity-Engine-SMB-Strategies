In plain words: the new brand kit is consistent with itself, but two different brands are both still called "current", the logo with the name is taught everywhere while it is not cleared for public use, and the moving logo, fonts, contact details and the way the business is described each say different things in different places.

# Audit session 7: across all media

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 independent audit, session 7 of 7 (S324). 29 October 2026. Claude Opus 5.5, no helper agents. Read-only: only this file, `AUDIT_SUMMARY.md`, the ledger and the handoff files were changed. Nothing approved.

**Done:** 25 rules checked across every medium by mechanical search (`grep -rn` over the kit, templates, signature, website, discovery form and rule files), both sides of each contradiction quoted; tone checked against the voice page (`KIT/01-idea.html`); all 105 findings from sessions 1 to 7 ranked in `AUDIT_SUMMARY.md`. Ledger rows 225 to 249.

**Next:** Brad reads `AUDIT_SUMMARY.md` and confirms the fix order (approval gate).

**Decision needed:** yes, see the summary. The first is 7.1: confirm the new kit is the one current brand.

**Not checked:** no new screen, print or app checks; this session compared words and rules. Where a finding depends on how something looks, it cites the earlier session that saw it.

Paths below are under `01_Brand_System/Current/LOGO_BRAND_KIT/` unless they start with `01_Brand_System/`, `02_Discovery/` or `AGENTS.md`.

## Findings, most serious first

**7.1 Two brands are both called "current" (serious, root cause).**
- Side one: `AGENTS.md:205` "Current project design guide: `01_Brand_System/CURRENT_DESIGN_GUIDE.md`", which links the v1.0 guide. Its readme says "It specifies Satoshi Medium headings and Instrument Sans reading text" (`Approved_Library/Web_and_Print_Style_Guide_v1.0/README.md:15`), and its text uses `#ffd64e`, `#f9f6f0` and `#cec8f4`.
- Side two: `01_Brand_System/Current/FONT_DECISION.md` "Clarity Engine fonts: locked" (PP Frama, PP Neue Montreal), and `KIT/README.md:22` "Brad approved Direction A in chat; the formal colour write-up is still queued" (Kōwhai `#FCBB20`).
- The records in `Current/` still lean to the old side: `COLOUR_IDENTITY/DIRECTION_A/values.md:3` "Proposal only."; `CONFLICTS.md:11` "Recommend: #ffd64e everywhere."; `CONFLICTS.md:46` "keep the mark and type the name beside it, as the website does"; `BS1-draft-2/BRAND_SYSTEM.md` uses `#ffd64e` four times.
- Why it matters: the website, the form and the five cheat sheet PDFs follow the old guide faithfully (findings 2.1, 3.1, 4.2). They are not careless; they follow the pointer AGENTS.md gives every session. Until one record says which brand is current, any new session can rebuild in the old brand.
- Fix: Brad confirms in writing that the new kit (`01_Brand_System/Current/`) is the current brand; then one session updates the pointer chain (AGENTS.md design section, `CURRENT_DESIGN_GUIDE.md`, `DESIGN_GUIDE_HISTORY.md`), writes the colour decision, sets `values.md` to Approved and marks `CONFLICTS.md` superseded. AGENTS.md and the design guide files need Brad's yes to change.

**7.2 The logo rules forbid the lockup in public, then tell you to use it everywhere (serious).** Extends 6.2.
- `LOGO_RULES.md:15` "Do not put the lockup (mark plus name) on anything public until either a Logo Licence is bought". Same file, `:29` "Website, web app, form | `MASTER_FILES/svg/ce-lockup-black.svg`", `:30` "Email, Word, PowerPoint ... `ce-lockup-<colour>-<size>px@2x.png`", `:135` "Email signature: lockup PNG, 48 px tall."
- `HTML_EMAIL_STANDARD.md:62` "Until it is, the lockup is not used in public", while its own examples at `:18` and `:47` use the lockup.
- Every use found by `grep -rn ce-lockup`: the cover and all 9 chapter pages; all 14 example pages in `KIT/examples/` (business card, flyer, letter, setup plan, social and the rest); `KIT/examples/email/newsletter.html:21` and `:58`; `KIT/examples/signature-preview.html:11`; `EMAIL_SIGNATURE/signature.html:11`; `TEMPLATES/build_word.js:70`; `TEMPLATES/build_slides.js:48`. The website and form use neither: they show an old mark PNG (2.16, 3.1).
- Why it matters: anyone following the "Which file to use" table breaks the font licence on the first email, letter or slide sent.
- Fix: until the Logo Licence is settled, the table in section 2 says "mark only" for anything public, and the signature, newsletter, Word and slide templates switch to `ce-mark-*`. The kit's own headers can keep the lockup while the kit stays internal.

**7.3 Four sources describe the moving logo differently (moderate).** Extends 5.1, 6.9, 6.10.
- Looping: `MOVEMENT_RULES.md:34` "Nothing loops except the waiting state." `KIT/10-movement.html:243` "Loop anything except the waiting state and the animated mark's three plays." `MOTION/README.md:10` "loops, for the kit page only." `EMAIL_SIGNATURE/signature.html:26` uses the draft GIF that loops forever.
- Direction: `MOVEMENT_RULES.md:24` "The 27 rays brighten in turn"; `KIT/10-movement.html:161` "light up in turn"; `:206` "Rays brighten in turn". The code dims them: `KIT/kit.css:186` `35%{opacity:.25}`.
- Timing: `MOTION/README.md:16` Sweep "2.2 seconds. Same shape as the kit waiting state"; `KIT/kit.css:185` "1.6s"; `KIT/10-movement.html:207` "Under 2.2 seconds", while Sweep is exactly 2.2.
- Reduce motion: `MOVEMENT_RULES.md:32` "`prefers-reduced-motion: reduce` turns all of it off". An email GIF or a social video cannot do that, and no rule says what to do instead (for example, few plays and a still last frame).
- Status: `KIT/kit.css:181` still calls the waiting state a "proposal".
- Fix: one short rewrite of the movement section in all three files after Brad picks the mark (recommended Sweep).

**7.4 The font rule and what readers actually see differ in five media (moderate).** Extends 4.4, 5.2.
- Rule: `FONT_DECISION.md:41` brand fonts for documents; `KIT/04-type.html:81` "Email lists Arial as a hidden backup".
- Seen in earlier sessions: email shows Arial to almost every reader (5.2); website DM Sans, Satoshi and Instrument Sans (2.1); form Helvetica and Arial, its reports Helvetica and Liberation Sans (3.1, 3.2); cheat sheet PDFs DM Sans and Space Grotesk (4.2); Word and PowerPoint only on a computer with the fonts installed (4.4); slide bullets Arial (4.12). Only the kit pages and PDFs made on Brad's Mac show the brand fonts.
- Also: `FONT_DECISION.md:16` still reads "Fallback ... (Word, Google Docs, email ...): Arial." It is replaced lower down (`:41`), but a reader of the table alone gets the old rule.
- Fix: a plain "what each reader sees" line per medium in `04-type.html`; strike through or move line 16. The real fix waits on the font licence terms.

**7.5 Four different answers to "how do I contact Clarity Engine?" (moderate).** Extends 1.7, 2.4, 3.11, 5.3, 5.12.
- `EMAIL_SIGNATURE/signature.html`: real "brad@clarityengine.co.nz" and "+64 22 854 9696" (not confirmed by Brad).
- Discovery form `web/index.html`: "support@clarityengine.co.nz" (6 times); `web/app.js`: both "support@" and "brad@".
- Website: no email or phone anywhere (2.4).
- Kit examples, Word and slides: fields `{{clarity.email}}` and `{{clarity.phone}}`.
- Fix: Brad confirms one public email and phone; every medium uses those, or fields until then.

**7.6 The business is described differently on the website (moderate).**
- Voice page `KIT/01-idea.html`: "Clarity Engine sets up AI properly for small New Zealand businesses, teaches the team to use it on the jobs they already do, and keeps improving it with them."
- Website `about.html:3`: "Clarity Engine is an independent AI consultancy for small and medium businesses. We set up and optimise AI around your business knowledge". "Optimise" is in the voice page's own "Not us" example; "consultancy" is a corporate word.
- Old cheat sheet PDFs: "BUSINESS, SWITCHED ON." (4.2).
- Fix: one plain description from the voice page, reused on the website, PDFs and any "about" text.

**7.7 The name is written in capitals outside the kit (moderate).**
- Rule: `LOGO_RULES.md:92` "Title case: "Clarity Engine". Never all capitals"; voice page: do not "Write the name in capitals or bold in a sentence."
- Found: 21 website labels such as "CLARITY ENGINE / CONTACT" (`contact.html:2`, `about.html:2`, `pricing.html:2`); form report `outputs.py:391` `"CLARITY ENGINE", 12, weight="bold"` (capitals and bold). Kit, templates and signature: 0.
- Fix: in the website restyle and the form report fix.

**7.8 One tap size rule is missing, and every medium misses it (moderate).**
- `KIT/06-buttons.html:128` "Make every control at least 48 px tall"; `KIT/kit.css:49` menu links 44 px. Nothing says what a plain text link needs.
- Measured short: kit footer links 23 px (1.8), website links 18 to 22 px (2.14) and phone menu 37 px (2.11), form tick rows 23 px (3.8), newsletter stop link 14 to 15 px (5.8), movement video links 16 px (6.13).
- Fix: one rule (44 px for links, 48 px for buttons and fields) in `06-buttons.html` and `HTML_EMAIL_STANDARD.md`, then one sweep.

**7.9 The website breaks the logo size and colour rules (low, inside the restyle).**
- `LOGO_RULES.md:59` "Screen, lockup or mark alone | 32 px"; website `style.css` `.brand-mark{width:25px}` and `{width:22px}`.
- `HTML_EMAIL_STANDARD.md:14` "Never `filter: invert(1)`"; website `style.css` `.brand-mark{filter:invert(1)}`.
- Signature: mark shown at 72 px (`signature.html:26`) while `LOGO_RULES.md:135` says 48 px and `MOTION/README.md:9` makes the new files "for showing at 48 px" (5.1).

**7.10 Thick accent side bars in three media (low).** `05-layout.html` says lines are 1 px and never decorate. Found: kit `kit.css:160` 4 px (1.10), website 3 to 5 px (2.15), form four places (3.16). One decision for all three.

**7.11 The gold rule is worded four ways (low).** `values.md:26` "One kōwhai moment per view: one button, or one band"; `MOVEMENT_RULES.md:19` "One Kōwhai band per page"; `KIT/examples/slides.html:128` "At most one gold slide per section"; `IMAGE_STYLE_GUIDE.md:29` a gold touch inside the picture, "One only". Nothing says whether a picture's gold light plus a gold button is one moment or two. Eye checks in sessions 1, 4 and 5 found no example breaking it. Fix: one sentence in `03-colour.html`, repeated word for word.

**7.12 No rule for placeholders shown to readers (low).** Templates rightly use `{{business.name}}` style fields. Published reader copies also show them: website cheat sheets "Replace {{business.name}} with your business name" (2.18) and the PDFs (4.2), next to "[your business name]" in square brackets. Fix: one rule: fields for templates, "[your business name]" for anything a client reads.

## Clean

- Colours: the kit, templates, newsletter and signature use only the 12 Direction A colours (one other value in `build_word.js:405` is a replacement that removes Word's default blue).
- No em dash in any reader file in the kit, templates, signature, website or form (search tested on a known em dash first).
- NZ spelling: US spellings appear only in code (CSS `color`, schema `Organization`, licence names).
- Voice: the banned words list finds nothing in the templates, signature or social pieces; in the kit only as "Not us" examples on the voice page.

## Background

- Method: `00_Governance/Sessions/Prompts/2026-10-29-317-9d2c_IMPECCABLE_FULL_AUDIT.md`; this session's prompt `00_Governance/Sessions/Prompts/2026-10-29-323-9d2c_AUDIT_S7_ACROSS_MEDIA.md`.
- Ledger rows 225 to 249 in `AUDIT_LEDGER.md`: 25 listed, 25 looked at, 17 with findings, 5 clean, 3 confirming earlier findings.
- No server, browser or app was used this session.
