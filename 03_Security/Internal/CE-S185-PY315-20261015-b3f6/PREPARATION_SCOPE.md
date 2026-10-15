# Clarity Engine | Neutral preparation on the MacBook Air

Prepared for Brad Friis, 15 October 2026.

The read-only checks are complete. Review these exact operations before execution. This preparation uses public app source and a new neutral record; the private recovery rehearsal remains separate.

## Scope to agree

- Device/account: the reported MacBook Air M2, macOS Tahoe 26.6.2, ordinary account, native Apple silicon and standard Python 3.15.0. Keka 1.6.8 opens. Official certificate completion succeeded and verified package access returned 200.
- Location: a fresh `ClarityEngineRecovery/CE-S185-b3f6` root inside that account's home folder. The expanded path and absent name were reported in Terminal. Brad confirms the location is outside sharing and automatic syncing.
- New files: App, Environment, Evidence and Outputs. Folders are owner-only. No existing root is reused or overwritten. The App contains only checked source/fonts and test helpers; generated records/keys and outputs stay in protected Evidence.
- Downloads: only the named source ZIP and named preparation helper from the private repository. Keep the exact filenames in Downloads. Stop if an existing filename would be replaced. No whole-workspace download or private archive transfer.
- Packages: ReportLab 4.4.9, Pillow 12.3.0 for standard Python 3.15 on Apple silicon, and charset-normalizer 3.5.2. Install into the new Environment only, using verified HTTPS, exact hashes and no optional extras. No global package, shell, existing Python, operating-system or trust-setting change.
- Checks: the self-contained target checker validates exact runtime/environment/packages, report HTML/JSON/PDF, workflow text/SVG/PNG/PDF/ZIP, Māori glyph coverage, explicit neutral-record selection, refusal cases and safe closure. Inspect the generated PDF and PNG for readable text, including “Te Kāinga”.
- Stop: wrong source/hash/device/path/build, occupied destination, failed installation/check, wider access request or 30 minutes elapsed. Keep the partial folder and results; do not delete or silently retry. Do not grant Keka folder access.

The helper has not executed these target operations. Brad's current request approves the local package update and continued dependency work; exact new target-folder/environment operations are ready for his separate review under the recorded preparation gate. Private archive/extraction/Working-copy access and the timed rehearsal still need their own scope.

## Downloads after the preparation scope is agreed

From the named private branch file views, use **Download raw file** for:

1. `ClarityEngine-recovery-source-185-py315-r4.zip`
2. `ClarityEngine-prepare-neutral-185.py`

Keep these exact names in Downloads. The file links will be recorded in the save receipt after GitHub verification. Do not use the old Python 3.14 package.

Check the source ZIP:

```zsh
shasum -a 256 "$HOME/Downloads/ClarityEngine-recovery-source-185-py315-r4.zip"
```

Expected: `8c74a0e8e7f5fbc6d86327efe8ff702d91c2ea8f8a8ff244085cb89b84f8a59f`.

Check the helper:

```zsh
shasum -a 256 "$HOME/Downloads/ClarityEngine-prepare-neutral-185.py"
```

Expected: `2bd249a1fdd274110c02dc4919aff24da89893c70d12a5b17336677b73d22520`.

Stop for a different fingerprint or filename. The helper also checks the ZIP and every payload before creating any folder.

## One-line execution after agreement

Record the start time, then copy only this single line into Terminal:

```zsh
/Library/Frameworks/Python.framework/Versions/3.15/bin/python3.15 -I "$HOME/Downloads/ClarityEngine-prepare-neutral-185.py" --source "$HOME/Downloads/ClarityEngine-recovery-source-185-py315-r4.zip" --expected-sha256 8c74a0e8e7f5fbc6d86327efe8ff702d91c2ea8f8a8ff244085cb89b84f8a59f --root "$HOME/ClarityEngineRecovery/CE-S185-b3f6" --execute
```

Expected: `36 neutral checks passed.`, followed by the preparation-finished message. The `--execute` option is a mechanical guard, not evidence of permission by itself.

Results stay in Evidence/neutral-01/CHECKS.json; the software installation log stays in Evidence/software-install.txt. Open the generated discovery PDF and one PNG from the workflow image ZIP. Confirm “Te Kāinga” is readable and the layout is usable. Keep all files. Never paste access-key sidecars into chat.

The 30-minute stop requires the operator to watch elapsed time and stop with Control-C if needed. Installation has bounded subprocess timeouts, but the whole workflow is not a timed recovery test. Verify closure after an interruption. Count this earlier preparation in the later end-to-end recovery assessment; do not subtract it to claim a fresh-Mac rebuild pass.

[Dependency result](DEPENDENCIES_REVIEW.md). [Background](BACKGROUND.md).
