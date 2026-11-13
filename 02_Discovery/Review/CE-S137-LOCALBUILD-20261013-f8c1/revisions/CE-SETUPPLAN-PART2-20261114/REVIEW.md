# Setup plan part 2: review

14 November 2026. Task CE-FORMNAME-PART2-20261113. Writer: Claude. Status: Review. Built under D-SETUPPLAN-FORMFIRST-20261110 (part 2 as written in `02_Discovery/Review/CE-SETUPPLAN-PURPOSE-20261110/CHANGE_PLAN.md` in the main folder) on branch `claude/form-platforms-chatgpt-20261030`.

**Done:** the setup plan is now made only from a finished form with permission given. The three samples are rebuilt from finished made-up records.
**Next:** Brad reads the three samples and screenshots below.
**Decision needed:** accept part 2, or name what to change.

## What changed

1. The form is called "Business assessment", matching the website (T01). Page heading, tab, loading line, start button ("Accept and begin the assessment") and two lines on Brad's setup screen.
2. The towns question no longer mentions an "I don't know yet" choice owners never had.
3. The setup plan builder refuses an unfinished form. It says whose part is open (the owner's, or Brad's review) and lists every open question with its reason. Nothing is saved.
4. The builder uses the discovery report's permission check: terms agreed, notes agreed, "No extra limits" ticked and no written limit. Otherwise it refuses and saves nothing.
5. Gone from the plan: "Still to find out", "I don't know yet" and "Plan last seen in the account".
6. New on the at a glance page: "First, open Settings and check the plan name matches", with a box for the plan name and the date checked. It also shows under What we found.
7. "What needs protecting" now has two parts: "What we know" (the owner's ticks and choices) and "What this changes in the setup" (one line per answer). Wording for kinds of information comes from the AI policy's "What stays out" section.
8. "Nobody does this yet" for backups adds a backup line and a "Check before setting up" note. No backup or export steps are written until they are checked against each provider's help pages.
9. "Prefer not to answer" takes the safe default: treat every kind on the AI policy list as kept, and treat backups and sign-in help as nobody yet.

## Look at

- [CE-DEMO-02 (Claude Team)](sample/CE-DEMO-02/outputs/CE-DEMO-02_claude-0.5_setup-plan.html): an outside IT company does backups.
- [CE-DEMO-03 (ChatGPT Business)](sample/CE-DEMO-03/outputs/CE-DEMO-03_chatgpt-1.4_setup-plan.html): nobody does backups yet, plus an extra private kind the owner typed.
- [CE-DEMO-04 (ChatGPT and Claude)](sample/CE-DEMO-04/outputs/CE-DEMO-04_chatgpt-1.4_claude-0.5_setup-plan.html): two services, two plan checks.
- Screenshots: [protection, phone](screenshots/01-protection-375.png), [what changes, desktop](screenshots/02-protection-changes-1000.png), [plan check, phone](screenshots/03-plan-check-two-services-375.png).

## Check these things

1. The "What this changes in the setup" lines. The backup and sign-in lines are new advice in my words. Are they right for a small business owner?
2. Is "First, open Settings and check the plan name matches" clear enough for you on the day?
3. Anything on the protection page that reads like a question still waiting for the owner.

Recommendation: accept. The plan now gives advice and steps only, and every refusal saves nothing. Trade-off: a form with any open question cannot produce even a draft plan, so you finish the form with the owner first.

Accepting permits: using this builder for review samples. Still waits: client use, card rechecks, backup and export research, the "What we found" tidy, training plan, workflow sequences, focus pages and the button.

## Not done or not tested

- "What we found" still lists about 50 "Not found out yet" lines per plan (80 for two services). These are the facilitator's boxes for the day, kept for a later tidy (your choice, 10 November).
- The privacy terms still say "this discovery". Changing them changes the terms version, so every owner would accept again. Left for your say.
- Two of your facilitator notes (business and summary) still say "I don't know yet is a fine answer". Under the finish-first rule that answer keeps the question open. Not changed, because you approved that note on 13 November.
- No owner has read the new plan. Browser checks were done by Claude only.
- CE-DEMO-04 warns that the Claude Pro card has not checked which account types the plan covers. That is the queued card recheck.

## Background

- Sample records: built from the full mock (`../CE-FORMCONTEXT-20261113/mock/CE-MOCK-FULL/record.json`, invented framing shop) with each sample's AI services from `../CE-SETUPPLAN-STEP1-20261110/sample/`. The mock's written limit was replaced by "No extra limits", because the builder must refuse a written limit.
- Code: `pack.py` (`completeness_refusal`, `_protection`, `build`). Tests: `test_setup_plan.py`, `test_pack.py`, `test_coverage.py`, `test_completeness.py`.
- Checks: whole suite 226 tests, 7 failures, the same 7 as before this session (missing local add-ons: PDF fonts, picture converter, logo, blank record file). New tests cover the refusals, the permission check, the protection lines and the safe defaults. Browser: all three samples at 375 px and 1000 px, no sideways scrolling, brand fonts loaded.
