# Clarity Engine form design and opening review

Asset CE-FORM-137 v1.1. Status REVIEW. Session CE-S138-FORMREVIEW-20261013-d4b7. Date 13 October 2026, Pacific/Auckland. Authority Brad Friis; local correction scope D-REVIEW-138-d4b7. Original source and earlier decisions are preserved. This is a local correction, not master adoption or client release.

## Outcome

The form is open in the Codex browser, showing Your business. Use OPEN_FORM.command to reopen it. The new loopback service stays running independently of the launcher window. It can be restarted the same way after a computer restart. OPEN_FORM.command and START_WALKTHROUGH.command use the separate neutral design record on port 8770; START_LOCAL.command uses a separate empty design record on 8771. Earlier walkthrough/blank runtime files and the earlier service remain unchanged. Assigned views retain their existing role/permission boundaries; use the latest assigned link, not the managed launcher.

## Findings and corrections

| Finding | Correction and reason |
| --- | --- |
| Header used typed lettering without the actual logo. | Original Logomark_Black_MASTER.png copied byte-for-byte, displayed with the Clarity Engine name on light paper; no recolour or replacement. Local logo serving is explicitly allowlisted. |
| Opening depended on a running terminal and its original browser session. A second start failed; make_server replaced the key before discovering an occupied port. | Reopen checks the exact local record/service, starts a detached loopback process when needed and opens a fresh access link. The socket now binds before any key/record creation. Duplicate start cannot invalidate the first service. |
| Help said to contact Clarity Engine without details, including when the form could not open. | Confirmed D82 contact brad@clarityengine.co.nz is visible in navigation/footer, errors, invalid-link page, no-JavaScript message, local-file opening help, launcher failures and offline START_HERE.html. No phone number was invented. |
| Narrow layout used a long horizontal list with hidden sections. | A labelled section selector shows every available section. Desktop keeps readable vertical navigation and a clear active section. |
| Setup, instructions and questions competed visually. | Restrained paper/white/charcoal layout, clear section count and heading, quieter setup disclosure, readable information summary, consistent form spacing and visible Save answers. Existing palette is adapted for this candidate only. |
| A business name occupied a large paragraph box. | Short identity/location answers use single-line fields. Existing multiline values keep a textarea so line breaks are preserved. |
| Continue could move away with answers still unsaved, and navigation could retain a previous section’s scroll position. | Continue saves changed answers and only moves after success. Failed saves retain the current section. Section navigation returns to the top. Header saving and before-close warnings remain. |

Recommendation: use this restrained form direction for Brad’s next inspection. Main trade-off: the local runtime is still required; the form is not available on another device. Existing browser fonts avoid a new font dependency; this does not approve unfinished master styling.

## Checks and boundaries

32 automated tests pass: existing 18 API/model and nine export checks plus five opening/security regression checks. Actual in-app browser checks cover desktop/mobile, unchanged logo, no horizontal overflow, keyboard order, Continue save/reload, restoration of the neutral answer after testing, report regeneration with nine panels and readable invalid-link help. Five screenshot files are held locally in visual/. Native Finder double-click and default-browser dispatch were not trialled. Launcher start/reopen were exercised without browser dispatch; the form itself was opened and checked through Codex.

The requested attachment was not available in this turn. Assessment used source and direct live-page inspection. No participant/full accessibility/physical device/independent security or complete off-device recovery trial. Existing setup terms still require their separate Save proposed terms action. No AI processing, recording, connection, sending, client record change, installation, publication or merge.

Logo redistribution evidence is still unresolved, so the binary and image-bearing screenshots stay local. Source-only Git saving is not a self-contained branded restore or full backup. Runtime records/access keys, original snapshots, three historical navigation files and mixed backlog remain local. Source code and neutral check records are separately eligible for routine saving.

## Next action

Brad inspects the working form and records corrections or scoped acceptance. Review before client use/master adoption/remote delivery remains the gate. Reopening the form does not accept proposals or authorise external changes.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: high.
Reason: Review the working form and information/access wording together before deciding use.

Resume Clarity Engine from 00_Governance/NEXT_SESSION.md.
