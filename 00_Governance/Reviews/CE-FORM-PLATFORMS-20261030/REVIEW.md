# Discovery form and platform guides: where it stands

CE-FORM-PLATFORMS-20261030. 30 October 2026, Pacific/Auckland. Status: REVIEW. This is a review only. It does not approve any change to the form, the guides or a client account.

## In plain words

The form works and saves answers safely on Brad's Mac. It does not yet make a client pack. The only full guide set is for Claude, and it was written by hand for one made-up business. There is nothing for ChatGPT, Gemini, Copilot or Grok yet.

## 1. Where the form is up to

- The real form is the local build in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/`. It runs on Brad's Mac only, and owners use a view Brad opens for them (D-DELIVERY-303-f1a3).
- Steps 1 to 6 of the 27 October plan are done and in review. The step 6 release check says it is not ready for a client until four human checks run: a screen reader, a beginner read-through, a real owner trial and confirming the sample business is made up (`00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`, "Still not run").
- `FIND_IT.md` line 42 points to the older one-page form (`02_Discovery/Client-facing/Full_Discovery/START_HERE.html`, v0.3 Review). That is not the current form. This needs fixing so nobody uses the wrong one.

## 2. What it actually produces from saved answers

From `outputs.py` and `instruction_templates.py` in the form folder:
- A list of gaps (missing or unknown answers).
- A proposed improvement plan.
- Workflow diagrams, as pictures and PDF.
- Account and project instruction text, filled in from two templates (`05_Instruction_Generators/Review/CE-S232-TEMPLATES-20261023-c9e5/`). The templates name no provider, so the text is the same whatever platform the client uses.
- Review stamps on the instruction text (prepared, reviewed).
- The chosen reply style is shown on the Instruction setup screen. It is not put into the instruction text yet.

It does not produce: a facilitator guide, training areas with lessons and checks, a short client guide, or a record of proposed, approved, done and checked changes.

## 3. What has been tested from start to finish

- 151 automated tests pass. Rerun today with the form's own Python: "Ran 151 tests ... OK".
- One answer, reply style, was chosen, saved, reopened and shown on the Instruction setup screen in a browser (step 5, `CE-S302-CONNECT-20261027-e5a9/REVIEW.md`).
- An owner view was created and checked to hide Brad's admin screens (step 6).
- Nothing has gone from a filled form to a finished client pack. No guide has been tested inside a real provider account.

## 4. What is still manual, incomplete or untested

- The Claude guide pair (five pages in `09_Document_Templates/Review/CE-S258-CHECKLIST-PREP-20261025-d3f8/continuations/2026-10-26-c7d2-full-guide-content/full-pair-v0.2/`) was written by hand for Tūī Bench Workshop. Its own map says "a complete manually authored guide pair does not prove automatic assembly" (`FORM_TO_GUIDE_CONTENT_MAP.md`).
- Claude facts (where settings are, what the plan allows) sit inside the guide wording, not in a separate checked list. They cannot be reused or rechecked on a date.
- The form has no fixed choices for provider, plan, account type or device. The full question list asks "Which plan or subscription do you have?" as free text, so nothing can pick the right guide from it.
- No ChatGPT, Gemini, Copilot or Grok material exists. Searched: the names of all saved files, excluding website, blog, download and image files.
- Human checks from step 6 have not run.

## 5. The five-clients, five-providers problem

The risk is twofold: a client gets steps for a feature their plan does not have, or one client's details end up in another client's pack.

Recommended approach, the simplest one that holds:

1. **One form for everyone.** The business, people, work and protection questions stay common.
2. **A platform profile for each client account.** Fixed choices: provider, plan, account type (personal, business, managed by work), device and app, who controls the settings, and the date it was seen. "I don't know yet" is allowed and shows as a gap.
3. **A platform card for each provider and plan.** A separate, dated file listing each feature (custom instructions, projects or equivalent, memory, files, data-use setting, sharing), where it is, the official help link, the date checked and who checked it. Each feature is marked Available, Not on this plan, or Not checked.
4. **The pack builder only joins the two.** It reads one client record and the one card that matches its profile. A feature marked Not on this plan or Not checked prints as "Not available" or "Check before setting up", never as steps.
5. **One folder and one client code per client.** Every pack page carries the client code and the card's version. The builder refuses to run if the record and card do not match, and a check looks for any other client's name in the pack.
6. **One record of changes.** Each proposed change is listed as Proposed, Approved (by whom, when), Done and Checked. The instruction stamps already in the form are the starting point.

A card is written from research on that provider. It is never a copy of another provider's card with the name changed.

Why this over the alternatives: a separate form for each provider would repeat the common questions five times and drift. One guide with "if ChatGPT, do this" notes all through it would be hard to read and easy to mix up.

Downside: each card must be rechecked when a provider changes its plans. A card older than an agreed age should show a warning.

## 6. Gaps to fix, in order

1. Point `FIND_IT.md` at the current form.
2. Add the platform profile questions to the form.
3. Pull the Claude facts out of the Claude guide into a Claude card, so the existing work becomes the first card.
4. Research and write the ChatGPT card, for each plan Brad sells to.
5. Build the pack from record plus card: facilitator guide, training areas with lessons and checks, proposed instructions, projects, reference files and memory changes, short client guide, and change record.
6. Put the chosen reply style into the instruction text, once Brad agrees the account wording.
7. Run the four human checks still open from step 6.

## 7. Tests that would prove it works

1. Five made-up clients on five providers. Each pack shows only its own client code and card. A search for the other four client names finds nothing.
2. A plan without projects. The pack says "Not available on this plan" and gives no steps.
3. A feature marked Not checked. The pack says "Check before setting up".
4. A card past its recheck date. The builder warns.
5. Change the plan answer, save, reopen and rebuild. The pack changes to match.
6. Record and card that do not match. The builder refuses.
7. Brad follows the ChatGPT guide on his own test account, not a client's, and records what differed.

## 8. ChatGPT as the next full example

Recommended next task: research ChatGPT's current plans and features from OpenAI's own help pages, write the ChatGPT card with dates and links, add the platform profile questions, and produce one pack for a made-up ChatGPT client. Gemini, Copilot and Grok follow the same pattern, one at a time.

## Decision

D-PLATFORMCARDS-20261030: Brad confirmed the recommended path in chat on 30 October 2026 ("Confirm the path"). One common form, a platform profile per client account, a dated platform card per provider and plan, and ChatGPT as the first full example. This permits planning and building the ChatGPT example inside the form's review folder. It does not permit client account changes, release or publication.

## What approval would permit

Approving this review permits planning the ChatGPT example only. Form changes, guide changes, client account changes, release and publication each still need their own approval.

## Not checked in this review

- I did not open the Claude guide pages in a browser or reread them in full.
- I did not check current ChatGPT, Gemini, Copilot or Grok features. That is research for the next task.
- `web/style.css` in the form folder has an unsaved change from another session. I did not touch it.
