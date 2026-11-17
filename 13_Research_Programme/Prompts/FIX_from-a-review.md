# FIX: Fix only what a review marked

**Open this folder first:** `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`). Do not search the main folder first.

In plain words: repair the faults a review found in one session's work, and nothing else.

Paste into the tool that wrote the work: Codex for a Codex session, Claude for a Claude Code session. Use the same model and effort as the session being fixed.
Row in `13_Research_Programme/STATUS.md`: FIX. Needs: a review file with a FIX verdict.

**For Brad, before you start:**

1. Paste this line with the two blanks filled in: "Read [the full path of this file] and do exactly what it says. Review file: V-___. Session to fix: ___."
2. Paste it into the tool that wrote the work. A Codex session's work is fixed in Codex. A Claude Code session's work is fixed in Claude Code.
3. Pick the same model and effort that session used. They are in its row in `13_Research_Programme/STATUS.md`.

---

## 1. Model, effort and tool

1. Tool: the tool that wrote the work being fixed. Codex work is fixed in Codex, running Local on this folder, never Worktree. Claude Code work is fixed in Claude Code, opened on this folder.
2. Model and effort: the same as the session being fixed. They are in part 1 of that session's prompt and in its row in `STATUS.md`.
3. Why this is the cheapest that works: the model that wrote the work already fits the job, and a fix is smaller than the first pass.
4. No helper agents and no subagents. Brad has not approved them for this session.

## 2. Question set and what is out

Brad's paste line names the review file and the session to fix. If either is missing, ask him once and wait.

This session answers:

1. Which findings in the named review file belong to the named session?
2. Fix every finding marked "Must fix".
3. Fix every finding marked "Should fix", unless it needs new research. Say why for each one you leave.
4. Which findings do you disagree with, and why? Do not fix those. Set out your view for the reviewer and Brad.

Out of scope:

1. Anything no finding names. If you see another fault, put it in the open items.
2. New claims, beyond what a finding needs.
3. Tidying the style of lines that have no finding.
4. Any other session's files.

Traps:

1. Two fix rounds at most for one session. If this would be the third, stop and tell Brad, with a recommendation.
2. Deleting a claim is not a fix, unless the finding says to delete it.
3. The original prompt's rules still apply, including its traps.

## 3. Read first

1. `13_Research_Programme/STATUS.md`: the row of the session you are fixing. Its State must be Fix. If it is not, stop and tell Brad.
2. The review file Brad named, in `13_Research_Programme/Handoff/Reviews/`: the findings for your session.
3. The original prompt for that session, in `13_Research_Programme/Prompts/`, all of it. Its rules still apply.
4. `13_Research_Programme/HANDOFF_PROTOCOL.md`, sections 3, 5, 8, 10 and 11.
5. Each file a finding names, at the line it names.
6. Any earlier fix result for this session, named `R-<ID>-fix1.md`.

Read only what is listed. If a listed file is missing, stop and tell Brad.

## 4. Sources

1. The same sources as the original prompt, part 4.
2. A fix that needs a new quote opens the page and copies the words from it.
3. Use the official pages first. Open each page yourself in this session. A search result's summary of a page is not the page.
4. After the official pages: named experts and reputable publications, each with an author and a date. These are labelled Reported, never Documented.
5. Avoid content farms, undated listicles and AI-written summaries. A page with no author and no date is not a source.
6. Labels: Verified live, Documented, Reported, Unconfirmed. Their meanings are in `13_Research_Programme/HANDOFF_PROTOCOL.md` section 6. Desk research can give Documented, Reported or Unconfirmed only.

## 5. Outputs

1. The files the findings name, changed only where a finding says. Work not yet passed by a review may be edited in place.
2. The index, the glossary or a test script, only where a fix changes a claim they point to.
3. `13_Research_Programme/Handoff/Results/R-<ID>-fix<n>.md`, where `<ID>` is the session you fixed and `<n>` is 1 or 2.

Create a folder if it is missing. Write no other file.

## 6. Do and do not

Do:

1. Take the findings one at a time, in the review's order.
2. In the result file, give a table with one row for every finding: its number, what you changed with the file and line, or why you did not change it.
3. When a fix changes a claim's number or label, update "Labels used", and every index row, glossary entry and test script that points to that claim. List them.
4. Run again every check in part 7 of the original prompt on each file you touched.
5. For a finding you disagree with, write both views in the result file and change nothing. The reviewer recommends and Brad decides.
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
8. Fix something no finding names.
9. Delete a claim to make a finding go away.

## 7. Self-check

1. Run the checker commands from part 7 of the original prompt on every file you touched, and paste the output. Both scripts must exit clean.
2. Paste the findings table. Every finding for this session must have a row.
3. Run `git diff --stat` and paste it. Only files a finding names, files that point to a changed claim, and `STATUS.md` may appear.
4. Give the claim and label counts again for each file you touched.
5. Report what you checked, with the output. Do not report only that you checked.

## 8. Hand-off

1. Write `13_Research_Programme/Handoff/Results/R-<ID>-fix<n>.md` in the layout in `HANDOFF_PROTOCOL.md` section 3.
2. In `STATUS.md`, edit the row of the session you fixed, not the FIX row. Set its State to Done. In its Review cell, add "fix <n> done, awaiting re-review". A FIX run works for the session it fixes (`HANDOFF_PROTOCOL.md` section 8, exception 2).
3. Run `git add` on each file you changed, by name. Commit with one sentence that says why, ending with the date. Run `git push`. Never use `git add -A` or `git add .`.
4. Run `git status --short` after the push and paste what it prints into your reply to Brad.
5. What the next session needs from this one: the findings table. The reviewer checks only the findings and whatever the fix touched, and writes `V-<review ID>-r<n+1>.md`.
6. Tell Brad, in plain words and in under 150 words: how many findings were fixed, which were not and why, and this line for him to paste into the reviewer's tool: "Read [the full path of the review prompt] and do exactly what it says. Re-review after fix round <n>."

## 9. Size

1. Only the findings. A fix round is smaller than the session it fixes.
2. Stop at 60 percent of the context or 90 minutes, whichever comes first. Then write the result file with what is unfinished, and set your row to Stopped. `HANDOFF_PROTOCOL.md` section 8 says how the next session carries on.
