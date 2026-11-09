# Checkpoint: setup plan typing boxes ready for Brad; brand kit v13 confirmed; v13 audit leftovers fixed

10 November 2026, 12:30 PM NZDT. Writer: Claude (Cursor). Prompts followed: `00_Governance/Sessions/Prompts/2026-11-09-BRANDKIT_CHECK_THEN_SETUP_PLAN_BOXES.md` and its follow-on `2026-11-09-AUDIT_LEFTOVERS_THEN_SETUP_PLAN_BOXES.md` (written by a session that ran and saved at 11:13 PM on 9 November while this one was waiting on Brad). Successor: `00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_BOXES_REVIEW.md`.

## Brad's answers (chat form, 10 November 2026)

1. Brand kit v13 records (`CURRENT_DESIGN_GUIDE.md`, website section of `values.md`): correct. Brad could not open the links in chat, so the content was shown in the question itself. CE-BRANDKIT-V13-20261109 confirmed by Brad.
2. `GUIDE_AND_DOCUMENT_STYLE.md` line 14 ("website: not yet"): leave it. The entry page already explains.
3. Website sizes: smaller stage lines and matching band side text, plus "I am relying on you adhering to copy and design best practices, and with impeccable I should be able to trust these things being done accurately and correctly!"
4. First two screens repeating each other: change the second one.

## Done

Setup plan typing boxes (CE-CARD-CHATGPT-BUSINESS-20261104 follow-on, D-FORMNEXT-20261109), Review:
- Every topic has its own boxes and on/off choices, listed in the platform card the same way Workspace admin is. "Check before setting up" topics get one "What you found" box. What we found covers every topic, numbered as in the steps, so every plan now has that page.
- Claude Team's Share projects and Public projects are linked between Workspace admin and Sharing: typed once, listed once.
- On/off choices are grouped under their question for screen readers.
- Cards: ChatGPT 1.3, Claude 0.4. No help-page facts reread; recheck dates unchanged.
- Review note: `revisions/CE-CARD-CHATGPT-BUSINESS-20261104/REVIEW.md`, section "Typing boxes for every topic" (on the form branch).

v13 audit leftovers (CE-WEB-V13-DOCSTYLE-20261107), mockup only, COPY_CHANGES items 55 to 58:
- Stage lines 24 / 20 px (were 32 / 24). Band side text 21 px in both bands.
- Second-screen sentence: "A real person sets it up with you, trains your team on their own work, and checks in each week until it sticks."
- Walkthrough heading "From enquiry to paid invoice" (two lines, was four); the building company moves into the opener. Done under Brad's best-practice instruction; he did not pick it.
- `DESIGN.md` type list updated (Stage line, Lead includes band side text). `AUDIT_2026-11-09.md` records the fixes.

## Checks

- Builder: `python3 -m unittest test_pack test_setup_plan`, 32 tests pass. Both samples built with no warnings. Cursor browser: typed, picked, reloaded (answers kept), linked choices, print view. Demo answers cleared. Every new label read as a non-technical owner.
- Website: 1440 px headless Chrome (crops of the three changed sections), 375 px Cursor browser, no sideways scroll; heading line counts measured with the brand fonts. Impeccable detector: same 12 known findings, nothing new.
- Not done: other browsers, real phones, a real screen reader, a real account or owner.

## Still open

- Brad approves the boxes for the other topics. Permits using them in setup plans; not use with a client, output 2 or the button.
- The change record at the end of the setup plan is still a printed table.
- Email drafting, calendar booking help and the daily brief are on the v13 page but not built or tested. Blocks publication only.
- Audit finding 13 (PRODUCT.md says "Bigger AI projects", the page says "Larger") and the detector's four small values stay as recorded.
- No practical user guide covers the setup plan builder yet, so no guide page changed.

## Update, 12:50 PM: document header and alignment

Brad (chat, two screenshots): fix the band alignment; logo and "AI Setup Plan" on one line; business name below, larger, never over one line; a coloured block with an icon at top right marks the kind of document (setup plan green, training guide purple).
- Done in the builder, Review: lockup left, mint "AI SETUP PLAN" block with the setup (gear) icon right, equal height; business name sized to its length (one line up to 59 characters on a computer, about 28 on a phone, then wraps rather than going below 24 px); label bands outside topic boxes now line up with their box; samples now find the brand fonts.
- Needs Brad's yes: the locked style guide's rule 2 gives each colour one meaning; the header block adds "kind of document" for mint and lilac. Training plan icon proposed: "learning" (graduation cap).
- Detail: the CE-CARD-CHATGPT-BUSINESS `REVIEW.md`, section "Document header and label alignment".

## Save receipt

Builder: commit 330911ee on `claude/form-platforms-chatgpt-20261030`, pushed from the worktree `.claude/worktrees/chatgpt-business`; remote tip read back and matched exactly. Included: `pack.py`, both platform cards, `test_pack.py`, `test_setup_plan.py`, the CE-CARD-CHATGPT-BUSINESS `REVIEW.md`, and the two new samples (CE-DEMO-03 chatgpt-1.3, CE-DEMO-02 claude-0.4; demo businesses only).

Header follow-on: builder commit fbeb1a56 on `claude/form-platforms-chatgpt-20261030`, pushed and matched; shared records in the next commit on `claude/website-rethink-20261104`.

Shared records and website: commit ceb1042b on `claude/website-rethink-20261104`, pushed; remote tip read back and matched exactly. Included: v13 `index.html`, `site.css`, `COPY_CHANGES.md`, `AUDIT_2026-11-09.md`; `DESIGN.md`; manifest, NEXT_SESSION, NEXT_SESSION_MANIFEST, CE-136, this checkpoint and the successor prompt.

Local only, not saved: `.impeccable/`, font files, `v5/frames/`, `video-source/`, and the earlier unrelated changes already in the working copy (CE-S303 `RELEASE_CHECK.md`, CE-S307 `REVIEW.md` and the untracked review and planning files). Screenshots stayed in `/tmp`. No merge; nothing published.
