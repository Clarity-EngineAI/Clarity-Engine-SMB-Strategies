Form fit for a solo owner (step 3 of 6): resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

In plain words: step 2 is approved; saved answers are protected. This step makes the form work for an owner filling it in alone.

Model: Sonnet on the Mac (Claude Sonnet 5.5, medium reasoning).
Folder: /Users/admin/Developer/____Clarity Engine Business Setup
Manifest v4.19 REVIEW. Task ID: pick a new CE-S300 ID. Status at start: step 2 (CE-S299-PROTECTANSWERS-20261027-a3c6) APPROVED by Brad on 27 October 2026, D-STEP2-APPROVED-299-a3c6.

# Read first, in this order

1. `WHERE-WE-ARE.md`.
2. `00_Governance/NEXT_SESSION.md` (top entry only).
3. `00_Governance/Reviews/CE-S299-PROTECTANSWERS-20261027-a3c6/CODEX_RESULT_AND_RESPONSE.md` (step 2 result and approval).
4. `00_Governance/Reviews/CE-REVIEW-FORM-GUIDES-20261027-61dj/`, the form findings only.

# Known form problems for this step

- 23 questions say "your facilitator will help", but an owner may be alone.
- The client "Getting started" page opens a sample business, not a blank form.
- Carried from step 2: run the browser tests (`*.cjs`, `*.mjs`) in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/` and look at the new "No extra limits" tick box in a browser. Not done yet.

# Your job

1. Say "About N files, about N minutes, helpers: yes/no. Go?" and wait for Brad's yes. His yes authorises the form fixes listed above and nothing else.
2. Fix the smallest set of wording and flow problems so a solo owner can finish the form. Keep every saved answer.
3. Before changing any code, save the full test run to the review folder and copy every test file you will edit. Then test normal and failure cases after the change; write a Codex check prompt labelled "Paste into Codex". (Lesson from step 2's Codex FAIL 1 and FAIL 2.)
4. Close out, save, write the step 4 prompt. Then stop.

# Rules

- Claude writes shared records directly (D-ROLES-298-dfe8). Claude acts as project manager: at the end, assess Codex's check, recommend whether Brad should approve, and give the next-session prompt. Brad approves the finished step.
- Check `.git/clarity-engine-save.lock` before writing.
- Save on a `claude/` branch per CE-130 v1.1. Form code stays local-only until the older-branch mix-in question is settled.
- Do not touch the guides (step 4) or form-to-guide wiring (step 5).
- Plain NZ English. No em dashes or emojis. Start updates with Done / Next / Decision needed.

# Approval gate

Form changes stay Review until Codex checks them and Brad approves. That does not cover guide acceptance, client release or publication.

Recommended next-session model: Claude Sonnet 5.5.
Reasoning level: medium.
Reason: form wording and flow fixes for a solo owner are standard build work.
