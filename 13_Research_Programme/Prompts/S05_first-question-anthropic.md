# S05: First question, Anthropic

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: find out from Anthropic's own help pages whether one AI session can use the company library and a person's own folder together, and write the test that will prove it.

Paste into Codex. Model: GPT-6.2-Sol, effort high.
Row in `13_Research_Programme/STATUS.md`: S05. Needs: S01 PASS.

---

## 1. Model, effort and tool

1. Tool: Codex, which is the ChatGPT desktop app with Codex selected, running Local on this folder. Never Worktree, because a Worktree chat starts on no branch.
2. Model and effort: GPT-6.2-Sol, high. If GPT-6.2-Sol is not in the picker, use GPT-6.1-Sol, high.
3. Why this is the cheapest that works: The job is reading official pages, quoting them and filling a fixed layout. Sol is the everyday model, and the two checkers catch slips, so the top model is not needed.
4. If the picker words the effort differently, pick the nearest one and say which in the result file.
5. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

Provider: Anthropic. Products in scope: Claude Desktop, in its Chat and Cowork modes, and Claude Code where it matters for CE's own tooling.

Facts CE already holds. Re-verify each one on its page today. Do not trust them.

1. Cowork projects let you "Attach the local folders Claude should have access to", and "attach more folders, links, or projects from Chat at any time from the project's settings" (`claude.com/docs/cowork/guide/projects`, read 18 Nov 2026, quoted in the brief).
2. Not proven: whether one Cowork task outside a project can use two folders, how shared or synced folders behave, and whether online-only files can be read.
3. A Google Drive file cannot be added to a shared Claude project. Shared projects use uploaded files (CE's storage explainer, "Good to know").
4. Claude can save into SharePoint and OneDrive only after the Microsoft admin allows it (the brief).
5. Plan section 1, facts 10, 11 and 15: the limits of a chat project and of a Claude Code Project, and where computer use is offered.

This session answers:

1. Name and define every kind of project, and every near thing, in these products. For each: what it is called, where it lives (the provider's cloud, or the person's computer), who can share it and with whom, what it holds (instructions, files, connectors), and which plan it needs.
2. Brad's hypothesis is a shared company project that every relevant staff member belongs to, holding the company's instructions, library and capabilities, plus each person's own project tuned to their writing style and work. Does this provider support that on the desktop app? What breaks? What is the closest pattern that works?
3. Can one session, meaning one chat or one task, use the company's shared library folder and the person's own folder at the same time on the desktop app? Answer for each route the product offers: two local folders attached; a shared project and a personal one together; shared instructions and personal instructions together, and which wins.
4. How does the desktop app treat a folder that syncs with company storage: OneDrive, a synced SharePoint library, or Google Drive for desktop? Can it read from it and save into it?
5. Can it read a file that is kept online only, such as OneDrive Files On-Demand or Google Drive streaming?
6. When a file is added to a shared project, is it a copy or the live file? What happens when the original changes?
7. Under whose permissions does the AI read? Can a staff member reach a file through the AI that they could not open themselves?
8. Can the shared part be made read-only for staff?
9. For each of the three kinds of project, say whether it can hold a link to a live folder, or only copies.

Out of scope:

1. Plans and prices, beyond naming the plan each kind of project needs. The track sessions cover them.
2. Browser-only features, unless the desktop route depends on one or it fills a desktop gap. Say which, each time.
3. Any live testing. Desk research ends at the "Needs live test" list.
4. Editing the storage explainer, a field guide or CE's facts files.

Traps:

1. "Project" means three things at Anthropic: chat Projects in claude.ai, Cowork projects that attach local folders, and Claude Code Projects with a Library. Say which one every time.
2. Claude's computer use is not on Team or Enterprise plans (plan section 1, fact 15). Do not write a team workflow that needs it.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S05. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 6, 7, 8, 9 and 11.
3. `13_Research_Programme/PROGRAMME_PLAN.md`, section 1 and section 7.
4. `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md`, section 1 only, from "Why this programme exists" to "Facts already checked".
5. `11_Training_and_Adoption/Storage_Explainer/storage_explainer_source.html`: only the parts headed "Good to know" and "Sources, checked 18 November 2026". Search for those headings. Do not read the whole file.
6. `13_Research_Programme/Format_Reference_Pack/01_topic-file-example.md`, `13_Research_Programme/Format_Reference_Pack/02_workflow-diagram-example.md` and `13_Research_Programme/Format_Reference_Pack/04_glossary-entry-and-prompt-card-example.md`
7. `13_Research_Programme/Handoff/Reviews/V-S02.md`, the four-host table only. It says whether the quote script can read this provider's pages.

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. Anthropic, official: support.claude.com, claude.com/docs, code.claude.com/docs, claude.com/pricing.
2. Use the official pages first. Open each page yourself in this session. A search result's summary of a page is not the page.
3. After the official pages: named experts and reputable publications, each with an author and a date. These are labelled Reported, never Documented.
4. Avoid content farms, undated listicles and AI-written summaries. A page with no author and no date is not a source.
5. Labels: Verified live, Documented, Reported, Unconfirmed. Their meanings are in `13_Research_Programme/HANDOFF_PROTOCOL.md` section 6. Desk research can give Documented, Reported or Unconfirmed only.

## 5. Outputs

1. `13_Research_Programme/Knowledge/Anthropic/a04-shared-plus-personal.md`, in the topic layout.
2. `13_Research_Programme/Live_Tests/Anthropic/T-a04-shared-plus-personal.md`, in the live test script layout (`HANDOFF_PROTOCOL.md` section 9).
3. `13_Research_Programme/Knowledge/Anthropic/INDEX.md`: create it, with one row for the topic file.
4. `13_Research_Programme/Knowledge/Anthropic/GLOSSARY.md`: create it, with one entry for each kind of project and near thing from question 1, in the layout of the pack's fourth example.
5. `13_Research_Programme/Handoff/Results/R-S05.md`

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Answer every question with at least one claim. When the official pages do not say, write that as a claim and label it Unconfirmed.
2. Put each thing desk research cannot settle into "Needs live test", one line each, naming the claim it tests.
3. Write the test script so two people can run it: an owner and one staff member. Each test names the claim it settles, the demo files it needs, the steps, what to look for, and what counts as a pass.
4. Mark "Yes" in the Windows column for every step a staff member clicks.
5. Use the made-up business Ridgeline Builders and demo files only. List each demo file by name, with what goes in it.
6. Include at least these tests: two folders in one session; shared instructions with personal instructions; reading a synced folder; reading an online-only file; saving into the synced library; what the staff user can see and change; whether a changed original shows up, which tells copy from live.
7. Add one Mermaid diagram of the closest working pattern, in the layout of the pack's second example, inside "What it means for CE". Head it "As documented, not yet tested".
8. Set "Re-check by" one month after the research date.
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

1. Run `python3 13_Research_Programme/Tools/check_topic.py 13_Research_Programme/Knowledge/Anthropic/a04-shared-plus-personal.md` and paste the output into the result file.
2. Run `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/Anthropic/a04-shared-plus-personal.md --hand-checks 13_Research_Programme/Handoff/Results/R-S05.md` and paste the output into the result file.
3. For each quote the script marks UNREACHABLE or NOT FOUND, open the page with your own web tool. If the words are there, paste the sentence around them into part 6 of the result file and run the script again. If they are not there, correct the claim or relabel it Unconfirmed.
4. Both scripts must exit clean before you hand off. If one cannot, say why in the result file and set your row to Stopped.
5. Show that each numbered question in part 2 has at least one claim. In the result file, list each question number beside its claim numbers.
6. Show that each line in "Needs live test" has a test in the script. List them side by side.
7. Give the claim and label counts for each file.
8. List every Unconfirmed item with what would settle it.
9. Re-read each output against `13_Research_Programme/Format_Reference_Pack/` and fix what does not match.
10. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-S05.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row S05 only: the State (Done, or Stopped), the result file name and today's date.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: S09 reviews this topic file and judges the test script.
6. What the next session needs from this one: L01 runs the test script with Brad, so every step must be something a person can do and see.
7. Tell Brad, in plain words and in under 150 words: what was written, what was not checked, and which row in `STATUS.md` runs next.

## 9. Size

1. One topic file of roughly 20 to 40 claims, one test script, and two small files. This fits one session.
2. If time runs short, finish questions 1 to 3 and the tests for them first. They are the ones that stalled the guides.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.
