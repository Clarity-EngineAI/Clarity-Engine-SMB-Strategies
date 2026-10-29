Brand kit review fixes, remainder: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Task CE-S307-LOGOKIT-20261028-9d2c, Stage 5 review. Status: whole kit REVIEW, not approved. Model: Claude Sonnet 5.5, reasoning high, Mac. Plain NZ English, no em dashes, no emojis. Open every report with Done, Next, Decision needed.

## Objective

Finish the critique and second-opinion fixes the earlier session did not reach, check them all, then close out. Do not redo finished work.

## First, find out what is already done

1. Run `git status` and `git log -3` on `01_Brand_System/Current/LOGO_BRAND_KIT/KIT/`. The earlier session may have saved, or left edits uncommitted in: `index.html`, `01-idea.html`, `04-type.html`, `07-applications.html`, `README.md`, `kit.css`, `examples/ex.css`.
2. Read `00_Governance/Reviews/CE-S307-LOGOKIT-20261028-9d2c/DESIGN_CRITIQUE.md` (12 findings) and `IMPECCABLE_SECOND_OPINION.md` (6 issues). For each item, open the file and confirm whether it is fixed. Do not trust this list over the files.
3. Check the earlier session's own progress note or checkpoint if one exists in `00_Governance/Sessions/Checkpoints/`.

## Believed still to do (verify first)

Critique:
- 1: small preview picture beside each link on `08-examples.html`.
- 3: `examples/signature.html` preview shows real phone and email. Show fields instead (same as the business card) until Brad confirms the details.
- 5 (rest): remove the "draft made by an earlier side session" line in `examples/signature.html`, and the file name "LOGO_RULES.md section 11" in `08-examples.html` body text. Keep the rule, drop the story.
- 7: large-figure style for the "8 / 3 / 40" numbers on the setup plan page.
- 9: give two of the four examples that share the headline "AI that works the way your business does" different real messages, one longer.
- 11 (rest): `examples/colour-in-use.html` lone seventh card; `examples/newsletter.html` white block below the email footer on the phone frame.

Second opinion:
- 1 (07 and 08 duplication) and 3, 4, 5 (menu, cover, two-panel rule) look done in the earlier session. Verify.
- 2: scaled A4, slide and card examples at phone width. Verify the sideways-scroll fix reads at a usable size in the built-in browser at 375 px.
- 6: group the 24 icons in fours on `09-icons.html`; move the open three-way choice at the end of `10-movement.html` (about lines 170 and 248) to the review record, and end the chapter on "what next".

## Needs Brad's yes first (do not do without it)

- Finding 6 and section 7 of `LOGO_CHAPTER.html` (menu and footer; the two small audit screenshots). The chapter is approved. Also its Arial on line 134.
- Finding 2 and 12: picture slots and warmth wait for the image plan approval.
- Finding 10: needs a real LinkedIn check. Finding 8: watch item only.
- Signature contact details: Brad confirms.

## Limits

Change only the files the items above name. Never redraw or recolour the mark. Never edit the website, the form, AGENTS.md, CURRENT_DESIGN_GUIDE.md or DESIGN_GUIDE_HISTORY.md. Never git add `01_Brand_System/Current/fonts/` or `fonts-local/`. No subagents unless Brad says so. Local server port 18309. Headless Chrome at 375 px renders wider than 375: use the built-in browser at 375 px for phone checks. One writer at a time: confirm no other session holds `.git/clarity-engine-save.lock` or has unsaved edits in the same files.

## Checks

`TESTS/kit_check.html` (375 and 1200 px) and `TESTS/wrap_check.html` after the fixes. Look at each changed page by eye at both widths. Report what was not checked (Safari, Firefox, print, email apps, screen reader).

## Then

- If it does not exist yet, write the Impeccable full-audit prompt Brad asked for: covers all media in the kit (pages, 13 examples, email, signature, slides, A4 documents, social, business card, video background, icons, motion, PowerPoint and Word templates, the logo chapter). Nothing missed. It may need several sessions, so split it into numbered sessions with a checklist and a tracking file.
- Close out per AGENTS.md: manifest, checkpoint, prompt, NEXT_SESSION.md, routine save.

## Approval gate

Fixes stay Review. Brad approves the kit as a whole after this.

Recommended next-session model: Claude Sonnet 5.5. Reasoning level: high. Reason: small, listed edits to a finished kit plus its checks.
