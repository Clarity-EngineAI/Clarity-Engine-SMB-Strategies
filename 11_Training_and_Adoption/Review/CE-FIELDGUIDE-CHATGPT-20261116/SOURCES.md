# ChatGPT field guide: sources

Checked on 16 Nov 2026 by reading OpenAI pages (help.openai.com, learn.chatgpt.com, developers.openai.com, openai.com) through a text extractor (Tavily extract and search). I could not take screenshots or open the real app, so every menu label is from OpenAI's written pages, not from the screen.

Reading notes:
- help.openai.com refused the plain web-fetch tool (HTTP 403), so those pages were read through Tavily extract instead. The text came back whole.
- Help Center pages show only "Updated: N days ago". The dates below are worked out from 16 Nov 2026 and are approximate (about, give or take a day).
- developers.openai.com/codex/... now redirects to learn.chatgpt.com/docs/... (ChatGPT Learn). Both are OpenAI sites.
- Where a page was seen only as a search excerpt and not read in full, it says "excerpt only".
- Third-party posts: one OpenAI Developer Community forum thread was seen (users, not OpenAI staff). It is used only as an unconfirmed hint, in item 1.

## Pages opened (full list)

- https://openai.com/index/chatgpt-for-your-most-ambitious-work/ (extract, partial)
- https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex (full)
- https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan (partial)
- https://help.openai.com/en/articles/6825453-chatgpt-release-notes (partial)
- https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt (full)
- https://help.openai.com/en/articles/10169521-projects-in-chatgpt (full)
- https://help.openai.com/en/articles/20001256-plugins-in-chatgpt (full)
- https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt (full)
- https://help.openai.com/en/articles/20001278-creating-and-editing-documents-spreadsheets-and-presentations-with-chatgpt-work (full)
- https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions (full)
- https://help.openai.com/en/articles/8590148-memory-in-chatgpt (partial)
- https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt (partial)
- https://help.openai.com/en/articles/8914046-temporary-chat-in-chatgpt (excerpt only)
- https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites (excerpt only)
- https://help.openai.com/en/articles/8792828-chatgpt-business-overview (excerpt only)
- https://learn.chatgpt.com/docs/app (read; was developers.openai.com/codex/app)
- https://learn.chatgpt.com/docs/get-started-with-work (full)
- https://learn.chatgpt.com/docs/use-chatgpt (partial)
- https://learn.chatgpt.com/docs/pricing (partial)
- https://learn.chatgpt.com/docs/personalize (partial)
- https://learn.chatgpt.com/docs/customization/memories (partial)
- https://learn.chatgpt.com/docs/reference/slash-commands (full)
- https://learn.chatgpt.com/docs/reference/settings (partial)
- https://learn.chatgpt.com/docs/skills-and-plugins (partial)
- https://learn.chatgpt.com/docs/projects (partial)
- https://learn.chatgpt.com/docs/automations (partial)
- https://learn.chatgpt.com/docs/artifacts-viewer (partial)
- https://learn.chatgpt.com/docs/long-running-work (partial)
- https://learn.chatgpt.com/docs/permission-modes (excerpt only)
- https://learn.chatgpt.com/docs/sandboxing (excerpt only)
- https://learn.chatgpt.com/docs/windows/windows-app (excerpt only)
- https://learn.chatgpt.com/docs/whats-new (excerpt only)
- https://developers.openai.com/codex/guides/agents-md (partial)
- https://developers.openai.com/codex/cli/slash-commands (partial)
- https://developers.openai.com/codex/agent-approvals-security (partial)
- https://developers.openai.com/codex/sites (excerpt only)
- https://learn.chatgpt.com/docs/enterprise/chatgpt-work-local-security (excerpt only)
- https://learn.chatgpt.com/guides/best-practices (excerpt only)
- https://community.openai.com/t/where-did-my-chatgpt-projects-go/1386177?page=7 (third party, excerpt only)

Not opened or not found: no OpenAI page that shows a screenshot of the full desktop sidebar; no OpenAI page that names the exact "context left" indicator in the desktop app; no page giving the exact click path to start a Temporary chat on desktop.

---

## 1. Getting the desktop app, and switching Chat / Work / Codex

Answer:
- The ChatGPT desktop app is for Mac and Windows (Linux also exists). Download page lists "Download ChatGPT for macOS, Windows, or Linux." The page's button reads "Download for macOS (Apple Silicon)"; Intel Macs are not mentioned. Windows can also install from the Microsoft Store (winget id 9PLM9XGG6VKS).
- Existing Codex app users: updating the app turns it into the new ChatGPT desktop app. The old ChatGPT desktop app is renamed "ChatGPT Classic".
- Switching: use the menu to select ChatGPT or Codex. Inside ChatGPT, a toggle above the composer picks Chat or Work. Codex is a separate view with its own history.
- Chat and Work chats appear together in Recents (sort, filter, pin). Existing ChatGPT Projects appear under Projects.
- "New chat" in Codex opens Quick Chat (Quick chat icon to the right of New chat).

Path: Menu › ChatGPT › (toggle above composer) Chat | Work. Menu › Codex.

Source: https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex ; https://learn.chatgpt.com/docs/app ; https://learn.chatgpt.com/docs/windows/windows-app ; https://openai.com/index/chatgpt-for-your-most-ambitious-work/ ; https://help.openai.com/en/articles/6825453-chatgpt-release-notes (16 July 2026 entry: "A global switcher lets you choose between ChatGPT and Codex. In ChatGPT, choose Chat ... or Work").
Page date: Work and Codex help page updated about 6 Nov 2026 ("10 days ago"); release note dated 16 July 2026; launch post 9 July 2026; learn.chatgpt.com pages show no date.
Status: CONFIRMED for the switch (menu ChatGPT / Codex, toggle Chat / Work) and for the download. CHECK ON SCREEN for the exact left-hand sidebar list. The launch post only has image alt text: "ChatGPT desktop app menu with Work selected above Codex, Scheduled, and Sites." The Help Center wording is different (Work is a toggle inside ChatGPT, not a top-level item). Unconfirmed hint from a user forum post: the sidebar showed "New Task, Projects, Scheduled, Plugins, Sites, Chat". Do not rely on that.

## 2. Which plans include Work and Codex

Answer:
- Pricing page: "ChatGPT Work and Codex are included in your ChatGPT Free, Go, Plus, Pro, Business, Edu, or Enterprise plan." Work and Codex share one usage allowance.
- Launch post: the desktop app with Chat, Work and Codex is available "to users on every plan, including Free."
- Work on web and mobile is different: release note says "paid plans except Free and Go" (Pro, Pro Lite, Enterprise, Edu first; Plus and Business followed). Help page: Work in the desktop app is available "when included for your plan and workspace".
- Codex: "included across ChatGPT plans, including Free and Go." Codex Cloud (cloud tasks) is not included with Free or Go.
- Business: Standard seats ($25 monthly, $20 annual per user) include ChatGPT, Work and Codex; Premium seats have higher usage. Enterprise and Edu: Work needs admin permissions (and Enterprise Key Management for eligible workspaces); it is on by default for the default workspace role unless an admin turns it off.
- Sites is not available on Free or Go.

Source: https://learn.chatgpt.com/docs/pricing ; https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan ; https://help.openai.com/en/articles/6825453-chatgpt-release-notes ; https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex ; https://help.openai.com/en/articles/8792828-chatgpt-business-overview (excerpt only).
Page date: Codex plan page updated about 11 Nov 2026 ("5 days ago"); Work and Codex page about 6 Nov 2026; release note 9 July 2026.
Status: CONFIRMED that Work and Codex are included on all plans in the desktop app. CHECK ON SCREEN for Free and Go users: whether Work (not just Chat and Codex) is usable in the desktop app on those plans. The pricing page and launch post say yes; the Help page hedges with "when included for your plan".

## 3. Custom instructions; Work vs Codex instructions

Answer:
- ChatGPT custom instructions: Settings › Personalization › Custom Instructions. Make sure "Enable customization" is on, then type in the "Custom Instructions" field. (On iOS and Android the path is Settings › Customize ChatGPT.) Available on all plans, applied immediately to all chats. Limit: 1,500 characters on Free and Go; 5,000 on Plus, Pro, Business, Enterprise and Edu.
- Settings › Personalization also has "Base style and tone" (personality).
- Project instructions: inside a project, ••• › Project settings. They apply only in that project and override the global custom instructions. In project chats the account-level custom instructions are not used.
- Work: no separate Work-only instructions page was found. A Work task in a ChatGPT project uses the project's instructions. A shared Work task link lists "custom instructions" among things not shared, which implies Work uses the account's custom instructions, but no OpenAI page says so plainly.
- Codex: personal instructions are stored in your global AGENTS.md. In the desktop app: Settings › Personalization lets you "Edit your personal instructions in AGENTS.md for the selected machine." File location: ~/.codex/AGENTS.md (or ~/.codex/AGENTS.override.md for a temporary override). Project-level AGENTS.md files in the repository root and folders below it are layered on top. Size cap 32 KiB by default. Slash command /init creates an AGENTS.md scaffold for the current project.

Path: Settings › Personalization › Custom Instructions (Chat). Settings › Personalization (Codex: AGENTS.md editor). Project: ••• › Project settings.
Source: https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions ; https://learn.chatgpt.com/docs/personalize ; https://learn.chatgpt.com/docs/reference/settings ; https://developers.openai.com/codex/guides/agents-md ; https://help.openai.com/en/articles/10169521-projects-in-chatgpt
Page date: custom instructions page about 29 Oct 2026 ("18 days ago"); projects page about 8 Nov 2026; learn.chatgpt.com pages undated.
Status: CONFIRMED for ChatGPT custom instructions path, fields and limits, project instructions, and Codex AGENTS.md. CHECK ON SCREEN for whether Work reads the same Custom Instructions field (best guess: yes, same account setting) and for whether the desktop Settings › Personalization screen shows both the Custom Instructions box and the AGENTS.md editor, or only one depending on whether ChatGPT or Codex is selected.

## 4. Memory

Answer:
- Path: Settings › Personalization › Memory. Controls vary by account and may include: Memory (or "Enable memory"), Reference saved memories, Reference chat history, Memory summary, Manage, Saved memories.
- Turning off "Reference saved memories" also turns off "Reference chat history". With saved memories on, chat history can be switched separately. Turning chat history off schedules remembered information for deletion within 30 days; original chats stay.
- View and delete: ask ChatGPT to forget a saved memory, or delete it from Memory settings (Manage / Saved memories). Deleting a chat does not delete a separate saved memory. Deletions can take time to propagate; logs may be kept up to 30 days.
- Work uses the account's ChatGPT memory settings. It does not use the local Codex memory store.
- Codex has its own local memories, off by default: Settings › Personalization › "Enable memories" (the Settings page words it "Enable Codex memories"). Per chat: /memories.
- Temporary chat does not create or update memories.

Source: https://help.openai.com/en/articles/8590148-memory-in-chatgpt ; https://learn.chatgpt.com/docs/customization/memories ; https://learn.chatgpt.com/docs/reference/settings
Page date: memory help page shows no date in the text I read; learn.chatgpt.com pages undated.
Status: CONFIRMED for the path and control names. CHECK ON SCREEN for the exact click to open the saved-memory list (the page says "Manage" or "Saved memories" depending on the account) and for the exact on/off label ("Enable memory" vs the two "Reference" toggles).

## 5. Projects

Answer:
- Create: select "New project" in the sidebar, enter a name, pick an icon and colour.
- Project instructions: ••• › Project settings. Project files: upload PDFs, spreadsheets, docs, images or paste text; Add sources links Google Drive files and folders, and Slack channels. Save a reply with "Add to project sources". Limits per project: Free 5 files; Go and Plus 25; Pro, Business, Enterprise and Edu 40.
- Project memory: Project settings › Memory › "Default memory" or "Project-only memory" (then Save). Project-only memory ignores saved memories and outside chats. Shared projects are always project-only.
- Work and projects: the Work page says, "From a project, choose Chat to start a new chat, or choose Work to start a Work chat using the project's context." BUT the Projects page says that with project-only memory "ChatGPT Work is not available in the project." So Work in a project works with default memory; it is blocked with project-only memory.
- A scheduled task created inside a project cannot read that project's files.
- In the desktop app there are also "local projects": a project that points at one or more folders on your computer. Open the project's menu › Edit project › Add folder; "Make primary" sets the working folder. Projects do not need a folder.

Source: https://help.openai.com/en/articles/10169521-projects-in-chatgpt ; https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex ; https://learn.chatgpt.com/docs/projects ; https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt
Page date: projects page about 8 Nov 2026 ("8 days ago").
Status: CONFIRMED. The Work-versus-project-only-memory conflict is between two OpenAI pages, so CHECK ON SCREEN before telling readers which memory setting to choose for a Work project.

## 6. Privacy and training

Answer:
- Stop chats training models: on web, account menu › Settings › Data controls › "Improve the model for everyone" › turn off › Done. On iOS and Android: sidebar › profile icon › Settings › Data controls › turn off "Improve the model for everyone". The setting applies across web and mobile when signed in. Turning it off does not delete or hide saved chats. Desktop app path was not stated separately (Settings › Data controls is the best guess).
- Defaults: personal Free, Plus and Pro: sharing is on by default. Business, Enterprise, Edu (and Healthcare): OpenAI does not use inputs or outputs to train models by default.
- Codex has a separate setting: "Include environments" in Codex settings, which controls whether extra context from Codex environments can train models. It is not changed by the ChatGPT setting.
- Temporary chat: stays out of history, does not create or update memories, and is not used to improve models while it remains temporary. You choose Personalized or Unpersonalized before you start. OpenAI may keep a copy up to 30 days for safety. Saving it turns it into a normal chat that follows your normal settings.
- Work local security note: files can stay on the computer, but relevant excerpts, prompts, screenshots and browser content may be sent to OpenAI to complete a task.

Source: https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt ; https://help.openai.com/en/articles/8914046-temporary-chat-in-chatgpt (excerpt only) ; https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan ; https://learn.chatgpt.com/docs/enterprise/chatgpt-work-local-security (excerpt only)
Page date: Codex plan page about 11 Nov 2026; data controls and temporary chat pages show no date in the text I read.
Status: CONFIRMED for the training setting path and defaults. CHECK ON SCREEN for where the Temporary chat button sits in the desktop app (no OpenAI page I read gave the click).

## 7. Working folder / local folder access

Answer:
- Work in the desktop app can use local files and desktop apps with your permission: "Open a local folder or project and grant access only to the files the task needs." Work on web and mobile cannot reach files on your computer.
- Choosing a folder: in Work or Codex on desktop, open a local folder, or add a folder to a local project (project menu › Edit project › Add folder; "Make primary" sets the default working folder). New chats start in the primary folder.
- Local or Cloud: if your workspace has local computer access, the composer shows a Cloud / Local choice. Local tasks run on your computer; Cloud tasks run in OpenAI's cloud and can continue across devices, but steps needing your files need the laptop online. If the computer is offline at the start of a turn, the task can continue in a cloud container without your files.
- Persistent filesystem: no OpenAI page says Work has its own persistent sandbox folder. Cloud Work files "may be saved to Library where available"; local outputs "may remain in local projects or folders."
- Codex: it works in the folder or project you open; it can read, edit and run commands inside that workspace (sandbox "workspace-write"). It starts from the primary folder and finds AGENTS.md, skills and config.toml there.

Source: https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex ; https://learn.chatgpt.com/docs/projects ; https://learn.chatgpt.com/docs/get-started-with-work ; https://help.openai.com/en/articles/20001278-creating-and-editing-documents-spreadsheets-and-presentations-with-chatgpt-work
Page date: Work and Codex page about 6 Nov 2026; others undated.
Status: CONFIRMED for local folder access and folder choice. CHECK ON SCREEN for the exact label and position of the "Cloud / Local" selector and the "Open folder" button; and whether a Work-specific persistent workspace exists (no page says it does).

## 8. Plugins (apps / connectors)

Answer:
- Current name: "plugins". Help Center: "Plugins expand what you can do with ChatGPT and Codex." A plugin can bundle skills and connected "apps" (an app connects ChatGPT to a service like Slack or Google Drive). The older word "connectors" survives in some URLs only. ChatGPT and Codex share one plugin directory.
- Reaching the directory: Help Center says "Go to Plugins on the sidebar on ChatGPT web, desktop, or mobile" (directory link https://chatgpt.com/plugins). ChatGPT Learn says "Select Customize, then Plugins, in the left navigation to view the plugins library." Connected accounts are managed at Settings › Plugins.
- Install and connect: open the plugin › "Install plugin" › "Connect" › sign in to the provider account › review permissions. For Google, if you see "ChatGPT needs all requested permissions", choose Try again and tick "Select all" on Google's screen.
- Using one: type @ and the plugin name, or select + and pick it, or choose Plugins in the composer.
- Seen in the directory (images on OpenAI pages): Google Drive, Outlook Email, Gmail, Teams, Slack, SharePoint, Salesforce MCP, Adobe Acrobat, Zoom, LinkedIn, Google Calendar, GitHub, Canva, Dropbox.
- Microsoft calendar: no page I read names a Microsoft or Outlook Calendar plugin. Outlook Email and Teams ("Look up events and availability") are listed.
- Business workspaces: apps are on by default; admins manage plugins in the Admin console › Plugins. Enterprise and Edu start with a selected set of apps on.

Source: https://help.openai.com/en/articles/20001256-plugins-in-chatgpt ; https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt ; https://learn.chatgpt.com/docs/get-started-with-work ; https://learn.chatgpt.com/docs/skills-and-plugins ; https://openai.com/index/chatgpt-for-your-most-ambitious-work/
Page date: plugins page about 30 Oct 2026 ("17 days ago"); app accounts page about 31 Oct 2026 ("16 days ago").
Status: CONFIRMED for the name "plugins", the install and connect steps, and the plugins listed. CHECK ON SCREEN for the exact sidebar label: two OpenAI pages disagree ("Plugins" on the sidebar vs Customize › Plugins). Also CHECK ON SCREEN for a Microsoft/Outlook calendar plugin.

## 9. Scheduled tasks

Answer:
- Create (Chat or Work): go to Scheduled, or just ask in a chat ("Let me know when my package is delivered", or "Every Monday morning, review ... "). ChatGPT drafts the task; you review the schedule, then confirm. The Scheduled page has a "Schedule a task" input and an "Active" filter.
- Event-triggered tasks run in Work (Gmail new message, Slack new channel message, GitHub pull request activity). Connect the app first at Settings › Apps (the Scheduled help page still says "Settings > Apps"; the app-accounts page says Settings › Plugins). Review "Trigger", "Condition" and "Prompt". Create or edit triggers on web or mobile; the desktop app can show but not edit them.
- Where listed: "Scheduled". On desktop: "Find all scheduled tasks and their runs on Scheduled in the ChatGPT desktop app sidebar." Also Settings › Notifications › Manage tasks. If Scheduled is missing in the desktop app, use ChatGPT on the web.
- Limits: active tasks 3 on Free and Go, 5 on Plus, 10 on Business and Edu, 15 on Pro and Enterprise. Free users: once a day at most. Paid: up to hourly.
- Must the computer be on? Cloud tasks (made on web, or set to Cloud) run in OpenAI's cloud. Tasks that use local files: "Keep the computer on and the app running when a scheduled task needs local files." Tasks that run only on your computer cannot be scheduled from a shared link.
- Codex has its own "automations", but the current docs call them scheduled tasks and manage them in the same Scheduled view.
- Approvals: a task that would send a message or change external data may pause until you approve.

Source: https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt ; https://learn.chatgpt.com/docs/automations ; https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex
Page date: scheduled tasks help page about 11 Nov 2026 ("5 days ago").
Status: CONFIRMED. CHECK ON SCREEN for whether the Scheduled item shows in the desktop sidebar for your account and version (the Help page says availability depends on app version and account).

## 10. Slash commands, skills, saved prompts

Answer:
- Desktop app slash commands (type / in the composer, then pick or filter): /approve, /archive, /chat, /cloud, /cloud-environment, /compact, /fast, /feedback, /fork, /goal, /ide-context, /init, /local, /mcp, /memories, /model, /new, /pet, /pin, /plan, /project, /reasoning, /rename, /review, /side, /status, /usage, /worktree. "Available commands vary based on your environment and access." The page does not say whether Work and Codex show different lists.
- Skills: type $ in the Codex composer to invoke a skill; in ChatGPT use @ mentions. Enabled skills also appear in the slash list. Build one with @skill-creator in ChatGPT or $skill-creator in Codex.
- Custom prompts appear as /prompts:<name> commands (the page's wording).
- Plugins are called with @ (see item 8). Templates: @Documents, @Spreadsheets, @Presentations open a Templates gallery; @Template-Creator makes a template.
- Codex CLI has its own, longer list (for example /permissions, /resume, /app, /side).

Source: https://learn.chatgpt.com/docs/reference/slash-commands ; https://learn.chatgpt.com/docs/skills-and-plugins ; https://developers.openai.com/codex/cli/slash-commands ; https://help.openai.com/en/articles/20001278-creating-and-editing-documents-spreadsheets-and-presentations-with-chatgpt-work
Page date: undated (ChatGPT Learn pages).
Status: CONFIRMED for the command list as written. CHECK ON SCREEN for which commands show in Work compared with Codex.

## 11. File types Work can create; where files go

Answer:
- Work "can create or edit documents, spreadsheets, presentations, reports, and analyses". Template starting formats named: Word (.docx), Excel (.xlsx), PowerPoint (.pptx), or a Google Doc, Sheet or Slides link. Native Google Docs, Sheets and Slides are supported when Google Workspace is connected.
- Conflict: the Help article (updated about mid Sep 2026) says "PowerPoint is not included in this Work desktop flow at launch", and Excel direct control needs the ChatGPT for Excel add-in used from Codex. But the ChatGPT Learn pages show a Work example that returns "Solara Health.pptx" and a spreadsheet example, and the Work with files page shows a "Create PPT ... output.pptx" example.
- PDFs: the desktop app previews generated documents, presentations, spreadsheets and PDFs beside the chat; on the web, Work can create a PDF and you download it. HTML and LaTeX previews also exist.
- Where saved: cloud Work files "may be saved to Library where available". Local desktop outputs "may remain in local projects or folders" and do not automatically appear on web or mobile. Files made in Temporary Chat are not saved to Library.

Source: https://help.openai.com/en/articles/20001278-creating-and-editing-documents-spreadsheets-and-presentations-with-chatgpt-work ; https://learn.chatgpt.com/docs/artifacts-viewer ; https://learn.chatgpt.com/docs/get-started-with-work
Page date: Help article about mid Sep 2026 ("2 months ago"); Learn pages undated.
Status: CHECK ON SCREEN for .pptx and .docx creation in Work on the desktop (OpenAI's own pages disagree). CONFIRMED that Google Docs/Sheets/Slides and spreadsheet and PDF output are supported.

## 12. Long chats, context, compaction

Answer:
- Default context window for GPT-6.1 Sol in Work and Codex is 500,000 tokens. Longer chats count toward usage limits (no extra surcharge on included allowance).
- /compact "Compact the current chat's context." Codex also compacts automatically; the app can show "Context automatically compacted". Advice: if that message repeats without progress, stop the task and start a new chat with a short summary of the goal and work done. Starting a new chat does not reset usage limits.
- /status "Show the chat ID, context usage, and rate limits."
- Best practice page: use one chat per coherent outcome; one chat for a whole project gives bloated context and worse results.
- /side starts a temporary side chat without interrupting the main one; /fork copies a chat.
- I did not find an OpenAI page that names or shows a visual "context left" indicator in the desktop app.

Source: https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex ; https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan ; https://learn.chatgpt.com/docs/reference/slash-commands ; https://learn.chatgpt.com/guides/best-practices (excerpt only)
Page date: Work and Codex page about 6 Nov 2026; Codex plan page about 11 Nov 2026.
Status: CONFIRMED for the 500,000 figure (for that one model), /compact, /status and the advice. CHECK ON SCREEN for the on-screen context indicator and whether Work (not just Codex) auto-compacts.

## 13. Approvals and permissions

Answer:
- Work: "You can follow its progress, answer questions, change direction, and approve important actions." Cloud browser: "it will always ask for confirmation before consequential actions, such as completing a reservation or payment." Connected apps: an action that sends a message or changes external data may require approval, and a scheduled task pauses until you approve. Spoken approval is not supported; use on-screen controls.
- Desktop permissions control (below the composer): "Ask for approval" (start here; works inside the current workspace and pauses before going beyond it), "Approve for me" (same sandbox, but eligible requests go to automatic review), and "Full access". Named or custom permission profiles may also appear. Which modes show depends on app version, setup and workspace rules. Same control is used by Work and Codex in the app.
- CLI and config names: sandbox modes read-only, workspace-write, danger-full-access; approval policies on-request and never (the "untrusted" policy is retired). In the CLI use /permissions.
- Destructive tool calls from apps always need approval when the tool says it is destructive.
- Windows: select "Ask for approval" under the composer before sending to get the sandbox.

Source: https://learn.chatgpt.com/docs/permission-modes (excerpt only) ; https://learn.chatgpt.com/docs/sandboxing (excerpt only) ; https://developers.openai.com/codex/agent-approvals-security ; https://help.openai.com/en/articles/6825453-chatgpt-release-notes ; https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt ; https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex
Page date: undated for Learn pages; release note 9 July 2026.
Status: CONFIRMED for the three mode names and the sandbox and approval names. CHECK ON SCREEN for the exact third label ("Full access" appears in prose; one docs example shows "Agent (full access)") and whether the control appears in Work, not just Codex.

## 14. "Sites"

Answer: Sites turns your work or ideas into an interactive site or web app (dashboards, trackers, prototypes, internal portals), hosted by ChatGPT, that you can share with your team or publicly by a link. In public beta; new Sites are private by default; not on Free or Go.
Create: Work (or Codex) in the desktop app, describe the website, include the word "website" or mention @Sites; preview, then deploy to get a URL.

Source: https://openai.com/index/chatgpt-for-your-most-ambitious-work/ ; https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites (excerpt only) ; https://developers.openai.com/codex/sites (excerpt only)
Page date: launch post 9 July 2026; Sites help page shows no date in the excerpt.
Status: CONFIRMED.

## 15. Codex: install, sign-in, settings, use without code

Answer:
- Install: same app as above (the ChatGPT desktop app; Codex is a view inside it). Sign in with your ChatGPT account; Codex is included on all plans incl. Free and Go (usage limits vary). You may be asked to add or verify a phone number. Codex can also be used in the CLI, the IDE extension, and Codex web.
- Settings: Open Settings from the app menu, or Cmd+, (Mac) or Ctrl+, (Windows). Sections named: General, Profile, Computer Use, Personalization, Suggested prompts, Memories, Archived chats. Personalization holds the AGENTS.md editor and "Enable Codex memories". Config file: ~/.codex/config.toml (Mac and Linux) or %USERPROFILE%\.codex\config.toml (Windows).
- Choosing a folder: open a local folder or local project in Codex (see item 7). Slash commands /project and /init help.
- Without a code project: yes. "Projects don't need a folder." The Work page says "If you have used Codex for non-coding work, you can stay in Codex or use ChatGPT Work instead." In Codex you can still start a chat without a project; "New chat" opens Quick Chat. Differences: Codex shows developer detail (diffs, Git, shell commands, a pull requests pane); ChatGPT Work hides them.

Source: https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan ; https://learn.chatgpt.com/docs/app ; https://learn.chatgpt.com/docs/reference/settings ; https://learn.chatgpt.com/docs/use-chatgpt ; https://learn.chatgpt.com/docs/get-started-with-work ; https://learn.chatgpt.com/docs/projects
Page date: Codex plan page about 11 Nov 2026; Learn pages undated.
Status: CONFIRMED for sign-in, plan inclusion, settings shortcut and section names, and that a folder is not required. CHECK ON SCREEN for whether a Codex chat with no project at all is offered on the first launch screen (Learn page: "Start a chat, create a project, or open a folder").

---

## Contradictions with the "Already known" list

1. Menu shape: the launch post's image alt text says "Work selected above Codex, Scheduled, and Sites". OpenAI's Help Center and release notes (16 July 2026) describe it differently: a menu with ChatGPT and Codex, and a Chat / Work toggle inside ChatGPT. Treat the sidebar list as unconfirmed.
2. Rollout wording: the launch post says Work rolled out to Pro, Enterprise, Edu first, then Plus and Business. Release notes also name "Pro Lite". Work on web and mobile excludes Free and Go; the desktop app with Chat, Work and Codex is stated as available on every plan including Free.
3. Plugins directory entry point: Help Center says "Plugins" on the sidebar; ChatGPT Learn says Customize › Plugins. Connected accounts are at Settings › Plugins.
4. Scheduled Tasks "on a trigger": confirmed, but only Gmail, Slack and GitHub events, on Plus and above, created on web or mobile (desktop can show them, not edit triggers).
5. Not a contradiction but a trap: Work does not run in a project set to project-only memory.

---

## Menu paths used in the guide, traced (added by the build session, 16 Nov 2026)

Every ChatGPT click path in ChatGPT_Workspace_Field_Guide.html, with the item above that backs it. "Check on screen" paths have an "If the words look different" box in the guide.

1. chatgpt.com/download (Step 1). Item 1 confirms the download page exists, not this exact address. Check on screen; the guide says to download only from chatgpt.com or openai.com.
2. Menu ChatGPT or Codex; Chat / Work toggle above the message box (Steps 1, 6). Item 1, confirmed.
3. Settings by Cmd , or Ctrl , (Step 3). Item 15, confirmed.
4. Settings › Personalization › Memory: Reference saved memories, Reference chat history (Step 3, Work). Item 4, confirmed; exact toggle labels check on screen.
5. Settings › Data controls › Improve the model for everyone (Step 3). Item 6, confirmed for web and phone; desktop is best guess, check on screen.
6. Settings › Personalization › Enable Codex memories; Include environments (Step 3, Codex). Items 4 and 6, confirmed.
7. Permissions control under the message box: Ask for approval; Full access (Step 3, fixes table). Item 13, confirmed; whether Work shows it is check on screen.
8. Settings › Personalization › Custom Instructions, Enable customization (Step 4, Work). Item 3, confirmed; whether Work reads it is check on screen.
9. Settings › Personalization › personal instructions (AGENTS.md) (Step 4, Codex). Item 3, confirmed.
10. Plugins in the sidebar, or Customize › Plugins; Install plugin; Connect; Settings › Plugins (Step 5, fixes table). Item 8, confirmed except the sidebar entry point, which is check on screen.
11. Cloud or Local; open a folder (Step 6, Work). Item 7, confirmed; exact labels check on screen.
12. Open folder; Edit project › Add folder; Make primary (Step 6, Codex; Projects). Items 5 and 7, confirmed; "Open folder" label check on screen.
13. Scheduled in the sidebar; Schedule a task (Step 8). Item 9, confirmed; sidebar entry check on screen.
14. New project; ••• › Project settings; Default memory (Projects, Work). Item 5, confirmed; the Work and project-only memory conflict is check on screen.
15. /status (backpack). Items 10 and 12, confirmed; whether Work shows it is check on screen.
16. @ for skills in ChatGPT, $ in Codex (Learn next). Item 10, confirmed.
17. Library for cloud files; Recents (Where things are saved). Items 1 and 11, confirmed.
18. Event-triggered tasks on Plus and up, made on web or phone (Learn next). Item 9, confirmed.
19. Sites, not on Free or Go, private by default (Learn next). Item 14, confirmed.

Not ChatGPT paths (computer settings, not checked against OpenAI): Finder and File Explorer folder steps (Step 2); System Settings › Keyboard dictation and Windows H (Step 7).

## Build checks (16 Nov 2026)

- Headless Chrome at 1280 and 375 wide: no sideways scroll at either width; brand fonts and logo load.
- Ticked two steps: progress read "2 of 9 setup steps done" and the contents list crossed both off. After reload the ticks, the progress bar and the Codex choice all stayed.
- Switch: Codex hides the Work steps and shows the Codex steps; the running word changes to Codex.
- Storage blocked: the page still works (ticks and switch work, nothing is remembered).
- Copy: headless Chrome blocks the clipboard, so only the backup path was seen ("Selected: press Cmd C or Ctrl C"). The normal copy path is not tested.
- Rulebook lengths: long 4,336 characters (Plus limit 5,000); short 990 (Free and Go limit 1,500).
- Leftover-word search (Claude, Cowork, Anthropic, Brad, environmental, legal, teal codes): two hits for "legal", both as a kind of risk in pros and cons. Kept on purpose.
- Impeccable detector: fixed one skipped heading. Remaining flags are false alarms: fonts and sizes are judged against the website's DESIGN.md, not the guide style; banned-word and short-sentence flags are inside the Rulebook's own ban list and instructions; the small-capitals line above the title and the box spacing match the source guide and the brand label style.
