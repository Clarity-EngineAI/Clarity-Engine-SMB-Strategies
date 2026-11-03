# Codex check of step 3 (27 October 2026)

Overall FAIL on one point; four checks PASS. Codex changed no files.

1. FAIL, wording promise. `full-questions.json:343` (CE-Q05-08) says "You will be asked about each step one at a time." The form does not do that: it shows a fixed text question, then moves on, and workflow tasks are added by hand. Codex recommends: "Describe the steps in order. Add one step at a time." Structure PASS: 30 lines removed, 30 added, 29 questions, only hint and after changed, 151 unique ids in the same order, titles identical.
2. PASS: SHA-256 of OPEN_FORM.command and web/reopen.js match ORIGINALS_SHA256.txt.
3. PASS: the four-test file fails 2 against the originals (0 != 14). The earlier "4 of 6 failed" was the older six-test version.
4. PASS: full Python set 143 run, OK, no project file changed.
5. PASS: Finding 1 is right. design-blank.sqlite3 has no terms rows. Blank mode uses privacy-blank.sqlite3, absent until first launch, copied from design-blank.
Not run by Codex: browser or participant trial.
