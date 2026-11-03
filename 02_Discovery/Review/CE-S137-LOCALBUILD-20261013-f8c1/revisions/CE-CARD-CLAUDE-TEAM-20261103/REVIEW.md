# Claude Team card entry: review

CE-CARD-CLAUDE-TEAM. 3 November 2026, Pacific/Auckland. Status: Approved (see end). Built under Brad's instruction of 3 November 2026: "Build the Claude Team plan entry in the Claude platform card, with admin steps". This was the separate task recorded when Brad approved the setup plan format (commit dd13c1be, [setup plan review](../CE-FORM-SETUPPLAN-20261103/REVIEW.md)).

## In plain words

The Claude card now has a Team plan, as well as Pro and Max. A Team plan is a shared workspace, so its setup plan starts with a new "Workspace admin" part: find out who runs the workspace, write down each person's role, and write down the workspace-wide settings. Nothing is changed at that step.

The form now offers Team as a Claude plan choice.

## Look at

Sample: [CE-DEMO-02 Team setup plan](sample/CE-DEMO-02/outputs/CE-DEMO-02_claude-0.3_setup-plan.html). Same made-up business as the setup plan sample, switched to Claude Team, with "Someone else in the business" able to change settings.

Look for: an admin step an owner could not follow, a workspace setting that should be checked and is not, and anything that reads as permission to change the account.

## What the Team entry says, from Anthropic's help pages (read 3 November 2026)

- Workspace admin: one Primary Owner. Roles are Primary Owner, Owner, Admin and User. Only Owners and the Primary Owner change workspace-wide settings and billing. Admins add and remove people.
- Account instructions: Available. Each person sets their own. An Owner can also set organisation instructions for everyone, up to 3,000 characters.
- Projects: Available. Private or shared with the whole workspace. Owners control sharing.
- Memory: Available, off for each person until they turn it on.
- Training on your chats: Available. Not trained on by default. A thumbs up or down rating sends that chat to Anthropic; Owners can turn off Rate chats.
- Sharing: Available. Share projects and Public projects both start on.
- Desktop app: Available.
- Files and Phone app: Not checked. The plan prints "Check before setting up" for these.

## Conflict found and not resolved

Anthropic's memory page says both "owners control whether memory is available" on Team and Enterprise, and "Team plans do not have organization-level controls for memory". The card says so and tells the facilitator to look in Organization settings, then Capabilities. Only a real Team account can settle it.

## Files

- `platform_cards/claude.json`: version 0.2 to 0.3. Team plan added with sources T1 to T9. Pro and Max unchanged. Recheck date kept at 28 January 2027 because Pro and Max were not rechecked.
- `pack.py`: reads an optional `admin` part on a plan, refuses a card whose admin part has no steps or an unlisted source, and prints it first under "1. Protect first".
- `model.py`: Team added to the Claude plan choices.
- `test_setup_plan.py`: the order test allows the admin part; 2 new tests (Team puts admin first and Pro or Max do not show it; a broken admin part is refused).

## Checks

- `python3 -m unittest test_pack test_setup_plan`: 25 tests, all pass.
- Full suite with the system Python: 176 run, 171 pass. The 5 that fail all stop on missing PDF and picture tools (ReportLab, Pillow) on this computer. None touch the setup plan or the cards.
- Read-through of the sample's admin and protection steps as text. Not tried in a real Team account or with a real owner.

## Open

- Approving this permits using the Team entry and its admin steps in setup plans. It does not approve use with a client.
- Next in the same task line: ChatGPT Business admin steps (workspace owner, workspace-wide settings), using the same `admin` part.

## Brad's decision, 3 November 2026

Brad approved the Team entry and its Workspace admin steps in chat ("Approve Team entry"), as recommended. "Check before setting up" stays on files and phone app until a real Team account is seen. Approval covers using the Team entry and admin steps in setup plans. Not approved: use with a client.

Next task: ChatGPT Business admin steps, using the same `admin` part.
