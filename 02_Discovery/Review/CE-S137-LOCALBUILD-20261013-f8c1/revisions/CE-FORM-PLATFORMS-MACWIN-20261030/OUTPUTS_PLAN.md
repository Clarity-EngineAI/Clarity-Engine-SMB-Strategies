# One-button outputs from a finished form: plan

CE-FORM-PLATFORMS-MACWIN. 30 October 2026, Pacific/Auckland. Status: APPROVED as a plan (Brad, 3 November 2026, D-OUTPUTSPLAN-20261103). A plan only. Nothing here is built, and approving it does not approve building.

## In plain words

When a client's form is finished, one button makes four documents for that client. Each document is one template. The template is filled from the client's answers and the one platform card that matches their AI service and plan. There is no separate guide for each service on each computer.

## How every output works

- A finished form comes first (added 10 November 2026, D-SETUPPLAN-FORMFIRST-20261110). Every output refuses to build until the owner's part has no open questions and Brad's review (Summary questions and at least one workflow) is done, and lists what is open. See `02_Discovery/Review/CE-SETUPPLAN-PURPOSE-20261110/CHANGE_PLAN.md` in the main copy.

- It reads one client folder (named by a client code like CE-DEMO-01) and the one matching card. This is the same join the setup pack uses now (`pack.py`).
- It keeps the pack's safety rules: refuse if the card does not match, refuse if another client's name appears, save nothing on a refusal.
- A feature marked Not on this plan never gets steps. Not checked prints "Check before setting up".
- Mac or Windows steps print only for the computers the client picked. If nobody knows yet, both print.
- Every page carries the client code, card name, version and checked date.
- A document is a proposal. It does not give permission to change an account or start work.

## 1. Setup plan

What it holds: the account profile, then each setup item in a safe order. Protection first (training on chats, sharing, memory), then account instructions, projects, files, and last the desktop and phone apps. Each item says available, not on this plan, or check first, and who must agree. A change record at the end.

Fed by: `platform.*` answers, `protection.*` answers, `consent.*` answers, `people.outside`; card features, plans and computers.

Checks: the current pack tests still pass; protection items always come before files; the setup plan is made only from a finished form and holds no unanswered questions (changed 10 November 2026 under D-SETUPPLAN-FORMFIRST-20261110; the earlier wording listed blanks as "still to find out").

Note: this is the current setup pack with a fixed order and the protection answers added. It replaces the pack rather than sitting beside it.

## 2. Training plan

What it holds: short lessons in order. Each one is Do this, Check this, Expected result. Each uses one feature on the client's own plan and computer. Where the owner starts depends on their AI experience. Lessons use the reply style they chose. Features still Not checked become "after we check your plan".

Fed by: `ai.personal`, `ai.tried`, `ai.help`, `reply.style`, `platform.devices`; card features and computers. (`staff.support` removed 14 November 2026: no such field, and version 1 is owner only. D-TRAININGPLAN-PATH-20261114.)

Checks: no lesson uses a feature that is not Available on the plan; every lesson has all three parts; no dates, prices or promises are invented; a beginner read-through, recorded as a read-through and not a trial.

Gate: the project rules need the brand guide, teaching requirements and an accepted task and voice before polished training material. This output can be planned and tested, but not used with a client until those are in place.

## 3. Workflow sequences

What it holds: for each workflow the client recorded, the steps in order, who does each one, the tool, the checks and the handovers. Steps where AI could help are marked Proposed, with the card feature that would do it (only if Available on the plan). The diagram the form already makes goes with it.

Fed by: `workflows` (tasks, contributions, handovers, checks, approval), `improvements`, `frustrations.*`, `work.*`; card features.

Checks: the current report tests in `outputs.py` still pass; every AI suggestion stays Proposed; every gap is printed, never filled in.

Note: `outputs.py` already makes the diagrams, gaps and recommended plan. This output reuses it and adds the plain step list and the card link.

## 4. Focus areas for each person

What it holds: one short page per person. Their role, the work they do, what frustrates them, where they start, two or three things to focus on, and their first lesson from the training plan.

Fed by: `people` (name, role), `staff.*` answers, workflow contributions for that person, that person's staff skills check answers; card features.

Changed 2 November 2026 under D-STAFFCHECK-20261102: each person's level comes from the staff skills check, not a single comfort question. See the [staff check strategy](../CE-FORM-STAFFCHECK-20261102/STAFF_CHECK_STRATEGY.md). Its group rule also adds a group training list to output 2, and its setup problems feed output 1.

Settled by that decision:

- No single "How comfortable are you using AI?" question. The check replaces it.
- Privacy: the person sees their own levels and plan; the owner sees focus topics and setup problems, never answers or levels; nobody is compared or ranked.

Still open: each person needs their own private way into the skills check. The form already gives each person on the `people` list a personal link (`collaboration.py`, line 101). We have not yet tested whether the check can use that same link. If it cannot, we make a new personal link for the check.

Checks:

- No level is ever guessed. If a person answers "I don't know yet", their page says "start at the beginning".
- Each page names one person only, so no one reads another person's page by mistake.
- The privacy rule is tested: a test checks the owner's copy shows focus topics and setup problems but never a person's answers or levels.

## The button, and Brad's control (added 2 November 2026 at Brad's request)

The button comes last. Nothing it makes leaves Brad's Mac until Brad says so.

1. The button runs the four outputs one after another. It saves them on Brad's Mac, in that client's folder. It lists any it held back and why.
2. Brad reads each piece and can correct it. Nothing is final until he approves it.
3. Approving a piece prepares an email draft for each person it concerns: a set email body (the same wording each time), with that person's name and details put in, and their own card attached. Only the owner's pages go to the owner.
4. The drafts wait in Brad's drafts folder. Brad sends each one himself. The button never sends.

Each output must work on its own first. Not yet decided: which email program holds the drafts (Gmail drafts or Apple Mail). That is checked when the button is planned.

## Recommended build order

1. Setup plan: the smallest step, as it extends the pack that already works.
2. Training plan: needs the teaching requirements first, and the teaching gate before client use.
3. Workflow sequences: reuses `outputs.py`.

Steps 2 and 3 swapped on 14 November 2026 so the build follows the service order (assess, make safe, train, then workflows). D-TRAININGPLAN-PATH-20261114.
4. Focus areas: needs the staff skills check built first.
5. The button.

Each step is its own session, with tests, then Brad's review.

## Approval record

Brad approved this plan on 3 November 2026 (D-OUTPUTSPLAN-20261103), with the build order as written and the review-and-release rule for the button. Scope: the plan only. It does not approve building any output, the staff check, sending, hosting or client use. Next: setup plan build (output 1), its own session.
