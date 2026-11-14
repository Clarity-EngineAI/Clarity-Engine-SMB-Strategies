# Setup steps plan: four new service steps

Saturday 14 November 2026. Task CE-SETUPSTEPS-TRAINSCOPE-20261114. Writer: Claude. Status: Review. Authorised by D-TRAINSCOPE-20261114. A plan only. Nothing is built, no client has seen it and no account was changed. Approving it permits a separate build session for the setup plan builder (`pack.py`), not the build itself.

**Done:** the four setup steps the training scope moved out of training are planned: where each sits in the setup order, what happens, who agrees, and where it is written down.
**Next:** Brad confirms this plan. Then the teaching requirements can go to review.
**Decision needed:** confirm the plan, including the three recommendations under "Decisions for Brad".

## In plain words

Training no longer teaches settings, so setup must do four jobs nobody has written steps for yet. Clarity Engine gets into the account under a written agreement, builds the projects, connects each person's apps and sets each person's voice in one group session, then hands the account back on a fixed date. Every change goes in the change record the setup plan already prints.

## Sources read

1. The approved replan: `../CE-TRAINSCOPE-REPLAN-20261114/TRAINING_SCOPE_REPLAN.md` (D-TRAINSCOPE-20261114), with its three research answers.
2. The setup plan builder: `../../pack.py`. Setup order at lines 34 to 36, the "Writing voice" business rule at line 30, the change record table at lines 605 to 628.
3. Platform cards: `../../platform_cards/chatgpt.json` (version 1.8, ChatGPT Business) and `../../platform_cards/claude.json` (version 0.7, Claude Team).
4. `00_Governance/CE-005_SERVICE_AND_DISCOVERY_PLAN.md` and `00_Governance/CE_REMAINING_PROJECT_PLAN.md`, read in the main folder because neither is on this branch.

## Where the four steps fit

The setup plan today runs three groups: Protect first, Then set up how it works, Apps last (`pack.py` lines 34 to 36). The new steps go around and inside them:

0. **Before we start (new): written agreement and Clarity Engine access.** Step 4, part one.
1. Protect first (unchanged). The existing Connected apps block becomes the owner's approval list for step 3.
2. Then set up how it works. The existing Projects block grows into step 2. Account instructions stay where they are.
3. **Group session (new): each person connects their apps, then sets their voice.** Steps 3 and 1, in that order, because the voice test needs email connected.
4. Apps last (unchanged).
5. **Hand over (new): Clarity Engine access removed.** Step 4, part two.

Fit with the wider plans: the service plan names "brand voice" and "Knowledge capture" as service goals (CE-005, lines 16, 19 and 20) and "Choose the fewest useful workspaces" (remaining plan, item 4, CE-007 and CE-008). Steps 1 and 2 deliver those. Neither plan names per-person app connection or an Admin handoff. Both are new service scope.

## Step 1. Guided voice setup

**What it gives:** each person's AI writes like them, and shared projects write like the business.

**Two voices, kept apart:**
- The business voice. Already a business rule in the setup plan ("Writing voice", `pack.py` line 30), agreed with the owner. It goes into the instructions of every shared project.
- Each person's own voice. Made in this step. It goes into that person's account instructions.

**The setup risk the research found:** in a shared ChatGPT project, a person's account instructions do not apply, and the project's instructions replace them (replan, research answer 2; ChatGPT card, projects step 3). So a voice set only in account instructions is lost inside every shared project. The business voice must be pasted into each shared project's instructions. For Claude, whether account instructions apply inside a shared project is **not confirmed**. Treat it the same way.

**Steps, in the group session with Brad:**
1. Before the session, each person picks 6 things they wrote and were happy with: emails, quotes, replies. No private customer details, using the AI policy's "What stays out" rule.
2. Each person pastes the 6 into a fresh chat with the voice prompt. The AI writes a short description of how they write.
3. The person reads it and fixes anything that is not them.
4. They paste the agreed description into their own account instructions.
5. With email connected (step 3), they ask for a reply to a real, harmless email. It must stay a draft. Nothing is sent.
6. A colleague reads the draft and says whether it sounds like the person. If not, back to line 3.
7. Anyone stuck gets one to one help after the session.

**Not confirmed:**
- Whether ChatGPT's and Claude's email apps can save a draft in the mailbox, or only write the reply in the chat. If only in the chat, "drafts only" means the person copies the reply into their own email. Check on screen before the first session.
- The voice prompt is not written yet.
- **How the voice "learns" from edits.** The staff check's best answer says "let the voice learn from it" (`../CE-FORM-STAFFCHECK-20261102/STAFF_CHECK_STRATEGY.md` line 116). Neither provider is confirmed to learn a voice from edited drafts. The plan's method: the person keeps their best edited drafts; at the first retainer check, Brad and the person swap 2 or 3 of them into the samples and refresh the description. That staff check line needs rewording to match. Not done here.

**Who must agree:** the owner, for the session and the email connection. Each person agrees their own voice description.

## Step 2. Project build with knowledge extraction

**What it gives:** the business's knowledge lives in shared files, and each team works in a project set up for it.

**Shape (from the replan):**
1. One shared Company project: the AI policy, about the business, the business voice, key facts.
2. One shared project per department, for that team only. The list comes from the form's work areas (`business.areas`) and roles (`people.roles`), cut to the fewest useful ones.
3. Personal projects for each person's own work.
4. A shared drive folder as the real store. ChatGPT's company knowledge or Claude's enterprise search reads it.

**Steps:**
1. Agree the project list with the owner from the form answers.
2. For each shared project, run the extraction prompt with the person who knows that work best. It asks what the team does, the facts it relies on and the mistakes to avoid, and turns the answers into a knowledge file.
3. The owner reads each knowledge file before it goes in. The knowledge file is saved to the shared drive folder first, then added to the project.
4. Write each project's description and instructions. Every shared project's instructions include the business voice (step 1).
5. Set who sees what: who can use the project and who can edit it. People matters stay out of shared projects (already a setup plan line, `pack.py` line 456).
6. Leave shared projects on project-only memory. In ChatGPT shared projects are always project-only (replan, research answer 2).

**Limits to plan around:**
- ChatGPT: up to 40 files a project (ChatGPT card, projects note).
- Claude Team: connectors work only in private projects (Claude card, connected apps note). A shared Claude project cannot read email or the drive directly. It relies on files added to it.
- Not confirmed: whether a shared Claude project's memory is shared between its members.
- The extraction prompt is not written yet.

**Who must agree:** the owner, for the project list, each knowledge file and who sees each project.

## Step 3. Per-person app connection

**What it gives:** each person's AI can read the apps they already use, and only those the owner approved.

**Steps:**
1. In Protect first, the owner decides which apps the business allows, and for each one, read only or allowed to draft. Nothing that sends, pays or deletes. The existing Connected apps block already lists what is on today.
2. An admin or owner turns on only the approved apps. ChatGPT Business: apps are on for the workspace until turned off, so this means turning the others off. Claude Team: an Owner turns each one on, and can limit it to reading only (both from the cards).
3. In the group session, each person signs in to their own accounts. Clarity Engine never signs in as them and never holds their passwords.
4. Each person tries one read request and checks the answer against the app.

**Not confirmed:** which apps can only read and which can also change things, per provider. Check each approved app on screen before the session.

**Who must agree:** the owner approves apps and files. Each person connects only their own accounts.

## Step 4. Admin handoff

**What it gives:** Clarity Engine can do the setup work inside the account, then the business takes full control on a known date.

**Part one, before we start:**
1. A written agreement, signed before any access: what Clarity Engine may do, what it must never do, and the removal date. No agreement template exists yet.
2. The business names one Admin. Up to two others may shadow.
3. The business's Owner invites Clarity Engine.

**Which role Clarity Engine gets (from the cards):**
- ChatGPT Business: an Admin can manage workspace settings and apps. Only an Owner can change roles, sign-in, join settings and GPT settings.
- Claude Team: an Admin can only add and remove people. Workspace settings, connectors and sharing need an Owner.

**Part two, hand over:**
1. The named Admin has watched each setup step and learned the deeper setup from the Complete User Guide.
2. On the agreed date, the business's Owner removes Clarity Engine from Members.
3. The owner and Brad both check the Members list shows Clarity Engine gone.

**Cons:** Clarity Engine holding admin rights is a trust and privacy risk, so the written agreement and the fixed removal date come first. A Clarity Engine seat may cost the client; seat pricing is **not confirmed**. It adds Brad's time, inside the account and in the handoff.

**Who must agree:** the owner signs the agreement and names the Admin.

## Step 5. Shared place (added Sunday 15 November 2026, D-R04-SHAREDPLACE-20261115)

Brad confirmed this in chat. The plan stays in Review and is still only a plan: no setup builder makes this step yet.

**What happens:** Clarity Engine and the owner choose the one place the business keeps things it reuses (best drafts, good results, reusable requests, quoting notes, house rules). The owner names it. It is written down in the setup plan like any other step.

**Where it sits:** in the group "Then set up how it works", after Projects, because the place is often the project's shared folder.

**Who must agree:** the owner names the place and who may change it.

**Checked means:** the owner opens the place as a member and finds the first file in it.

**What training does with it:** the training builder knows this step as `shared_place`. Until it is Checked, the voice, projects and repeat lessons leave out their "keep it in" lines, and the memory lesson's pointer to it. The lessons still show. The memory lesson now says business facts go in that same place, not in "files inside your projects".

## Where each step is written down

Every step uses the setup plan's existing record: the step's "Write down this" box, gathered under What we found, and one line in the change record at the end (columns: Change, Proposed, Approved by and date, Done, Checked; `pack.py` line 605). A change is only done once someone has checked it worked.

New change record lines:

| Step | One line for each | Checked means |
|---|---|---|
| 4, part one | Clarity Engine access given: role, agreement date, removal date | Clarity Engine shows in Members with that role |
| 2 | Each project made: who sees it, who can edit | Reopen it as a member and see the files and instructions |
| 2 | Each knowledge file added | The owner read it; it is in the shared folder |
| 1 | Business voice in each shared project's instructions | Reopen and compare the whole text |
| 1 | Each person's voice in their account instructions | Test draft passed the colleague check |
| 3 | Each app the owner approved: read only or may draft | Off for everyone else in the admin list |
| 3 | Each person's app connected | One read request answered correctly |
| 5 | The shared place: its name, who may change it | The owner opens it and finds the first file |
| 4, part two | Clarity Engine access removed, date, removed by | Owner and Brad both see it gone from Members |

The voice "Where it is kept in the AI" box already exists under the Writing voice rule (`pack.py` line 31). It now lists every shared project.

## Decisions for Brad

1. **Clarity Engine's role.** Recommended: Admin only, never Owner. Anything only an Owner can do, the business's Owner does on screen with Brad guiding. Why: less risk to hold and less to remove. Con: on Claude Team almost every setting needs an Owner, so the owner must be present for most of the work. Lost alternative: Clarity Engine as Owner. It is faster, but it is the highest trust risk, and on ChatGPT only an Owner can change roles, so Clarity Engine could change everyone's access.
2. **Who pays the Clarity Engine seat.** This is your business call. Default if you say nothing: the client pays it for the setup period only, and removing access on the handoff date ends the charge.
3. **Two voices.** Recommended: the business voice in shared projects, each person's voice in their own account. Con: a person's own style does not show inside shared projects. Lost alternative: one voice for everyone. Simpler, but staff replies stop sounding like them.

## Not confirmed or not done

- Card facts were read from the cards, not checked on screen this session.
- Email drafts in the mailbox, read versus change per app, Claude shared project memory and instructions, and seat pricing: all not confirmed.
- Not written yet: the voice prompt, the extraction prompt, the written agreement, and the setup plan builder changes.
- The staff check's "let the voice learn from it" answer does not match the method above. It needs a small rewording.
- No owner or staff member has seen this plan.
