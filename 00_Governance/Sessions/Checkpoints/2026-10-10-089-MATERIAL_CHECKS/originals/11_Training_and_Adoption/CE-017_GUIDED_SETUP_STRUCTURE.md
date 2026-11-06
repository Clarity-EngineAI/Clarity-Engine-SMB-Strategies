# CE-017 | Guided setup structure

**Version:** 0.1  
**Status:** Draft, for future development  
**Purpose:** Give a person a clear, checkable path through a client setup task. This is a design note, not an approved procedure or an installed skill.  
**Location:** `11_Training_and_Adoption/CE-017_GUIDED_SETUP_STRUCTURE.md`  
**Source of truth:** The approved Clarity Engine method and the client's verified systems at the time of use.  
**Idea source:** [AI Hero's `/wizard` skill](https://www.aihero.dev/skills-wizard), reviewed 8 October 2026. The structure below is adapted for Clarity Engine; the skill's Bash script and credential handling are not adopted.  
**Inputs and dependencies:** CE-010 integration controls, CE-014 client handover materials, CE-015 acceptance tests and CE-017 training design. These tasks remain subject to their own approval gates.  
**Approval evidence:** None. Brad Friis must approve any master template before client use.

## Structure to develop

1. **Define the outcome.** Name the setup task, responsible person, system of record, prerequisites and what completion will prove. Identify decisions that need human approval.
2. **Map the stages before starting.** Put actions in dependency order. Show each stage's input, destination, permission needed, expected output and stop condition. Have a human review the stage map.
3. **Guide one focused action at a time.** For each stage use: **Do this → Check this → Expected result**. Link to the verified product screen or current official instructions. Keep the step short enough to follow without losing place.
4. **Pause at consequential actions.** Require explicit human authorisation before sending, spending, changing external client records, expanding access, making commitments or deleting anything irreversibly. Start with minimum access and read-only checks where possible.
5. **Record progress safely.** Capture stage status, date, owner, evidence and any blocker. Record where a secret is stored, never the secret itself. Make it clear how to resume or recover from a failed step.
6. **Close with a handover.** List completed, skipped and blocked stages; outstanding human actions; access granted; verification results; rollback or revocation steps; and the owner of each follow-up.

## Development path

- **CE-010:** Test the structure on one bounded integration procedure, including permission and revocation checks.
- **CE-014:** Place the approved step format and evidence fields in the Setup Workbook or Configuration Pack where they belong.
- **CE-015:** Verify that following the guide produces the expected result and that stop gates work.
- **CE-017:** Turn the tested procedure into a client-facing quick guide and training exercise.

Do not assume the AI Hero skill, an executable wizard or a universal client setup sequence has been approved. Confirm current product behaviour and each client's systems before writing operational steps.
