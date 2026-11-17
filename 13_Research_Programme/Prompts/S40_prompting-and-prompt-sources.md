# S40: Prompting best practice and prompt sources

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: find what each of the four providers officially says about writing good prompts, what they all agree on, and where trustworthy ready-made prompts come from.

Paste into Codex. Model: GPT-6.2-Sol, effort high.
Row in `13_Research_Programme/STATUS.md`: S40. Needs: Gate D.

---

## 1. Model, effort and tool

1. Tool: Codex, which is the ChatGPT desktop app with Codex selected, running Local on this folder. Never Worktree, because a Worktree chat starts on no branch.
2. Model and effort: GPT-6.2-Sol, high. If GPT-6.2-Sol is not in the picker, use GPT-6.1-Sol, high.
3. Why this is the cheapest that works: The job is reading official pages, quoting them and filling a fixed layout. Sol is the everyday model, and the two checkers catch slips, so the top model is not needed.
4. If the picker words the effort differently, pick the nearest one and say which in the result file.
5. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. **Prompting best practice (`b02-prompting-best-practice.md`).** What does each of the four providers officially advise about writing prompts for its product? Quote each one.
2. Which advice do all four share? That shared set is the provider-agnostic advice.
3. Where does the advice differ by provider or by kind of model, and what reason does the provider give?
4. What do credible experts add that the providers do not say?
5. **Prompt sources (`b03-prompt-sources.md`).** Where do trustworthy prompts come from? For each provider's own prompt library or gallery, and for reputable collections: who publishes it, what it covers, and its terms of reuse.
6. May CE adapt those prompts into a library it charges for? Quote the terms.
7. What should a prompt pass before it becomes a card in CE's library? Base the list on the sources, and on the pack's fourth example.

Out of scope:

1. Writing the prompt library. Phase 2 does that.
2. How to teach prompting. S35 and Phase 2 cover that.
3. Defining glossary terms. The provider tracks and S43 do that.

Traps:

1. Codex is a mode inside the ChatGPT desktop app. There is no separate Codex app (plan section 1, fact 1).
2. Copilot Chat, Microsoft 365 Copilot and Copilot Business are different products. Say which one every claim is about.
3. The Gemini app, Gemini in Drive, Gems, Gemini Notebook and Workspace Studio are different things. Say which one every claim is about.
4. Advice written for an older model can be wrong for a current one. Give each page's date, and prefer the provider's newest guide.
5. A prompt collection with no author and no terms of reuse is not a source for CE's library.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S40. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 6, 7, 8 and 11.
3. `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md`, section 2, part B, items 2 and 3.
4. `13_Research_Programme/Format_Reference_Pack/01_topic-file-example.md` and `13_Research_Programme/Format_Reference_Pack/04_glossary-entry-and-prompt-card-example.md`
5. `13_Research_Programme/Handoff/Reviews/V-S02.md`: the four-host table only.

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. Anthropic, official: support.claude.com, claude.com/docs, code.claude.com/docs, claude.com/pricing.
2. OpenAI, official: help.openai.com, developers.openai.com/codex, learn.chatgpt.com/docs, chatgpt.com/pricing.
3. Microsoft, official: learn.microsoft.com, support.microsoft.com, microsoft.com/en-nz.
4. Google, official: support.google.com, knowledge.workspace.google.com, workspace.google.com, gemini.google.
5. Use the official pages first. Open each page yourself in this session. A search result's summary of a page is not the page.
6. After the official pages: named experts and reputable publications, each with an author and a date. These are labelled Reported, never Documented.
7. Avoid content farms, undated listicles and AI-written summaries. A page with no author and no date is not a source.
8. Labels: Verified live, Documented, Reported, Unconfirmed. Their meanings are in `13_Research_Programme/HANDOFF_PROTOCOL.md` section 6. Desk research can give Documented, Reported or Unconfirmed only.

## 5. Outputs

1. `13_Research_Programme/Knowledge/General_Information/b02-prompting-best-practice.md`, in the topic layout.
2. `13_Research_Programme/Knowledge/General_Information/b03-prompt-sources.md`, in the topic layout.
3. `13_Research_Programme/Knowledge/General_Information/INDEX.md`: create it if it is missing, and add two rows.
4. `13_Research_Programme/Handoff/Results/R-S40.md`

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. In `b02`, group the claims under the four providers, then under "Shared by all four", then under "Experts add".
2. Put a claim under "Shared by all four" only when you have a quote from each of the four.
3. In `b03`, give each prompt source its own claims: the publisher, what it covers, and the reuse terms in the provider's own words.
4. Where the terms do not say whether paid reuse is allowed, write that as an Unconfirmed claim. Do not read permission into silence.
5. Set "Re-check by" three months after the research date.
6. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
7. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
8. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Invent a URL. Every URL is copied from the address bar of a page you opened.
2. Quote from memory. Every quote is copied from the page while it is open.
3. Fill a gap with a guess. Write "not found", label the claim Unconfirmed, and say what would settle it.
4. Show a third-party price as official. A price is Documented only from the provider's own page.
5. Raise a label. Nothing becomes Verified live without a screenshot from a live test.
6. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
7. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Run `python3 13_Research_Programme/Tools/check_topic.py 13_Research_Programme/Knowledge/General_Information/b02-prompting-best-practice.md 13_Research_Programme/Knowledge/General_Information/b03-prompt-sources.md` and paste the output into the result file.
2. Run `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/General_Information/b02-prompting-best-practice.md 13_Research_Programme/Knowledge/General_Information/b03-prompt-sources.md --hand-checks 13_Research_Programme/Handoff/Results/R-S40.md` and paste the output into the result file.
3. For each quote the script marks UNREACHABLE or NOT FOUND, open the page with your own web tool. If the words are there, paste the sentence around them into part 6 of the result file and run the script again. If they are not there, correct the claim or relabel it Unconfirmed.
4. Both scripts must exit clean before you hand off. If one cannot, say why in the result file and set your row to Stopped.
5. For each claim under "Shared by all four", list its four source numbers.
6. List every prompt source in `b03` beside the quote of its reuse terms, or the words "terms not found".
7. Give the claim and label counts for each file.
8. List every Unconfirmed item with what would settle it.
9. Re-read each output against `13_Research_Programme/Format_Reference_Pack/` and fix what does not match.
10. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-S40.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row S40 only: the State (Done, or Stopped), the result file name and today's date.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: S44 reviews both files. Phase 2 builds the prompt library from them.
6. Tell Brad, in plain words and in under 150 words: what was written, what was not checked, and which row in `STATUS.md` runs next.

## 9. Size

1. Two topic files of roughly 20 to 35 claims each. This fits one session.
2. If time runs short, finish `b02` first.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.
