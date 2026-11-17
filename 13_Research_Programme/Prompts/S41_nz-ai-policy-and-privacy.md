# S41: NZ AI policy, privacy and security

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: find what New Zealand law and official guidance really say a small business must do when it uses AI, and keep what the law requires apart from what is only recommended.

Paste into Codex. Model: GPT-6.2-Astra, effort high.
Row in `13_Research_Programme/STATUS.md`: S41. Needs: Gate D.

---

## 1. Model, effort and tool

1. Tool: Codex, which is the ChatGPT desktop app with Codex selected, running Local on this folder. Never Worktree, because a Worktree chat starts on no branch.
2. Model and effort: GPT-6.2-Astra, high. If GPT-6.2-Astra is not in the picker, use GPT-6-Astra, high.
3. Why this is the cheapest that works: A wrong reading here is costly. Astra's allowance is far smaller than Sol's, so the plan uses it in three sessions only: S13, S41 and S52.
4. If the picker words the effort differently, pick the nearest one and say which in the result file.
5. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. **NZ AI policy (`b09-nz-ai-policy.md`).** What does the Privacy Act 2020 require of a small business that uses AI tools with personal information? Go through the information privacy principles one at a time, and say what each means for AI use. Quote the Act.
2. What does the Office of the Privacy Commissioner's current guidance on AI say? Give its title, its date and its version.
3. What does the New Zealand Government's public-service AI framework say? Which parts are useful to a private business that is not bound by it?
4. What newer law or guidance exists: amendments to the Act, codes of practice, anything announced? Give its status and the date it takes effect.
5. What does a good AI policy for a New Zealand small business contain, section by section, and which source supports each section?
6. Where does CE's existing AI policy template agree with these sources, and where does it differ? List the differences. Change nothing.
7. **NZ privacy and security (`b10-nz-privacy-and-security.md`).** For setting up AI in a small business, which items are a must under the law, and which are recommended? Give two separate lists. Each must names the section of the Act. Each recommendation names its source.
8. What must a business do before it sends personal information to an AI provider overseas?
9. What must it do after a privacy breach that involves an AI tool?

Out of scope:

1. Legal advice. This is research. Mark each place where a lawyer must check.
2. Rewriting CE's AI policy template. Phase 2 makes a new version.
3. Each provider's own privacy terms. The provider tracks cover those in `a09`.
4. Law outside New Zealand, unless a New Zealand source points to it.

Traps:

1. Check whether the Plain Language Act 2022 is still in force before quoting it. Quote legislation.govt.nz for its status on the day you read it.
2. Guidance is not law. Never file guidance as a must.
3. Quote the version of the Act that is in force on the day you read it. Give the "as at" date that legislation.govt.nz shows.
4. An announced change is not yet law. Give the date it takes effect, or say "not yet in force".
5. The public-service framework binds government agencies, not private businesses. Say so wherever you use it.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S41. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 6, 7, 8 and 11.
3. `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md`, section 2, part B, items 9 and 10.
4. The files in `/Users/admin/Developer/____Clarity Engine Business Setup/09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/` in the main folder. Read them. Do not change them.
5. `13_Research_Programme/Format_Reference_Pack/01_topic-file-example.md`
6. `13_Research_Programme/Handoff/Reviews/V-S02.md`: the four-host table only.

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. New Zealand, official: the Office of the Privacy Commissioner's own site, legislation.govt.nz, digital.govt.nz.
2. For the law itself, legislation.govt.nz only. A law firm's summary is Reported, and is never the source for a must.
3. Use the official pages first. Open each page yourself in this session. A search result's summary of a page is not the page.
4. After the official pages: named experts and reputable publications, each with an author and a date. These are labelled Reported, never Documented.
5. Avoid content farms, undated listicles and AI-written summaries. A page with no author and no date is not a source.
6. Labels: Verified live, Documented, Reported, Unconfirmed. Their meanings are in `13_Research_Programme/HANDOFF_PROTOCOL.md` section 6. Desk research can give Documented, Reported or Unconfirmed only.

## 5. Outputs

1. `13_Research_Programme/Knowledge/General_Information/b09-nz-ai-policy.md`, in the topic layout.
2. `13_Research_Programme/Knowledge/General_Information/b10-nz-privacy-and-security.md`, in the topic layout.
3. `13_Research_Programme/Knowledge/General_Information/INDEX.md`: create it if it is missing, and add two rows.
4. `13_Research_Programme/Handoff/Results/R-S41.md`

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Start every claim about the law with the section or principle it comes from.
2. End each claim in `b10` with "Must (law)" or "Recommended (guidance)" before its label, so the two lists can never be mixed.
3. Give the title, the date and the version of every piece of guidance you quote.
4. Where two official sources disagree, show both and say which is newer.
5. Under "Not checked", list each point a lawyer must check before CE relies on it.
6. Set "Re-check by" three months after the research date.
7. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
8. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
9. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Invent a URL. Every URL is copied from the address bar of a page you opened.
2. Quote from memory. Every quote is copied from the page while it is open.
3. Fill a gap with a guess. Write "not found", label the claim Unconfirmed, and say what would settle it.
4. Show a third-party price as official. A price is Documented only from the provider's own page.
5. Raise a label. Nothing becomes Verified live without a screenshot from a live test.
6. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
7. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Run `python3 13_Research_Programme/Tools/check_topic.py 13_Research_Programme/Knowledge/General_Information/b09-nz-ai-policy.md 13_Research_Programme/Knowledge/General_Information/b10-nz-privacy-and-security.md` and paste the output into the result file.
2. Run `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/General_Information/b09-nz-ai-policy.md 13_Research_Programme/Knowledge/General_Information/b10-nz-privacy-and-security.md --hand-checks 13_Research_Programme/Handoff/Results/R-S41.md` and paste the output into the result file.
3. For each quote the script marks UNREACHABLE or NOT FOUND, open the page with your own web tool. If the words are there, paste the sentence around them into part 6 of the result file and run the script again. If they are not there, correct the claim or relabel it Unconfirmed.
4. Both scripts must exit clean before you hand off. If one cannot, say why in the result file and set your row to Stopped.
5. List every claim marked "Must (law)" beside the section of the Act it quotes. Every one must have a quote from legislation.govt.nz.
6. List every piece of guidance with its date and version.
7. Show the status of the Plain Language Act 2022 on the day you read it, with the quote, if either file mentions it.
8. Give the claim and label counts for each file.
9. List every Unconfirmed item with what would settle it.
10. Re-read each output against `13_Research_Programme/Format_Reference_Pack/` and fix what does not match.
11. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-S41.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit row S41 only: the State (Done, or Stopped), the result file name and today's date.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: S45 checks every quote of the law in these two files, not a sample. Phase 2 builds the AI policy template from them.
6. Tell Brad, in plain words and in under 150 words: what was written, what was not checked, and which row in `STATUS.md` runs next.

## 9. Size

1. Two topic files of roughly 25 to 40 claims each. This fits one session.
2. If time runs short, finish `b10` first. The must-do list is what set-up work depends on.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.
