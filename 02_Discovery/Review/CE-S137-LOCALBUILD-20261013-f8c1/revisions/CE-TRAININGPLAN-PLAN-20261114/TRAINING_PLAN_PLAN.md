# Training plan: what it holds, who reads it, what comes first

14 November 2026. Task CE-TRAININGPLAN-PLAN-20261114. Writer: Claude. Status: APPROVED path (D-TRAININGPLAN-PATH-20261114). Topic list, voice row and voice dependency changed Saturday 14 November 2026 under D-TRAINSCOPE-20261114 (task CE-TRAINSCOPE-DOCS-20261114; Brad confirmed these changes in chat, Saturday 14 November 2026). A plan only. Nothing here is built, and approving it does not approve building.

**Done:** the training plan is planned. One gap found: the teaching requirements the project rules call for were never written.
**Next:** Brad confirms the recommended path at the end.
**Decision needed:** confirm the recommended path, including one change to the approved build order.

## In plain words

The training plan is the second document a client gets, after the setup plan. The setup plan makes the account safe. The training plan then teaches the owner to use it, one short lesson at a time, on their own plan and their own computer.

## Who reads it

- **The owner.** They must be able to work through it alone, after the day. No facilitator assumed.
- **Brad.** He uses the same pages on the day to walk the owner through the first lessons.
- **Not staff, in the first version.** Staff get their own focus page (output 4), and the group training list needs the staff skills check, which is not built yet.

## What it holds

1. **A short opening.** Where you start and why, in one or two lines. It quotes what the owner said they want help with (`ai.help`) in their own words. Brad links that wish to a lesson during his review. Nothing is guessed from the typed text.
2. **Lessons in the safe order.** The same 9 topics as the staff skills check, so the check, the training plan and the focus pages share one topic list:
   1. Privacy and the AI policy (from the client's AI policy; no settings steps)
   2. Your voice: test and refine it (uses the voice set up for them)
   3. Working in projects (uses the projects setup built)
   4. Memory habits
   5. Asking well (the old "Chat habits" and "Asking well" merged, with the commands table; no card feature)
   6. Ongoing work (plan mode, context limits, next-session prompt)
   7. Repeat jobs: commands, skills and artifacts
   8. Checking answers (no card feature)
   9. Using files and apps safely (card: files, desktop app, phone app)

   Changed by D-TRAINSCOPE-20261114. Most topics now have no card feature to set. The settings, voice, projects, memory and app connections are done by Clarity Engine setup, and **a lesson never teaches a step the setup plan already did**. Where a lesson names a menu (for example where to look at memory), the name comes from the platform card, never typed into the lesson.
3. **Each lesson** has Do this, Check this, Expected result. Steps come from the platform card for the client's plan and the computers they picked, the same way the setup plan gets its steps.
4. **A place to write down** what happened, as the guides do (typing box plus a summary page, not paper).

### How the owner's answers change it

| Answer | What it changes |
|---|---|
| Never used AI (`ai.personal`) | Adds a short starter lesson first: what AI is, and that it can sound sure and still be wrong. |
| Used AI before | No starter. Begins at Privacy. |
| Reply style (`reply.style`) | Feeds the guided voice setup in the setup plan, not a lesson. The voice lesson tests and refines the voice set up for them. Their first useful result uses their own voice. |
| Computers (`platform.devices`) | Mac, Windows or phone steps print only for what they ticked. Both print if nobody knows. |
| A feature Not on this plan | The lesson is left out, with one line saying why. |
| A feature Not checked on the card | The lesson says "after we check your plan". No steps are invented. |

## What must be true first

| Needed | State today | Effect |
|---|---|---|
| Finished form | Built. The completeness check in `model.py` already blocks the setup plan. | The training plan uses the same check. |
| Platform cards | ChatGPT 1.7 and Claude 0.7 cover the card features above. | Enough to build and test. |
| Brand for documents | Current kit, guide style with coloured bands, no teal in documents. | Ready. |
| **Teaching requirements** | **Not written.** Planned on 17 October (S202 plan) as "small steps, worked example, practice, feedback, later recall, useful visuals and independent use". No file exists on either branch. | Blocks a good build, not just client use. Without it each lesson's parts are a guess. |
| Staff skills check | Approved as a strategy (D-STAFFCHECK-20261102). Not built. | The group training list waits. Version 1 is owner only. |
| Accepted writing task | Needs a real client. | Writing lessons (for example drafting a customer reply) wait. The 9 topics do not need it. |
| Voice | Moved to setup (D-TRAINSCOPE-20261114). It now comes from the guided voice setup, a setup plan step not yet planned. | The voice lesson (topic 2) waits on that setup step, not on training. |

## Faults found in the approved outputs plan

- Its "Fed by" line for the training plan names `staff.support`. That field does not exist in `model.py`. Staff answers are `staff.role`, `staff.work`, `staff.tools` and similar. Version 1 does not need staff answers at all, so the line should drop it.
- Its build order puts workflow sequences before the training plan. Brad's service order (assess, make safe, train, then workflows) puts training first for the client. See the recommendation.

## Checks for the build

- Refuses an unfinished form and lists what is open (shared check).
- No lesson uses a feature that is Not on this plan.
- Every lesson has all three parts and meets the teaching requirements.
- No dates, prices, times or promises are invented.
- Mac and Windows steps match the card.
- Three samples rebuilt from the demo records. A beginner read-through, recorded as a read-through and not a trial.

## Recommended path

1. **Next session: write the teaching requirements.** One short page: what every lesson must have, how long a step can be, how practice and later recall work, and what "can do it alone" means. Researched from good adult learning sources, then Brad reviews. About one session.
2. **Then build the training plan, version 1.** Owner only, the 9 topics above, from the form and the card. Brad reviews the samples.
3. **Swap the build order.** Training plan before workflow sequences, to match the service order. Workflow sequences follow.
4. **Leave for later:** the group training list (after the staff check is built) and writing lessons (after a real client accepts a task; the voice comes from setup).

**Why:** the teaching requirements are a gate in the project rules, and they decide what a lesson looks like. Building lessons first would mean redoing them.

**Con:** this delays the workflow sequences, which are cheaper to build because they reuse `outputs.py` and have no gate. A first client would get the setup plan and training plan before any workflow document. That matches the service order, but it is a change to an order Brad approved on 3 November.

**Alternatives considered:**
- Build the training plan now without teaching requirements. Lost: it breaks a project gate and the lessons would likely be rebuilt.
- Keep the approved order and build workflow sequences next. Lost: the client would reach workflows before training, which is backwards for the service.

## What confirming permits and what still waits

Confirming permits: writing the teaching requirements as a Review draft, the build order swap and the one-line fix to the outputs plan's "Fed by" line.

Still waits: building the training plan (its own confirm after the teaching requirements), client use, the staff check, the group training list, writing lessons, workflow sequences, focus pages and the button.

Sources: `revisions/CE-FORM-PLATFORMS-MACWIN-20261030/OUTPUTS_PLAN.md` section 2 and build order (D-OUTPUTSPLAN-20261103); `02_Discovery/Review/CE-SETUPPLAN-PURPOSE-20261110/CHANGE_PLAN.md` on branch `claude/website-rethink-20261104` (D-SETUPPLAN-FORMFIRST-20261110); `revisions/CE-FORM-STAFFCHECK-20261102/STAFF_CHECK_STRATEGY.md` (topics, group rule); `00_Governance/Planning/CE-S202-REVISION-20261017-d9e3/STAGE_ONE_PLAN_REVIEW.md` on the website branch (teaching requirements); `model.py` fields; `platform_cards/chatgpt.json` 1.7 and `claude.json` 0.7.

## Approval record

Brad confirmed the recommended path in chat on 14 November 2026 (D-TRAININGPLAN-PATH-20261114). Permits: writing the teaching requirements as a Review draft, the build order swap and the "Fed by" fix in the outputs plan. Does not permit building the training plan, which needs its own confirm after the teaching requirements are reviewed.
