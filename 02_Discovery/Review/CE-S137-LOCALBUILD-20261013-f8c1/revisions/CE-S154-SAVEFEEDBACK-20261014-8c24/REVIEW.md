# Clarity Engine answer-level save feedback

Internal asset CE-SAVEFEEDBACK-154 v1.0. Status Review. 14 October 2026, Pacific/Auckland. Approval authority Brad Friis. Local implementation authority: [decision record](AUTHORITY.md). Manifest v2.56 REVIEW; context v1.53.

## Result

Brad clarified that the existing “Answers saved” notice appeared correctly at the top, outside his view. The correction adds a short status directly below the answer being changed. It remains visible after saving or selecting Done, without a timed popup, covering an input or moving focus. Other questions do not repeat it. Header save controls remain.

web/app.js tracks the edited question by its stable field reference and renders the same state used by the header. Shared questions and repeated workflow answers use the existing collaboration save path. Managed-record questions use the existing manual save path, which now exposes its in-flight/failure status through the same header-and-inline renderer. web/style.css adds restrained text and a distinct failure colour. Screen-reader status semantics and field descriptions are present; no full screen-reader trial is claimed. The message is not stored with the answers.

No server, permissions, consent rules, certificates, connections, original services or real records changed. Existing answers, old evidence and sources were preserved before editing. Current open tabs have not been reloaded and are not evidence that the corrected script is running there.

## Checks

JavaScript syntax passed. Eight focused browser groups passed with two independent sign-ins and fresh synthetic data: both roles while header is above the viewport, unsaved/saving/confirmed save states, incoming update with caret preservation, rejected save and explicit retry, offline retention/reconnect, 390 px mobile layout and status semantics, Done/conditional rerender, repeated workflow answer and managed-record separation/manual failure recovery. The existing collaboration browser suite also passed, including history, conflicts, lost confirmation, real lock expiry, conditional answers and managed return. Final desktop/mobile images inspected: inline text is readable, visible and does not cover controls. No page errors.

Initial check attempts exposed runner errors, not reproduced application failures: edit-lock acquisition was not awaited before scrolling; a repeated-field selector matched multiple inputs. These were corrected, failed-run evidence retained locally, and both final suites passed on fresh independent synthetic meetings. Servers closed in finally blocks. No new two-Mac run, original-service restart, participant, full accessibility or private recovery trial.

## Screenshot identifies a different practice session

Brad separately reported that an answer changed on the other Mac did not appear here, then identified “What does the business do?” and expected “Repair garden equipment on site”. The assistant initially inspected a different Chrome managed-record window. Brad’s supplied private-window screenshot shows a shared response in the older local-only practice meeting, version 8. The initial managed-record explanation does not apply to that screenshot and must not be treated as the cause.

Read-only inspection of the screenshot-matched existing database confirms version 8, business name “The Repair Shop” and activity “Repair equipment”. That response and database are distinct from S153. Read-only S153 history confirms the expected “Repair garden equipment on site” at response version 2, attributed to Brad/admin access; version 3 changes the business name through assigned-link access. An access label is not proof of a person/device. The S153 database fingerprint is unchanged by inspection. Private source paths, response identifiers, raw history and screenshot stay outside Git.

Finding: the screenshot’s current window and S153 are different practice sessions. They are not expected to share edits. This explains the current displayed difference without treating storage as proof of what Brad saw earlier. The exact earlier watched tab is not independently established; no same-response physical failure has been reproduced here. Both original records remain unchanged. No attempt was made to move an answer between them or reuse the stopped TLS session. Native private-window selection was interrupted by user activity; the supplied screenshot and exact response/database match establish the comparison instead.

One next task: Brad reviews the answer-level confirmation and the different-session finding, then decides whether a fresh physical two-Mac walkthrough is needed. If required, hand over exactly one new matching shared response per role, compare the same named question and have Brad confirm the visible value before counting the check as passed. No fresh physical listener/trust run follows automatically. Keep S146 handling/recovery, S148 content and wider release gates separate.

## Paths and saving

Changed application: 02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/web/app.js, web/style.css; focused check: test_save_feedback.cjs. Practical instructions: USER_GUIDE.md and discovery-form.md, shared-response.md, two-computers.md. Internal checks: CHECKS.json and PREFLIGHT.json. Raw runtime/access configuration, originals, browser evidence and images remain under local-evidence and outside Git.

Routine saving: D-SAVE-130-3f82, branch codex/save-feedback-20261014-8c24, base S153 final fdc79160d33af4ed96b84e1938aea3c0491e5865. Exact reviewed scope/exclusions: INCLUSION.json. Actual remote result belongs in SAVE_RECEIPT.md after verification. Three historical navigation files, all private/runtime/key/link/certificate material, screenshots, uncertain binaries/rights, previous reference gaps and mixed backlog remain excluded. Scoped saving is not a complete backup; private recovery remains unresolved.
