# Claude card recheck (card v0.6)

14 November 2026. Task CE-CARDRECHECK-CLAUDE-20261114. Status: Approved for review samples only (Brad, 14 November 2026, D-CARDVERDICT-20261114). Not approved for client use. Built on branch `claude/form-platforms-chatgpt-20261030`.

**Done:** every Claude topic for the Pro, Max and Team plans is now set from Anthropic's current help pages. The two Claude samples no longer say "check before setting up" for Claude.
**Not done:** the Ultra plan (still all "Check before setting up"), a real Claude account, a real computer, and a look at the samples in a browser.

## What changed

1. Team: the 5 open topics (Files, Phone app, Connected apps, Folders, How much it may do without asking) are now Available, each with steps, boxes to fill in and a help link.
2. Pro and Max: all 10 open topics are now Available the same way.
3. Memory changed. Anthropic now says workspaces made on or after 31 October 2026 start with memory on. Older ones start off. The old card said "off until turned on" for Team. Its page also contradicts itself on whether a Team Owner can switch memory off for everyone, so the card says to look and write down what shows.
4. Pro and Max account type is now "Personal". Anthropic's own pages call them plans for individual consumers, and treat Team as the business plan.
5. Team sharing: chats can only be shared inside the workspace, never by public link.
6. Things worth telling an owner that the old card did not say: on Pro, Max and Team the "how much it may do without asking" setting defaults to Auto (Claude keeps going without asking at each step). A Team Owner can turn Auto off. Pro and Max chats are used to improve Claude only if the person allows it.
7. Card version 0.5 to 0.6, checked 14 November 2026, next recheck due 8 February 2027. 14 new help links are listed on the card.

## What to look for

1. Any step that looks wrong for a real Claude screen. The steps come from Anthropic's pages, not from a real account.
2. The folder steps. Anthropic's pages do not give the click path for adding a folder, so the card says to give Claude one working folder and then check "Trusted folders" in Settings.
3. Whether Pro and Max really should be "Personal" only for a small business.

## Checks

- Whole suite: 226 tests, 2 failures and 5 errors (7), the same 7 tests as before (PNG, PDF and font add-ons missing on this Mac). Three tests were edited because they assumed the old card: the topic test now uses Ultra, the "new topics" test accepts Available plans, and a file-name test reads the card version.
- Samples rebuilt: `sample/CE-DEMO-02` (Team) and `sample/CE-DEMO-04` (ChatGPT Business and Claude Pro). CE-DEMO-02 has 0 "Check before setting up" topics. CE-DEMO-04 has 3, all ChatGPT's. No warnings from the builder.
- Not checked: the samples were not opened in a browser.

## Sources

Each claim on the card links to its Anthropic page. Pages read on 14 November 2026: Cowork get started, Cowork and chat are one Claude, Cowork on Team and Enterprise, connectors, Google Workspace connectors, upload files, iOS and Android install, install Claude Desktop, memory, personalisation, Team plan, Pro plan, Max plan, set organisation instructions, project sharing (both pages), public links, share and unshare chats, model training (consumer and commercial), and model improvement settings. Where a page was read through search extracts only, the card claims only what the extract showed.

## What approval permits and what still waits

Approving permits: using card v0.6 for review samples. Still waits: client use, Ultra, the ChatGPT card recheck, backup and export steps, the "What we found" tidy, training plan, workflow sequences, focus pages and the button.
