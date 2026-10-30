# Clarity Engine | Full mock-form flow test

Internal test outline v0.1, Review. CE-S276-MOCKFLOW-20261025-b9e2. 25 October 2026, Pacific/Auckland.

- **Done:** Brad's requested test and its place after Claude guide completion are recorded.
- **Next:** Finish the existing guide correction/review process, then the assistant prepares and runs the bounded mock-data test.
- **Decision needed:** None for recording this requirement. The existing guide correction-scope decision remains pending.

## Purpose and authority

D-MOCKTEST-276-b9e2 records Brad's request: “When the Claude guide is completed, can you set up a full test where the mock form is completed and you test pushing the data through to the form and populating the areas that get populated?”

Use a fresh mock business response and the actual local form/preparation route. Preserve the existing work and responses. Check both the populated form and every applicable downstream prepared area. A static filled guide alone cannot demonstrate the full flow. This outline is a proposed test method; it is not an accepted master testing standard. Execution is not started.

## Before running

1. Confirm the guide version, resolved corrections and Brad's review outcome. Completion is not inferred from a PDF integrity pass.
2. Find the current form/runtime and supported generation route from the manifest and named local records, without scanning private client folders. Record exact local versions and test-only storage location. Review existing tests and reuse useful fixtures.
3. Inventory every destination that should be populated for this mock scenario. For each, record the source question/answer, permission, transformation, destination, expected value and checking method. Keep required, optional and intentionally excluded outputs distinct.
4. Confirm the route can accept a fresh mock response without touching existing answers. Confirm stop/reopen steps, storage and a way to preserve evidence. If a connection is absent, record that gap. Show any necessary change and check existing authority before extending code, configuration, access or dependencies.
5. Keep real client data, cloud account writes, folder grants, Project creation, sending, scheduling, installation and publication outside this local test. Product save/reopen checks need their own exact authorised account scope. No unattended monitor is requested.

## Complete and follow one representative response

Use a fully answered neutral business case, including explicit “I don't know yet”, declined and not-applicable answers where appropriate. Use distinctive values so wrong field reuse is visible. Include two different people and Projects to expose accidental first-person/first-Project selection. Provide only neutral supporting material that is actually available; preserve missing or unaccepted voice/brand material as a hold.

| Part | Action | Expected result |
| --- | --- | --- |
| Form entry and saving | Complete the mock form through its normal interface, including applicable business, experience, people, accounts, protected information, tasks and permission choices. Save, close and reopen. | Answers, answer states, selected person/Project, revision and permissions survive exactly. No existing response changes. |
| Form population | Pass answers through the actual supported process. Inspect all automatically filled form areas found in the inventory. | Correct values appear in the correct places. No invented answer, silent overwrite or accidental selection. |
| Prepared inputs | Follow the same response into setup summary, workspace/file plan, profile/information rules, first task and applicable Project/settings/material records. | Each value can be traced to permitted answers or an identified accepted asset. A missing required input visibly holds its affected output. |
| Instructions | Check complete account instructions, each selected Project's separate instructions and any additional skill requirements. | Existing text is preserved for a reviewed merge; no cross-Project mixing or treating a proposed skill as installed. Character checks cover the entire final text. |
| Guide and companions | Generate through the actual route; inspect personalised guide sections, copy blocks, named files and companion text. | Correct business/person/platform/Project and exact text agree throughout. No unresolved marker in an otherwise ready personalised output; intentionally held outputs explain the gap. |
| Saved outputs | Open the generated files and recheck saved results after reopen. Inspect normal HTML and PDF output where supported. | Files exist at the stated test location, values persist and visible content matches the response. Copy text, required images/links and page flow remain usable. Record platform coverage separately. |

The prepared-input map I01-I09 is a planning source, not proof these fields or a generator currently exist. Build the final coverage table from the actual current implementation and report unavailable destinations as unimplemented or blocked. Do not inject expected data straight into a destination and call that a passing upstream test.

## Failure and boundary cases

- Required blank, unknown, declined, conflicting or missing material: hold the affected preparation, keep unrelated permitted answers and explain what is missing.
- Permission withdrawn or source answer revised: stale dependent output must not be issued as current. Re-agreement and regeneration must use the correct revision.
- Unselected person/Project and protected answers: do not appear in unrelated outputs or reusable material.
- Limits: test complete account text at 8,000/8,001 and Project text at 5,000/5,001, including spaces/line breaks and the conservative Unicode count already specified. Apply a lower verified provider limit. Unknown provider capacity holds client delivery and is not a reason to claim a failed local data transfer. These ceilings are Brad's requirements, not confirmed vendor capacities.
- Repeat generation and changed answers: no duplicate records or silent replacement of accepted instructions. Only authorised current changes propagate; preserve the original mock evidence.
- Failed save/generation or unavailable destination: show failure, retain source answers and record recovery steps. No false success message or permission bypass.

## Evidence and finish

Keep a test-only input snapshot, source revision/permission record, destination coverage table, expected/actual comparisons, relevant screenshots, generated file fingerprints, failures/retests and saved/reopened results. Protect exact storage routes separately if private. Use PASS, FAIL, BLOCKED or NOT RUN for each destination and case. Record fixes separately and rerun affected checks.

Show Brad a short result: what filled correctly, what failed, what could not be tested and the single next action. This is a data-flow test, not proof that an AI beginner can complete setup independently. Do not claim Windows, participant, accessibility or provider tests that were not performed.

## Checked planning sources

- `09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-25-e4d7-forensic-review/REVIEW_FOR_BRAD.md`
- `09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-25-c8a1-claude-completion/SOURCE_CHANGE_ACTION_MAP.md`
- `09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-25-c2e8-provider-captures/INSTRUCTION_SOURCE_AND_LIMITS.md`
- `00_Governance/NEXT_SESSION.md`: S275 guide correction scope is still pending.
- `00_Governance/CE-130_ROUTINE_SAVING_POLICY.md`: bounded routine saving only.

The sources describe intended preparation and existing holds. They have not been used as evidence that the live connection is implemented.
