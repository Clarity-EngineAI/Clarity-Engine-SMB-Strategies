# Checkpoint: forensic audit fixes (CE-FORENSIC-FIXES-20261114)

In plain words: the confirmed audit fixes are applied, the samples are rebuilt and 243 tests pass.

- Fixed: F2 to F7, F12, F14 to F19, F21, F22. Skipped: F9 (main folder), F11 (not confirmed), F20 (client use).
- Tests: `.venv/bin/python -m unittest discover -p "test_*.py"` returned "Ran 243 tests ... OK".
- Samples rebuilt: DEMO-01 and 02 on ChatGPT 1.9, DEMO-03 on Claude 0.8 (new card steps for Memory and Files from Anthropic's memory and upload pages, read as search extracts only).
- Not tested: no beginner, no real account, no browser look at the pages. Card statuses are Review.
- Next: `Sessions/Prompts/2026-11-14-BEGINNER_READ_LESSONS.md`. Model: Sonnet 5.5, medium, on Mac.
