# Role decision: Claude leads, Codex checks

Decision ID: D-ROLES-298-dfe8
Date: 27 October 2026
Status: APPROVED by Brad Friis in chat.

## What Brad said

- 27 October 2026, after the form and guides review: "I really need to polish this whole project now and get it A plus standard, ready to go out to clients ... I want to use Codex for simple tasks and for reviewing." He answered the proposed strategy with "confirmed".
- 27 October 2026, at the start of step 1: "i dont need you to show me every record before you proceed, this will just slow everything down. you are more than capable of executing this correctly. go ahead with step one."

## What changes

1. Claude is lead architect and main builder for judgement work: the form, guides, code and wording.
2. Codex does simple, repeatable jobs and independently checks Claude's finished steps.
3. Brad approves each finished step and every master standard.
4. Claude is the default saver and shared-record writer. Codex saves or writes shared records only when Brad hands it a step.
5. Claude no longer shows Brad each shared-record write before making it. This replaces the per-write review in `00_Governance/Reviews/CE-REVIEW-CLAUDE-FULL-P2-20261027-d8da/SHARED_RECORD_AUTHORITY.md`. That file is preserved.
6. Still one writer at a time. Nobody writes while the other holds `.git/clarity-engine-save.lock` or has unsaved changes in the same file.
7. Save branches are named for the active saver: `claude/` or `codex/`. Direct saving to `main` stays held.

## What does not change

- Every earlier approval, original and history stays valid within its scope.
- Sending, spending, publication, merges, deletion, settings changes and client changes still need their own authority.
- Brad's acceptance of a finished step is separate from permission to build the next one.

## Files changed by this decision

- `AGENTS.md`: new ROLES section; saving line now allows `claude/` branches.
- `00_Governance/CE-130_ROUTINE_SAVING_POLICY.md`: v1.1, saver role and branch rule.

## The six steps to client-ready

1. Clean handover (this session).
2. Protect saved answers (S296 F06, F01).
3. Form fit for a solo owner.
4. Guides use the approved styles and commands, then Brad accepts them.
5. Connect the form to the guides.
6. Release check.

Evidence for the plan: `00_Governance/Reviews/CE-REVIEW-FORM-GUIDES-20261027-61dj/FINDINGS_FOR_CODEX.md`.
