# Gemini guide: facts and step map

In plain words: Gemini can do most of the Claude guide. On a work account it cannot hold personal instructions. The Gemini app cannot make folders, but Gemini inside Google Drive can, so the guide keeps a folder step. The guide has 7 steps. Nothing is built until Brad approves this map.

Status: approved by Brad, 18 Nov 2026, with all four decisions. Built as `field_guide_source_gemini.html`. Revised with Brad's folder research (Part 1, section 8). Task prompt: `00_Governance/Sessions/Prompts/2026-11-18-GEMINI_FIELD_GUIDE.md`.

How this was checked: three research helpers opened official Google pages on 18 Nov 2026. The quotes below are what the page fetch returned. Re-open a page before any of its wording goes into the guide word for word. Nothing was seen in a live Google Workspace account.

## Part 1. The facts

### 1. Which plans include Gemini

1. Gemini app: Business Starter, Standard and Plus all include it. Google lists Business Starter, Standard and Plus as core-service editions for the Gemini app. knowledge.workspace.google.com/admin/gemini/turn-the-gemini-app-on-or-off (updated 2026-11-10).
2. Starter is much weaker. It has "Basic access - access varies", a 32,000 context window against 1 million on Standard and Plus, and 5 deep research reports a month. knowledge.workspace.google.com/admin/getting-started/editions/compare-business-editions (2026-11-10).
3. Gemini in Gmail, Docs, Drive and Calendar: Standard and Plus, yes ("Access to the Gemini AI assistant in Gmail, Docs, Meet, and more", business-editions page). Starter: UNCONFIRMED. The compare page seems to tick Gmail for Starter, and the editions page lists only the Gemini app for Starter.

What it means: the guide needs Business Standard or higher. A 32,000 window cannot hold the Rulebook, the profile and a morning's email.

### 2. Desktop app and sign-in

1. Desktop apps exist: "Runs on Windows 10 or later" and "Runs on Apple Silicon MacBooks and requires macOS Sequoia (15.0) or later". gemini.google/desktop/
2. Mac, work account: "a work or school account that your administrator has enabled Gemini". support.google.com/gemini/answer/17011627. Windows with a work account: UNCONFIRMED.
3. Browser: "Make sure you're signed into your work or school account." support.google.com/gemini/answer/14620100
4. Admin switch is on by default for users over 18 with a qualifying licence (Admin console › Generative AI › Gemini app).

What it means: Step 1 uses the browser, gemini.google.com, which works on every computer. The desktop app goes to "Try these next" until Windows is checked.

### 3. Personal instructions and one shared Rulebook

1. The Gemini app's own instructions and memory of past chats are off for work accounts: "This feature isn't available when you sign in to a work, school, or supervised Google Account." support.google.com/gemini/answer/16598625
2. Gems work on business accounts and can be shared with specific people or the whole organisation: "anyone signed in to an account in your organization can open the Gem." support.google.com/gemini/answer/16504957
3. Admins can only turn Gem sharing on or off. No setting was found to push one Gem to every user. knowledge.workspace.google.com/admin/gemini/turn-gem-sharing-on-or-off
4. A Gem can use Drive files as knowledge and reads the live file: "If you add a file from your Drive, Gemini will use the most recent version of the file." support.google.com/gemini/answer/15146780
5. Anyone who can open a shared Gem can read its instructions and files.
6. Gems are being replaced by "skills". For Business plans: "No sooner than March 1, 2027." knowledge.workspace.google.com/admin/generative-ai/gemini-app/about-the-transition-to-skills (updated 9 Nov 2026)

What it means: the Rulebook lives once, as a Google Doc in the company library, kept by Clarity Engine. Each person makes one small Gem whose knowledge files are that Rulebook Doc and their own profile Doc. Edit the Rulebook once and every Gem reads the new version. The guide will need a rewrite when Gems become skills.

### 4. Reading Drive, Gmail and Calendar, and saving

1. Connected Google apps are on by default for business accounts, but History must be on: "Users must have Gemini conversation history turned on." knowledge.workspace.google.com/admin/generative-ai/gemini-app/turn-google-apps-in-gemini-on-or-off (2026-11-10)
2. Each new chat must ask for the app by name: "for each new conversation, you need to ask Gemini explicitly to get information from the other app." support.google.com/gemini/answer/14959807
3. "Only sees what the person can see": UNCONFIRMED for the Gemini app. Google says it only for Workspace Studio.
4. The Gemini app cannot "create folders or move content between folders" (same page). Gemini inside Google Drive can. See section 8.
5. Export to Docs "saves a new doc in Google Drive". No folder choice is mentioned. Files made by Ask Gemini in Drive save "to your My Drive root folder".
6. Gmail drafts: the Export menu offers "Draft in Gmail", which makes a new draft, not a reply in the thread. Another page says the Gmail connection cannot create drafts. The two pages contradict each other.
7. Calendar: Gemini can "Create, find, and edit your events". Whether it asks first: UNCONFIRMED.
8. Sending email from the Gemini app: no page says it can.

What it means: Gemini reads well but cannot file its own work. The reader exports once and moves the file. Replies are drafted in Gmail's own Gemini panel, inside the thread.

### 5. Anything like Cowork

1. Gemini Agent: "isn't available if you sign in with a work or school Google Account." support.google.com/gemini/answer/16596215
2. Google Workspace Studio is in all Business plans. It can "Choose the folder in Google Drive to save the doc", draft replies, and start "at a specific date and time". workspace.google.com/studio/ and support.google.com/workspace-studio/answer/16444479
3. Gemini's scheduled actions on work accounts: two Google pages contradict each other. UNCONFIRMED.

What it means: no folder agent in the guide. A daily morning brief would need a Studio flow. That is setup work for Clarity Engine, and is not taught.

### 6. NotebookLM (now Gemini Notebook)

1. In Business Starter, Standard and Plus as a core service. support.google.com/notebooklm/answer/16337734
2. Drive sources "will sync every few minutes" (help page), but the Privacy Hub says it "creates a new copy of each file". These contradict each other.
3. Sharing a notebook with the whole organisation: UNCONFIRMED.

What it means: leave it out of this guide. The shared Rulebook Doc in each Gem already reads the library live, and a copy goes against the storage rule.

### 7. Training on business prompts

1. "Workspace does not use customer data for training models without customer's prior permission or instruction." Also: "Your chats and uploaded files won't be reviewed by human reviewers". knowledge.workspace.google.com/admin/generative-ai/generative-ai-in-google-workspace-privacy-hub (updated 6 Oct 2026)

What it means: there is no privacy switch to turn off, unlike Claude Step 3.

### 8. Folders (Brad's research, 18 Nov 2026)

Source: Brad's research doc, "Google Workspace Knowledge Bank & Automation Guide". Points 1 and 2 were re-checked on Google's pages on 18 Nov 2026. The rest is from the doc and was not re-opened. Brad's six live tests were not done; the doc lists them with the research tool's expected answers only. Brad ran the folder test on 18 Nov 2026 (point 7).

1. Gemini inside Google Drive can make folders and move files: "You can use Ask Gemini to move, rename, share, copy, and create files in Drive." Google's own example: "Create a new folder called Working Drafts and add @December Brainstorming to it". It asks the user to "Review suggested file management actions before confirmation." support.google.com/drive/answer/18745288 (needs "an eligible Google Workspace or Google AI plan").
2. Gemini inside Google Drive can read a folder, with limits: "The response that Gemini provides might not include every file in your selected folder. You can use Gemini to analyse only one folder at a time." support.google.com/drive/answer/16686465
3. The Gemini app (gemini.google.com) cannot be pointed at a folder. Typing @ picks the Drive service, and the picker takes single files only.
4. A Gem's knowledge takes single Drive files, not folders. A new file in a folder does not reach the Gem. Edits to a file already added do.
5. The two Google pages that seemed to contradict each other do not. The Gemini app cannot manage folders. Gemini in Drive can.
6. Workspace Studio flows can be shared, and each person who copies one runs it as themselves. Reading a whole folder in one step is not documented.
7. Live test, Brad, 18 Nov 2026: the Folder Builder pasted into Ask Gemini in Drive got "I cannot create, modify, or move folders and files in your Google Drive." The panel showed "You have limited access to Ask Gemini in Drive" and an Upgrade button, so the account may not be on an eligible plan. Business Standard was not tested.

What it means: the guide keeps a Claude-style folder step, but the reader makes the four folders by hand with New › New folder (the fallback in decision 4). The guide does not rely on Gemini to make or move anything. The folders are for filing. The Gem still reads only the files added to it.

## Part 2. The step map

1. Claude Step 1, Install Claude, becomes Gemini Step 1, Open Gemini. It runs in the browser at gemini.google.com with the work account. The desktop app comes later.
2. Claude Steps 2 and 6 (Make your folder, Build your folders) merge into Gemini Step 2, Build your folders. The reader opens drive.google.com, goes to My Drive, and makes `Gemini Workspace` with New › New folder, then four folders inside it (changed after Brad's live test, 18 Nov): `01 About Me`, `02 Briefings`, `03 Templates`, `04 Drop Zone`. Claude's other folders are left out: Cowork fills them itself, Gemini cannot, and project work stays in shared drives per the storage explainer.
3. Claude Steps 3 and 5 (Switch on the tools, Connect email and calendar) merge into Gemini Step 3, Check Gemini can see your email and calendar. Work accounts have no memory switch or privacy switch, and email and calendar are already connected. The reader checks History is on and asks one test question.
4. Claude Step 4, Paste the Rulebook, becomes Gemini Step 4, Make your Gem. The reader pastes a short instruction and adds the company Rulebook Doc and AI policy from the library. The Rulebook stays in one place.
5. Claude Step 7, The interview, becomes Gemini Step 5. It runs in the Gem and makes one profile Doc, `About me`, not seven files. The reader exports it to Docs, drags it into `01 About Me`, renames it, and adds it to the Gem.
6. Claude Step 8, Your first morning brief, becomes Gemini Step 6. The brief runs in the Gem. The Gem writes each reply; the reader pastes it into a Gmail reply and sends it. (Changed at build, 18 Nov: Gmail's own Gemini panel does not read About me, so its drafts would skip the reader's voice and lessons.) There is no schedule.
7. Claude Step 9, Teach it your edits, becomes Gemini Step 7. Gemini suggests rules. The reader pastes them into `About me`, which the Gem reads live.

After the steps, the same sections as Claude, changed where Gemini differs. Commands are typed as plain words (`morning brief`), because a slash in Gemini is unchecked. Projects become one more Gem per job, with the job's main files from its shared drive as knowledge (a Gem takes files, not folders). Questions about a whole folder go to Ask Gemini in Drive. The backpack section changes to "start a new chat after a long job", because no Gemini token warning is checked.

## Decisions for Brad

1. Business Standard or higher in What you need. Recommended, because Starter's 32,000 window is too small. Con: Starter firms cannot use the guide.
2. Each person makes one Gem that reads the single Rulebook Doc. Recommended, because it keeps one Rulebook and each person's own profile. Con: 15 small Gems exist, and the reader adds files to theirs in two steps.
3. No daily schedule in the guide. Recommended, because Gemini's own schedule is unconfirmed on work accounts and a Studio flow is setup work. Con: the brief is run by hand each morning until Clarity Engine sets one up.
4. (Fallback taken after Brad's live test, 18 Nov: the reader makes the folders by hand.) Gemini makes four folders in My Drive, from a Folder Builder pasted into Drive's Ask Gemini. Recommended, because it matches the Claude guide, Gemini does the work, and it follows the storage explainer. Con: not yet tried in a live account. If Ask Gemini cannot make nested folders in one prompt, the step falls back to the reader making them with New › Folder.

## Not checked

Brad ran the folder test only (it failed, see Part 1 section 8 point 7). The other five live tests were not done.

1. Every screen and menu name: no live Google Workspace account was used.
2. Whether Business Starter has Gemini in Gmail.
3. The number of Drive files a Gem can hold.
4. Whether Gemini treats a typed slash as a command.
5. Windows desktop app with a work account.
