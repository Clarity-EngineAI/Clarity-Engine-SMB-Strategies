# Workflow diagram options (B2) built

7 November 2026, 12:30 PM NZDT. ID CE-WORKFLOWMAP-20261107-c3a7. Status: Review. Follows `2026-11-07-WORKFLOW_MAP_B2_DRAFTED.md`.

- Brad's answers recorded: the first map is made at the assessment, "Not rated yet" stays visible and the website chips are kept. Applied to the template and BACKGROUND.md section 7.
- Brad rejected the text-list map as the way to deliver workflows. He asked for diagrams made with the diagram-design skill from the assessment form's data, and three options built from his examples.
- Done: a Clarity Engine profile saved in the skill (`~/.diagram-design/profiles/clarity-engine.md`, plus a pristine `default.md`) and the project marker `.diagram-design`, both approved by Brad in chat. The skill's own `style-guide.md` is unchanged.
- Done: the builder workflow written as a real form record (`options/record_builder.json`, passes the form's `model.validate`), with ratings in a companion file. One script draws three options: swimlane, handovers and stages. Files are in `09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/options/`.
- Checks: skill self-check OK on all three; screenshots at 1340 px; brand fonts load; the diagram scrolls inside its frame on narrow screens. Not checked: print, other browsers, screen reader, reader test, a record with gaps.
- Waiting on Brad: pick one option (or a mix).
- Not done: no change to the form's `outputs.py`, no rating field in the form, no website change, B2 not approved.
- Next: Brad picks an option. Prompt `00_Governance/Sessions/Prompts/2026-11-07-WORKFLOW_DIAGRAM_CHOICE.md`.

## Save
Saved (CE-130), 7 November 2026: content commit `1de9e8a8` on `claude/website-rethink-20261104`; remote tip matches and all 19 files match by fingerprint. Not included: `shots/example-a4.pdf` (embeds the licensed brand fonts; local only), the skill profiles in `~/.diagram-design/` (outside the project), two older unrelated edits and the untracked backlog. Lock released after the receipt commit.
