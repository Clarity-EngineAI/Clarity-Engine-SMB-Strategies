# Save receipt: unsaved backlog, batches 1 to 4

In plain words: 2,808 files from Brad's working folder are on GitHub, and every one matches the working folder exactly. This proves only these files. It is not a full backup.

Verified: 2 November 2026, 19:56 NZDT. Private repository Clarity-EngineAI/Clarity-Engine-SMB-Strategies. Authority: D-SAVE-130-3f82, policy steps 5 and 6 in `00_Governance/CE-130_ROUTINE_SAVING_POLICY.md`.

## The four saved commits

Each branch sits on the one before, so the last holds everything.

1. `claude/save-batch1-20261102`, commit a22ecdc0: 54 edited files.
2. `claude/save-batch2-20261102`, commit 88025e73: 773 session checkpoints and prompts.
3. `claude/save-batch3-20261102`, commit 526fc9c6: 1,859 review, discovery, template and brand text files.
4. `claude/save-batch4-20261102`, commit 71cd7a32: 122 root and working files.

Total 2,808 (54 + 773 + 1,859 + 122). The list came from `git diff --name-status` between c756920c and 71cd7a32: 54 changed, 2,754 added. The per-batch counts matched the stated numbers.

## Restore test

1. Cloned `claude/save-batch4-20261102` fresh from GitHub into an empty scratch folder outside the project. HEAD read 71cd7a3224df09b51d33700a3f56a13cb72d3847.
2. Compared the SHA-256 fingerprint of every one of the 2,808 files with the working folder.
3. Result: 2,808 match, 0 differ, 0 missing.
4. Opened and read the start of samples from the batches: a session prompt (CE-R016), the brand handover authority record, the training and support guide, WHERE-WE-ARE.md, and a PDF cheat sheet (opens as a valid 2-page PDF).

## Findings against the stated exclusions

1. One finance copy was saved: `00_Governance/Reviews/CE-MINDMAP-20261030-7b3e/Views/12_Business__Finance__COSTINGS_AND_RATES_SUMMARY.html`. It is a reading copy of the rates summary (hourly rate and price tables, marked Review). The exclusion list says finance stays local. The repository is private. Nothing was removed.
2. 100 saved files mention BOOST, the pilot. The exclusion list says "anything that mentions the pilot". Most are likely governance records that name the pilot in passing, but this was not read file by file. Nothing was removed.
3. A scan for secret-style text (API keys, private keys, tokens) found one hit, `00_Governance/Reviews/CE-S220-FORMDELIVERY-20261022-e7b2/save_review.py`. It is a false alarm: the script holds the search pattern, not a key.

## Not proved

- Only 2,808 files were tested. About 19,300 other files stay on Brad's Mac on purpose: internal security folder, finance and sales, Clarity_Engine_Transfer, font packs, images and other binaries, evidence and original copies, third-party source pages, pilot and transcript material, and files edited in the 24 hours before the save. None of those can be restored from GitHub.
- The test shows the files are intact and readable. It does not show every file was read in full.
- Matching today says nothing about files that change after this time.
- The save lock `.git/clarity-engine-save.lock` could not be read through a rule that blocks `.git`. A check that the file does not exist returned "No such file", so no lock was held.
- Pull request 191 is a draft and is not merged. Merging is Brad's separate decision.
