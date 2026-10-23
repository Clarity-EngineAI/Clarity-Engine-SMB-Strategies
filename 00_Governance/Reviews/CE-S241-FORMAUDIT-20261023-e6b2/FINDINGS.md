# Clarity Engine | Whole-form findings

CE-FORMAUDIT-241 v0.1. Status Review. 23 October 2026, Pacific/Auckland. Diagnosis and proposals only. No application source or accepted wording changed.

P1: protect answers or permission boundaries first. P2: important correctness, usability or accessibility. P3: later convenience. Reproduced evidence is distinguished from design judgement.

| ID | Priority | Finding | Evidence level |
| --- | --- | --- | --- |
| F01 | P1 | [New typing can be lost when a save finishes](#f01) | Confirmed fault, production-handler simulation |
| F02 | P1 | [Unknown information limits still permit managed reports and diagrams](#f02) | Confirmed HTTP fault |
| F03 | P1 | [A hidden follow-up answer can be copied into an assigned view](#f03) | Confirmed HTTP fault |
| F04 | P2 | [Assigned workflow exports omit people used only in a handover](#f04) | Confirmed HTTP/export fault |
| F05 | P2 | [Answer provided can still be saved beside a blank answer](#f05) | Confirmed schema/API fault; visible control permits it |
| F06 | P2 | [Unsaved handling-detail edits disappear without a warning](#f06) | Confirmed browser fault |
| F07 | P2 | [Phone layouts hide the main saved-status message](#f07) | Confirmed rendered behaviour; usability finding |
| F08 | P2 | [Selecting a business checkbox loses keyboard focus](#f08) | Confirmed browser fault |
| F09 | P2 | [Follow-up questions are one long list and reuse differs by role](#f09) | Confirmed structure and source behaviour; improvement proposal |
| F10 | P2 | [A changed linked destination can block saving with no field location](#f10) | Confirmed API rejection and source cause |
| F11 | P2 | [Long-answer limits reject the whole save without identifying the answer](#f11) | Confirmed API fault in error usability |
| F12 | P2 | [Resting input borders have weak contrast](#f12) | Confirmed rendered colours; accessibility issue |
| F13 | P2 | [Export opening pages do not explain the connected work](#f13) | Confirmed sample presentation; improvement proposal |
| F14 | P3 | [Repeated records can be added but not retired through the form](#f14) | Confirmed UI/source limitation; proposal |

<a id="f01"></a>
## F01 | P1 | New typing can be lost when a save finishes

**Evidence level:** Confirmed fault, production-handler simulation.
**Location and role:** Managed form and ordinary assigned responses; web/app.js save() at line 380. Shared field saves have a separate implementation.

**Expected:** A successful save must preserve any edits made after its request began and keep them visibly unsaved.

**Observed and minimal reproduction:** Start a save of “Before save”; edit the same in-memory answer to “Typed while saving”; resolve the original save response. The displayed answer becomes “Before save” and dirty becomes false. The newer text is absent from the request and lost on screen.

**Evidence:** SAVE_RACE.json; tests/save_race.cjs; production save handler. Browser delay was not simulated.

**Likely cause:** save() replaces the entire mutable record with the response and clears dirty without comparing an edit generation. Only the save button is disabled while waiting; inputs remain editable.

**Smallest proposed correction:** Track a request snapshot and edit generation. Accept the new revision while retaining later local edits, or briefly lock all relevant editing controls with a clear message. Prefer retaining edits. Do not silently merge conflicting server changes.

**Acceptance checks:** Delay completion in a neutral test, type and clear in the same and different fields and repeated rows, and navigate during save. Earlier response must never erase later edits; a second save persists them. Test failure, conflict, repeated submission and instruction invalidation.

**Benefit and trade-off:** Prevents further answer loss. An edit-generation approach adds a small amount of save-state logic; disabling editing is simpler but interrupts typing.

<a id="f02"></a>
## F02 | P1 | Unknown information limits still permit managed reports and diagrams

**Evidence level:** Confirmed HTTP fault.
**Location and role:** Managed report/diagram routes; model.py permitted() and server.py App.permitted()/check_sharing().

**Expected:** Unknown, declined, deferred or conflicting information limits should hold use until clarified, consistently with instruction and recipient-download gates.

**Observed and minimal reproduction:** Save consent.restrictions with an empty value and state unknown, declined, deferred or conflict. Both /api/report and /api/diagram?format=text return 200 for every state. Instruction preparation already holds these states.

**Evidence:** AUDIT_CHECKS.json entries managed-limits-*; test_download_permissions.py and instruction tests establish the existing stricter gate.

**Likely cause:** The general permitted path checks restriction text but not its state. check_sharing also tests only retained text, so this is a common gate gap. The active states remain faithfully stored.

**Smallest proposed correction:** Use one current restriction-state check before extraction/preparation/sharing. Preserve explicit unanswered/blank behaviour already accepted; hold unknown/declined/deferred/conflict and nonblank limits. Keep private recovery/history available.

**Acceptance checks:** Run the four ambiguous states with blank and retained text through report, all diagram/report formats, assignments/shared context and instructions. Reject before extraction; preserve answers/history. Explicit permitted blank and agreed None cases still work.

**Benefit and trade-off:** Closes an inconsistent permission gate. More outputs will intentionally wait for clarification; no new access or blanket consent is needed.

<a id="f03"></a>
## F03 | P1 | A hidden follow-up answer can be copied into an assigned view

**Evidence level:** Confirmed HTTP fault.
**Location and role:** Assigned context creation, server.py /api/assign; also the shared-context display in web/app.js.

**Expected:** Answers hidden because their parent no longer applies must remain in private history without silently becoming current shared context.

**Observed and minimal reproduction:** Set ai.personal=No and retain ai.tried=INACTIVE-DETAIL-S241. The permitted record excludes ai.tried. Create a staff assignment with ai.tried explicitly selected as shared context. Its response contains that retained inactive value.

**Evidence:** AUDIT_CHECKS.json inactive-shared-context; model.py permitted conditional filtering; server.py shared-field construction.

**Likely cause:** The endpoint checks a permitted record but copies selected values from the unfiltered master. Context display also omits the answer state. Selection of a field does not warn that the value is inactive.

**Smallest proposed correction:** Build assigned context from the same permitted current view used for outputs. Reject or clearly omit inactive selected fields; never fall back to raw saved values. Preserve the original answer in history. Do not retroactively erase old recipient copies.

**Acceptance checks:** Test each parent condition, hidden/unknown/declined sources and all-business expansion; assign with and without the parent. Active permitted values retain exact wording/state and source revision. Inactive values never appear in new assignments or refreshed context.

**Benefit and trade-off:** Avoids sharing stale information while keeping history. Some old field selections will require a clear explanation or reselection.

<a id="f04"></a>
## F04 | P2 | Assigned workflow exports omit people used only in a handover

**Evidence level:** Confirmed HTTP/export fault.
**Location and role:** server.py filtered_diagram(); assigned-owner diagram and matching written output.

**Expected:** A permitted workflow must retain every person needed to explain its contributions, continuations and handovers.

**Observed and minimal reproduction:** Add a person used only as the recipient and continuation of an assigned workflow task. Permit that workflow download. The filtered people list omits them; exported text contains the reference handover-only and omits the recorded name Dispatch reviewer only.

**Evidence:** AUDIT_CHECKS.json assigned-handover-output; local-evidence/assigned-workflow.txt.

**Likely cause:** filtered_diagram gathers contribution person IDs only. workflow_subset already gathers continues and handover recipients, so the two selection paths disagree.

**Smallest proposed correction:** Reuse a single dependency collector for both assigned workflow views and exports; include only referenced people/tools/materials, without unrelated accounts or workflows.

**Acceptance checks:** Handover-only, continuation-only, contribution-only and unused-person markers across text/SVG/PDF/PNG; assigned summary names match the source and unrelated markers remain absent.

**Benefit and trade-off:** Restores readable responsibilities. A shared dependency collector must be maintained when linked fields change.

<a id="f05"></a>
## F05 | P2 | Answer provided can still be saved beside a blank answer

**Evidence level:** Confirmed schema/API fault; visible control permits it.
**Location and role:** All ordinary questions; model.py validate and the Answer status selector.

**Expected:** A blank value must not misleadingly claim an answer was supplied. Special states should remain available with explanations.

**Observed and minimal reproduction:** Clear a question, then select Answer provided. The handler preserves blank text and validate saves state=answered/value="" unchanged. API probe confirms persistence.

**Evidence:** AUDIT_CHECKS.json answered-blank; question() status callback. S239 fixes typing and clearing but deliberately does not normalise a later manual status choice.

**Likely cause:** Status and value are independently accepted, without a consistency rule for answered blanks.

**Smallest proposed correction:** Show a near-question explanation and require text/selection before Answer provided. Preserve earlier inconsistent records for explicit review, without guessing missing text or rewriting history.

**Acceptance checks:** Blank and whitespace text, empty selections, all statuses and old inconsistent records. Non-answer states retain explanations and are not coerced into answered.

**Benefit and trade-off:** Makes completion more truthful. Historical inconsistent records need a visible review step rather than silent repair.

<a id="f06"></a>
## F06 | P2 | Unsaved handling-detail edits disappear without a warning

**Evidence level:** Confirmed browser fault.
**Location and role:** Before we begin > Clarity Engine: edit handling details. Assigned-view creation uses the same temporary-draft pattern, but its loss was source-inspected rather than separately reproduced.

**Expected:** A typed administrative draft should either survive section navigation or warn before being discarded. Saved feedback must not suggest that draft was saved.

**Observed and minimal reproduction:** Open handling details, replace Purpose, then visit Your business and return. Purpose returns to the stored value. Header remains Saved version 4 throughout. No warning appears.

**Evidence:** local-evidence/browser-probes.json termsDraft; renderAgreement copy object; renderAccess local variables.

**Likely cause:** The terms editor writes into a render-local copy without markDirty or a separate draft state. Rendering creates a fresh copy.

**Smallest proposed correction:** Keep a separate terms/assignment draft with its own saved/unsaved message and guarded navigation. Save proposed terms remains separate from saving discovery answers and from acceptance.

**Acceptance checks:** Edit each administrative input; navigate, change route, open a policy and retry a failed terms save. Draft survives or explicit discard is required. Proposed terms never inherit acceptance.

**Benefit and trade-off:** Prevents retyping and false reassurance. Separate drafts add state; do not conflate them with accepted terms.

<a id="f07"></a>
## F07 | P2 | Phone layouts hide the main saved-status message

**Evidence level:** Confirmed rendered behaviour; usability finding.
**Location and role:** Managed and ordinary assigned views, style.css max-width:800px rules. Shared view explicitly overrides this.

**Expected:** People should be able to see whether work is saved, saving or failed at phone width.

**Observed and minimal reproduction:** Inspect 390×844 and 320×740. #save-state has display:none, including after successful save. Local per-question notes can still appear after an edit; they do not replace a persistent status for the whole record.

**Evidence:** local-evidence/browser-probes.json small; business-mobile.png; mobile-320.png.

**Likely cause:** Earlier responsive rules hide .save-area span. The shared-response stylesheet restores it only for collaboration.

**Smallest proposed correction:** Keep a compact visible status for every role, with existing polite live announcements. Preserve room for the title and Save answers.

**Acceptance checks:** 320, 390, compact and desktop; saved/saving/failed/offline/conflict and administrative drafts, without horizontal overflow.

**Benefit and trade-off:** Clearer saving feedback. The phone header needs a little more vertical space.

<a id="f08"></a>
## F08 | P2 | Selecting a business checkbox loses keyboard focus

**Evidence level:** Confirmed browser fault.
**Location and role:** question() multi-select handler and render() focus restoration.

**Expected:** Selecting a checkbox must keep keyboard focus on that checkbox or its predictable successor.

**Observed and minimal reproduction:** Check The whole business. The control triggers render; document.activeElement becomes BODY with no ID. Repeated-object checkboxes use focus keys, ordinary question checkboxes do not.

**Evidence:** local-evidence/browser-probes.json focus; question()/multi()/render() source.

**Likely cause:** The replaced checkbox has neither a stable ID nor a data-focus-key for render to restore.

**Smallest proposed correction:** Give ordinary checkbox choices stable per-question/per-value focus keys and restore focus after conditional rendering. Keep the all/unknown exclusivity behaviour.

**Acceptance checks:** Operate all checkbox groups by keyboard, including show/hide branches and unknown/whole-business choices. Tab continues logically; selections and text remain intact.

**Benefit and trade-off:** Makes keyboard use reliable. Maintain stable keys when options change; do not use array position as the only identity.

<a id="f09"></a>
## F09 | P2 | Follow-up questions are one long list and reuse differs by role

**Evidence level:** Confirmed structure and source behaviour; improvement proposal.
**Location and role:** Full questionnaire; model.py add_full_questions and web/app.js question().

**Expected:** Relevant follow-up should be easy to find and existing answers reused with clear provenance in each permitted role.

**Observed and minimal reproduction:** Open More detail when useful: 151 fields form a 36,552 px content region at 1280×720. The source questionnaire groups are flattened. Nine reuse_of aliases apply only when admin() is true, so ordinary assigned owners edit separate legacy fields.

**Evidence:** FIELD_INVENTORY.json; local-evidence/managed-sections.json; owner-sections.json; full-questionnaire-desktop.png; explicit admin-only alias branch.

**Likely cause:** Historical questions are retained as one followup section. Reuse is a UI-only managed-role substitution, not a shared semantic mapping.

**Smallest proposed correction:** Offer relevant topic groups with counts and a linked read-only reused answer. Propose explicit per-role canonical mapping only after checking meaning and assignment scope. Preserve differing legacy answers as conflicts, with no automatic migration.

**Acceptance checks:** Managed/owner/staff permitted paths; all nine aliases; different old/new answers; restricted or unassigned sources; all/essential routes; topic progress.

**Benefit and trade-off:** Reduces searching and double entry. Mapping and relevance rules add maintenance and need review; do not hide unanswered essential discovery.

<a id="f10"></a>
## F10 | P2 | A changed linked destination can block saving with no field location

**Evidence level:** Confirmed API rejection and source cause.
**Location and role:** Workflow connections and improvement workflow/task selections; model.py ref validation.

**Expected:** Changing a parent choice should identify an incompatible child choice beside that control before blocking the full save.

**Observed and minimal reproduction:** Select workflow-partial but leave a task from workflow-main. Save returns “A linked item is missing. Keep its record or correct the link.” It does not name the workflow, connection or question. Source preserves a recorded option even if absent from the new list.

**Evidence:** AUDIT_CHECKS.json stale-destination; renderWorkflows destination selector; select() recorded-value fallback.

**Likely cause:** The UI keeps the old task after the workflow changes. The server correctly rejects the broken reference, but errors are unlocated.

**Smallest proposed correction:** Keep old selections visibly for review; mark the specific invalid child and request a new one. Return structured field locations with server validation. Do not silently delete links.

**Acceptance checks:** Change destination workflow and improvement workflow with a selected child. Preserve all other draft answers; focus the invalid field and explain the correction.

**Benefit and trade-off:** Faster safe recovery from a failed save. Returning field paths requires a small validation-message extension.

<a id="f11"></a>
## F11 | P2 | Long-answer limits reject the whole save without identifying the answer

**Evidence level:** Confirmed API fault in error usability.
**Location and role:** Ordinary text questions and model.py text().

**Expected:** A person should know which answer is too long before losing confidence in saving the record.

**Observed and minimal reproduction:** Submit 12,001 characters in business.base. The request is rejected with a general 12,000-character message, without the question location. Ordinary inputs have no matching maximum-length or count guidance.

**Evidence:** AUDIT_CHECKS.json oversize; textInput()/question(); model.py text.

**Likely cause:** Shared validator raises a generic message and the ordinary form gives no boundary feedback.

**Smallest proposed correction:** Add a visible count/limit only when useful and return the precise question path. Preserve and allow copying the full draft; never truncate silently.

**Acceptance checks:** 11,999/12,000/12,001 characters, multiline/macrons, repeated entries, no silent truncation and no unrelated data loss.

**Benefit and trade-off:** Makes correction straightforward. Client and server limits must stay aligned.

<a id="f12"></a>
## F12 | P2 | Resting input borders have weak contrast

**Evidence level:** Confirmed rendered colours; accessibility issue.
**Location and role:** Ordinary input border and white field background, style.css.

**Expected:** The boundary needed to identify an empty text input should meet the 3:1 non-text contrast guidance.

**Observed and minimal reproduction:** Rendered border rgb(170,168,158) against white is about 2.39:1. Input and white form background do not otherwise distinguish the empty field. Labels in the inspected business section are correctly linked.

**Evidence:** local-evidence/accessibility-colours.json; accessibility calculation in BACKGROUND.md; W3C source linked there.

**Likely cause:** The restrained border colour is too light. Focus styling does not fix the resting empty-input boundary.

**Smallest proposed correction:** Darken the shared border token within the existing visual style and check all states. No brand redesign is proposed.

**Acceptance checks:** Empty/enabled/invalid/focus inputs and selects on each actual background; text contrast; keyboard focus. Disabled controls assessed separately.

**Benefit and trade-off:** Makes fields easier to see. Slightly stronger borders trade some visual softness for clarity.

<a id="f13"></a>
## F13 | P2 | Export opening pages do not explain the connected work

**Evidence level:** Confirmed sample presentation; improvement proposal.
**Location and role:** Generated PDF/SVG/PNG workflow bundle and report.

**Expected:** A reader should quickly see what the workflow is for, how recorded paths connect and where decisions or gaps matter.

**Observed and minimal reproduction:** The neutral 13-task main workflow produces 26 PDF pages; the report has 39 pages for two workflows. Page 1 is a grid of seven task boxes without connections; page 2 shows two subtasks with large blank space. Full matching text remains available. This is an effort/readability issue, not evidence of clipped or lost text.

**Evidence:** local-evidence/pdf-checks.json; rendered report-page-01/02.png and workflow-page-01/02.png; export-panel.png; report.pdf.

**Likely cause:** Outputs prioritise separate reference panels and complete text over a concise connected overview. No fixed page-count standard is assumed.

**Smallest proposed correction:** Later prepare one representative content-led overview with traceable connections, nearby uncertainty and full permitted background. Retain existing exports until exact review/acceptance; no wholesale output rebuild in the first group.

**Acceptance checks:** One complete and one incomplete workflow; all formats; source-to-arrow/summary traceability; human checks; readability and intended-reader trial when available.

**Benefit and trade-off:** Reduces effort to understand the work. A good overview needs careful source mapping and a separate review.

<a id="f14"></a>
## F14 | P3 | Repeated records can be added but not retired through the form

**Evidence level:** Confirmed UI/source limitation; proposal.
**Location and role:** People, tools, accounts, materials, workflows, tasks, connections, contributions, links, handovers and improvements.

**Expected:** Mistaken or obsolete entries need a reversible, understandable correction route.

**Observed and minimal reproduction:** collection() exposes Add and editing only. No remove/archive control appears in inspected managed sections. Blank test additions become saved entries and can add gaps. Removal was not attempted through an unavailable control.

**Evidence:** web/app.js collection(); local-evidence/managed-sections.json; repeated-entry-screen.png; repeated-roundtrip.json.

**Likely cause:** There is no implemented retirement workflow or dependency explanation. Direct database deletion is outside scope.

**Smallest proposed correction:** Later propose reversible archive/undo with a dependency check and earlier-version retention. Do not add irreversible deletion or silently remove referenced records.

**Acceptance checks:** Unused and referenced entries, undo, exports, assignments, instruction sources, history and restore.

**Benefit and trade-off:** Makes correction possible. Archive semantics and downstream references require a separately bounded design.

## Residual questions, not reproduced faults

- The browser close/refresh warning needs a permitted native-dialog test. Its handler exists; survival after a crash is not established for ordinary managed drafts.
- Slow-network effects in the live browser, disk-full recovery and large-record limits remain untested. The save race is independently confirmed in the production-handler simulation.
- A blanket field-by-field autofill would risk overwriting edits or treating ownership as authority. The reuse proposal keeps confirmation, provenance and invalidation separate.
- No screen-reader, physical-phone, participant, private recovery or live-account certification is claimed.

No new framework, dependency, installation, skill, agent or schedule is recommended.
