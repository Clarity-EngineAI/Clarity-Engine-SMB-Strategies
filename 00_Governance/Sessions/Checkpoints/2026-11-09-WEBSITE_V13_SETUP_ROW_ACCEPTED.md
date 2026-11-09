# Checkpoint: v13 setup row accepted, walkthrough confirmed, setup plan typing boxes next

9 November 2026, 9:05 PM NZDT. Task CE-WEB-V13-DOCSTYLE-20261107, mockup only. Writer: Claude (Cursor). Prompt followed: `00_Governance/Sessions/Prompts/2026-11-09-SETUP_ROW_CHECK_THEN_WALKTHROUGH.md`. Successor: `00_Governance/Sessions/Prompts/2026-11-09-BRANDKIT_CHECK_THEN_SETUP_PLAN_BOXES.md`.

## Brad's answers (chat form, 9 November 2026, about 9:00 PM)

1. "Your AI, set up" wording: yes, with the calendar line changed to "Your calendar connected, to help book meetings. You confirm each one." (D-WEBV13-SETUPROW-20261109)
2. "Tailored setup" should name the same items: yes.
3. Builder walkthrough rework (COPY_CHANGES items 39 to 42, including the merged step sentences): reads clearly, keep it. (D-WEBV13-WALK-20261109)
4. Brand kit v13 records: not checked yet; ask again.
5. Form track: Brad first picked the setup plan sample review. Both items offered had already been approved on branch `claude/form-platforms-chatgpt-20261030` (setup plan format 3 November, commit dd13c1be; ChatGPT Business admin steps 4 November, commit 4a6c267d); the question came from records on this branch that were behind. Asked again, Brad chose typing boxes for the remaining setup plan topics, the next task recorded on 4 November. (D-FORMNEXT-20261109)

All three approvals cover the mockup only. No publication, pricing, form wiring or other pages.

## Done

- v13 `index.html`: calendar point reworded; "Tailored setup" now reads "We set up the AI accounts you already have: your brand voice, security and safety settings, email drafting, your calendar and a daily brief. You get an AI policy (staff agreement) and a record of every change."
- `COPY_CHANGES.md` items 45 to 47.

## Checks

- Cursor browser at about 500 px and 1440 px (emulated): both rows wrap cleanly; at 1440 px the setup list is 424 px wide, each point one or two lines.
- Impeccable detector on `index.html` and `site.css`: 8 cramped-padding findings and 4 advisory notes, identical to the copy saved before this session (the section ruled lines, already known). Nothing new.
- Not done: other browsers, real phones, screen reader, full-page shots.

## Still open

- Email drafting, calendar booking help and the daily brief are on the page but are not yet built, tested Clarity Engine methods. Fine in a mockup; each must be true before publication.
- "Tailored setup" no longer names "privacy settings" or "business instructions" on their own; privacy stays covered by "security and safety settings" and by "Your clients' details stay out" further down.
- Brand kit v13 check (`2026-11-09-BRANDKIT_V13_CHECK_THEN_FORM.md` questions 1 and 2) still waits on Brad.
- The setup plan sample is on branch `claude/form-platforms-chatgpt-20261030`, checked out in the worktree `.claude/worktrees/chatgpt-business`, not in the main working copy.

## Save receipt

Content commit b970320d on `claude/website-rethink-20261104`, pushed 9 November 2026; remote tip read back and matched exactly. Included: the 8 files in that commit (v13 `index.html` and `COPY_CHANGES.md`, manifest, NEXT_SESSION, NEXT_SESSION_MANIFEST, CE-136, this checkpoint, the successor prompt). Local only, as before: font files; v5 `frames/`, `video-source/`, `__pycache__/`; `.impeccable/`; the unrelated untracked and modified files already in the working copy, not touched or saved here. Nothing changed on `claude/form-platforms-chatgpt-20261030`.
