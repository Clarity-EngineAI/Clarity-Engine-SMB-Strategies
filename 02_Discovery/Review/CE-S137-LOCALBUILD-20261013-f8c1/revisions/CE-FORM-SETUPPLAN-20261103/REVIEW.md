# Setup plan (output 1): review

CE-FORM-SETUPPLAN. 3 November 2026, Pacific/Auckland. Status: Review. Built under Brad's instruction of 3 November 2026 to build output 1 of the approved [outputs plan](../CE-FORM-PLATFORMS-MACWIN-20261030/OUTPUTS_PLAN.md) (D-OUTPUTSPLAN-20261103).

## In plain words

The setup pack is now the setup plan. It is the same join (one client's answers plus their one platform card), with three changes:

1. A fixed safe order. Protect first (training on chats, sharing, memory), then how it works (account instructions, projects, files), then the apps last.
2. A new "What needs protecting" page. It shows the client's protection answers and outside helpers, lists every blank one as "Still to find out", and shows the permissions the owner gave Clarity Engine.
3. Each item says who must agree: the owner, plus whoever can change the settings if that is someone else.

It warns, but still builds, when the owner has not agreed the privacy terms and saved notes.

## Look at

Sample: [CE-DEMO-01 setup plan](sample/CE-DEMO-01/outputs/CE-DEMO-01_chatgpt-1.1_setup-plan.html). The demo answers on protection and permissions are made up for this sample. One protection answer is left blank on purpose so the "Still to find out" list shows.

Look for: anything in the wrong order, a protection question that should be there and is not, and wording an owner would not follow.

## Files

- `pack.py`: the builder (file name kept so nothing else breaks). Saves to `<client>/outputs/<code>_<card>-<version>_setup-plan.html`.
- `test_setup_plan.py`: 8 new tests. `test_pack.py`: 3 lines changed (six pages now, new folder name).
- The old pack samples in `CE-FORM-PLATFORMS-CHATGPT-20261030/sample/` are kept as history.

## Checks

- `python3 -m unittest test_pack test_setup_plan`: 23 tests, all pass.
- Full suite with the form's own Python: 174 run, 167 pass. The 7 that fail are PDF and picture exports that need a font and libraries kept outside git; none of them touch the setup plan. Not rerun in the main folder, which holds those files.
- Read-through of the sample as text. Not tried with a real owner.

## Open

- Should a missing privacy agreement stop the plan being built, rather than warn? Recommendation: keep the warning for now and make it a hard stop when the button is built, because the button is where drafts go to people.
- Approving this permits using the setup plan format as the template for output 1. It does not approve use with a client, the other outputs or the button.

## Brad's decision, 3 November 2026

Brad confirmed the recommended path in chat: approve the setup plan format (output 1) as the template, and keep the missing-privacy warning until the button is built. Approval covers the format only. Not approved: use with a client, outputs 2 onward, the button.

Separate task, not started: add the Business and Team admin steps (who runs the workspace, workspace-wide limits, who can change settings). Claude Team card first, because the Claude card has only Pro and Max and nearly every item is "Not checked". ChatGPT Business is second.
