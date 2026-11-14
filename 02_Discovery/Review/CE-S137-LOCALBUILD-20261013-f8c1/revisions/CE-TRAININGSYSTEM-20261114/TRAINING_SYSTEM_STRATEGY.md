# Training system strategy: per-topic, templated, current

Saturday 14 November 2026, 12:51 PM NZDT. Updated Saturday 14 November 2026, 1:00 PM NZDT. Topic list replaced Saturday 14 November 2026 under D-TRAINSCOPE-20261114 (task CE-TRAINSCOPE-DOCS-20261114; Brad confirmed these changes in chat, Saturday 14 November 2026). Task CE-TRAININGSYSTEM-20261114. Writer: Claude (Cursor). Status: Approved (D-TRAININGSYSTEM-20261114; topic list and the setup rule by D-TRAINSCOPE-20261114). Strategy only. Nothing is built. This approval does not permit building, account changes, hosting, sending or client use.

**Done:** Brad confirmed this training-system strategy in chat (D-TRAININGSYSTEM-20261114). Locks per-topic lesson packs, card currency, progress tracking and stuck scaffolds.
**Next:** rewrite teaching requirements to match (CE-TEACHREQ-20261114).
**Decision needed:** None for this strategy.

**Approval evidence:** Brad in chat, Saturday 14 November 2026, 1:00 PM NZDT: "I Confirm the training-system strategy". Decision ID: D-TRAININGSYSTEM-20261114.

## In plain words

After the big owner questionnaire, each staff member does a short skills check on their phone. Clarity Engine scores nine topics separately. It then builds a short personal focus list from ready-made lesson packs for those topics, and a group list for things most people need. Menu names and “is this on your plan?” come from the platform card, not from typing into every lesson by hand. You watch progress in Clarity Engine’s own records. When someone is stuck, the pack already says the next smaller step. You do not invent a new course for each person.

This rejects three whole Beginner / Intermediate / Advanced courses. Someone can be Solid on Working in projects and Start here on Privacy; one band would either re-teach projects or skip Privacy.

## Decision locked in this note

| Choice | Locked to | Source |
|---|---|---|
| Course shape | Per-topic packs assembled from the staff check | Brad, 14 November 2026; matches D-STAFFCHECK-20261102 |
| Three whole courses | Rejected | Same |
| Scored check delivery | Form on phone, not an AI agent quiz | D-LEARNAPPROACH-PATH-20261114 (pending specimen match still separate) |
| UI truth for lessons | Platform cards only | Teaching requirements check 6; setup-plan pattern in `pack.py` |

## Four reusable layers

Brad does not hand-write each person’s course.

1. **Platform cards** — facts about each AI plan: menu names, Available / Not on this plan / Not checked, `checked_on`, `recheck_by`. Already used by the setup plan.
2. **Topic lesson packs** — one pack per of the nine topics shared with the staff check and owner training plan. Stable teaching shape (breadcrumb ladder, Check this, Expected result, “can do it alone”). UI words fill from the card via slots.
3. **Assembler** — reads staff-check topic levels + card → group list + personal focus page (about 2 or 3 weakest topics not already in the group) + owner training plan. Same rules for every client.
4. **Progress record** — per person, per topic: check level → not started / done once / can do it alone / stuck → 6-week retest. Stuck flag points to the pack’s next scaffold.

```
Card recheck --> Platform cards --\
                                  +--> Assembler --> Group list
Topic lesson packs ---------------/          \--> Focus page --> Progress --> Stuck scaffold
Staff skills check --> Topic levels ---------/          \--> Owner training plan
```

## The nine topics (one pack each)

Same safe order as the staff check and training plan plan. Replaced on Saturday 14 November 2026 by D-TRAINSCOPE-20261114 (source: `../CE-TRAINSCOPE-REPLAN-20261114/TRAINING_SCOPE_REPLAN.md`, "Recommended plan"):

1. Privacy and the AI policy  
2. Your voice: test and refine it  
3. Working in projects  
4. Memory habits  
5. Asking well (the old "Chat habits" and "Asking well" merged, with the commands table)  
6. Ongoing work (plan mode, context limits, next-session prompt)  
7. Repeat jobs: commands, skills and artifacts  
8. Checking answers  
9. Using files and apps safely  

**Setup rule (D-TRAINSCOPE-20261114):** a lesson never teaches a step the setup plan already did. Clarity Engine setup does the settings, voice setup, project build, memory setup, app connection and the Admin handoff. Training teaches people to use what setup gave them. A topic pack that needs a setting points to the setup plan record; it does not walk the person through changing it.

## Skill alignment (not one label)

- The check scores each topic: **Start here** / **Getting there** / **Solid**.
- The assembler **skips Solid** topics for that person.
- **Start here** always begins at ladder step 1 (copy and paste).
- **Getting there** may start at ladder step 2 or 3 (skip pure copy-paste when the check already showed they can find the place). Starting rule: Getting there begins at step 2. Tune after the first real business.
- Group session rules stay as approved in D-STAFFCHECK-20261102: privacy in the group if anyone is below Solid; other topics when half or more of people who did the check are below Solid; group sessions only when 5 or more people did the check; otherwise every needed topic sits on the personal focus page.
- People Solid on a group topic can skip that part.

## How content stays current (the update tool)

**Principle:** split “what to teach” from “what the screen says.”

| Layer | Changes when | Who / how |
|---|---|---|
| Pedagogy in topic packs | Teaching method changes (rare) | Rewrite the pack; Brad reviews once |
| Menu names, routes, plan availability | Vendor UI or plan changes | **Card recheck** (help pages → bump card version → rebuild samples) |
| Issued client docs | After a card change that touches that client’s AI and plan | Rebuild from the new card; old HTML stamped with the old card version stays as history |

Stage One does **not** add a separate update product. The update tool is:

1. Keep using each card’s `recheck_by` (setup-plan build already warns when overdue).
2. Add a **lesson impact list** on each card feature: which topic packs use it.
3. After any card version bump: run one **currency check** — regenerate review samples; list packs that must be re-read against the new card; refuse to issue **new** client training docs if that client’s card is past `recheck_by` (stronger than the setup-plan warning).
4. Do **not** keep a second copy of menu names inside lesson packs. Packs use slots filled from the card at build time.

When OpenAI or Anthropic renames a menu, you recheck the card once. Every future focus page and training plan that rebuilds picks up the new words. Packs that only teach habits with no card feature (for example “asking well”) are unchanged by that recheck.

## Trackable progress

Stored in the client folder. Not by reading people’s chats.

| When | What is recorded |
|---|---|
| Before | Topic levels from the skills check |
| During | Per focus topic: not started / done once / can do it alone / stuck |
| Stuck | Person ticks stuck, or fails Check this twice → record shows ladder step + pack’s next scaffold |
| After about 6 weeks | Same check again; person sees before and after; owner sees group summary only (no named scores), per D-STAFFCHECK-20261102 |

**Done once:** finished the Your turn (or current ladder step) with Check this showing the expected result, on the day.  
**Can do it alone:** that, plus they answer the Come back question and do the task again at the next check-in without the lesson in front of them.

## Scaffolding when stuck (templated)

Each topic pack includes these fixed paths, in order:

1. Re-do the current ladder step with the option list visible again.  
2. Shorter Check this (one screen proof only).  
3. Stop and book the next support check-in. Write what happened in the box. Check this never has “ask Brad” as its only proof (teaching rule 10).  
4. Optional study or learning mode practice for that topic only (not the scored check).

Helpers listed to the owner only if the person opted in on the check and is Solid on that topic.

## Brad’s jobs versus automated jobs

| Job | Who |
|---|---|
| Keep platform cards current (recheck sessions) | Brad (or assistant under a card-recheck task) |
| Write or change a topic pack once | Clarity Engine build session; Brad reviews |
| Send staff check links; check the people list | Brad |
| Score the check; build group list and focus pages | Assembler (automated) |
| Review auto-built pages and draft emails before send | Brad |
| Walk first lessons on the day; later check-ins from progress summary | Brad |
| Rewrite a unique course per person | Nobody — out of scope |

## Phased build order

So Stage One stays sane. Confirming this strategy does not start these builds; each phase needs its own go-ahead.

1. **Teaching requirements rewrite** — breadcrumbs; options before free writing; skip rules by Start here / Getting there / Solid; stuck paths.  
2. **Owner training plan version 1** — nine topic packs, card-fed steps; no staff yet.  
3. **Staff check build + assembler + focus pages + progress boxes.**  
4. **Card impact list + refuse/rebuild rules** for new training docs when a card is overdue.

Owner path can run before staff assembly exists. Staff assembly waits on the check.

## Explicit non-goals

- Three whole Beginner / Intermediate / Advanced courses as the main model.  
- Hand-written per-person curricula.  
- Reading private chats for progress.  
- Monitoring outside what staff knowingly share.  
- A separate Stage One “update app” besides card recheck + rebuild + impact list.  
- Building anything in this session.

## What this approval permits and what still waits

**Permitted now:** treating this as the locked training-system model; rewriting teaching requirements to match; updating the learning-approach plan and specimen to point here; planning staff-check / outputs wording in their own sessions.

**Still waits:** building packs, check, assembler, progress UI, impact lists in cards; hosting; sending; account changes; client use; approving the rewritten teaching requirements; approving owner training plan build.

## Links

- Specimen (lesson ladder + Sam assembly sketch): `../CE-LEARNAPPROACH-20261114/SPECIMEN.md`  
- Learning approach plan: `../CE-LEARNAPPROACH-20261114/LEARNING_APPROACH_PLAN.md`  
- Staff check strategy (approved): `../CE-FORM-STAFFCHECK-20261102/STAFF_CHECK_STRATEGY.md`  
- Training plan plan (approved path): `../CE-TRAININGPLAN-PLAN-20261114/TRAINING_PLAN_PLAN.md`  
- Outputs plan: `../CE-FORM-PLATFORMS-MACWIN-20261030/OUTPUTS_PLAN.md`  
- Teaching requirements (rewrite next): `../CE-TEACHREQ-20261114/TEACHING_REQUIREMENTS.md`

## Recommendation (kept for history)

Confirm this training-system strategy.  
**Why:** one card update keeps every future lesson’s UI words honest without rewriting nine packs by hand each time; per-topic assembly skips what people already know.  
**Trade-off:** more moving parts on paper; first build is still owner-only packs, then staff assembly — not all at once.  
**Outcome:** confirmed Saturday 14 November 2026, 1:00 PM NZDT (D-TRAININGSYSTEM-20261114).
