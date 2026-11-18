# Clarity Engine research checkers

In plain words: check a research file's layout, then check its quoted words against its web pages. Both scripts read and print only. Python 3.10 or later is required. They use the standard library; nothing is installed.

Run from the worktree root:

```sh
python3 13_Research_Programme/Tools/check_topic.py path/to/topic.md
python3 13_Research_Programme/Tools/check_topic.py --report path/to/report.md
python3 13_Research_Programme/Tools/check_quotes.py path/to/topic.md
python3 13_Research_Programme/Tools/check_quotes.py path/to/topic.md --hand-checks path/to/result.md
python3 13_Research_Programme/Tools/check_quotes.py path/to/folder --list-sample 20 --seed 42
python3 -m unittest discover -s 13_Research_Programme/Tools/tests -v
```

Give either script several file or folder paths. Folders include Markdown files below them. Both skip `INDEX.md`, `GLOSSARY.md`, `PROJECT_INSTRUCTIONS.md` and `_Inbox/`, and check overlapping paths once. Keep both scripts together because the quote checker reuses the layout checker's table reader.

| Rule | What the layout checker checks |
|---|---|
| T01 | First text is a `# ` title, with one optional format-only line before it. |
| T02 | First text after the title starts `In plain words:`. |
| T03 | Header has all seven non-empty fields in order. |
| T04 | Research and re-check dates are valid `YYYY-MM-DD`; re-check is later. |
| T05 | Required sections and Back to index line appear once, in order. |
| T06 | Claims exist, run from 1 without gaps, and end in one label and source numbers only. |
| T07 | Documented and Reported claims have sources; cited numbers have credits rows. |
| T08 | Each Unconfirmed claim has an indented `Would settle it:` line immediately after it. |
| T09 | Verified live names Mac or Windows, app version, date and an existing PNG under `Live_Tests/`. |
| T10 | Labels used matches the four actual counts. |
| T11 | Credits rows have seven non-empty cells, unique source numbers, HTTPS URLs and double-quoted passages of 3 to 40 words without omissions. |
| T12 | Knowledge filenames match the specified naming pattern, including names without numbers. |
| T13 | No em dash or emoji outside the Quoted words column. |

Uncited credits produce `WARN`, which does not fail the file. `--report` checks T01 to T04, the three closing parts with T05, body citations with T07, T11 and T13. It skips claim counts and filename checks. Empty credits are allowed when no sources are cited. The exact format-only line on line 1 skips screenshot existence and filename checks.

The quote checker makes a GET request per distinct URL, follows redirects, waits at least one second between request starts to the same host and uses a generic browser-style User-Agent. `--timeout 20` sets the timeout in seconds. It removes script/style contents and tags, decodes entities and normalises spacing, case and curly punctuation. Pages below 200 words are `UNREACHABLE`, even if a quote matches. Other results are `FOUND`, `NOT FOUND`, `FOUND BY HAND` and `SKIPPED (format example)` for example.com. Hand checks use the five-column table under `Quotes checked by hand` in a result file. Use paths from the worktree root, absolute paths, or unique bare filenames.

`--list-sample N --seed K` prints `SAMPLE <file> <source> <URL>` lines and fetches nothing. It selects every row in files with at most 20 rows; otherwise it selects N rows using the seed, plus every row with a dollar sign or NZD, AUD or USD in its quote. Sampling exits 0 without a quote-result summary because nothing was fetched or verified.

Exit codes: **0** means all checks passed or a sample was listed; **1** means at least one file failed or a quote remains NOT FOUND/UNREACHABLE; **2** means invalid arguments, unreadable input or malformed quote-checker credits. Each layout failure includes its file, line and rule number.

## Not checked

The tools do not prove facts, judge a publisher, inspect screenshot contents or establish permission to use material. The HTML reader cannot see text drawn by JavaScript, and unusual HTML can affect matching. The Unicode guard covers common emoji ranges, not a full Unicode classification. Run the layout checker before the quote checker. Independent challenge testing is S02. Tests use temporary files and a local server only.
