# Checkpoint: website v13 Impeccable audit and fixes

9 November 2026, 11:15 PM NZDT. Task CE-WEB-V13-DOCSTYLE-20261107. Writer: Claude (Cursor), through Impeccable (audit and layout playbooks). Successor prompt: `00_Governance/Sessions/Prompts/2026-11-09-AUDIT_LEFTOVERS_THEN_SETUP_PLAN_BOXES.md`. Authority: Brad in chat, 9 November 2026, 11:03 PM: "why is the copy on this page so large - I want you to audit the site for copy consistency and layout with impeccable. Also remove the link 'about Brad'". Fix choices from Brad in the chat form. Mockup only.

## Done

- Audit: `01_Brand_System/Website_Mockup_v13_Document_Style/AUDIT_2026-11-09.md`. Measured sizes, 13 findings, detector results.
- Why the text looks large: normal text 18 px and openers 21 px are DESIGN.md's scale. The outlier was the 47-word "Working with us" paragraph at 32 px.
- Fixed (COPY_CHANGES items 48 to 54): "About Brad" link removed; that paragraph at opener size; "First safe" opener now "Then we agree your setup plan and how we'll measure success."; email switch "AI with no setup / Clarity Engine setup"; close button "Book a free chat"; "We read every answer" once; animation wording uses "AI", not "agent" or "trained".
- Brad's decision: the quote comes after the free chat, before the assessment (D-WEBV13-QUOTE-20261109).

## Checks

- 1440 px headless Chrome capture and 375 px Cursor browser: no sideways scroll; both switches 164 by 44 px, no overflow; paragraph 21 px desktop, 18 px phone.
- Detector: same 12 findings before and after (8 known false alarms, 4 small deliberate values).
- Not done: other browsers, real phones, screen reader.

## Open for Brad

1. Sizes: he ticked "Other" with no text. Ask what he meant. Options from the audit not taken: stage lines 32 to 24 px; walkthrough heading smaller; both band side texts at 21 px.
2. The first two screens still say "set it up and teach your people" twice (audit finding 9).
3. Earlier questions still stand: brand kit v13 check (two questions).

## Save receipt

Content commit 6d20f2ad on `claude/website-rethink-20261104`, pushed 9 November 2026; remote tip read back and matched exactly. Included: the 11 files in that commit. Local only, as before: font files; v5 `frames/`, `video-source/`, `__pycache__/`; `.impeccable/`; the two unrelated modified review files (`CE-S303-RELEASE` and `CE-S307-LOGOKIT`) and the untracked backlog, not touched or saved here.
