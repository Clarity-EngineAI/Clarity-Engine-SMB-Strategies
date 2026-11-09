# Checkpoint: website v13 "What you get" setup row added

9 November 2026, 8:45 PM NZDT. Task CE-WEB-V13-DOCSTYLE-20261107, status Review (waiting on Brad). Writer: Claude (Cursor). Successor prompt: `00_Governance/Sessions/Prompts/2026-11-09-SETUP_ROW_CHECK_THEN_WALKTHROUGH.md`. Authority: Brad in chat, 9 November 2026, 8:35 PM: "What you get" "is missing the step after Setup plan, where the client's environment is set up: brand voice, security and safety, email (trained on your writing style), calendar integration (for managing meeting bookings), daily brief (sent to you each morning with the day's priorities, emails already drafted, meetings and notes for them drafted etc)". Mockup only.

## Done

- `01_Brand_System/Website_Mockup_v13_Document_Style/index.html`: new row "Your AI, set up" second in "What you get", with "Ready before training starts." and five points (brand voice; security and safety settings; email replies in your writing style, for you to check and send; calendar connected for meeting bookings; daily brief each morning). Lead line now "Your AI set up and working, and real documents written for your business."
- `site.css`: `.setup-list` (plain bullets, resets the row grid for the nested items).
- `COPY_CHANGES.md` items 43 and 44.

## Checks

- Cursor browser at 1280 px and 390 px: row sits after "Setup plan"; ruled lines only between rows, not between bullets; text wraps cleanly.
- Not done: other browsers, real phones, screen reader, Impeccable detector, full-page shots.

## Open for Brad

1. Is the row wording right? "Trained on your writing style" became "drafted in your writing style", because the AI is given examples and instructions rather than retrained.
2. Should "Tailored setup" in "First safe. Then useful." list the same items? It still says privacy settings, business instructions and voice.
3. Email drafting, calendar bookings and the daily brief are not yet built, tested Clarity Engine methods. Fine for a mockup; each needs its method tested before the page goes live.
4. Earlier questions still stand: walkthrough check (`2026-11-09-WALKTHROUGH_CHECK_THEN_BRANDKIT.md`) and brand kit v13 check (`2026-11-09-BRANDKIT_V13_CHECK_THEN_FORM.md`).

## Save receipt

Content commit 19a4fd5c on `claude/website-rethink-20261104`, pushed 9 November 2026; remote tip read back and matched exactly. Included: the 8 files in that commit. Local only, as before: font files; v5 `frames/`, `video-source/`, `__pycache__/`; `.impeccable/`; the unrelated untracked and modified files already in the working copy, not touched or saved here.
