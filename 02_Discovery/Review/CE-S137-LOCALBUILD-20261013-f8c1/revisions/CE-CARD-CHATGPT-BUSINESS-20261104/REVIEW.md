# ChatGPT Business admin steps: review

CE-CARD-CHATGPT-BUSINESS. 4 November 2026, Pacific/Auckland. Status: Approved by Brad in chat on 4 November 2026 (layout, colours, typing boxes and summary page). Built from the prompt `00_Governance/Sessions/Prompts/2026-11-03-CHATGPT_BUSINESS_ADMIN_BUILD.md`, the next task Brad set when he approved the Claude Team entry (f7c67b11, [Team review](../CE-CARD-CLAUDE-TEAM-20261103/REVIEW.md)).

## In plain words

The ChatGPT card's Business plan now has the same "Workspace admin" part as Claude Team. It prints first in the setup plan: find out who runs the workspace, write down each person's role, write down who is waiting to join and whether people from the business's email domain can join by themselves. Nothing is changed at that step.

## Look at

Sample: [CE-DEMO-03 ChatGPT Business setup plan](sample/CE-DEMO-03/outputs/CE-DEMO-03_chatgpt-1.2_setup-plan.html). Same made-up business as the Team sample, switched to ChatGPT Business.

Look for: an admin step an owner could not follow, a workspace setting that should be written down and is not, and anything that reads as permission to change the account.

## What the admin part says, from OpenAI's help pages (read 4 November 2026)

- Roles: Owner, Admin, Analytics Viewer and Member. There can be more than one Owner (O18).
- Only an Owner changes roles, seat types, sign-in and join settings (Identity & access) and GPT settings. An Admin manages other workspace settings and apps, and removes people with a lower role (O18, role table).
- Any Member can invite new Members, and OpenAI says this cannot be restricted (O18).
- Workspace discovery starts on for Business: people with a verified email on the business's domain can find the workspace and ask to join (O18).
- Workspace settings may open the Admin Console for some workspaces (O11).
- Turning workspace Memory off deletes members' saved memories (O19). The admin part warns about this, and the Memory note now says so too.

Also changed on the Business plan: the Sharing note now says Business has no switch to turn shared links off for everyone (O10).

## Not checked

- Workspace-wide instructions limit (unchanged from 1.1).
- Which workspace settings an Admin sees, beyond OpenAI's role table. Only a real Business account can settle it.
- Enterprise was not given an admin part. It has its own help pages and is a separate task if needed.

## Files

- `platform_cards/chatgpt.json`: version 1.1 to 1.2. Business admin part added, sources O18 and O19 added, Business Memory and Sharing notes extended. Other plans unchanged; recheck date kept at 28 January 2027.
- `test_setup_plan.py`: 1 new test. Business prints Workspace admin first, before Training on your chats; Free, Plus and Enterprise do not show it.
- No change to `pack.py` or `model.py`: the `admin` part built for Claude Team already works, and Business was already a ChatGPT plan choice.

## Checks

- `python3 -m unittest test_pack test_setup_plan`: 26 tests, all pass.
- Sample built with no warnings. Admin and protection steps read through as text. Not tried in a real Business account or with a real owner.

## Open

- Approving this permits using the ChatGPT Business admin steps in setup plans. It does not approve use with a client.

## Layout change after Brad's first look (4 November 2026)

- Admin steps are one action per numbered line with a tick box. Facts sit in "Good to know"; findings sit in "Write down this" lines. Claude Team admin steps changed the same way.
- Every topic in the setup plan has a numbered heading and a coloured band per content type (Ask, Do, Good to know, Write down, Who must agree).
- Colours: Brad approved light lilac, mint and yellow with dark text on 4 November 2026, as an exception to the no-pale-tints rule, for guides and checklists only. The exception is not for the website.
- Built after Brad confirmed: the admin write-down lines are typing boxes and on/off choices, saved in the browser. A "What we found" page after the steps gathers them, with a print button. Only Workspace admin has boxes so far; the other topics still print a plain write-down line. 27 tests pass. Tried in the preview by typing and choosing; not tried after closing and reopening the browser.

## Approval (4 November 2026)

Brad approved the ChatGPT Business admin steps in this layout. Permits: using them in setup plans. Does not permit: use with a client, or boxes for the other topics (next task).
