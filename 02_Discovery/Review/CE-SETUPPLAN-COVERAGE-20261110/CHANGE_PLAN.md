# Setup plan change plan: step 1, record and links

10 November 2026, 2:30 PM NZDT. Updated 2:45 PM with Brad's answers. CE-SETUPPLAN-CHANGEPLAN-20261110. Status: Approved as a plan (Brad, 10 November 2026, D-SETUPPLAN-CHANGEPLAN-20261110). Nothing has been built or changed. Follows Brad's decision D-SETUPPLAN-COVERAGE-20261110 ([ASSESSMENT.md](ASSESSMENT.md), answers at the end). Evidence: [BACKGROUND.md](BACKGROUND.md).

## For Brad: what changes

The setup plan keeps its approved look, header and typing boxes. Step 1 adds a record of what the business uses and links to its business rules. It adds no new setup instructions.

1. **The form asks about every AI service.** "Which AI service will this setup use? Pick one" becomes "Which AI services does the business use? Tick every one." For each one ticked, the form asks the plan, whose account it is and who can change its settings. One new question asks whether anyone uses AI that works on the computer or writes code (ChatGPT Work, Codex, Claude Cowork, Claude Code). Old answers carry across by themselves.
2. **One setup plan for the business.** A business using ChatGPT and Claude gets one plan with a setup steps page for each service. Today it would need two.
3. **"Your AI at a glance" replaces the Account profile page.** It shows each AI service, its plan, whose account it is and who can change it, with a box for who uses it and on which computer. Below that, the apps that work on the computer: used, not used or not known yet. Coding tools only say "used" or "not used". If used, coding is set up as its own project.
4. **Three new topics under "Protect first"**, for each service: Connected apps, Folders the AI can open, and How much it may do without asking. Until Clarity Engine has checked each one on the provider's help pages, they say "Check before setting up" and only have boxes to write down what is there now: which apps, which folders on which computer, read only or not, who agreed, and the current setting. Each topic starts by asking whether there is one yet. A business new to this will often have no working folder, or none with the right things in it. Then the facilitator ticks "no" and nothing is made on the day. Making the folder and choosing what goes in it is a later setup step, guided by the AI policy.
5. **"Business rules this setup uses" replaces the Account instructions page.** Four lines: the AI policy, the writing voice, the design style rules and the account instructions (which keep everything that page shows today). Each has boxes for its version, where it is kept in the AI and whether the owner has agreed it. Until filled in, it counts as not ready and anything that depends on it waits. The page also lists the business's work accounts, such as "ChatGPT Business" and "Claude Pro", ready for the AI policy's first section.
6. **Everything typed is still gathered under What we found**, including the new boxes.

For one AI service the plan stays at seven pages, in the same order: at a glance, what needs protecting, setup steps, what we found, business rules, setup in short, change record. Each extra service adds one setup steps page.

### What you will see after the build

Three sample plans for the made-up business: the ChatGPT Business sample, the Claude Team sample, and a new one using both ChatGPT and Claude, with Cowork in use. Look for:
- Does the at a glance page tell you, in a few seconds, what the business uses?
- Are the three new topics clear about what to write down, and clear that nothing gets set up yet?
- Does the business rules page make it obvious what is missing?

### What waits

Step-by-step instructions for connected apps, folders and the permission setting (step 2, after each card is checked). The card rechecks. The writing voice and design rules methods. Client use, the training plan and the button.

## Questions for Brad

Asked in chat. Answers are recorded at the end of this file.

1. **Form change.** Tick every AI service, then plan, whose account and who can change settings for each one, plus the new question about apps that work on the computer. Or: keep one main service and add "Any others?" with the plan only (shorter, but who must agree for the second service is unknown until the visit).
2. **New topics before they are checked.** Print them now as "Check before setting up" with record boxes. Or: leave them out until each card is checked (shorter plan, but nothing about folders or connected apps is written down).
3. **Claude Ultra.** Add Ultra to the form and the Claude card now, with every topic "Check before setting up", so an Ultra business gets a plan instead of being refused. Or: wait for the Claude card recheck.
4. **Card recheck order.** Claude card first (Ultra missing, Pro and Max mostly unchecked, chat and Cowork merging), then ChatGPT (Pro tiers, the new desktop app). Both after step 1 is built and before step 2. Or: recheck both before building step 1.

Approving this plan permits building step 1 on the builder branch in its own session. It does not permit card research beyond "Check before setting up" entries, client use, the training plan or the button.

---

## Build detail for the next session

Background for the builder. Brad does not need to read this part.

### Where

- Worktree `.claude/worktrees/chatgpt-business`, branch `claude/form-platforms-chatgpt-20261030`, last commit 38f165ab. Folder `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/` (called "the form folder" below).
- Files: `model.py`, `pack.py`, `platform_cards/chatgpt.json`, `platform_cards/claude.json`, `test_pack.py`, `test_setup_plan.py`, new `test_coverage.py`, new revision folder `revisions/CE-SETUPPLAN-STEP1-<date>/` with `REVIEW.md` and samples.
- Nothing else imports `pack.py`. `model.py` changes reach the web form (`web/app.js` renders `multi` fields and `when` conditions already, so no JavaScript change is planned) and every test file that validates records.

### Traceability

| Change | Brad's answer |
|---|---|
| Services multi-select, per-service plan, account and settings questions | 1 (one plan for every service) |
| Joining several cards into one plan | 1 |
| Work apps question; coding tools "used / not used" lines | 2 |
| Business rules page with voice, design rules, AI policy and instructions | 3 |
| Connected apps, Folders, How much it may do without asking, under Protect first; folder record points to the AI policy | 4 |
| Record boxes only, "Check before setting up", no new steps | 5 |

### Build order

Each step is one commit, with the whole test suite run before and after. The main assessment form (the owner's discovery form, "Accounts and tools" section) comes first, because the setup plan is built from its answers. Brad expected the work to start there (10 November 2026).

**Step A. The main assessment form.**

1. `model.py`: new `platform.services`, type `multi`, label "Which AI services does the business use?", hint "Tick every one anyone uses for work, even a free plan. Names only, never passwords.", options `[*PROVIDERS, UNKNOWN]`. Validation: "None yet" and "I don't know yet" must each be chosen on their own.
2. `platform.provider`, `platform.account_type`, `platform.settings_control` become `legacy_hidden` (kept, never deleted).
3. Per service with a card, generated in one loop over `PLANS`: existing `platform.plan_chatgpt` and `platform.plan_claude` (ids unchanged), plus new `platform.account_chatgpt`, `platform.account_claude` ("Whose ChatGPT account is it?") and `platform.control_chatgpt`, `platform.control_claude` ("Who can change the ChatGPT settings?"), same options and hints as today. Each has `when={'id': 'platform.services', 'values': [provider]}`. `platform.provider_other` and `platform.plan_other` switch their `when` to `platform.services` (label "Which plan is each one?").
4. New `platform.work_apps`, type `multi`, label "Does anyone use AI that works on the computer or writes code?", hint "These can open files and do tasks by themselves, so they need extra care. Tick any you know about.", options "ChatGPT Work (in the ChatGPT desktop app)", "Codex (writes code)", "Claude Cowork (Claude doing tasks)", "Claude Code (writes code)", "None of these", `UNKNOWN`; "None of these" on its own. `when` on `platform.services` with ChatGPT or Claude.
5. Claude Ultra (Brad agreed, question 3): `PLANS['Claude (Anthropic)']` becomes `['Pro', 'Max', 'Ultra', 'Team']`, and the Claude card gains an Ultra plan, `account_types: []`, every topic "Not checked", including the three new topics once step B adds them. The card change is part of this step so `test_cards_load_and_match_form_plan_choices` keeps passing.
6. Old records: inside `_validate`, after the answer loop, if `platform.services` is absent and `platform.provider` is present, add `platform.services` from it (answered, unknown or declined state carried; "None yet" and "I don't know yet" kept as themselves), and copy `platform.account_type` and `platform.settings_control` into that provider's new fields when those are absent. The legacy answers stay in the record. `permitted()` already drops `legacy_hidden` answers from derived outputs.
7. Keep the builder working between steps: `pack.profile` reads `platform.services` and that service's new account and settings fields. Until step C, a record with more than one ticked service that has a card is refused: "This record uses more than one AI service. The builder cannot join them yet. Nothing was built." Never build a half plan silently.
8. Run the browser checks (`test_question_retention.cjs`, `test_save_feedback.cjs`, `browser_check.mjs`) if Node and the local server start in the worktree; record if they cannot.

**Step B. New topics in the cards and the builder (single-service plans).**

1. `pack.py`: `FEATURES` gains `connected_apps`, `folders`, `permission_mode`. `SETUP_ORDER` group 1 becomes `['data_use', 'sharing', 'memory', 'connected_apps', 'folders', 'permission_mode']`.
2. New feature-level card key `record`: the things to write down while a topic is "Not checked". `load_card` checks it with `_check_write`. `_feature_fields` for a "Not checked" topic returns the `record` labels (ids `{name}-0` onwards) followed by the existing "What you found in the account and on the help page" box; a topic without `record` keeps today's single box. Existing topics get no `record`, so their output does not change.
3. Both cards: three new `features` entries and, on every plan, a `{"state": "Not checked", "note": "", "sources": []}` entry for each. Card versions: ChatGPT 1.4, Claude 0.5. `checked_on` and `recheck_by` unchanged; `checked_by` notes that the three topics were added as "Not checked" on this date with no help pages reread. New source codes only if a source is cited in `plain` text (ChatGPT next free O20, Claude next free A6), taken from BACKGROUND section 3.
4. Feature text (same on both cards unless a check says otherwise):

| Key | name | plain | record |
|---|---|---|---|
| `connected_apps` | Connected apps | Other apps the AI can reach, such as email, calendar or Google Drive. Some can only read. Some can also make changes. If none are connected yet, tick no. Nothing is connected today. | "Any apps connected yet: yes / no", "Apps connected now (their names):", "Who connected each one:", "Any of them can make changes, not just read: yes / no", "The owner agrees to each one: yes / no" |
| `folders` | Folders the AI can open | A folder on the computer that an AI app can open and change. Use one working folder, never the whole computer. What may go in it comes from the AI policy. Many businesses do not have one yet. If not, tick no. Nothing is made today. | "A folder is linked to the AI yet: yes / no", "Folders it can open (folder name and which computer):", "Which app opens them:", "Read only: yes / no", "Only what the AI policy allows is in the folder: yes / no", "Who agreed, and the date:" |
| `permission_mode` | How much it may do without asking | Whether the AI checks with you before each step, or carries on by itself. Only apps that do tasks have this setting. | "This setting shows in the account yet: yes / no", "What the setting shows now (such as Auto or Ask):", "The owner wants it to ask before each step: yes / no", "Who can change this setting:" |

Every label must match the existing write-down pattern (`label: one / two`, single words) so on/off choices render as buttons. The first box of each topic is always the "yet: yes / no" choice (Brad, 10 November 2026: the workflow may be new, so there may be no folder, or no folder with the right content). The later boxes are only filled in when the answer is yes; the topic's plain line says so.

Making the working folder and filling it belongs to step 2 (step-by-step). Starting material for that: the October folder map (`09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-25-f6a3-all-page-corrections/example/prepared-pack/00 System/HOW-THIS-WORKS.md`), its "Find your working folder" step, and the AI policy's "What goes in" and "What stays out" for the content.

5. "Your AI at a glance" (replaces `profile_body`, same first position, `_page` title changes). For one service it shows today's table rows (service, plan, whose account, where used, who can change settings, plan last seen), keeping `<td>{plan}</td>`. Then a box "Who uses it, and on which computer" (id `glance-{n}`). Then "Apps that work on the computer or write code", only for apps belonging to services in use: ChatGPT: Work, Codex. Claude: Cowork, Claude Code. Lines:
   - Used, working app: "Used. See Connected apps, Folders the AI can open and How much it may do without asking, under Protect first."
   - Used, coding tool: "Used. Coding work is set up as its own project, scoped separately."
   - Not ticked when the question was answered: "Not used. Ask before anyone starts using it."
   - Question unanswered or "I don't know yet": "Not known yet. Find out before setting up."
   - Never print another provider's full name (such as "ChatGPT (OpenAI)") for a service not in use; `test_1` relies on this.
   - "Still to find out" keeps today's gap list.
6. "Business rules this setup uses" (replaces the Account instructions page, same position). Rows, each a `<h3>` with a short line and boxes (ids `rules-{n}`):
   - AI policy (staff agreement): "This business's own copy of the Clarity Engine AI policy. Section 1 lists the work accounts below." Boxes: "Version and date signed:", "Signed by the team: yes / no". Then "Work accounts for the AI policy": one line per service in use, short product name and plan ("ChatGPT Business"), and "List only accounts that are set up and checked."
   - Writing voice: "How the business sounds in writing. Its own document, tested with the owner." Boxes: "Version or date:", "Where it is kept in the AI (such as a project file or a skill):", "The owner has agreed it: yes / no".
   - Design style rules: "How the business's documents look: colours, fonts and layout. Its own document." Same three boxes.
   - Account instructions: today's page content unchanged (Instruction setup screen sentence, fit check, reply style chosen, the "Check before setting up" line).
   - Closing line: "Until a line is filled in, treat it as not ready. Anything that depends on it waits."
   - The page names documents and records where they are kept. It never copies their contents.
7. What we found: after the topics, add an unnumbered `<h3>At a glance</h3>` group for `glance-*` boxes and an unnumbered `<h3>Business rules</h3>` group for `rules-*` boxes. Intro line gains "and on the at a glance and business rules pages".
8. Samples: rebuild CE-DEMO-03 (ChatGPT 1.4) and CE-DEMO-02 (Claude 0.5) into the new revision folder. Older sample files stay untouched (file names carry the card version).

**Step C. One plan from several cards.**

1. `pack.profile(record)` returns the business-level answers (devices, seen date, gaps, work apps) and `services`: one dict per ticked service with `provider`, `plan`, `plan_field`, `account_type`, `settings_control`. `who_agrees` keeps taking a dict with `settings_control`, so the existing test still works.
2. New `cards_for(services)`: the matching card paths in `PROVIDERS` order, using `card_for` for each (never a near match).
3. `build(client_dir, card_path=None, ...)`: `card_path` may be one path or a list. Refuse, saving nothing, when:
   - no service in the record has a card ("There is no platform card for ... yet. Nothing was built.", as now);
   - a given card's provider is not ticked in the record (today's mismatch rule);
   - a ticked service has a card in `platform_cards/` that was not given ("The record also uses Claude, but its card was not given. Nothing was built.");
   - any ticked service with a card has a plan that is not on its card, or is "I don't know yet" (today's rule, per service).
   A ticked service without a card (such as Gemini) prints one at a glance line: "No Clarity Engine card yet. Nothing in this plan sets it up." It gets no steps.
4. `render` takes the list. With one card the output is as in step B. With two or more:
   - one "Setup steps for the facilitator" page per service, in card order, each with a first line naming the service and plan, its own computers notes, groups, workspace admin and "Who must agree" from that service's own settings answer;
   - every box id and radio group name gains the card name (`chatgpt-memory-0`, `claude-admin-2`) so the same topic on two services is never linked; ids stay unprefixed for one card so existing samples and tests keep their ids;
   - What we found, Your setup in short and the change record group topics under each service name;
   - the business rules page shows each service's fit check under Account instructions;
   - every page stamp lists each card, version and checked date;
   - the other-client name check runs on the whole document, as now.
5. New sample CE-DEMO-04: the same made-up business using ChatGPT Business and Claude Pro, Cowork used, Claude Code not used, Codex not known. Fictional details only.

**Step D. Checks and Brad's review file.**

`REVIEW.md` in the new revision folder: what changed, the three samples, the test counts, what was not checked. Rebuild samples, then check in the Cursor browser at 375 px and 1000 px: typing, picking, reload and print, header unchanged.

### Tests

Baseline today on the builder branch (system Python in the worktree): 151 Python tests, 144 pass. The 7 that fail need local files a separate worktree does not have (PDF and picture add-ons, the logo file, a local blank database): `test_download_permissions` 1, `test_four_corrections` 1, `test_opening` 1, `test_outputs` 3, `test_solo_owner` 1. No new failure is allowed; the build session reruns the whole suite before and after each step and compares.

The current 32 builder tests (`test_pack.py` 15, `test_setup_plan.py` 17) must still pass. Two have counted expectations that change because the plan gains three topics, with Brad's agreement to this plan:
- `test_each_item_says_who_must_agree`: 8 becomes `len(pack.FEATURES)` (11).
- `test_summary_and_change_record_follow_the_same_order`: compares with Available topics only, since the three new topics are "Not checked" on ChatGPT Plus.

No other existing test changes. `test_1` keeps its 7 pages per plan and its rule that no other provider's name appears.

New tests (`test_coverage.py`, plus model checks in the same file):
1. On every plan of both cards, the three new topics sit under Protect first before Account instructions, say "Check before setting up", have no numbered steps and have their record boxes.
2. A `record` list with an empty or non-text label is refused.
3. At a glance: each service row, the "who uses it" box, work app lines for used, not used and not known; coding tools print only "used" or "not used" lines, never steps.
4. Business rules page: four rows, the "not ready" line, the work accounts list ("ChatGPT Business", "Claude Pro") and no document contents.
5. Two services, one file: two steps pages; every box id and radio name unique; each id listed once under What we found; each service's own "Who must agree".
6. Refusals with two services: a missing card, a card for an unticked service, an unknown plan. Nothing saved.
7. A service without a card (ChatGPT plus Gemini) builds the ChatGPT plan with one Gemini line and no Gemini steps.
8. An old record (only `platform.provider`, `platform.account_type`, `platform.settings_control`) builds the same plan as before, and validating it keeps the legacy answers.
9. Form: "None yet", "I don't know yet" and "None of these" only on their own; per-service questions dropped from outputs unless that service is ticked.
10. Another client's name in a two-service plan is refused.
11. Each new topic's first box is its "yet: yes / no" choice, and its plain line says nothing is made or connected on the day.
12. Between steps A and C: a record with two carded services is refused with nothing saved. This test is replaced by test 5 once step C lands.

The existing helper `record()` in `test_pack.py` writes the old single-service answers, so every existing test also exercises the old-record path from step A onwards.

### Limits

- No provider page was reread for this plan; it relies on BACKGROUND section 3 (10 November 2026).
- The three new topics stay "Check before setting up" on every plan until a card recheck confirms them. Step 2 adds steps only after that.
- Menu names such as "Trusted folders" are not used in the plan text until checked in a real account.
- Read through once as a non-technical owner. A read-through is not a participant trial.

## Brad's answers

10 November 2026, 2:38 PM, chat question form. D-SETUPPLAN-CHANGEPLAN-20261110.

1. Form change: tick every AI service, then plan, whose account and who can change settings for each, plus the question on apps that work on the computer. (Recommended option.)
2. New topics: print them as "Check before setting up" with record boxes. Brad added that this workflow and setup may be new for some businesses, so there will be no folder to select, and no folder with the correct content in it either. Built in: each new topic's first box asks whether there is one yet; nothing is made on the day; making and filling the folder is step 2, guided by the AI policy.
3. Claude Ultra: add it now, every topic "Check before setting up". (Recommended option.)
4. Card recheck: Claude first, then ChatGPT, after step 1 is built and before step 2. (Recommended option.)
5. "Approve with my answers above. I am assuming this work begins with the larger primary assessment form?" Yes: the build now starts with the main assessment form (step A), then the setup plan builder.

Permits: building step 1 (steps A to D above) on branch `claude/form-platforms-chatgpt-20261030`, in its own session, including the form change and Claude Ultra as "Check before setting up". Still waits: card research beyond "Check before setting up" entries, step 2 (step-by-step folders, connected apps and the permission setting), the writing voice and design rules methods, client use, the training plan and the button.
