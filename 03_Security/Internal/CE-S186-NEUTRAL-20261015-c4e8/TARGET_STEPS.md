# Clarity Engine | Prepare the MacBook Air

For Brad Friis, 15 October 2026.

Use the MacBook Air and its ordinary account. Your approval covers this neutral preparation for up to 30 minutes. Start the clock before downloading. Keep the earlier files.

1. Open the [source ZIP](https://github.com/Clarity-EngineAI/Clarity-Engine-SMB-Strategies/blob/035f7499948d70d4204ccc026208e9940f0ce7e7/03_Security/Internal/CE-S185-PY315-20261015-b3f6/ClarityEngine-recovery-source-185-py315-r4.zip) and [preparation helper](https://github.com/Clarity-EngineAI/Clarity-Engine-SMB-Strategies/blob/035f7499948d70d4204ccc026208e9940f0ce7e7/03_Security/Internal/CE-S185-PY315-20261015-b3f6/ClarityEngine-prepare-neutral-185.py). On each GitHub page, choose **Download raw file**. Keep the exact filenames in Downloads. Stop if either filename already exists or the browser adds a number.
2. In Terminal, run each fingerprint check below. A fingerprint is a code used to check that a file is unchanged. Compare the whole code with the expected value. Stop on any difference.

```zsh
shasum -a 256 "$HOME/Downloads/ClarityEngine-recovery-source-185-py315-r4.zip"
```

Expected: `8c74a0e8e7f5fbc6d86327efe8ff702d91c2ea8f8a8ff244085cb89b84f8a59f`.

```zsh
shasum -a 256 "$HOME/Downloads/ClarityEngine-prepare-neutral-185.py"
```

Expected: `2bd249a1fdd274110c02dc4919aff24da89893c70d12a5b17336677b73d22520`.

3. Run this one line once:

```zsh
/Library/Frameworks/Python.framework/Versions/3.15/bin/python3.15 -I "$HOME/Downloads/ClarityEngine-prepare-neutral-185.py" --source "$HOME/Downloads/ClarityEngine-recovery-source-185-py315-r4.zip" --expected-sha256 8c74a0e8e7f5fbc6d86327efe8ff702d91c2ea8f8a8ff244085cb89b84f8a59f --root "$HOME/ClarityEngineRecovery/CE-S185-b3f6" --execute
```

**Check this:** The helper checks the source before creating the fresh folder. It creates App, Environment, Evidence and Outputs, restricted to your account. The three packages are installed together in the new Environment, separately from existing software: ReportLab 4.4.9, Pillow 12.3.0 and charset-normalizer 3.5.2. The installation log records that step; Terminal may be quiet while it runs.

**Expected result:** `36 neutral checks passed.` followed by `Neutral preparation finished.` Keep the Terminal output. All 36 entries in `ClarityEngineRecovery/CE-S185-b3f6/Evidence/neutral-01/CHECKS.json` must be true, including `safe_shutdown` and `service_closed`. This file contains check results, not an access key. Keep key sidecars private.

4. In Finder, open `ClarityEngineRecovery/CE-S185-b3f6/Evidence/neutral-01` inside your home folder. Open the discovery PDF. Open the workflow PNG ZIP there with macOS's built-in Archive Utility, then open one PNG from the new extracted folder. Keep the extracted output beside the ZIP. Check that text is readable, nothing is cut off and **Te Kāinga** has its macron. Outputs is reserved; the checker writes these files under Evidence.
5. Record the elapsed minutes, both completion messages, whether all 36 checks are true, the two closure results and the PDF/PNG result. Report these results to the helper. No password, key or private record is needed.

**If anything fails:** Stop. At 30 minutes, press Control-C if it is still running. Keep every file and the last Terminal message. Do not rerun into the occupied root, delete partial files or grant Keka folder access. An interrupted run needs a closure check before continuing.

This preparation does not establish private recovery or the one-day rebuild target. Include its time in the later end-to-end assessment. Private transfer, extraction, Working copies and the timed rehearsal require their separate scope.

[Back to operating guide](../../../11_Training_and_Adoption/User_Guide/service-and-onboarding.md#review-replacement-mac-recovery). [Background record](AUTHORITY_AND_STATUS.md).
