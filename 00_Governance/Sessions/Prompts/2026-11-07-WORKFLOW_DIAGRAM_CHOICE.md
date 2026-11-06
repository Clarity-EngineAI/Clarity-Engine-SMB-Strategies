Workflow diagram choice (B2): resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

Written 7 November 2026, 12:30 PM NZDT. Manifest top entry. Task CE-WORKFLOWMAP-20261107-c3a7, status Review.

Recommended next-session model: Claude Opus 5.5.
Reasoning level: high.
Reason: turning the chosen option into the form's real output touches form code (`outputs.py`), the record format and every past record.

Objective: Brad picks one of three workflow diagram options (or a mix). Then plan how the business assessment form draws that diagram from its own record.
Sources: `09_Document_Templates/Review/CE-WORKFLOWMAP-20261107-c3a7/options/` (three HTML options, `record_builder.json`, `ai_fit_builder.json`, `build_options.py`, `shots/`); BACKGROUND.md section 7a; form `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/outputs.py` and `model.py`; skill `/Users/admin/.agents/skills/diagram-design/` with project marker `.diagram-design` (profile `clarity-engine`).
Approvals: Brad's chat answers of 7 November 2026 (map made at the assessment; "Not rated yet" shown; website chips kept); profile and marker approved. B2 not approved as a master standard.
Questions: (1) which option; (2) should the form gain an AI-fit rating field, or stay in a companion file; (3) is the stage grouping (form parent tasks) how owners should see their work.
Constraints: changing `outputs.py`, the record format or the form needs Brad's explicit go-ahead for that scope. No website change, no client data, no prices. Licensed fonts are not committed.
Output: the choice recorded in BACKGROUND.md; if authorised, a plan for the form output (fields, empty and partial records, longer workflows over 9 steps) before any code.
Checks: diagrams still pass `self_check.py`; the form record still passes `model.validate`; a record with gaps and one with more than 9 steps both draw sensibly.
Next action: Brad's choice. Approval gate: Brad approves the chosen diagram and B2 as a master standard; that does not authorise form changes or client use.
