# Checkpoint: website v13 copy now says "we", ready for Brad's verdict

9 November 2026, 5:30 PM NZDT. Task CE-WEB-V13-DOCSTYLE-20261107, Review. Writer: Claude (Cursor). Prompt followed: `00_Governance/Sessions/Prompts/2026-11-09-WEBSITE_V13_DECISION.md`. Successor: `00_Governance/Sessions/Prompts/2026-11-09-WEBSITE_V13_VERDICT.md`.

## Brad's instructions this session

- 4:23 PM: remove "You work with Brad Friis. In person around Auckland, or by video anywhere in New Zealand." from the first screen. "As previously communicated, you are not to present Clarity Engine as a one man band business." Also asked for an Impeccable live browser session to annotate v13.
- 4:58 PM: the Brad section becomes title "Working with us", body "I'm Brad Friis, founder of Clarity Engine. I oversee Clarity Engine and our work with clients: this covers our delivery agreements, setup strategies and training plans. Our team work in person around Auckland, or by video anywhere in New Zealand."
- 4:59 PM: confirmed "I" and "me" become "we" and "us" in the remaining lines.
- 5:13 PM: "one thing to try" becomes "new things to try".

## Done

- `01_Brand_System/Website_Mockup_v13_Document_Style/index.html`: first-screen Brad line and photo removed; "Working with us" section in Brad's words; six lines changed to "we" (What happens first: free chat, week one, week two, then; two answers in Questions people ask). `site.css`: the four `.hero-brad` rules removed.
- `COPY_CHANGES.md` items 34 to 37 (old and new wording). `README.md`: copy changes section, shots note, not-tested list.
- v13 shots retaken at 1440 and 375 px. Desktop heights unchanged; phone page 32 px shorter. Compare page phone offsets, "What changed" list and the "Working with us" row label updated.
- Impeccable live mode: config written for v13 only (`.impeccable/live/config.json`), helper started, no annotations arrived, helper stopped and its script removed from the page (checked: no live or variant markers left).

## Decision recorded

"Our team" is allowed in website copy (Brad's own wording, 9 November 2026). This replaces the earlier note never to write "our team". Never present Clarity Engine as one person still stands.

## Not done or not tested

- Contrast, one gold per view and sideways scroll were not rerun after the copy changes (words only; no new colours or buttons).
- At 1440 px the first screen's left column now has an empty gap where the Brad line was. Not changed; for Brad to judge.
- v12, `SPEC.md` and other documents were not searched or changed for one-person wording. The about page is not built.
- Safari, Firefox, Edge, real phones, keyboard, screen reader, no-JavaScript view, console (as before).

## Approval needed

Brad: keep v13's look for the website, keep v12, or adjust. Keep v13 permits a separate brand-kit and DESIGN.md task, not publication.

## Save receipt

See the commit that carries this file on `claude/website-rethink-20261104`. Local only: font files; v5 `frames/`, `video-source/`, `__pycache__/`; `.impeccable/` (tool working files).
