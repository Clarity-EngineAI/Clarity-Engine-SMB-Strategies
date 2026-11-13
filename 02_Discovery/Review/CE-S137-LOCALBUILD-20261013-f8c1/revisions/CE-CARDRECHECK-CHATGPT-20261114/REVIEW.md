# ChatGPT card recheck (card v1.5)

14 November 2026. Task CE-CARDRECHECK-CHATGPT-20261114. Status: Approved for review samples only (Brad, 14 November 2026, D-CARDVERDICT-20261114). Not approved for client use. Built on branch `claude/form-platforms-chatgpt-20261030`.

**Done:** the three open topics (Connected apps, Folders the AI can open, How much it may do without asking) are now set from OpenAI's current help pages for Plus, Pro and Business. Connected apps and How much it may do without asking are also set for Free and Go. The ChatGPT part of both samples no longer says "check before setting up" for these topics.
**Not done:** Free and Go folders (OpenAI's pages do not say whether Free and Go can use Work on the desktop), Enterprise (all topics still Not checked), a real ChatGPT account, a real computer, and a look at the samples in a browser.

## What changed

1. Connected apps: Available on Free, Go, Plus, Pro and Business. Steps are to write down what is connected, and connect nothing. Business: apps are on for the workspace until an admin turns one off; the admin place is Admin Console, then Plugins.
2. Folders: Available on Plus, Pro and Business through Work in the ChatGPT desktop app. Work on web and phone cannot open files on the computer. Business adds who can use Work locally (Workspace settings, then Permissions & roles).
3. How much it may do without asking: Available on all five plans. It is two settings: app permissions (Always ask, Allow read actions, Allow low-risk actions, Allow all actions) and the desktop app mode (such as Ask for approval). The card does not say which is the default, because the pages read do not say.
4. The names changed. OpenAI now says Plugins where the old card says Apps, and Work and Codex in the desktop app. The other topics on the card were not reread, so some of their menu names may now be out of date. Recheck them next.
5. Card version 1.4 to 1.5, checked 14 November 2026, next recheck due 14 February 2027. 8 new help links listed on the card (O20 to O27).

## What to look for

1. Any step that looks wrong for a real ChatGPT screen. The steps come from OpenAI's pages, not a real account.
2. Folders: the pages say "open a local folder" in Work but give no further click path, so the card stays short.
3. Whether Business owners can set an ask-first default for the whole workspace. OpenAI's Enterprise and Edu pages say yes. The Business pages read do not say, so the card says so.

## Checks

- Whole suite: 226 tests, 2 failures and 5 errors (7), the same count as after the Claude recheck. I did not reopen each of the 7. Three more failed after the card change because they hard-coded card 1.4 and the 28 January 2027 date; they now read the version and use 14 February 2027.
- Samples rebuilt in `sample/CE-DEMO-03` and `sample/CE-DEMO-04` in this folder. CE-DEMO-04 (ChatGPT Business and Claude Pro) has 0 "Check before setting up" topics. CE-DEMO-03 has 1, the backup and export line, which is not part of this task. No warnings from the builder.
- Not checked: the samples were not opened in a browser.

## Sources

Pages read on 14 November 2026: Connected apps in ChatGPT, Managing app permissions in ChatGPT, Admin controls for plugins and apps, ChatGPT Work and Codex, Permissions and Roles and workspace permissions (ChatGPT Learn), plugin troubleshooting, What is ChatGPT Go. Most were read as search extracts, so the card claims only what the extracts showed.

## What approval permits and what still waits

Approving permits: using card v1.5 for review samples. Still waits: client use, Enterprise, Free and Go folders, backup and export steps, the other ChatGPT topics' recheck, the "What we found" tidy, training plan, workflow sequences, focus pages and the button.
