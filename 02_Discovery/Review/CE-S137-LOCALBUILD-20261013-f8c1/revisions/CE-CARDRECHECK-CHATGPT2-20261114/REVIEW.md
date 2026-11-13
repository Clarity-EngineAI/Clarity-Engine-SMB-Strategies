# ChatGPT card recheck, other topics (card v1.6)

14 November 2026. Task CE-CARDRECHECK-CHATGPT2-20261114. Status: Approved for review samples only (D-CARDVERDICT2-20261114, Brad, 14 November 2026). Built on branch `claude/form-platforms-chatgpt-20261030`.

**Done:** I reread OpenAI's help pages for the eight topics not rechecked last time. The menu names on the card still match, so almost nothing changed. OpenAI has not renamed these menus. The "Apps" to "Plugins" rename only touched Connected apps, which v1.5 already fixed.
**Changed:** one line. The Memory step now says the control names can differ by account (Memory, Memory summary or Saved memories may show), and to write down what shows. Card version 1.5 to 1.6.
**Not done:** Windows app requirements for the new app, the Library page, Business and Enterprise pages for these topics, Free and Go folders, Enterprise, a real account, a look at the samples in a browser.

## Topic by topic

1. Account instructions: matched. Web and desktop: Settings, then Personalization. Phone: Customize ChatGPT. Limits 1,500 (Free, Go) and 5,000 (others) match.
2. Projects: matched. Project menu (three dots), then Project settings.
3. Memory: Settings, then Personalization, then Memory matched. Control names vary, so the step now says so.
4. Files: attach to a conversation matched. Plan limits were not reread.
5. Training on your chats: Settings, then Data controls, and "Improve the model for everyone" matched. Business, Enterprise and Edu are not trained on by default, matched.
6. Sharing: Settings, then Data controls, then Shared links, Manage matched. The "Share, then Create link" click path was not on the extracts I got, so it is unchanged.
7. Desktop app, Mac: macOS 14 or later, Apple silicon or Intel, Option and Space, and ChatGPT Classic all matched.
8. Desktop app, Windows and the new app: the new app (Chat, Work, Codex) and ChatGPT Classic matched. The Windows page I could read is the older one (Windows 10 version 17763 or higher) and lists Plus, Team, Edu and Enterprise. The card already says the new app's minimum was not checked. That stays.
9. Phone app: Customize ChatGPT matched.

## What to look for

1. Whether the Memory wording reads clearly to a beginner.
2. Whether you are happy to leave the Windows minimum as "not checked" until a real Windows computer is looked at.

## Checks

- Card tests (pack, coverage, setup plan): 52 run, all pass.
- Whole suite: 226 tests, 2 failures and 5 errors (7), the same 7 as after the last two rechecks. I did not reopen them.
- Samples rebuilt in `sample/CE-DEMO-03` and `sample/CE-DEMO-04` here. CE-DEMO-04 has 0 "Check before setting up" topics. CE-DEMO-03 has 1, the backup and export line, which is a separate task. No builder warnings.
- Not checked: the samples were not opened in a browser. Most pages were read as search extracts, so the card claims only what they showed.

## What approval permits and what still waits

Approving permits: using card v1.6 for review samples. Still waits: client use, Enterprise, Free and Go folders, backup and export steps, "What we found" tidy, training plan, workflow sequences, focus pages and the button.

## Verdict

Brad approved card v1.6 on 14 November 2026 (D-CARDVERDICT2-20261114). Scope: review samples only. Client use, Enterprise, Free and Go folders, backup and export steps and the other items above still wait.
