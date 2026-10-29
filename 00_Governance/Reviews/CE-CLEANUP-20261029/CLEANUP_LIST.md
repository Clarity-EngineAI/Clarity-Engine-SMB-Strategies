# Clean-up list, 29 October 2026

In plain words: nothing has been removed. The project folder is about 6.4 GB. Almost all of it is old review folders that GitHub does not hold, so those are the only copy. Only about 25 MB is safe to remove today.

Status: Review. Brad approves anything before it is removed. Removal means moving to the Mac Trash, so it can be restored.

## Safe to remove now (about 25 MB)

| Item | Size | Why | Other copy |
|---|---|---|---|
| 119 `__pycache__` folders | 24 MB | Python rebuilds them by itself | Not needed |
| `Clarity_Engine_Transfer 2` | 0.9 MB | `diff -r` against `Clarity_Engine_Transfer` found no difference | `Clarity_Engine_Transfer` |

## Big, but only copy: move to an external drive, do not delete (about 1.5 GB)

None of these is in GitHub (0 files tracked in each, checked with `git ls-files`).

| Item | Size | What it is | Recommendation |
|---|---|---|---|
| `01_Brand_System/the-pangram-...bbbf1553150a72f8/` (folder) | 793 MB | Unzipped font starter pack, 4,933 files | Move to external drive once you check the original zip below can recreate it |
| `01_Brand_System/the-pangram-...bbbf1553150a72f8.zip` | 365 MB | The original download: a PDF and two inner zips | Keep (it is the original) |
| `02_Discovery/Review/CE-S189-WORKFLOW-OUTCOME-20261016-d4e8/continuations` | 362 MB | Old session snapshots | Move to external drive |
| `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions` | 352 MB | 35 old build snapshots, 6,408 files | Move to external drive |

Also large and not yet opened: `03_Security/Internal` (966 MB; for example S196 at 166 MB), `01_Brand_System/Review/*/local-evidence` (about 46 MB to 60 MB per folder, many folders) and `00_Governance/Sessions/Checkpoints` (206 MB). Their totals are not measured.

## Not changed, and why

- `Archive/` (8 MB): ignored by git, so it is the only copy of the original documents. Keep.
- `LIve files/` (20 KB): holds one file, `PROJECT_MANIFEST.md`. Not compared with the live manifest yet. Keep.
- The two root zips (780 KB and 776 KB): their contents were not compared with `Clarity_Engine_Transfer`. Keep until compared.
- Never touched: `.git`, `.local`, client material, keys, `01_Brand_System/Current/`, files named in `AGENTS.md` or `NEXT_SESSION.md`.

## Not checked

Whether the pangram folder is fully recreated from the zip. Whether any other file links into the folders above.

## Approval and what was removed

Brad approved the plan in chat on 29 October 2026 ("Confirm: go ahead with the recommended path"). Done the same day, by moving to the Mac Trash (folder `~/.Trash/CE-cleanup-20261029`, so each can be restored):

- 119 `__pycache__` folders, now in `pycache/` there, numbered 1 to 119 (they have no other use, so they were not mapped back to their original places).
- `Clarity_Engine_Transfer 2`.

Nothing else was touched. The large folders above stay where they are until Brad has an external drive and decides. README.md says legacy root files should not be moved until CE-002; the removed duplicate was identical to the one kept, and Brad approved it.
