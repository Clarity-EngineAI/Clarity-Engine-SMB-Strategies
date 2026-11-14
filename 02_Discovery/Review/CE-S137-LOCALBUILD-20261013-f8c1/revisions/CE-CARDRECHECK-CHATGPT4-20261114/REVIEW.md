# ChatGPT card recheck, last open cells (card v1.9)

14 November 2026. Task CE-CARDRECHECK-CHATGPT4-20261114. Status: Review. Built on branch `claude/form-platforms-chatgpt-20261030`. Not approved for client use.

**Done:** two of the four open cells are now set from OpenAI's current help pages. The other two stay "Not checked" because no page says.
**Not done:** Free and Go Folders (no page checked says whether those plans get local folders in the desktop app), the Enterprise storage figure, a real account, a real computer, a look at the samples in a browser.

## What changed

1. Go, Training on your chats: now Available. OpenAI's Go page says it may use conversations to improve its models and you can opt out at any time. Its data controls page says sharing is on by default for Free, Plus and Pro and does not name Go. So the card says to look at the switch (Settings, then Data controls, then Improve the model for everyone) and write down on or off.
2. Enterprise, Files: now Available. Each file up to 512 MB and up to 40 files a project. OpenAI's upload page caps shared upload storage at 25 GB per user and 100 GB per organisation without naming plans. Its Library page lists storage for Free, Go, Plus, Business and Pro but not Enterprise. The card says the Enterprise storage figure is not confirmed.
3. Free and Go, Folders: still "Not checked". The note now adds that OpenAI's release notes say Work on web and mobile is rolling out to paid plans except Free and Go, and that no page checked covers the desktop app for those plans.
4. "Apps" to "Plugins": already handled in v1.5. The Connected apps steps already say Settings, then Plugins, with a line for very old phone apps. Nothing to change.
5. Card version 1.8 to 1.9, new help link O31 (Enterprise and Edu release notes), fourth-pass line added to the card's checked-by note.

## What to look for

1. Whether Go Training on your chats should be "Available" while OpenAI does not say what Go starts as. The step asks the person to look and write it down.
2. Whether Enterprise Files should be "Available" with the storage figure open.

## Checks

- Whole suite: 258 tests, 2 failures and 5 errors (7). Two I read: PNG export (Pillow missing) and PDF fonts (ReportLab missing). Two more fail on a missing local file or a 404 that has nothing to do with the card. I did not rerun them on the old card, so "same 7 as before" is by count only (the earlier notes gave 7 without names).
- Three tests assumed the old card and were edited: the "not checked" test now uses Free Folders, and two file-name tests read the card version.
- Samples rebuilt: `sample/CE-DEMO-03` and `sample/CE-DEMO-04` here. Both are Business plans, so these changes do not show in them. Both have 0 "Check before setting up" topics. No builder warnings.
- Not checked: the samples were not opened in a browser. Every page was read as a search extract, so the card claims only what the extracts showed.

## What approval would permit and what still waits

Approving would permit: card v1.9 for review samples. Still waits: client use, Free and Go Folders, the Enterprise storage figure, the "What we found" tidy, workflow sequences, focus pages and the button.
