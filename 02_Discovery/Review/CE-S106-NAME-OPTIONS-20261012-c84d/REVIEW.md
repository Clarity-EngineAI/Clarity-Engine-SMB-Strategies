# Discovery name-field corrections

CE-S106-NAME-OPTIONS-20261012-c84d | Version 1.0 | Review | 12 October 2026, Pacific/Auckland.

This is a separate correction set for Brad's review. It uses the latest isolated CE-S104 form candidates and preserves their originals. It does not replace the main thread's files or approve master adoption.

- [Standard client discovery](Forms/Standard/START_HERE.html).
- [BOOST discovery](Forms/BOOST/Owner_Discovery.html).
- [Staff discovery](Forms/Staff/START_HERE.html), with the same self-identification correction.

Removed the automatic “I don't know yet” shortcut from the person completing the standard form, their own role, BOOST's business name, their name and role, the person giving permission and the reviewer name. A workflow title is a label the person chooses, so that shortcut is removed there too. The standard business-name and correction-reviewer fields already had no shortcut.

The staff form also loses the unknown and “Not applicable” shortcuts for their own role and the named person agreeing to the review. The full discovery form was checked and has no matching identity field to change.

Uncertainty remains available for genuine gaps, including another person's authority, account ownership, permissions, support contacts, technical details, costs and training needs. No permission choice is changed.

No answer ID, saved-data shape or earlier answer is removed. An earlier “I don't know yet” answer still opens unchanged and can be edited. A saved file contains the corrected controls as well as the answers. Saving still downloads a new HTML file: reopen the newest file to continue.

## Checks

Google Chrome 155.0.8059.39 passed the focused checks. Earlier standard and BOOST downloads imported without losing answers. Corrected names and Māori text survived download, a fresh browser process and reopening. BOOST's new workflow title and reviewer name also survived. Genuine unknown options remained available. No page errors or external requests were observed.

All three revised forms fitted at 1280, 390 and 320 px. Selected phone, desktop and field-detail screenshots were visually inspected. BOOST's reviewer field tabs directly to corrections. The source-generator candidate passed a syntax check.

These are focused checks for this correction, not a rerun of the full CE-S104 questionnaire regression. Safari, Firefox, physical devices and a participant trial remain unverified. No styling, font, document or PDF change was made here.

## Integration and evidence

Shared forms, builders, previous review outputs and design standards remain unchanged. [Builder corrections](Source/BUILDER_CORRECTIONS.patch) record the narrow source changes for later coordinator integration. Do not run the saved generator candidate against the shared workspace; its source dependencies were not duplicated here. Recheck current files before applying any patch.

Background: [scope](Background/SCOPE.json), [question audit](Background/QUESTION_AUDIT.json), [starting fingerprints](Background/STARTING_FINGERPRINTS.json), [test results](Checks/RESULTS.json), [final verification](Background/FINAL_VERIFICATION.json). The first test attempt used an incorrect permission-control selector; it changed no form and is retained in Checks/ATTEMPT_01.json. The corrected run passed.

Next task: Brad reviews these corrected forms. All assets remain Review.

Recommended next-session model: gpt-6.1-sol.
Reasoning level: low.
Reason: Review a small wording and control correction before any shared integration.
