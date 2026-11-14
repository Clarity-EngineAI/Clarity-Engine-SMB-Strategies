# Second adversarial audit, part 1: builder, tests, cards, browser

Saturday 14 November 2026. Task CE-AUDIT2-20261114 (part 1 of 2). Writer: Claude (Opus 5.5, high). Branch `claude/form-platforms-chatgpt-20261030`. Status: Review. Prompt: `00_Governance/Sessions/Prompts/2026-11-14-ADVERSARIAL_AUDIT_2.md`. Brad agreed a two-part split in chat ("go").

**Verdict: DEFECTIVE.** No foundation check failed: every lesson's setup step and card feature resolves, the builder runs and 251 tests pass. But both platform cards hold facts that OpenAI's and Anthropic's own pages contradict (13 mismatches), the page lost notes when open in two tabs, the builder crashed on badly shaped inputs, and 10 of 30 deliberate breaks got past the tests. The page, builder and test faults are fixed here. The card faults are roadmapped (cards change the setup plan too, and need their own session).

## Not checked (say this first)

Part 2 (next session) covers these. They are not done:

- Lessons read line by line as a beginner; the 21-check by lesson table; reading-level scores; ready lines run on a real model (not run: no permission asked for model use).
- Look-back chain with lessons left out; every "If you do not see this" fix.
- The 84 prompt files in `00_Governance/Sessions/Prompts/`: statuses not read (first audit said about 50 still say REVIEW).
- `NEXT_SESSION_MANIFEST.md` backfill (F11); every path, hash and count in the 14 Nov records; contradictions across documents.
- A fresh-machine setup run of `SET_UP_PYTHON.command` in a clean worktree.
- Print preview was not opened. Only the print CSS rules were read (four `@media print` rules: page breaks, steps kept whole, textarea border, buttons hidden).
- Screen reader not run. Headings were read from the page: one h1, then h2 per page, h3 per step (33 headings on DEMO-02).
- Fonts on another computer were reasoned from the code, not tried on one (see A2-12).
- No real account, no real computer, no real beginner.

## Findings

Severity: **stops work**, **wrong** (a reader or client would be misled), **untidy**.

| # | Severity | What | Evidence | Outcome |
|---|---|---|---|---|
| A2-01 | wrong | Two open tabs of the same page wipe each other's ticks and notes. Each tab saved its whole copy. | Browser, DEMO-02, two tabs: tab B ticked privacy, tab A then ticked asking. Saved value became `{"starter-done":"yes",...,"asking-done":"yes"}`; `privacy-done` gone. | **Fixed.** Script re-reads before each write (`training.py` SCRIPT). Rerun: `{"privacy-done":"yes","asking-done":"yes"}`. Test `test_the_page_saves_without_losing_another_tabs_notes_and_says_when_it_cannot` failed before, passes now. |
| A2-02 | wrong | When the browser blocks saving, the page still says "What you write is saved" and saves nothing. | `training.py` script wrapped every save in `try{...}catch(e){}` with no message. | **Fixed.** Hidden line "This web browser is not saving what you write. Write it on paper instead, and bring it to the next check-in." shows when storage fails. Browser with storage blocked: `{"hidden":false,"visible":true}`. Private windows still save until the window closes; that cannot be detected (roadmap R-13). |
| A2-03 | wrong | Repeat jobs lesson, steps 3 and 4 open a new chat, then ask the AI to "Turn the request I just sent into a reusable request". In a new chat nothing was just sent. | `training_lessons.py` repeat `skeleton`; steps 3 and 4 start with `{open}` = "Open a new chat in your work account." | **Fixed.** Skeleton now carries the request: `Turn this request into a reusable request for [the job, in general words]: "[paste a request that worked]". ...` Test `test_steps_three_and_four_work_in_a_new_chat` failed before, passes now. |
| A2-04 | wrong | Memory lesson: a new account with nothing remembered gets "None of these are there. It only lists how you like to work." An empty list lists nothing, so a beginner may think it failed. (Prompt weak spot 1.) | `training_lessons.py` memory `s1.expect` and `s2.expect`. | **Fixed.** Both now add "It may also say it remembers nothing yet. That passes too." Test `test_an_empty_memory_list_passes`. An empty list does pass the check; the lesson still teaches what belongs in memory through the example and come-back question. |
| A2-05 | untidy | Badly shaped `training_inputs.json` crashed the builder with a Python error instead of a plain refusal: `setup_checked` null (TypeError), `ai_policy` a list (AttributeError), the file a list (AttributeError), bytes not UTF-8 (UnicodeDecodeError). A dict `project_name` printed as `{'a': 1}`; a number contact printed as "ask 42". | Hostile run (`scratchpad/hostile.py`): `setup_checked None: CRASH TypeError`, `ai_policy list: CRASH AttributeError`, `inputs is a list: CRASH AttributeError`, `rebuild with bad bytes: UnicodeDecodeError`. | **Fixed.** `load_inputs` refuses each with a plain line. Test `test_a_wrongly_shaped_inputs_file_is_refused_not_a_crash` (7 cases) errored before, passes now. |
| A2-06 | wrong | 10 of 30 deliberate breaks passed every test: step 1 lines swapped, help link to the wrong page, Stuck tick removed, one radio group for the whole page, all lessons saving into one box, script never saving, lessons numbered from 2, step 4 leave-out line dropped, every client sharing one save key, help note dropped. | Mutation table below, "before" column. | **Fixed.** Five new tests close these gaps (eight new tests in all, 243 to 251). After: 34 of 34 breaks caught. |
| A2-07 | wrong | ChatGPT card: Business and Enterprise "How much it may do without asking" says no page tells whether an owner can set a workspace default. The cited page does. | Card note vs O22: "To change the workspace default app permission: Go to Workspace settings. Open General ... Under Plugin permissions, select the workspace-wide approval setting." | Roadmap R-01. |
| A2-08 | wrong | ChatGPT card: Free and Go Folders say no page names those plans. O1 (pricing) does, and O1 is not cited there. | O1: "ChatGPT Work: Limited (desktop app)" for Free and Go. Local folders on Free and Go are still not proven. | Roadmap R-01. |
| A2-09 | wrong | ChatGPT card, smaller mismatches: Business folders mention "custom roles" (O15: "Role-based access controls: Business No"); desktop app marked Available on Free and Go citing O14, which says "paid plans (Plus, Team, Edu, and Enterprise)" (old page); storage clash O5 "25 GB per user" vs O6 Pro "100 GB" with no note; "Settings > Apps" shows on current accounts, not only very old phone apps (O21, O26); "and save" not on O2; "Members is there too" not on O11; Business admin step 1 profile-icon wording only on O31 (Enterprise). O10 and O29 are one page. O30 title out of date. | Helper read all 31 sources in full via tavily_extract (help.openai.com refuses plain fetches with 403). | Roadmap R-01. |
| A2-10 | wrong | Claude card: Ultra is a real plan (Max 20x renamed). The card marks all 11 Ultra topics Not checked with an empty note, though pages answer most of them. Max rows may now mean Max 5x only. | Anthropic page 17728952: "The Max 20x plan is now called the Ultra plan." Card `plans.Ultra.features.memory`: `{'state': 'Not checked', 'note': '', 'sources': []}` (all 11 the same). | Roadmap R-02. |
| A2-11 | wrong | Claude card, other mismatches: Mac quick entry "Settings, then General" (A5: "Settings > Desktop app (or Settings > System ...)"); Pro and Max sharing "with named people by email" (S1: "there's no way to limit a public link to specific people"); Team export switch "page does not say where" (B2: "Organization settings > Data and privacy ... Data management"); Team memory switch "look in Organization settings" (T7: "Organization settings > Capabilities"); Team connectors "work only in private projects" (C2: only Google Drive in project files) and "synced chats cannot be shared" (C1: only when an owner turns the setting off); "Trusted folders" cited to W1 and A4 but found on A3; Pro export "projects" not on B1; memory toggle name differs between T7 and B3. T1 defined and never used. A4 address redirects. | Helper read all 31 sources in full with curl (all 200), copies in the session scratchpad. | Roadmap R-02. |
| A2-12 | untidy (F20, still open) | Fonts load by a relative path that climbs out of the worktree into the main folder (`../../../../../../../../01_Brand_System/Current/fonts/web/...`). Fonts are git-ignored (`.gitignore:44`). On any other computer, or an emailed page, text falls back to the system sans-serif (Arial on Windows; Brad does not want Arial in documents). | Browser: `@font-face` URLs as quoted; `document.fonts` loaded only on this Mac. The three files used total 207,864 bytes. | Brad's call R-03: embed fonts in client copies only. |
| A2-13 | untidy | Lesson labels ("Finished example (skip this if you have done it before)", "Check this", "Expected result") print at 12.48 px. Body text is 16 px. Small for an older reader on a phone. | Browser computed sizes: `12.48px: 118` elements, all `p.label`. | Roadmap R-10 (improvement). |
| A2-14 | untidy | The other-client name check reads the whole page source, including "Clarity Engine" and font names. A client called "Engine" blocks every build. | Hostile run: `other client called Engine: REFUSED Another client's name was found`. | Roadmap R-11. |
| A2-15 | untidy | A client with ChatGPT and Gemini gets a ChatGPT plan and no line saying Gemini has no training plan yet. | Hostile run: `[('CE-TWO-02_chatgpt-1.9_owner-training-plan.html', 0)]`. | Roadmap R-11. |
| A2-16 | wrong | Memory lesson says business facts live "in files inside your projects", while lessons 2, 3 and 7 say "the one place your business keeps things it reuses". Two places again (F15 came back). The memory lesson needs only the memory setup step, so it can show when the projects lesson is left out. No setup step makes "the one place" either (prompt weak spot 2, check 21). | `training_lessons.py` memory `example` and `answer`; `KEEP` line 11; `SETUP` has no shared-place step. | Brad's call R-04. |
| A2-17 | untidy | Teaching checks 7 (phone or computer lines) and 12 ("I don't know" path) have no code and no test. The fix session left them out of v1 but did not record that in `TEACHING_REQUIREMENTS.md`, which is Approved text. | `grep -n "devices" training.py` returns nothing; requirements lines 59 and 66 still state both rules. | Brad's call R-05. |
| A2-18 | wrong | Records out of date: `NEXT_SESSION.md` title and first line say the beginner read is next while its body says this audit comes first (F10 again). `PROJECT_MANIFEST.md:12` says "Claude card v0.7" and "258 of 258". | Quoted lines. | **Fixed** in this session's record update. |
| A2-19 | untidy | Card `checked_by` is now a 2,000-character log of five passes. Nobody can tell from it what is checked now. | `chatgpt.json` `checked_by`. | Roadmap R-12. |
| A2-20 | untidy | No decision log in this worktree. Decision IDs (D-xxx) live only in prompts, checkpoints and manifests; six older ones are in no manifest (`D-NOTEAL-DOCS-20261110`, `D-SETUPPLAN-FORMFIRST-20261110`, `D-FORMWORDING-20261113`, `D-FORMQUESTIONS-BUILD-20261113`, `D-STAFFCHECK-20261102`, `D-OUTPUTSPLAN-20261103`: `manifest:0 nsm:0`). | `find . -iname '*decision*'` found no log. | Part 2, R-08. |

## Checked and held (each with the check that tried to break it)

- **Foundation (Class 1 to 3).** Every lesson `needs` entry is a setup step or `ai_policy`; every card feature a lesson uses exists on both cards, with enough steps (projects plain, memory step 0, files steps 0 and 1). ChatGPT sources: none used and missing, none unused. Claude: none used and missing; T1 unused.
- **First audit fixes F2 to F7, F12, F14 to F19, F21, F22** re-read in source and on the built pages. F2: loader count `243 243` (all IDs, unique IDs) before this session's tests. F6: cover line only when every step is Checked (`training.py`, mutation M13 caught). F21: mutation M12 caught. F15 partly came back (A2-16).
- **Tests.** Plain run twice: "Ran 243 tests ... OK". Shuffled order, seeds 7 and 99: "ran 243 fail 0 err 0 skip 0". `git status` after: no new files. After fixes: "Ran 251 tests in 56.455s / OK".
- **Escaping.** Script and HTML text in business name, project name, `ai.help`, `kinds_other`, contact and business_never lines: no raw `<script>alert` or `<img src=x` in any built page; the escaped forms are present.
- **Client code.** A path-like folder name is refused: `"x" is not a client code like CE-DEMO-01`.
- **Dates.** Recheck warning only after the recheck day (2027-02-14 itself: no warning; 2099: warning).
- **Two services with cards.** ChatGPT and Claude: one plan each.
- **Lesson-facing card lines against the web.** ChatGPT memory steps (O4: "Open Settings. Select Personalization. Select Memory."), files (O5) and projects (O3) match. Claude memory (T7: "Settings > Your Claude by selecting "Manage" next to Your memory"), files (U1: "Click the "+" button in the lower left corner ... Select "Add files or photos"") and projects (A2) match.
- **Browser.** 390 px, 195 px (200 percent zoom on a phone) and 1280 px: page width equals screen width, no sideways scroll. Lighthouse accessibility 100 (mobile). Ticks, step choice and notes survive a reload. Every input has a label. Fonts load on this Mac.
- **No teal.** The style defines `--tide:#005860` but no rule uses it.

## Mutation table (30 breaks before, 34 after)

Run: `scratchpad/mutate.py` edits `training.py` or `training_lessons.py` once, runs `python -m unittest test_training`, then puts the file back. `git diff` after the run showed only this session's own edits.

| Break | Before | After |
|---|---|---|
| M01 Look back label renamed | caught | caught |
| M02 step 1 lines swapped (paste before copy) | **passed** | caught |
| M03 menu word outside a card line | caught | caught |
| M04 unchecked setup step still shows | caught | caught |
| M05 wrong plan used | caught | caught |
| M06 unsigned policy still shows | caught | caught |
| M07 no HTML escaping | caught | caught |
| M08 overdue warning never | caught | caught |
| M09 other-client check off | caught | caught |
| M10 look-back answer dropped | caught | caught |
| M11 starter never shown | caught | caught |
| M12 Something else ignored | caught | caught |
| M13 cover always says setup done | caught | caught |
| M14 business_never lines dropped | caught | caught |
| M15 Not checked still shows | caught | caught |
| M16 Not on this plan still shows | caught | caught |
| M17 setup_checked validation off | caught | caught |
| M18 help link to the wrong page | **passed** | caught |
| M19 Stuck tick removed | **passed** | caught |
| M20 one radio group for the page | **passed** | caught |
| M21 all lessons save into one box | **passed** | caught |
| M22 script never saves | **passed** | caught |
| M23 lessons numbered from 2 | **passed** | caught |
| M24 card line text changed | caught | caught |
| M25 step 4 leave-out line dropped | **passed** | caught |
| M26 one save key for every client | **passed** | caught |
| M27 left-out lesson has no why line | caught | caught |
| M28 memory lesson loses its card line | caught | caught |
| M29 help note dropped | **passed** | caught |
| M30 privacy lesson no longer needs the policy | caught | caught |
| M31 save writes a stale copy (two tabs) | n/a | caught |
| M32 no-save line removed | n/a | caught |
| M33 repeat skeleton back to "just sent" | n/a | caught |
| M34 bad bytes crash again | n/a | caught |

Not testable in Python: the script running in a browser. That was checked by hand in Chrome (A2-01, A2-02).

## Card versus web

Read 14 November 2026 by two helpers, every source page in full (ChatGPT through tavily_extract because help.openai.com returns 403 to plain fetches; Claude with curl, all 200). The full claim tables (about 50 rows for ChatGPT, 45 for Claude) are in the helpers' reports; the mismatches are A2-07 to A2-11 above. Summary:

| Card | Sources read | Match | Mismatch | Not on the page / not checkable |
|---|---|---|---|---|
| ChatGPT 1.9 | 31 of 31 | About 40 claims, including every lesson-facing step and every plan limit (1,500 and 5,000 characters; 5, 25 and 40 files per project; 3 uploads a day on Free; 512 MB per file) | 5 (A2-07, A2-08, A2-09: custom roles, desktop on Free and Go, Apps vs Plugins) | 6 (storage clash, "and save", "Members is there too", profile icon, Windows minimum, Free and Go local folders) |
| Claude 0.8 | 31 of 31 | About 35 claims, including every lesson-facing step, memory on by default for Pro and Max, file limits (500 MB, 20 files a chat, 30 MB in projects) | 8 (A2-10, A2-11) | 3 (Team account type names, desktop step 2, Team role columns) |

Memory and Files on Claude, feature level against plan level: the feature steps open the Topics list; the plan steps check the on/off switch. They do not contradict. The Files gatekeeper differs ("files the owner has agreed" at feature level, "files the AI policy allows" at plan level). Roadmap R-02.

## The 21-check by lesson table

Not done in part 1. Part 2 re-scores every lesson from the built pages.

## Recommended path

1. Part 2 of this audit (lessons, records, prompts, fresh machine): `00_Governance/Sessions/Prompts/2026-11-14-ADVERSARIAL_AUDIT_2_PART2.md`. Opus 5.5, high.
2. Card fix session from R-01 and R-02 (quoted page text above), cards to ChatGPT 1.10 and Claude 0.9, rebuild setup and training samples. Sonnet 5.5, medium.
3. Brad's three calls (R-03, R-04, R-05) in `00_Governance/ROADMAP_TRAINING_PLAN.md`.

---

# Part 2: lessons, records, prompts, fresh machine

Saturday 14 November 2026, late night. Task CE-AUDIT2-20261114 (part 2 of 2). Writer: Claude (Opus 5.5, high). Prompt: `00_Governance/Sessions/Prompts/2026-11-14-ADVERSARIAL_AUDIT_2_PART2.md`. Brad said "go" to the shape in chat.

**Verdict: DEFECTIVE.** No foundation check failed: every path, commit and count in the records resolves, the look-back chain holds with lessons left out, and a clean copy passes every test once the setup script has run and two local files are copied. But eight lesson lines told a beginner to do something that could not work as written (fixed here, two new tests, 253 pass), nothing stops a real client getting the uncleared policy wording, and one client sample teaches eight lessons before the AI policy exists (both Brad's calls).

## Not checked (say this first)

- Ready lines were not run on a real model (R-14, needs Brad's yes).
- No real beginner, account or computer. Policy wording is still template v0.1.
- The fresh-machine run was on this Mac, from a clean worktree. Not on a Mac with no Codex app (see P2-17), not on Windows.
- The "Open a new chat" card-line question from `TEACHING_REQUIREMENTS.md` line 205 is still open (folded into R-18).
- The rebuilt samples were checked by script and text read, not reopened in a browser.

## Findings (part 2)

| # | Severity | What | Evidence | Outcome |
|---|---|---|---|---|
| P2-01 | wrong | Starter, step 1: Check this asks for "a line that says the AI can be wrong". Ready line A ("what a small business can use an AI chat for") will not give one, so the first check in the first lesson fails. | Old `training_lessons.py` STARTER s1 check, quoted above. | **Fixed.** Check now "Look for one thing in it you would check before using it", as steps 2 to 4. Shorter check matched. Test `test_each_check_and_fix_fits_what_the_step_sends`. |
| P2-02 | wrong | Starter, step 2: "Copy one line from step 1. Swap "a small business"...". Only line A says "a small business". | DEMO-02 text, step 2 Do lines. | **Fixed.** "Copy line A from step 1." Same test (errored before: no `s2_do`). |
| P2-03 | wrong | Privacy shorter check: "look for any name or number. None means it passes." Every ready line holds a number ("30 minutes", "Under 40 words"), so it always fails. | DEMO-02 lines 153 to 155 and 219 of the page text. | **Fixed.** "any name, address, phone number or money amount". Same test. |
| P2-04 | wrong | Repeat jobs, steps 3 and 4: fix line says "send line B again". Those steps send no line B (step 2's check is shared with 3 and 4). | DEMO-02 page text lines 508 and 524. | **Fixed.** "in the same chat, send "Put [brackets] in place of every detail that changes."" Same test. |
| P2-05 | untidy | Asking well, line C asks the AI to ask questions first, so Check this (kind, length, tone) cannot pass on the first answer. | Ready line C, step 1 check. | **Fixed.** Check adds "If you sent line C, answer its questions first." Same test. |
| P2-06 | wrong | Voice, line A asks for a reply about "what time we open tomorrow". The AI does not know the hours and will make one up, the fault lesson 1 warns about. | Ready line A, voice lesson. | **Fixed.** Line A is now a call-back reply with no facts to invent. Same test. |
| P2-07 | untidy | Ongoing work, step 1 fix: "add "Use exactly that number."" The line asks for 3 to 5, not one number. | Step 1 fix. | **Fixed.** "Use no more than 5 steps." Steps 2 to 4 keep "that number of steps" (step 3 gives a number). |
| P2-08 | untidy | Claude page: "How can I create and manage projects?. Or ask". | DEMO-03 page text. | **Fixed.** `training.py` adds no full stop after a title ending "?". Test `test_a_help_page_title_ending_in_a_question_mark_gets_no_full_stop` failed before, passes now. |
| P2-09 | untidy | Policy list: the business's own line ("Alarm and gate codes... (your business)") has no full stop; the template lines do. | DEMO-01 and 02 "What stays out" list. | Roadmap R-16. |
| P2-10 | wrong (Class 5) | The policy wording is template v0.1, not cleared for a paying client. That is said only in a code comment (`training.py` line 19). The page says "your AI policy, section 3" and the builder accepts any client code shaped like CE-XXX-01 (`pack.py` line 22). "Client use waits" is prose, not enforced. | `grep -i 'template\|v0.1\|not cleared'` on the three pages: no match. | Brad's call R-17. |
| P2-11 | untidy | Check 4 (one action per Do line): "Copy line A, paste it and send it" is three. In ongoing, repeat and files lessons. The approved worked lesson pairs only paste and send. | Do-line scan, 7 multi-action lines listed in part 2 notes. | Brad's call R-18. |
| P2-12 | wrong | Files lesson, step 1: "Use a made-up file... saved as its own file." Nothing shows how to make or save a file (check 14). | Files lesson, DEMO-01 and 03. | Roadmap R-19. |
| P2-13 | untidy | "bullets" is never explained (check 8): projects line A, memory lines A and B, ongoing extra line, files line B. | Page text. | Roadmap R-16. |
| P2-14 | untidy | Voice, step 1 check cannot fail: "You find one or two phrases to change, or none at all." | Voice lesson step 1. | Roadmap R-16 (improvement). |
| P2-15 | wrong (check 21) | Still true: voice, projects and repeat lessons, and two come-back answers, rely on "the one place your business keeps things it reuses". No setup step makes it. | `training_lessons.py` line 11 `KEEP`, used in 4 lessons. | Already Brad's call R-04. |
| P2-16 | wrong | DEMO-03 has no signed AI policy, so the privacy lesson waits, but eight other lessons go ahead and put work into the AI first. That breaks the saved service order (make safe, then train). | DEMO-03 "Not in your plan yet": "What can go into the AI: after your AI policy is signed." Lessons 1 to 8 still print. | Brad's call R-20. |
| P2-17 | untidy | Fresh machine: `SET_UP_PYTHON.command` finds no brand fonts in a new worktree (git-ignored), then copies a fallback font from a Codex app cache. A Mac without Codex stops there with exit 1. It also does not fetch the logo or the design sqlite file. | Clean worktree run: "Brand fonts were not found. Reports fall back to Liberation Sans"; `.venv/fonts` holds `LiberationSans-*.ttf` from `~/.cache/codex-runtimes/...`. | Roadmap R-21. |
| P2-18 | untidy | Four loose ends with no owner, found reading the 85 prompts: go-to-market plan never run; cheat sheet PDFs still in the old brand (F4b shelved, 2d828708); setup plan "Output 2, workflow sequences" moved behind training (a4baeebb); form fixes F21 to F24 and T7 named in prompts not in this folder. | Prompt helper table, spot-checked. | Roadmap R-22 (tracking only). |
| P2-19 | untidy | `2026-11-14-BEGINNER_READ_LESSONS.md` line 5 said "243 tests pass". | grep. | **Fixed** (now 253). |
| P2-20 | untidy | Do lines show numbered squares with a pointer cursor but no tick box; the saved guide-layout rule asks for a tick box per line. | `pack.py` lines 377 to 384; `training.py` line 255 drops the box space. | Roadmap R-16 (improvement). |

## Checked and held (each tried to break)

- **Look-back chain with gaps.** Script compared each lesson's look-back to the previous shown lesson's come-back, on all three pages (DEMO-02 leaves out 4 lessons, DEMO-03 leaves out 1): 23 of 23 match, each lesson 1 says "First lesson". Re-run on rebuilt pages: 23 of 23.
- **Structure (checks 1, 2, 5, 10, 11, 13, 14 must-include, 15, 16, 17, 18, 19, 20).** Script over 23 lesson copies: no fail. Most Do lines per step: 5.
- **Every "If you do not see this" fix** read: none sends the person to anything private or outside their work account. Faulty ones are P2-01, P2-04, P2-07.
- **Reading level.** textstat 0.7.13, Flesch Reading Ease and Flesch-Kincaid grade per lesson: lowest ease 85.6 (Repeat jobs, grade 3.7), highest 94.9 (Ongoing work, DEMO-03, grade 2.3). All "very easy". Average sentence 9.0 to 10.8 words.
- **NZ English, dashes, emoji.** 0 em or en dashes, 0 emoji in the three pages' full source; the only US spelling is "Personalization", a ChatGPT menu name.
- **No teal, no Arial.** Tide (#005860) is declared in `pack.py` line 341 but never used (`var(--tide)`: 0). Fonts are PP Frama and PP Neue Montreal; Arial shows only as the system fallback (R-03).
- **Records.** Every backticked path in `NEXT_SESSION.md`, `PROJECT_MANIFEST.md`, `NEXT_SESSION_MANIFEST.md`, the roadmap and all 14 Nov prompts and checkpoints: 675 resolve here, the rest on another branch or in the main folder, none nowhere. 36 commit hashes: 0 missing (27 sit on other branches, all in the task history). Counts re-run: 251 tests (before fixes), 15 roadmap rows, A2-01 to A2-20, cards Claude 0.8 and ChatGPT 1.9.
- **Git state.** `revisions/CE-FORMCONTEXT-20261113/screenshots/debug-start.png` is untracked and not ignored (`git check-ignore`: exit 1). It is a debug leftover from 13 Nov; not committed and not deleted here (deleting is Brad's call; tracked in R-22).
- **Decision IDs.** 47 referenced in 13 and 14 Nov records; every one traced to the commit that first recorded it; 5 of those commits are only on other branches (confirms A2-20: no decision log here).
- **Prompt files.** 85 read by a helper: 72 done, 11 replaced, 2 live, 0 wrong; 4 verdicts re-checked against git and checkpoints, all held. 52 unmarked files now carry the done or replaced line; only the two live prompts are unmarked.
- **Task history (R-07, F11).** 18 entries added to `NEXT_SESSION_MANIFEST.md`, each naming its commit; every hash re-checked as on this branch.
- **Fresh machine ("seven failures", 3706b314).** Clean worktree from HEAD: no `.venv`, no brand fonts, no logo, no design sqlite. After `SET_UP_PYTHON.command` (needs internet for 4 pinned packages): 251 tests, 2 errors, exactly the logo and the sqlite file. After copying those two from the main folder: 251 pass. The story holds, with P2-17's font caveat.

## 21 checks by lesson (rebuilt pages)

Y = yes, N = no (finding named). Lessons: St starter, Pr privacy, Vo voice, Pj projects, Me memory, As asking, On ongoing, Re repeat, Ch checking, Fi files. Checks 1, 2, 5, 10, 11, 13, 15 to 20 were scripted; the rest read.

| Check | St | Pr | Vo | Pj | Me | As | On | Re | Ch | Fi |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 goal line | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 2 look back | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 3 one habit | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 4 one action per line | Y | Y | Y | Y | Y | Y | N P2-11 | N P2-11 | Y | N P2-11 |
| 5 five lines or fewer | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 6 card lines | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 7 plan states, devices | Y | Y | Y | Y | Y | Y | Y | Y | Y | N R-05 |
| 8 words explained | Y | Y | Y | N P2-13 | N P2-13 | Y | N P2-13 | Y | Y | N P2-13 |
| 9 pictures | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 10 example first | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 11 ready lines | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 12 your business, I don't know | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 13 only after step N | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 14 nothing not shown | Y | Y | Y | Y | Y | Y | Y | Y | Y | N P2-12 |
| 15 real job, leave out | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 16 where you start | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 17 own check | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 18 expected and one fix | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 19 stuck path | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 20 come back, done once, box | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y |
| 21 no unmade setup | Y | Y | N P2-15 | N P2-15 | Y | Y | Y | N P2-15 | Y | Y |

Notes: check 7 "N" on files is R-05 (no device lines are printed; only the files lesson names a screen that differs by device). Check 12 "Y" holds only for the "your business" half; the "I don't know" half is not built (R-05) and no lesson here meets that case. Before this session's fixes three cells were "N": St check 17 (step 1 check could not pass on line A), Pr check 19 (shorter check always failed) and Re check 18 (fix named a line B the step never sent).
