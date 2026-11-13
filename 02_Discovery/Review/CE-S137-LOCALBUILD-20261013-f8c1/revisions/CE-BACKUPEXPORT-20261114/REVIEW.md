# Backup and export steps research (Claude and ChatGPT)

14 November 2026. Task CE-BACKUPEXPORT-20261114. Status: Approved for review samples only (Brad, 14 November 2026, D-BACKUPEXPORT-20261114). Branch `claude/form-platforms-chatgpt-20261030`.

**Done:** I read the current Anthropic and OpenAI help pages on exporting and backing up chats, projects, memory and files. Below are plain draft steps for Claude (Pro, Max, Team) and ChatGPT (Plus, Pro, Business), and a list of what the pages do not say.
**Not done:** the cards still print "Check before setting up" for backup and export. Nothing is added to them until you give a verdict. No real account was used, so no export was run.
**The main finding:** the two providers work very differently for a business. Claude Team and ChatGPT Business members cannot just press a button. An owner has to allow it (Claude) or do it for them (ChatGPT). Neither export includes everything, so the business needs its own copy of important files.

## What each provider says

### Claude

1. Pro and Max (one person): Settings, then Privacy, then Export data. Web app or Claude Desktop only. The phone apps cannot run an export. The export has your chats, projects, memory and account data. It does not have the original files you uploaded.
2. Delivery: a download link arrives by email. It expires 24 hours after it is created and may work only once. A new one can be requested by running the export again.
3. Team members: the same button, but only after an owner turns on "Allow members to export their own data". Without it, no button shows. The member export has their own chats and not the contents of uploaded files.
4. Team Primary Owner: Organization settings, then Data and privacy, then Export Data. This exports the whole organisation. It has conversation data and user data. Primary Owners do not see the button in their own personal settings. Chats, files and projects deleted before the export are not in it.
5. Memory: open "View and edit your memory" in Settings, then Capabilities, or ask Claude in a chat: "Write out your memories of me verbatim, exactly as they appear in your memory." Copy the answer into a file on the computer. The page calls this a backup route.
6. Exported data cannot be imported into another personal Claude account.

### ChatGPT

1. Plus and Pro (one person): Settings, then Data controls, then Export data, then Export, then Confirm export. A second route is OpenAI's Privacy Portal ("Download my data"), which also works if the person cannot sign in.
2. Delivery: an email or text message when ready. It can take up to 7 days. The link expires 24 hours after it arrives. Download while signed in to the same account. The file is a ZIP with chat history and other account data. An export cannot bring back chats that were already deleted.
3. Business: members cannot export their own data from Settings, then Data controls. The workspace owner can export a member's data: Members page, the three dots (•••) next to the member, Export data, "if available".
4. Moving from a personal account to Business: Business has no self-serve export, so export the personal account first. Once the personal workspace is removed, an earlier export link may not open and a new export may not be possible.
5. Files: saved files are in Library (some accounts show Space instead). Select the files and press Download. Library is on the web. Library is open to Business.
6. Memory: the pages I read describe viewing and changing memory in Settings, then Personalization, then Memory. They did not describe an export of memory.

## Draft wording for the cards (not applied)

Written in the card's style. Nothing here is live.

**Claude card, "Backing up and exporting" (Pro, Max)**
- Steps: "On the web app or Claude Desktop, open Settings, then Privacy. Select Export data. Open the email Claude sends and download the file the same day. The link expires after 24 hours."
- Note: "The export has chats, projects, memory and account details. It does not have the original files that were uploaded. Keep the originals somewhere the business controls."
- Write: "Date the export was run:", "Where the file is kept:", "Who keeps the originals of uploaded files:".

**Claude card, Team**
- Steps: "The owner opens Organization settings, then Data and privacy, and selects Export Data (Primary Owner only). For members to export their own chats, an owner turns on 'Allow members to export their own data'. Write down whether it is on."
- Write: "Primary Owner is:", "Members can export their own data: on / off / not checked".

**Claude memory (all three plans)**
- Steps: "Open the memory screen. Copy what it shows into a document. Or ask Claude to write out its memories verbatim and copy the answer."

**ChatGPT card, Plus and Pro**
- Steps: "Open Settings, then Data controls. Under Export data, select Export, then Confirm export. Check the email or text for a download link. It can take up to 7 days and the link works for 24 hours."
- Note: "An export cannot bring back chats that were already deleted."

**ChatGPT card, Business**
- Steps: "Members cannot export their own data. The workspace owner opens the Members page, selects the three dots next to the person, then Export data if it shows. Write down whether it shows."
- Extra step if the business is moving from personal accounts: "Export each personal account first, then check the file opens, before merging into Business."

**ChatGPT files:** "Open Library, select the files, select Download. Library is on the web only."

## What the pages do not say (kept off the cards)

1. Claude: where in Organization settings the "Allow members to export their own data" switch sits. The page names it only.
2. Claude: how to download the files inside a project. I found no page for it. The export leaves out original uploads.
3. Claude: the memory screen has three names across the pages I read: Settings, then Capabilities, then "View and edit your memory"; Settings, then Memory; and Settings, then "Your Claude", then Manage. The steps say "the memory screen" for that reason. A real account would settle it.
4. ChatGPT: whether the ZIP includes projects, project files, memory or Library files. The page says "chat history and other relevant account data" and no more.
5. ChatGPT: any export or download route for projects and their files, and any export of memory.
6. ChatGPT Business: when the owner's Export data option is "not available", and the page does not say why.
7. How a business backs up the two accounts together. Neither provider describes a backup, only exports.

## What to look for

1. Whether "keep the originals somewhere the business controls" is the right advice, since neither export has uploaded files.
2. Whether the Business owner steps are clear enough for a beginner.
3. Whether you want the unknowns above on the cards as "write down what shows", as the Memory line already does, or left off.

## Checks

- Claude: three pages read in full on 14 November 2026: Export your Claude data (article 9450526), Export your organization's data (13346720) and Import and export your memory from Claude (12123587).
- ChatGPT: two pages read in full: Exporting your ChatGPT history and data (7260999) and Managing data, sharing, and privacy in ChatGPT Business (8798634).
- Search extracts only, not full pages: ChatGPT Library (20001052), Data controls (7730893), Migrating a personal workspace (8801890), Memory in ChatGPT (8590148), Memory FAQ for Business (9295112), the Claude projects and chat search pages. The Library and migration lines rest on these extracts.
- Nothing was run in an account. No test suite was run, because no code changed.
- The Windows minimum for the new ChatGPT app is still "not checked", unchanged.

## What approval would permit and what still waits

Approving permits: adding a backup and export entry to both cards, bumping their versions, and rebuilding the review samples so "Check before setting up" is replaced for the plans covered.
Still waits: client use, Enterprise, Ultra, Free and Go folders, "What we found" tidy, training plan, workflow sequences, focus pages, the button.

## Verdict

Brad confirmed the recommended path on 14 November 2026 (D-BACKUPEXPORT-20261114): approve as drafted, and show the unknowns on the cards as "write down what shows". Scope: review samples only. Client use, Enterprise, Ultra, Free and Go folders and the other items above still wait.

## What was built after the verdict

1. Claude card 0.6 to 0.7: Pro, Max and Team each gain a backup and export entry (steps, a note, boxes to fill in, help links). Pro and Max share one text.
2. ChatGPT card 1.6 to 1.7: Plus, Pro and Business gain the same. Plus and Pro share one text.
3. The "What needs protecting" page prints those steps under "Backing up and exporting". A plan with no entry (Ultra, Free, Go, Enterprise) still prints "Check before setting up". The boxes also appear on "What we found" under "Backup and export".
4. Three help pages are now linked by their number only (no title slug was recorded): Claude 9450526, 13346720, 12123587 and ChatGPT 7260999, 8801890. Check the links open.
5. Samples rebuilt in `sample/` here: CE-DEMO-02 (Claude Team), CE-DEMO-03 (ChatGPT Business), CE-DEMO-04 (ChatGPT Business and Claude Pro). Each has 0 "Check before setting up" and one "Backing up and exporting" section.
6. Tests: 228 run, 7 fail or error, the same 7 as before (PNG, PDF and font add-ons missing on this Mac). One test was changed because Plus now has steps. Two were added: Enterprise still says check, and the Team owner steps appear.
7. Not done: the samples were not opened in a browser. No account was used, so no export was run. The Library and migration lines still rest on search extracts.

Brad approved the rebuilt samples on 14 November 2026 (D-BACKUPEXPORT-SAMPLES-20261114). Scope: review samples only. Client use and the other items above still wait.
