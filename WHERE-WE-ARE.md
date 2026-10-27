# Where we are

Updated 27 October 2026, after the step 6 release check.

## What this project is

Clarity Engine helps New Zealand small businesses set up and use AI tools such as ChatGPT and Claude safely. This folder holds the reusable parts of that service: a discovery form the owner fills in, setup guides built from the answers, training material, governance records and the website mock-up.

Client material stays separate from the reusable master files.

## Who does what

- Claude leads the design and builds the judgement work: form, guides, code and wording.
- Codex does simple, repeatable jobs and checks Claude's finished steps.
- Brad approves each finished step.
- Decision: `00_Governance/Reviews/CE-S298-CLEAN-HANDOVER-20261027-dfe8/ROLE_DECISION.md`.

## The six steps to client-ready

1. Clean handover. **Finished 27 October 2026.**
2. Protect saved answers, so the form never loses or overwrites what an owner typed. **Approved 27 October 2026.**
3. Make the form work for an owner filling it in alone. **Approved 27 October 2026.**
4. Make the guides use the approved reply styles and commands. **Accepted 27 October 2026.**
5. Connect the form to the guides, so the chosen reply style is saved. **Approved 27 October 2026.**
6. Release check before anything goes to a client. **Run 27 October 2026: not ready yet, three blockers.**

## What is finished

- Discovery form and two full guides exist, in review.
- Full form and guides review, with findings: `00_Governance/Reviews/CE-REVIEW-FORM-GUIDES-20261027-61dj/`.
- Project brief for Claude: `CLAUDE_HANDOVER.md`.
- Roles recorded; the saving rule now lets Claude save (`00_Governance/CE-130_ROUTINE_SAVING_POLICY.md` v1.1).
- Start files cut from 2.6 MB to about 20 KB. Old entries are moved, unchanged, to `00_Governance/Archive/2026-10-27_S298/`, with hash proof.

## Known problems still open

From the release check, `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`:

- An owner who opens the form gets Brad's admin view, including a link to edit the privacy terms.
- The form only works inside this project folder, with Codex's Python for PDF and picture downloads.
- The form code has no backup.
- Not run: screen reader, beginner read-through, real owner trial.

## Next three steps

1. Save the form code to the private GitHub backup (waiting on Brad's yes).
2. Brad decides where the form runs and how an owner reaches it.
3. Claude fixes the admin view and the folder dependency to match, then reruns the release check.

## Where to start reading

1. This file.
2. `00_Governance/NEXT_SESSION.md`.
3. The prompt for the current step.
