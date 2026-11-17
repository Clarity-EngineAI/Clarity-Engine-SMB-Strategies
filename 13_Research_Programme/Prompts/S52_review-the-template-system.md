# S52: Review the template system (Gate F2)

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: check the new template with fresh eyes: work out every colour contrast again, and check that the sample page really follows every rule.

Paste into Codex. Model: GPT-6.2-Astra, effort high.
Row in `13_Research_Programme/STATUS.md`: S52. Needs: S51.

---

## 1. Model, effort and tool

1. Tool: Codex, which is the ChatGPT desktop app with Codex selected, running Local on this folder. Never Worktree, because a Worktree chat starts on no branch.
2. Model and effort: GPT-6.2-Astra, high. If GPT-6.2-Astra is not in the picker, use GPT-6-Astra, high.
3. Why this is the cheapest that works: A wrong reading here is costly. Astra's allowance is far smaller than Sol's, so the plan uses it in three sessions only: S13, S41 and S52.
4. If the picker words the effort differently, pick the nearest one and say which in the result file.
5. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

This session answers:

1. Work out every contrast ratio in `f02` again from its hex values, with the WCAG formula. Do the numbers match? Does each pair pass AA for the text size used?
2. Is every rule in `f02` shown in the specimen, and does the specimen obey it?
3. Is every element in the brief present: title block, document label, headings, body text, numbered steps, "You should see" check, Stop and safety note, tip, table, copy box for prompts, diagram frame, screenshot with step caption, glossary entry, prompt card, research credits, footer, page numbers, version and date?
4. Do the specimen's words follow the writing standard `d01`, and pass the checks in `d03`?
5. Does each of the six kinds of document have its label, its logo place and its colour? Is colour ever the only signal?
6. Does the specimen hold at 320 pixels wide, and in print? Say how you checked, or that you could not.
7. Is there any Arial, any boxed or tiled number, any emoji or any em dash?
8. Does each logo source and usage rule hold up when its page is opened?
9. Does `f02` act on every finding Brad approved at Gate F1?

Out of scope:

1. Fixing the specification or the specimen. Write findings.
2. Judging taste. Review against the rules, the brief and the approved findings.
3. Building other formats.

## 3. Read first

1. `13_Research_Programme/STATUS.md`, row S52. If its State is not Ready, or a need is not met, stop and tell Brad which one. If it is clear to run, set the State to Running. `HANDOFF_PROTOCOL.md` section 8 says how a need is met.
2. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 4, 5, 6, 7, 8 and 11.
3. `13_Research_Programme/Knowledge/General_Information/f02-document-template-system.md` and `13_Research_Programme/Knowledge/General_Information/f02-template-specimen.html`
4. `13_Research_Programme/Handoff/Results/R-S51.md`
5. `13_Research_Programme/Knowledge/General_Information/f01-brand-assessment.md`, and the row for Gate F1 in `13_Research_Programme/DECISION_LOG.md`.
6. `13_Research_Programme/Knowledge/General_Information/d01-instructional-writing-standard.md` and `d03-mechanical-check-specification.md` in the same folder.
7. `00_Governance/Sessions/Prompts/2026-11-18-FABLE_RESEARCH_PROGRAMME_PLANNER.md`, section 2, part F, items 2 to 7.

Read only what is listed. If a listed file is missing, stop and tell Brad. Do not search the main folder for another copy.

## 4. Sources

1. The current WCAG from the W3C, for the contrast formula and the AA limits. Quote the limits you use.
2. The pages `f02` cites for logos. Open each one.

## 5. Outputs

1. `13_Research_Programme/Handoff/Reviews/V-S52.md`, with one verdict for S51.

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Write a small throwaway script in a temporary folder outside the repo to work out the contrast ratios. Paste the script and its output into the review.
2. Read the specimen's HTML and CSS source for each rule. Where a rule is about how the page looks, say whether you could see the page or only read its source.
3. Give a table: each rule ID, where the specimen shows it, and obeyed or broken.
4. Try the `d03` checks on the specimen's words, by hand or with a throwaway script.
5. Write each finding with its file, its line, the problem and a suggested fix.
6. Write in NZ English. No em dashes, no emojis, and plain "1." numbers.
7. Put every date as `2026-11-20`, and every price with its currency, its billing period and whether GST is included.
8. Say what you did not check and what could go wrong. Put it in the "Not checked" part of each file and of the result file.

Do not:

1. Edit the specification or the specimen.
2. Give PASS while any contrast pair fails AA, or any rule is not shown in the specimen.
3. Leave a throwaway script in the repo.
4. Invent a URL, or quote from memory.
5. Edit any file this prompt does not list as an output. The `STATUS.md` cells named in part 8 are the one exception.
6. Change an existing project file. Outside `13_Research_Programme/` nothing changes at all.

## 7. Self-check

1. Paste the output of `python3 13_Research_Programme/Tools/check_topic.py --report 13_Research_Programme/Knowledge/General_Information/f02-document-template-system.md`.
2. Paste the output of `python3 13_Research_Programme/Tools/check_quotes.py 13_Research_Programme/Knowledge/General_Information/f02-document-template-system.md --hand-checks 13_Research_Programme/Handoff/Reviews/V-S52.md`.
3. Paste the contrast table: the pair, the ratio claimed, the ratio you worked out, and pass or fail.
4. Paste the rule table and the element list, each line marked present or missing.
5. Say plainly what you could not check, such as how the page looks in a browser.
6. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Reviews/V-S52.md` in the layout in `HANDOFF_PROTOCOL.md` section 4. A review session writes no result file.
2. In `STATUS.md`, set row S52 to Done with the review file name and today's date. In the Review cell of each row you reviewed (S51), write the verdict and `V-S52`. Where the verdict is FIX or FAIL, set that row's State to Fix. Edit no other cell.
3. Run `git add` on each of your files by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: Phase 2 builds every format from the approved specification, and checks every document against the specimen.
6. Tell Brad, in plain words and in under 150 words: the verdict first, then any contrast pair that fails, then what could not be checked. Ask Brad to confirm the recommended path.

**Gate F2.** Stop here and show Brad the decision: whether the document template is approved. Give one recommended path, the reason for it and its honest downside, and ask him to confirm the recommended path. If he approves in this chat, add a row to `13_Research_Programme/DECISION_LOG.md` with the next number, today's date, the decision, and his exact words. If he asks for changes, make them and ask again. If he does not answer in this session, say so in the result file. The next session that needs Gate F2 will ask him.

## 9. Size

1. One specification and one page of HTML. This fits one session.
2. If the stop rule hits, finish questions 1, 2 and 3 first.
3. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.
