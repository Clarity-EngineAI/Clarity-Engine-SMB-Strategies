# Full interactive discovery

Asset CE-005-DIS-006. Version 0.2 Review, 9 October 2026, Pacific/Auckland. Owner/master approval: Brad Friis. Final adoption/release STATUS: NOT CONFIRMED.

D53 authorises producing/showing the full discovery form in the existing short questionnaire format. D52 keeps the competency test BACKLOG. This is a bounded local form build, not provider setup, audio expansion or a client-readiness decision.

## Current pack | CE-S074

Owner v0.4, staff v0.2 and full v0.3 share current privacy/storage text from owner-handling.mjs. Source versions remain staff 0.1 and full 0.7 because their question schema is unchanged. Owner 0.4 imports 0.1/0.2/0.3 with archived permissions and fresh current notes/recording choices. Read OWNER_FORM_REVISION.md and the handling record before use. Prior checks below are historical. Current checks are in 2026-10-10-74_CHECKS; policy adoption and real use remain unapproved.

## Audience forms | CE-S047, historical

Sunday priority: `../../Client-facing/Owner_Discovery/START_HERE.html` (CE-005-DIS-007 v0.2 Review). Staff: `../../Client-facing/Staff_Discovery/START_HERE.html` (CE-005-DIS-008 v0.1 Review). Read [AUDIENCE_FORMS.md](AUDIENCE_FORMS.md) for sources, staged coverage and facilitator checks.

Owner v0.2 uses owner-ui.mjs for conditional questions and controls; read [OWNER_FORM_REVISION.md](OWNER_FORM_REVISION.md) for the feedback mapping. Owner v0.1 imports retain original answers and removed fields, and task choices preserve separate details. Account/task Remove has session Undo. One adaptive owner form is recommended; staff stays separate. `owner-browser-48.mjs` and staff/full regression scripts record CE-S048 checks.

The shared builder takes `owner`, `staff` or no argument for full. Owner/staff source wording is in `owner-questions.json` / `staff-questions.json`; generated `*-map.json` files are source maps, never answers. Full schema accepts previous v0.6 drafts and upgrades their metadata to source v0.7; owner/staff kinds are deliberately incompatible. Account repeats and the no-AI skip retain answers. The six folded note-handling fields save, print and appear in review copies. No new dependencies. `audience-browser-check.mjs` and `full-regression-47.mjs` preserve CE-S047 tests. Current checks: `owner-browser-48.mjs`, `staff-regression-48.mjs` and `full-regression-48.mjs`, with evidence in CE-S048’s CHECKS folder.

## Sources and files

- Source questions: `../../CE-005_SHARED_ASSESSMENT_RECORD.md` v0.7, all 137 question IDs/titles in order.
- Linked setup checks: `../../CE-005_ASSESSMENT_BACKGROUND.md` v0.5 section 3, all 14 checks, captured after protection questions in section 1 with CE-SETUP-01 to CE-SETUP-14.
- Existing short-form style, escaping helpers and brand image reused from `../Interview_Test/core.mjs` and its client folder. No changes to that prototype. No final brand adoption.
- `build.mjs`: parses the source form, builds the six sections and embeds typed-answer, saved-draft and review-copy behaviour.
- `QUESTIONS.json`: generated source/section mapping, not client answers.
- `browser-check.mjs`: fictional local browser verification using already available Playwright and Chrome. Its absolute paths match this Mac; adapt paths before use elsewhere. No packages installed.
- Client output: `../../Client-facing/Full_Discovery/START_HERE.html` and `READ_ME_FIRST.md`.

From the master root: run Node with `--openssl-config=02_Discovery/Internal/Interview_Test/openssl.cnf` and `02_Discovery/Internal/Full_Discovery/build.mjs` to rebuild. The existing short-form style is imported; future changes to that style require visual rechecking this form.

## Behaviour and limits

Standalone HTML, embedded brand image and system fonts. No external scripts/fonts, API calls, audio, browser storage, account connection or automatic sending. Six-section navigation retains answers. Text areas expand. The no-experience skip hides four questions and retains any previous answers; showing them again restores access. Unknown/not-applicable buttons do not replace an existing answer.

Repeat groups provide further relevant tools, offerings, audiences, documents, work steps and learning entries. Source questions remain linked by IDs; repeated instances add a suffix and stay separately saved/reviewed. There is a maximum of 60 added groups and 12,000 characters per answer. Relevant item names can be recorded in their answer or the preceding list. No automatic recommendation or qualification is generated.

Saved drafts contain all answers and repeated entries as escaped JSON. Import validates form kind/version, fields, lengths, known groups and IDs before replacing answers; imported scripts are never executed. Unsaved replacement asks before continuing. Inputs are escaped when shown in review HTML. Inline closing-script text is escaped before embedding the generated runtime.

Review copies present answer snapshots as ordinary text and separate correction notes. Review acknowledgement requires a name and resets after a note/name change. It is not an identity-verified signature or permission to change a system. Saving embeds notes and original text for reopening. This is normal-interface preservation, not tamper-proof protection against source editing; retain the original output separately in the agreed client location.

The full form’s print shows all six sections, including unanswered/skipped fields, for complete coverage. Owner printing shows its relevant conditional questions; its review copy labels earlier inactive answers and includes earlier task/source history. Repeated item names rely on recorded answers/list order. Printing or a PDF is a reading copy, not an editable questionnaire. Real device/browser/download/attachment policies and participant effort remain to be checked before client use. Record answers as statements, not verified protections; independent-use checks still apply later.

## Checks

Fictional local browser checks: 137 main questions + 14 setup checks; six-section navigation; expanding long answer; added tool/person; draft save/reopen; review save/reopen; notes/originals and acknowledgement; inert markup; malformed import does not replace answers; mobile width; all sections available for printing; no browser errors. Desktop/mobile screenshots visually inspected. Test evidence in CE-S046's `2026-10-09-46_CHECKS` folder.

The initial inline-script closing-tag issue was found by browser checks, corrected, rebuilt and retested. Playwright's default browser was absent; already installed Chrome used. No browser downloaded or installed.

No participant trial, assistive-technology trial, real private information, actual client handling, paid processing, production hosting or verified backup. Completion time and effectiveness remain unmeasured. Preserve the short prototype and existing source records.
