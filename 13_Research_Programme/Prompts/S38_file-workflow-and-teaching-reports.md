# S38: File and verify the S34 and S35 reports

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: take the two deep research reports, open every source they cite, keep only the claims that are really on the page, and file them as five checked topic files.

Paste into Codex. Model: GPT-6.2-Sol, effort high.
Row in `13_Research_Programme/STATUS.md`: S38. Needs: Gate D, S34 and S35 reports saved in `Knowledge/_Inbox/` (Brad).

---

## 1. Model, effort and tool

1. Tool: Codex, which is the ChatGPT desktop app with Codex selected, running Local on this folder. Never Worktree, because a Worktree chat starts on no branch.
2. Model and effort: GPT-6.2-Sol, high. If GPT-6.2-Sol is not in the picker, use GPT-6.1-Sol, high.
3. Why this is the cheapest that works: The job is reading official pages, quoting them and filling a fixed layout. Sol is the everyday model, and the two checkers catch slips, so the top model is not needed.
4. If the picker words the effort differently, pick the nearest one and say which in the result file.
5. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. Which claims in the S34 and S35 reports stand up when each source is opened again?
2. File the claims that stand as five topic files: proven workflows (B4), common themes (B5), where the tools are heading (B6), teaching adults AI (B7), and delivery through other media (B8).
3. Which claims were dropped, and why?

Out of scope:

1. New research. This session checks and files. It does not go looking.
2. Writing workflows up as set-up steps or user guides. Phase 2 does that, from Verified live facts.
3. Editing the reports in the inbox.

Traps:

1. A deep research report can cite a page that does not say what the report claims. That is why every source is opened again.
2. A provider's customer story is the provider's own claim. File it as Documented, and say in the claim that the provider is the source.
3. Codex is a mode inside the ChatGPT desktop app. There is no separate Codex app (plan section 1, fact 1).
4. The cloud agent is called ChatGPT Work. It uses its own browser in the cloud and cannot see the person's desktop apps (fact 7).
5. ChatGPT Business was called Team. An older page that says Team may mean the same plan. Check the page's date.
6. Copilot Chat, Microsoft 365 Copilot and Copilot Business are different products. Say which one every claim is about.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S38. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 6, 7, 8 and 11.
3. The two reports in `13_Research_Programme/Knowledge/_Inbox/`. Their names start `S34-report` and `S35-report`.
4. `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md`, section 2, part B, items 4 to 8.
5. `13_Research_Programme/Format_Reference_Pack/01_topic-file-example.md`
6. `13_Research_Programme/Handoff/Reviews/V-S02.md`: the four-host table only.

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. Only the sources the two reports cite, each opened again by you in this session.
2. Use the official pages first. Open each page yourself in this session. A search result's summary of a page is not the page.
3. After the official pages: named experts and reputable publications, each with an author and a date. These are labelled Reported, never Documented.
4. Avoid content farms, undated listicles and AI-written summaries. A page with no author and no date is not a source.
5. Labels: Verified live, Documented, Reported, Unconfirmed. Their meanings are in `13_Research_Programme/HANDOFF_PROTOCOL.md` section 6. Desk research can give Documented, Reported or Unconfirmed only.

## 5. Outputs

1. `13_Research_Programme/Knowledge/General_Information/b04-proven-workflows.md`, in the topic layout.
2. `13_Research_Programme/Knowledge/General_Information/b05-common-themes.md`, in the topic layout.
3. `13_Research_Programme/Knowledge/General_Information/b06-where-the-tools-are-heading.md`, in the topic layout.
4. `13_Research_Programme/Knowledge/General_Information/b07-teaching-adults-ai.md`, in the topic layout.
5. `13_Research_Programme/Knowledge/General_Information/b08-delivery-media.md`, in the topic layout.
6. `13_Research_Programme/Knowledge/General_Information/INDEX.md`: create it if it is missing, and add five rows.
7. `13_Research_Programme/Handoff/Results/R-S38.md`

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Take each claim in the report in turn. Open its cited URL yourself. Find the quoted words on the page.
2. When the words are there, copy the quote from the page, not from the report, and file the claim with the same label or a lower one.
3. When the page does not say it, drop the claim. If the question matters, file it as Unconfirmed with what would settle it.
4. Never cite the report. Only the pages it led you to are sources.
5. Keep one fact in each claim. Merge claims that say the same thing.
6. List every dropped claim in the result file's open items: the claim, its source and the reason.
7. Do no new research beyond opening the cited pages. A question left with no claim goes in the open items.
8. Write "What it means for CE" only from claims you filed.
9. Set "Re-check by" from the research date: `b06` one month; `b04` and `b05` three months; `b07` and `b08` one year.
10. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
11. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
12. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Invent a URL. Every URL is copied from the address bar of a page you opened.
2. Quote from memory. Every quote is copied from the page while it is open.
3. Fill a gap with a guess. Write "not found", label the claim Unconfirmed, and say what would settle it.
4. Show a third-party price as official. A price is Documented only from the provider's own page.
5. Raise a label. Nothing becomes Verified live without a screenshot from a live test.
6. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
7. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Run `python3 13_Research_Programme/Tools/check_topic.py 13_Research_Programme/Knowledge/General_Information/b04-proven-workflows.md 13_Research_Programme/Knowledge/General_Information/b05-common-themes.md 13_Research_Programme/Knowledge/General_Information/b06-where-the-tools-are-heading.md 13_Research_Programme/Knowledge/General_Information/b07-teaching-adults-ai.md 13_Research_Programme/Knowledge/General_Information/b08-delivery-media.md` and paste the output into the result file.
2. Run `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/General_Information/b04-proven-workflows.md 13_Research_Programme/Knowledge/General_Information/b05-common-themes.md 13_Research_Programme/Knowledge/General_Information/b06-where-the-tools-are-heading.md 13_Research_Programme/Knowledge/General_Information/b07-teaching-adults-ai.md 13_Research_Programme/Knowledge/General_Information/b08-delivery-media.md --hand-checks 13_Research_Programme/Handoff/Results/R-S38.md` and paste the output into the result file.
3. For each quote the script marks UNREACHABLE or NOT FOUND, open the page with your own web tool. If the words are there, paste the sentence around them into part 6 of the result file and run the script again. If they are not there, correct the claim or relabel it Unconfirmed.
4. Both scripts must exit clean before you hand off. If one cannot, say why in the result file and set your row to Stopped.
5. Give three counts for each report: claims in the report, claims filed, claims dropped. Paste the table.
6. Search the five files for the words "deep research" and "S34" and "S35" in the Research credits. There must be none.
7. Give the claim and label counts for each file.
8. List every Unconfirmed item with what would settle it.
9. Re-read each output against `13_Research_Programme/Format_Reference_Pack/` and fix what does not match.
10. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-S38.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row S38 only: the State (Done, or Stopped), the result file name and today's date.
3. In `STATUS.md`, also set rows S34 and S35 to Done with today's date. A deep research task cannot do this itself (`HANDOFF_PROTOCOL.md` section 8, exception 3).
4. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
5. Run `git status --short` after the push and paste what it prints into your reply to Brad.
6. What the next session needs from this one: S44 reviews these five files. It will look for any claim filed from the report without its source being opened.
7. Tell Brad, in plain words and in under 150 words: what was written, what was not checked, and which row in `STATUS.md` runs next.

## 9. Size

1. Five topic files from two reports. This is a full session.
2. File them in this order: `b04`, `b05`, `b06`, then `b07`, `b08`. If the stop rule hits, say which are not written.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.
