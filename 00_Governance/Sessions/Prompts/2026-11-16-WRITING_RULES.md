# Define the writing rules for Clarity Engine guides and training

In plain words: the training pages keep coming out with vague, padded copy. This session writes the rules that stop it, before any lesson text is written again.

Model: Opus 5.5, high effort, on Mac. Paste into Claude. Folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).

## Paste this

You are writing a rulebook. Do not write, edit or rebuild any lesson or guide text in this session.

Read first, in this order:
1. `/Users/admin/Developer/____Clarity Engine Business Setup/Archive/Training/Claude Workspace Field Guide.html` (Brad's own guide, the quality bar). Read it as a writer. Note how long its lines are, what verbs they start with, and what it leaves out.
2. `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/training_lessons.py` (the current lesson copy, which Brad calls "slop").
3. The `stop-slop` skill. Invoke it.

Brad's complaints, each with the real text that caused it. Use them as the "bad" examples:
- "Your email voice is how you write: how you start, how you sign off, your usual words, and how friendly or formal you sound. The AI learns it from emails you sent..." Complaint: a paragraph of explaining. Nobody can follow it.
- "After this lesson, you can get the AI to write emails that start like you, sign off like you and sound like you." Complaint: "Emails that start like you? What is that?" Vague, and it sounds like nothing.
- Heading "Three words", then "Work account: the Claude login setup made for work." Complaint: the heading says nothing, and the definitions are unclear.
- Five tick boxes for five one-line instructions. Complaint: insulting to an adult.

Produce `WRITING_RULES.md` in the same folder as this prompt's sibling files (`00_Governance/`). It must be short enough to read in two minutes. It must contain:
1. Who the reader is: a busy NZ tradie or small-business owner, an adult, never used AI at work, wants to get the job done.
2. The format: written like a software user manual. One action per numbered line, starting with a verb. A copy box where a prompt is needed. One Done tick per step. No paragraphs that explain.
3. Hard limits that a test can check: maximum words per line, per goal sentence and per heading; banned words and constructions (for example "like you", "set up for you", "learn", "journey", words ending in "-ify" used loosely); no heading that is a number or a vague label ("Three words").
4. Rules for naming things: every heading says what is in the section. Every term the reader must know is shown in the step where it is used, in one plain sentence, or not used at all.
5. Rules for goal lines: say what the person will have at the end that they can see. Example of the shape: "At the end you have a saved email style, and a test email written in it." Write 3 good goal lines for lessons in this project to prove the rule works.
6. NZ English spelling. No emojis.
7. At least 15 before and after pairs taken from the real current copy in `training_lessons.py`.

Then ask Brad to read it. Do not apply it to the lessons yet.

Finally, propose (do not build) how to enforce it: which rules `test_training.py` can check mechanically (word counts, banned words, heading patterns), and which need the `stop-slop` skill run on every lesson before a build is accepted. Recommend one path with its downside.

Write the answer to Brad in plain, short sentences. No tables.

## What this session must not do

- Do not rewrite any lesson.
- Do not weaken `test_manual_style_*` in `test_training.py`.
- Give every file link as a full absolute path, and run `test -f` on it first.

## State left by the previous session

- Done: explaining paragraphs and per-line tick boxes removed from the builder; two tests added (`test_manual_style_one_done_box_per_step_and_no_ticks_on_lines`, `test_manual_style_no_paragraph_of_explaining`). Samples rebuilt in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TRAININGREDESIGN-APPLY-20261115/samples/`.
- Not done: nothing committed. The start page "Three words" section and the lesson goal lines are still the old copy.
