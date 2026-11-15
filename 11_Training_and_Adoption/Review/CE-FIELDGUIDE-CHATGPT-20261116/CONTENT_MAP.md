# ChatGPT field guide: content map

In plain words: one line for each part of Brad's Claude field guide, saying what it becomes in the ChatGPT guide, what changes when the reader picks Codex instead of Work, or why it was dropped. Item numbers point to SOURCES.md.

Source: `Archive/Training/Claude Workspace Field Guide.html` (not in git). Built 16 November 2026.

## Changes that run through the whole guide

1. Reader: any small business owner or staff member, not one person in environmental, legal and compliance work. Examples are a renovation business, a supplier, an accountant. The legal-and-compliance file becomes `rules-and-privacy.md`; company.md becomes `business.md`.
2. Email can be Google (Gmail, Google Calendar) or Microsoft (Outlook Email). No Outlook Calendar plugin is named on OpenAI's pages (item 8), so Microsoft users are told to check on screen; Teams can look up availability.
3. Commands have no slash. ChatGPT's own slash menu already has /new, /review, /plan, /project and others (item 10), and "/new-project" would start with "/new". So commands are plain words at the start of a message: "morning brief", "log this", "learn my edit" (was /teach), "pros and cons", "new project", "new document", "new deck", "draft replies".
4. Email drafts: no OpenAI page says the Gmail or Outlook plugin can save a draft. Every command that drafts says: save it as a draft if you can, otherwise show it in the chat, and always keep a copy in 03 Email Lessons. Marked check on screen.
5. "Message Brad" becomes "message Clarity Engine". Footer reads "Made for you by Clarity Engine".
6. Work or Codex switch at the top. Default Work. It swaps only the parts listed under "Codex" below, and a word in the running text ("a new Work chat" or "a new Codex chat"). The choice is remembered in the browser.
7. Folder is "ChatGPT Workspace" in Documents.
8. Brand: Clarity Engine colours on white, PP Frama headings, PP Neue Montreal text, square corners as in the AI policy benchmark. Header: lockup left, lilac "Field guide" block with the learning icon right. "Field guide" is a new document kind; the header table in GUIDE_AND_DOCUMENT_STYLE.md does not list it yet.

## Section by section

| Source section | Work version | Codex version | Notes |
|---|---|---|---|
| Header and facts | Same shape. "Your ChatGPT Workspace". About 2 hours, 9 steps. | Same | Eyebrow now "ChatGPT desktop setup · for small business owners and staff". |
| What you need | Any ChatGPT plan has the desktop app (item 2); Plus or higher recommended for the 5,000-character instructions box (item 3). Google or Microsoft email login. Mac with Apple Silicon or Windows (item 1). | Same | "Do this first" kept; adds "if you own the business, decide these yourself". |
| How it fits together | Same flow: Rulebook, folder, email and calendar feed ChatGPT, which makes briefs, drafts and documents. | Same | |
| 1 Install | Download the ChatGPT desktop app; Chat / Work toggle above the message box (item 1). | Menu › Codex (item 1). | Old Codex app users: updating turns it into the new app. |
| 2 Make your folder | Same, folder named ChatGPT Workspace. | Same | Operating system steps, not ChatGPT. |
| 3 Switch on the tools | Settings › Personalization › Memory; Settings › Data controls › Improve the model for everyone; permissions "Ask for approval" (items 4, 6, 13). | Settings › Personalization › Enable Codex memories (off is fine); same privacy setting plus Codex's own "Include environments"; same permissions control. | "Code execution and file creation" dropped: ChatGPT has no such switch. |
| 4 Paste the Rulebook | Settings › Personalization › Custom Instructions, "Enable customization" on (item 3). Long version on Plus and up; short version on Free and Go (1,500 limit). | Settings › Personalization › personal instructions (AGENTS.md) (item 3). Short version optional in Custom Instructions for ordinary chats. | One Rulebook text for both, kept under 5,000 characters. |
| 5 Connect email and calendar | Plugins: install, then Connect (item 8). Gmail and Google Calendar, or Outlook Email. | Same: ChatGPT and Codex share one plugin directory (item 8). | Path is check on screen: sidebar "Plugins" or Customize › Plugins. |
| 6 Build your folders | Work chat, Local, open the ChatGPT Workspace folder, paste Folder Builder (item 7). | Codex, open the folder (or a local project with it as primary), paste Folder Builder (items 5, 7). | Folder tree and Folder Builder kept. Builder no longer needs slash commands. |
| 7 The interview | Kept, 7 parts. Part 4 becomes "Your rules" (privacy, industry rules, contracts, AI policy). | Same | Dictation tip kept. |
| 8 Morning brief | Kept, with a made-up small business example. Scheduled in the sidebar; "Schedule a task" (item 9). | Same Scheduled view (item 9). | Computer on and app open for tasks that use local files (item 9). |
| 9 Teach it your edits | Kept; command is "learn my edit". | Same | |
| Your commands | Kept as a card grid, without slashes. | Same | |
| Projects | New project in the sidebar; ••• › Project settings for instructions; keep "Default memory" (item 5). Project chats ignore Custom Instructions, so the project box starts with the key rules. | Codex reads your Rulebook from AGENTS.md everywhere; make a project with the ChatGPT Workspace folder as primary so its chats stay together (items 3, 5). | "Project-only memory" turns Work off in that project (item 5). |
| Documents and slides | Word, Excel, PDF from Work. PowerPoint is check on screen: OpenAI's pages disagree (item 11). | Codex makes files by running small programs inside the folder; allow commands inside the folder only. | |
| Where things are saved | Folder, Library, Recents, Scheduled, email drafts (items 1, 9, 11). | Codex chats sit in the Codex view with their own history (item 1). | "Artifacts" row becomes "Files shown beside the chat" and "Library". |
| The backpack (context) | Kept. Window is 500,000 tokens for the main model (item 12). Rulebook warns at 200,000 and stops at 300,000, because long chats get worse (item 12, best practice). | Same, plus /status shows context use (item 12). | Thresholds are our choice, set below the limit on purpose. |
| Good and bad prompts | Kept, small business examples. | Same | |
| Prompt library | Kept, 13 prompts, made general. | Same | |
| Staying safe at work | Kept, five habits. | Same | |
| When something goes wrong | Kept, ChatGPT paths. | Codex-only row for "Ask for approval". | |
| Learn these next | Kept: weekly tidy, screenshots, spreadsheets, web search, search old chats, keyboard, phone app, stronger thinking, back up, skills. Added: run a task when an email arrives (item 9), Sites (item 14). | Skills use $ in Codex, @ in ChatGPT (item 10). | Dropped "Styles for ordinary chats" (Claude only). Dropped "Claude inside Word and Outlook": no OpenAI page checked for a ChatGPT add-in for Word or Outlook. |
| Words to know | Kept, ChatGPT words: desktop app, Chat, Work, Codex, chat, Rulebook, command, plugin, project, skill, Scheduled, context and tokens, [CHECK] and [CONFIRM]. | Adds AGENTS.md. | "Artifact" dropped. |
| Team and group settings | Left out | Left out | Separate guide for managers and owners, later. |
