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

## Typing boxes for every topic (10 November 2026)

Status: Review. Brad chose this task on 9 November 2026 (D-FORMNEXT-20261109).

In plain words: every topic in the setup steps now has its own typing boxes and on/off choices, like Workspace admin. Everything typed is gathered on the What we found page, numbered to match the steps. Nothing is sent anywhere; answers stay in the browser.

Look at:
- [ChatGPT Business sample, card 1.3](sample/CE-DEMO-03/outputs/CE-DEMO-03_chatgpt-1.3_setup-plan.html).
- [Claude Team sample, card 0.4](../CE-CARD-CLAUDE-TEAM-20261103/sample/CE-DEMO-02/outputs/CE-DEMO-02_claude-0.4_setup-plan.html).

Look for: a box an owner could not answer, something worth writing down that has no box, and a box that asks for more than the step needs.

What changed:
- Each topic lists what to write down in the platform card, the same way Workspace admin does. "Label: on / off" or "yes / no" makes a choice; anything else makes a typing box. A plan can replace the list, as Business and Enterprise do for Training on your chats (no switch, so it asks for the workspace and the date checked).
- Any topic marked "Check before setting up" gets one box: What you found in the account and on the help page.
- What we found now covers every topic, so every plan has that page, not only Business and Team.
- Claude Team asks for Share projects and Public projects under both Workspace admin and Sharing. These are linked: choosing in one place ticks the other, and What we found lists them once.
- The note about boxes staying in the browser moved from the admin topic to the top of the steps, once, with a pointer to the change record for anything changed.
- On/off choices are now grouped under their question for screen readers. Before, a screen reader heard only "on" or "off".
- Files: `pack.py`, `platform_cards/chatgpt.json` (1.2 to 1.3), `platform_cards/claude.json` (0.3 to 0.4), `test_setup_plan.py` (5 new tests, 1 updated), `test_pack.py` (page count 6 to 7). Help-page facts were not reread; the recheck dates stay.

Checks:
- `python3 -m unittest test_pack test_setup_plan`: 32 tests, all pass.
- Both samples built with no warnings. In the Cursor browser: typed into boxes, picked on/off, saw the answers on What we found, reloaded the page and the answers were still there, checked the linked Claude Team choices, and checked the print view (all topics listed, print button hidden). Demo answers were cleared afterwards.
- Every new box label read through as a non-technical owner. Menu names keep the provider's spelling, such as "Organization settings", so they match the screen.
- Not done: other browsers, a phone, a real screen reader, a real account or a real owner.

Still open:
- The change record at the end is still a printed table to fill in by hand, not typing boxes.
- The 1.2 and 0.3 samples are kept beside the new ones.

Approval: Brad approves the boxes for the other topics. That permits using them in setup plans. It does not permit use with a client, output 2 or the button.

## Document header and label alignment (10 November 2026, 12:45 PM)

Status: Review. Same two samples, rebuilt.

Brad asked (chat, with two screenshots): fix the alignment; put the Clarity Engine logo and "AI Setup Plan" on one line; put the business name on the next line, larger, never running over one line; mark each kind of document with a block of colour and an icon at the top right, so a pile of documents can be told apart at a glance (setup plan green, training guide purple).

What changed:
- Header: the Clarity Engine lockup (master file `ce-lockup-black.svg`) on the left; a mint block with the setup icon and "AI SETUP PLAN" on the right. Both 44 px tall on a computer, 32 px on a phone (the logo's minimum).
- The business name is the page's main heading, in PP Frama. Its size is set from its length: up to 44 px, never below 24 px. Measured: one line up to 59 characters on a computer and in print; on a 375 px phone, one line up to about 28 characters, then it wraps rather than shrinking below 24 px.
- Alignment: label bands outside a topic box (Still to find out; Permissions the owner gave Clarity Engine) were pulled in 16 px on each side while their box was not. They now line up with the box. Bullets in those boxes now sit inside the border.
- Fonts: font files are never saved to git, so the worktree had none and the samples showed a stand-in font. The builder now uses the main copy's fonts when the worktree has none.

Icons, from the approved icon register (`01_Brand_System/Current/LOGO_BRAND_KIT/ICONS/ICON_REGISTER.md`): setup plan uses "setup" (gear); the training plan would use "learning" (graduation cap) on lilac. Workflow sequences and focus areas have no fitting icon in the 24 yet; choose when those documents are built.

Needs Brad's yes before it goes into the locked style guide: rule 2 there says each colour keeps one meaning. The header block gives mint and lilac a second meaning (kind of document), always with its icon and words.

Checks: 32 tests pass. Cursor browser at 375 px and 1000 px: header on one row, no sideways scroll, name line counts as above. Not done: print to paper, other browsers.

Brad, chat, 10 November 2026, 12:57 PM: "approved", and the look and layout "looks great". Header rule recorded in the style guide (D-DOCHEADER-20261110). The setup plan's contents are not approved: Brad reopened coverage (Cowork, Claude Desktop, Claude Code, ChatGPT desktop and browser, Codex, trusted folders, brand voice, design rules). Assessment first, in a new session: `00_Governance/Sessions/Prompts/2026-11-10-SETUP_PLAN_COVERAGE_ASSESSMENT.md` on `claude/website-rethink-20261104`.
