# Clarity Engine | Finish the PNG and closure checks

For Brad Friis, 15 October 2026.

The original preparation has stopped. Its elapsed time is unknown and you suspect it exceeded 30 minutes. The automatic run reported 36 checks passed. The PDF displays Māori macrons and has no reported clipping, but its layout is hard to read. The PNG is still unchecked.

## Scope for your decision

Allow a separate **10 minutes** on the same MacBook Air, in the same ordinary account, for these checks only:

1. Read the existing neutral CHECKS.json and display the count, whether every check passed, and the two saved closure results.
2. Check for the exact preparation service process. Display only its count and process numbers. This reads current process information; it does not start or stop anything. If a process remains, stop and review before acting.
3. Find the existing workflow ZIP ending `-png.zip` under the same Evidence/neutral-01 folder. Confirm the exact filename and that its new extraction folder is absent. Open it with macOS's built-in Archive Utility, creating only the matching new output folder beside the ZIP, then inspect one PNG in Preview. If the folder already exists or any access/overwrite choice appears, stop. Do not use Keka or grant folder access.

Check the PNG for readable text, clear separation, no overlapping or cut-off text, and **Te Kāinga** with the macron. Record pass/fail and elapsed minutes. Keep the files. This continuation adds no installation, downloads, private files, service start, PDF repair or deletion.

Use a visible timer. Start it before the first check and stop at ten minutes, on any failed check or unexpected prompt. Keep partial results; do not silently retry. Count this additional time in the later recovery assessment. This cannot establish a pass for the original 30-minute limit.

## Reviewed commands for use only after agreement

Run each separately, following the helper's one-step guidance.

Saved automatic results:

```zsh
"$HOME/ClarityEngineRecovery/CE-S185-b3f6/Environment/bin/python" -I -c "import json; from pathlib import Path; c=json.loads((Path.home()/'ClarityEngineRecovery/CE-S185-b3f6/Evidence/neutral-01/CHECKS.json').read_text())['checks']; print('Checks:',len(c),'all passed:',all(v is True for v in c.values())); print('safe_shutdown:',c.get('safe_shutdown'),'service_closed:',c.get('service_closed'))"
```

Expected: `Checks: 36 all passed: True`, `safe_shutdown: True service_closed: True`. This reports the earlier run's closure, not current closure.

Current task service check:

```zsh
"$HOME/ClarityEngineRecovery/CE-S185-b3f6/Environment/bin/python" -I -c "import subprocess; from pathlib import Path; n=str(Path.home()/'ClarityEngineRecovery/CE-S185-b3f6/App/ClarityEngineRecovery/recovery_open.py'); p=[s.split()[0] for s in subprocess.check_output(['/bin/ps','-axo','pid=,command='],text=True).splitlines() if n in s]; print('Task service processes:',len(p)); print('PIDs:',', '.join(p) if p else 'none')"
```

Expected: `Task service processes: 0` and `PIDs: none`. A non-zero result needs review. This is a check for this exact source service, not a general audit of the Mac.

PNG folder for Finder's Go to Folder:

```text
~/ClarityEngineRecovery/CE-S185-b3f6/Evidence/neutral-01
```

The helper will guide one step at a time after this scope is agreed. Private recovery remains a separate decision.

[Results and background](RESULT_AND_BACKGROUND.md). [Back to operating guide](../../../11_Training_and_Adoption/User_Guide/service-and-onboarding.md#review-replacement-mac-recovery).
