# Checkpoint: enquiry steps rebuilt simply

7 November 2026, 3:15 PM NZDT. Task CE-WORKFLOWMAP-20261107-c3a7 (B2), status Review. Writer: Claude (Cursor). Prompt followed: `00_Governance/Sessions/Prompts/2026-11-07-ENQUIRY_DIAGRAM_CHOICE.md`, overridden by Brad's chat instruction. Successor prompt: `00_Governance/Sessions/Prompts/2026-11-07-ENQUIRY_STEPS_REVIEW.md`.

## Brad's instruction (chat, 7 November 2026)

- Overcomplicated. Make it obvious and simple. A series of pictures with "Next step" so it fits phones.
- Options 2 and 3 are complete fails: delete or keep as what not to do.
- Minimal stacked words, not sentences.
- Use "human in the loop" in the intro: nothing goes out before a human in the loop approves it.
- It only shows an email enquiry through to the business's reply. Last attempt.
- Inspiration: `01_Brand_System/Website - screenshots/Workflow examples/`.

## Done

- `09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/enquiry/enquiry-steps.html`: four picture cards with "Next step" between them.
- Options 2 and 3 renamed with a `NOT-THIS_` prefix (pages and screenshots); `build_enquiry.py` writes those names. Option 1 kept as history.
- `BACKGROUND.md` section 7c, manifest, `FIND_IT.md`.

## Checks

- Screenshots `enquiry/shots/enquiry-steps-1340.png` and `enquiry-steps-375.png` reviewed.
- 375 px: page 375 of 375 px wide, nothing wider; brand fonts load.
- No price; draft "Not sent"; only Sam's "Approve and send" sends.
- Not checked: print, Safari, Firefox, screen reader, reader test.

## Decisions taken without asking Brad

- Hand-written HTML, not diagram-design or the record script.
- Rules check and "Message Sam" left out.
- Sarah's bands lilac.

## Save receipt (CE-130)

- 7 November 2026, 3:20 PM. Commit `55004d945fb3616727c39a2a3169fb3eb882fa99` on `claude/website-rethink-20261104`, pushed; `git ls-remote` matches; repository private. 15 explicit paths.
- Local only, by design: licensed font files; `shots/example-a4.pdf`. Other untracked files in the folder were not reviewed and are not part of this save.

## Next

Brad accepts or rejects `enquiry-steps.html`. Acceptance does not approve B2 as a master standard, form changes, website use or client use.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: any correction is visual work against the locked document style.
