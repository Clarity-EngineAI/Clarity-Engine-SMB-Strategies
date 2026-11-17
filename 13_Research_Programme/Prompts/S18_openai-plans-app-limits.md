# S18: OpenAI track, part 1: plans, desktop app, limits

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: read OpenAI's official pages on plans, desktop app, limits, and write what they say as three checked topic files.

Paste into Codex. Model: GPT-6.2-Sol, effort high.
Row in `13_Research_Programme/STATUS.md`: S18. Needs: Gate 1.

---

## 1. Model, effort and tool

1. Tool: Codex, which is the ChatGPT desktop app with Codex selected, running Local on this folder. Never Worktree, because a Worktree chat starts on no branch.
2. Model and effort: GPT-6.2-Sol, high. If GPT-6.2-Sol is not in the picker, use GPT-6.1-Sol, high.
3. Why this is the cheapest that works: The job is reading official pages, quoting them and filling a fixed layout. Sol is the everyday model, and the two checkers catch slips, so the top model is not needed.
4. If the picker words the effort differently, pick the nearest one and say which in the result file.
5. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

Provider: OpenAI. Products in scope: the ChatGPT desktop app, Codex, which is a mode inside it, and ChatGPT Work, the cloud agent.

Start from these names and facts. The product may have changed them. Confirm each one on its page, or say it is gone.

ChatGPT Business and ChatGPT Enterprise. Plan section 1, fact 13: Business needs two seats, at US$25 a user a month on the monthly plan. Fact 9: 40 files in a project, 10 uploaded at one time. Fact 8: deep research has an allowance the help page does not state. Facts 16 and 17: the Codex model names cached on Brad's Mac.

This session answers:

1. **Plans and prices (`a01-plans-and-prices.md`).** Which plans does a business of 2 to 50 people choose between? Name each one as the provider names it today.
2. What does each plan cost: for each user, each month, on monthly and on yearly billing? Give NZ dollars where the provider publishes them, and say whether GST or tax is included.
3. What is the smallest number of seats, and is there a free trial?
4. What does each plan unlock that matters to CE: the desktop app, shared projects or their equal, connectors to company storage, agents, admin controls, and the setting for training on data?
5. Which features need a higher plan or a paid add-on?
6. **Desktop app (`a02-desktop-app.md`).** Which desktop apps exist, and for which versions of macOS and Windows? How is each installed, and can an admin install it for all staff?
7. How does a person sign in with a work account?
8. What can the app reach on the computer: files, folders, other apps, the screen? What must the person or the admin allow first?
9. What does the desktop app do that the browser version does not, and the other way round?
10. Where do the Mac app and the Windows app differ?
11. **Limits (`a10-limits.md`).** What is the context size of each model on the business plans, in the provider's own numbers?
12. What are the file limits: the size of one file, the files in one chat, the files in one project, and any total?
13. What are the usage limits for each seat: messages or tasks in a period, and what happens at the limit?
14. What limits apply to agents, scheduled tasks and long research tasks?
15. Which limits does the provider publish, and which does it not? Say "not published" where that is the answer.

Out of scope:

1. The two-folder question. It is answered in `a04` and tested live. Add to it only when a page says something new.
2. Topics that belong to the other three track sessions for this provider.
3. Browser-only and phone-only features, unless the desktop route depends on one or it fills a desktop gap. Say which, each time.
4. Any live testing, and any step-by-step guide writing.

Traps:

1. Codex is a mode inside the ChatGPT desktop app. There is no separate Codex app (plan section 1, fact 1).
2. The cloud agent is called ChatGPT Work. It uses its own browser in the cloud and cannot see the person's desktop apps (fact 7).
3. ChatGPT Business was called Team. An older page that says Team may mean the same plan. Check the page's date.
4. A ChatGPT Business project holds 40 files, and only 10 can be uploaded at one time (fact 9).

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S18. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 6, 7, 8 and 11.
3. `13_Research_Programme/PROGRAMME_PLAN.md`, section 1.
4. `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md`, section 2, part A only.
5. `13_Research_Programme/Knowledge/General_Information/x01-storage-pattern-verdict.md`: the part for OpenAI.
6. `13_Research_Programme/Knowledge/OpenAI/a04-shared-plus-personal.md` and `13_Research_Programme/Knowledge/OpenAI/t01-live-test-shared-plus-personal.md`: the Claims part of each.
7. `13_Research_Programme/Knowledge/OpenAI/INDEX.md` and `13_Research_Programme/Knowledge/OpenAI/GLOSSARY.md`, as they stand now.
8. `13_Research_Programme/Format_Reference_Pack/01_topic-file-example.md` and `13_Research_Programme/Format_Reference_Pack/04_glossary-entry-and-prompt-card-example.md`
9. `13_Research_Programme/Handoff/Reviews/V-S02.md`: the four-host table only.

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. OpenAI, official: help.openai.com, developers.openai.com/codex, learn.chatgpt.com/docs, chatgpt.com/pricing.
2. Use the official pages first. Open each page yourself in this session. A search result's summary of a page is not the page.
3. After the official pages: named experts and reputable publications, each with an author and a date. These are labelled Reported, never Documented.
4. Avoid content farms, undated listicles and AI-written summaries. A page with no author and no date is not a source.
5. Labels: Verified live, Documented, Reported, Unconfirmed. Their meanings are in `13_Research_Programme/HANDOFF_PROTOCOL.md` section 6. Desk research can give Documented, Reported or Unconfirmed only.

## 5. Outputs

1. `13_Research_Programme/Knowledge/OpenAI/a01-plans-and-prices.md`, in the topic layout.
2. `13_Research_Programme/Knowledge/OpenAI/a02-desktop-app.md`, in the topic layout.
3. `13_Research_Programme/Knowledge/OpenAI/a10-limits.md`, in the topic layout.
4. `13_Research_Programme/Knowledge/OpenAI/INDEX.md`: add one row for each topic file.
5. `13_Research_Programme/Knowledge/OpenAI/GLOSSARY.md`: add an entry for each of these terms, in this provider's own words, each tied to a claim: tokens; context window. Add any other provider term your claims use. Do not repeat an entry that is already there.
6. `13_Research_Programme/Handoff/Results/R-S18.md`

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Start from what is already proven. Do not repeat a claim that is in the `a04` topic, the live test summary or the verdict. Point to it: "see a04, claim 7".
2. If a page now says something different from one of those files, do not edit the file. Put it under "Clashes with other topics" in the open items of the result file.
3. Desktop first. Say which app and which computer each claim is about, wherever that changes the answer.
4. Answer every question in part 2 with at least one claim. When the official pages do not say, write that as a claim and label it Unconfirmed.
5. Put every claim a guide step would rest on into "Needs live test", one line each, naming the claim. Session S47 turns those lines into tests.
6. Quote each price from the provider's own pricing page, and from the New Zealand version of the page where there is one.
7. Add a Mermaid diagram only where it replaces words, in the layout of the pack's second example.
8. Set "Re-check by" from the research date: `a01` one month; `a02` one month; `a10` one month.
9. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
10. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
11. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Invent a URL. Every URL is copied from the address bar of a page you opened.
2. Quote from memory. Every quote is copied from the page while it is open.
3. Fill a gap with a guess. Write "not found", label the claim Unconfirmed, and say what would settle it.
4. Show a third-party price as official. A price is Documented only from the provider's own page.
5. Raise a label. Nothing becomes Verified live without a screenshot from a live test.
6. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
7. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Run `python3 13_Research_Programme/Tools/check_topic.py 13_Research_Programme/Knowledge/OpenAI/a01-plans-and-prices.md 13_Research_Programme/Knowledge/OpenAI/a02-desktop-app.md 13_Research_Programme/Knowledge/OpenAI/a10-limits.md` and paste the output into the result file.
2. Run `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/OpenAI/a01-plans-and-prices.md 13_Research_Programme/Knowledge/OpenAI/a02-desktop-app.md 13_Research_Programme/Knowledge/OpenAI/a10-limits.md --hand-checks 13_Research_Programme/Handoff/Results/R-S18.md` and paste the output into the result file.
3. For each quote the script marks UNREACHABLE or NOT FOUND, open the page with your own web tool. If the words are there, paste the sentence around them into part 6 of the result file and run the script again. If they are not there, correct the claim or relabel it Unconfirmed.
4. Both scripts must exit clean before you hand off. If one cannot, say why in the result file and set your row to Stopped.
5. Show that every question in part 2 has at least one claim. In the result file, list each question beside its claim numbers, topic by topic.
6. List the glossary entries you added, each with the claim it is tied to.
7. Count the files in the provider folder with `ls 13_Research_Programme/Knowledge/OpenAI | wc -l`, and paste the number. It must be 40 or fewer.
8. Give the claim and label counts for each file.
9. List every Unconfirmed item with what would settle it.
10. Re-read each output against `13_Research_Programme/Format_Reference_Pack/` and fix what does not match.
11. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-S18.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row S18 only: the State (Done, or Stopped), the result file name and today's date.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: S31 reviews this session's files with the other three track sessions.
6. What the next session needs from this one: S47 builds the live tests from every "Needs live test" line, so each line must be something a person can do and see.
7. Tell Brad, in plain words and in under 150 words: what was written, what was not checked, and which row in `STATUS.md` runs next.

## 9. Size

1. Three topic files of roughly 10 to 25 claims each, plus the index rows and glossary entries. This fits one session.
2. If time runs short, finish the topics in the order they appear in part 2, and say which one is not written.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.
