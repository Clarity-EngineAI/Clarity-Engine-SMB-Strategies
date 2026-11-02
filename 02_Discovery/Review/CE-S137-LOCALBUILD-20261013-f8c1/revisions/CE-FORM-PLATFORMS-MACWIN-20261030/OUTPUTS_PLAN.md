# One-button outputs from a finished form: plan

CE-FORM-PLATFORMS-MACWIN. 30 October 2026, Pacific/Auckland. Status: REVIEW. A plan only. Nothing here is built, and approving it does not approve building.

## In plain words

When a client's form is finished, one button makes four documents for that client. Each document is one template. The template is filled from the client's answers and the one platform card that matches their AI service and plan. There is no separate guide for each service on each computer.

## How every output works

- It reads one client folder (named by a client code like CE-DEMO-01) and the one matching card. This is the same join the setup pack uses now (`pack.py`).
- It keeps the pack's safety rules: refuse if the card does not match, refuse if another client's name appears, save nothing on a refusal.
- A feature marked Not on this plan never gets steps. Not checked prints "Check before setting up".
- Mac or Windows steps print only for the computers the client picked. If nobody knows yet, both print.
- Every page carries the client code, card name, version and checked date.
- A document is a proposal. It does not give permission to change an account or start work.

## 1. Setup plan

What it holds: the account profile, then each setup item in a safe order. Protection first (training on chats, sharing, memory), then account instructions, projects, files, and last the desktop and phone apps. Each item says available, not on this plan, or check first, and who must agree. A change record at the end.

Fed by: `platform.*` answers, `protection.*` answers, `consent.*` answers, `people.outside`; card features, plans and computers.

Checks: the current pack tests still pass; protection items always come before files; every protection gap the client left blank is listed as "still to find out".

Note: this is the current setup pack with a fixed order and the protection answers added. It replaces the pack rather than sitting beside it.

## 2. Training plan

What it holds: short lessons in order. Each one is Do this, Check this, Expected result. Each uses one feature on the client's own plan and computer. Where the owner starts depends on their AI experience. Lessons use the reply style they chose. Features still Not checked become "after we check your plan".

Fed by: `ai.personal`, `ai.tried`, `ai.help`, `reply.style`, `platform.devices`, `staff.support`; card features and computers.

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

Still open: whether the check can reuse the form's assigned link for each person on the `people` list (found in `collaboration.py`, not tested).

Checks: no level is ever guessed; I don't know yet prints "start at the beginning"; a page names one person only; the privacy rule holds in a test.

## The button

The one button comes last. It runs the four outputs one after another, saves them in the client's folder, and lists any it held back and why. Each output must work on its own first.

## Recommended build order

1. Setup plan: the smallest step, as it extends the pack that already works.
2. Workflow sequences: reuses `outputs.py`.
3. Training plan: needs the teaching gate before client use.
4. Focus areas: needs the staff skills check built first.
5. The button.

Each step is its own session, with tests, then Brad's review.
