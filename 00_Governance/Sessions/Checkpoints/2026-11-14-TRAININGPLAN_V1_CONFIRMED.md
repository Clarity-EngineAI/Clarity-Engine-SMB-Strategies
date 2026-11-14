# Owner training plan version 1 confirmed

Saturday 14 November 2026. Task CE-TRAININGPLAN-CONFIRM-20261114. Writer: Claude.

**Done:** Brad confirmed the recommended path in chat (D-TRAININGPLAN-V1-20261114). The builder is now training plan version 1. `training_inputs.json` stays the hand-kept way to mark a setup step Checked until the setup builder records it.
**Next:** a session reads the nine lessons and the starter through and tidies them. Model: Sonnet, medium effort.

## Not safe to build on
- Client use, the staff check, group lists, focus pages, setup builder changes and the button still wait.
- A wrong entry in `training_inputs.json` would print a lesson before its setup step is done.
- Lessons 2 to 9 were never read by a beginner. Policy wording is template v0.1. Seven wider tests fail or error, not investigated.

## Git
Committed and pushed with this note.

## Update, 14 Nov 2026 (later)
The seven failing tests were not real faults: five needed the private Python (.venv), two needed local files only in the main folder. The suite now passes, 258 of 258. Samples were rebuilt on ChatGPT card v1.9. The live handoff is 00_Governance/NEXT_SESSION.md.
