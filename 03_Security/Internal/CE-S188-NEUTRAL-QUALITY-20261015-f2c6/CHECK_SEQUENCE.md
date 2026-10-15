# Clarity Engine | Check the existing neutral outputs

For Brad Friis, 15 October 2026.

Continue on the same MacBook Air and account. There is no time limit for these checks. We will work through one step at a time and keep the files.

## 1. Read the saved results

Open Terminal and run this one line. It reads the earlier results; it does not run the test again.

```zsh
"$HOME/ClarityEngineRecovery/CE-S185-b3f6/Environment/bin/python" -I -c "import json; from pathlib import Path; r=json.loads((Path.home()/'ClarityEngineRecovery/CE-S185-b3f6/Evidence/neutral-01/CHECKS.json').read_text()); c=r['checks']; print('Checks:',len(c),'all passed:',len(c)==36 and all(v is True for v in c.values())); print('Failed checks:',[k for k,v in c.items() if v is not True]); print('safe_shutdown:',c.get('safe_shutdown'),'service_closed:',c.get('service_closed')); print('Saved Python:',r.get('python','not recorded'))"
```

Expected: 36 checks, all passed True, failed checks [], both closure results True, saved Python 3.15.0. Copy the output into chat. If anything differs or an error appears, leave the files and review it before the next step. These closure results describe the earlier run.

## 2. Check whether the test service is still running

Run only after step 1 has been reviewed:

```zsh
"$HOME/ClarityEngineRecovery/CE-S185-b3f6/Environment/bin/python" -I -c "import subprocess; from pathlib import Path; n=str(Path.home()/'ClarityEngineRecovery/CE-S185-b3f6/App/ClarityEngineRecovery/recovery_open.py'); p=[s.split()[0] for s in subprocess.check_output(['/bin/ps','-axo','pid=,command='],text=True).splitlines() if n in s]; print('Task service processes:',len(p)); print('PIDs:',', '.join(p) if p else 'none')"
```

Expected: Task service processes 0; PIDs none. A different result needs review before starting or stopping anything. This checks this task's exact service source only.

## 3. Confirm the output files

In Finder, use Go to Folder for:

```text
~/ClarityEngineRecovery/CE-S185-b3f6/Evidence/neutral-01
```

The unchanged checker should have made these eight output files:

- Clarity-Engine-discovery-r0.html
- Clarity-Engine-discovery-r0.json
- Clarity-Engine-discovery-r0.pdf
- Clarity-Engine-workflows-r0-text.zip
- Clarity-Engine-workflows-r0-svg.zip
- Clarity-Engine-workflows-r0-png.zip
- Clarity-Engine-workflows-r0-pdf.zip
- Clarity-Engine-workflows-r0-zip.zip

Confirm the actual filenames first. The CHECKS file and neutral-working folder are separate test evidence. Leave the neutral-working folder alone. If a file is missing or names differ, review the difference; do not regenerate it.

## 4. Inspect the reports and workflow bundles

Open the existing discovery PDF in Preview. Check every page for readable text, headings, grouping, Māori macrons, cut-off text and overlap. The known PDF formatting failure remains until corrected and checked. Open the HTML report in a browser as a local file; it does not require starting the app. Compare its headings, answers and relationships with the JSON and PDF. Use a text viewer for JSON; do not edit it.

For each of the five existing neutral ZIPs, first confirm that the matching new folder without `.zip` is absent. Use Finder's Open With and choose Archive Utility. Keep the ZIP. If a folder already exists, a replace/access choice appears, the app would move/delete the ZIP, or the output location differs, stop for review. Do not use Keka, grant access or change settings as a workaround. Check the actual extraction folder before opening files.

Use each bundle's index.json as its contents list. Check every listed panel and its matching-text.txt, plus the read-me and font notice where present. The `-zip.zip` bundle contains SVG output in the checked source; record that fact rather than assuming it contains every format. Use Preview for PNG/PDF and a browser for SVG. Check every workflow PDF page and every PNG/SVG panel. Confirm Te Kāinga, readable labels, clear grouping, complete connections, no overlap or cut-off content, and agreement with matching text. Do not treat task display order as sequence; check the recorded connections.

Record each file/panel as Pass, Fail or Not checked, with a short reason. Keep narrative quality separate from diagram quality and file opening. No existing result should be marked Pass simply because a file opens.

## 5. Review the findings

Expected result: a complete list of checked neutral outputs, any faults and current service closure. PDF repair and private recovery need their own next scope. These checks do not establish a timed recovery result.

[Background and authority](REVIEW_AND_AUTHORITY.md). [Back to operating guide](../../../11_Training_and_Adoption/User_Guide/service-and-onboarding.md#review-replacement-mac-recovery).
