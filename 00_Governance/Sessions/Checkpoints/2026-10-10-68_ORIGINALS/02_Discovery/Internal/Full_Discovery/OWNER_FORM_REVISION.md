# Owner form revision

Asset: CE-005-DIS-007. Version 0.2 | Review | 9 October 2026, Pacific/Auckland.
Purpose: make the owner’s first discovery form clear, short and useful before Clarity Engine proposes a plan.
Authority: Brad’s current question-by-question feedback, recorded as D55 / CE-S048. This authorises revision and local checks; final content approval is not confirmed.
Output: `../../Client-facing/Owner_Discovery/START_HERE.html`.
Sources: `owner-questions.json`; preserved v0.1 in CE-S048 originals; D54 audience direction; approved CE-004 discovery/security specifications. The detailed follow-up source is retained unchanged.

## Recommended form structure

Use one owner form with questions that appear when relevant. Keep the separate staff form for individual staff experience. Do not create separate solo-owner and team-owner versions: duplicated questions would drift and require twice the maintenance. Conditional questions require browser checks, which are recorded for this revision.

A business-controlled account does not establish several users. Ask who controls it, then whether other people can use it. Record roles within that account. Create another account entry only for a different AI tool or a genuinely separate account, including a second account with the same provider. No passwords, email addresses or private contents are needed for this inventory.

The form has four sections and 49 possible main/follow-up questions in its source, plus six folded note-handling fields. It shows only relevant questions. The source count includes optional paid-plan, manager, users, team, privacy, other-choice and selected-task details; it is not a required-answer count or a completion-time estimate. Question numbers adjust as questions appear. Use stable source IDs for tracking.

## Brad’s feedback and the resulting changes

Numbers below refer to v0.1. Brad used Q22 twice in his feedback; the task wording, rather than the repeated number, resolves the reference.

| Original question or area | Result in v0.2 |
|---|---|
| Q6: Which AI tool is this? | Main AI tool used for the business. Short tool-name field; examples beneath it. Additional entries use different wording. |
| Q7–Q8: account type and plan | Compact radio choices for who controls the account and free/paid/unknown. Paid-plan name is a short follow-up only when Paid is selected. Business control is separate from user count. |
| Q9: use | Business work explicitly stated; examples remain beneath the field while typing. |
| Q10: active management | Ask whether someone looks after the account. Define this as checking settings, managing access and handling account problems. Ask who only when Someone else is selected. |
| Q11: access | Radio answer first. Yes reveals a roles field and a sign-in-method question. Own sign-ins and shared sign-ins are distinguished without requesting credentials. |
| Add AI account | “Add another AI tool or separate account”, with a short explanation. Each added entry has Remove this account. Removal offers Undo beside the affected area. Staff do not need a repeated account entry. |
| Q12–Q13: successes and difficulties | Ask what they use AI for that works well and which tasks they find challenging when using AI. |
| Q14: other tools | Ask for each software tool’s name, with familiar examples. |
| Q15: storage | Checkboxes for computer, Google Drive/Workspace, OneDrive, SharePoint/Microsoft 365, Dropbox, server/shared drive, paper, other and unsure. More than one can apply, so radio buttons would force a misleading answer. |
| Backups | Separate multi-select question for external drive, online/offsite copy, IT-company management, internal management, no known backup and unsure. Management arrangements alone do not prove recovery works. |
| Q16: missing/outdated | Specify business records: missing job notes, hard-to-find records, old prices or conflicting templates. “Nothing comes to mind” is a valid answer. |
| Q17: private information | Ask what kinds might need protection. Examples include customer pricing/details, staff contracts/pay, bank details and confidential agreements. Types only; uncertainty is allowed. This is a starting view, not a complete privacy classification. |
| Q18: previous sharing | Specify information put into an AI tool, including past use. Give public website, customer email, quote and job-note examples. None/unsure are valid. Retain this even with no current AI use. |
| Q19: concerns | Yes/no/unsure, then a short concern field only for Yes. Leave private contents out. |
| Team sharing | Ask whether other people use AI. For businesses with other people and known team/account use, show guidance and awareness questions separately. A policy is not proof of checking. Awareness options cover checking, partial knowledge, trust without checks, no knowledge and unsure. Hidden for Just me, even where an outside helper can access the account. |
| Q20: help | Explicitly ask who helps with AI-account and computer issues. |
| Advice question | Add yes/no/unsure about receiving advice on changes to the business’s AI setup, followed by who if Yes. |
| Q21 / approval authority | Explicitly ask who can approve changes to the business’s AI tools. The answer grants no permission to act. |
| Q22: repeated work | Separate task entries with Add another task, Remove and Undo. Gather several tasks without repeating the business/account sections. |
| Q23: tackle first | Choose from the entered task list: which would be most useful to make easier? Offer Choose together at the meeting and Another task. No AI knowledge is assumed. |
| Q24–Q28: task details | Show current steps, information sources, risks, frequency and estimated duration after choosing a task. Keep details for each task separately when switching. |
| Q26: things going wrong | Explicit task-specific wording and familiar examples. |
| Q29–Q30: improvement and ideas | Separate desired improvement from any ideas for getting there. The second is optional. No knowledge of AI solutions is needed. |
| Q31: people and checks | Ask who does each part and who checks the finished work before customer or internal use. “I do it all” is valid. |
| Q32: decisions | Ask what needs a person’s approval before work is used, with concrete examples. |
| Q33: without AI / proposed AI approach | Remove the repeated current-process question from intake. Do not replace it with an assumed AI design question. Clarity Engine develops possible approaches after review. Manual fallback remains a required later assessment check before reliance. |
| Q34: learning | Keep an optional question with examples and an unsure answer. |
| Q35: learning method | Checkboxes for trying with help, written steps, demonstration, another way and unsure. Another way reveals a short field. |
| Q36–Q38: time/budget, exclusions, next action | Remove from initial intake. Explain that Clarity Engine reviews answers and prepares options. The plan, costs, exclusions and permissions are agreed after the options have context. Existing old answers remain in imported-draft history. |

## Interface choices

- Keep the existing restrained typography, spacing, rules and four-section navigation. Use smaller fields for names and growing two-line fields for short descriptions.
- Use visible radio buttons for one answer and checkboxes for several. A dropdown is used for the task choice because it is drawn from the owner’s own list.
- Keep examples beneath text fields. Disappearing placeholder text can help initially, but it cannot be the only explanation once someone starts typing. Labels remain visible.
- Selecting No hides current-use account questions. Prior sharing is still asked later. Switching answers preserves earlier data; a review copy labels inactive answered fields as earlier answers.
- Undo restores the removed entry and its answers during the current open session. Closing the form or opening another draft ends that Undo history. Saved originals remain separate files.
- Saved v0.1 drafts are imported as data, without executing imported scripts. Original questions and answers are preserved in a reference section. Old free-text answers that do not match new radio choices remain editable and visible until the owner selects a new choice.
- Saving a draft preserves all task details. A review copy includes earlier tasks for reference, as well as original answers and separate corrections.

## Facilitator actions

**Ask this:** Agree discussion and note handling before collecting answers. Begin with the business, current tools and information. Let the owner use the form individually or with help. For a solo business, select Just me.

**Check this:** Confirm every relevant AI tool/account is represented. Who controls an account, who can access it, who actually uses AI and who checks sharing are different facts. Do not infer them from a paid plan or “business account”. Owner statements are not verified settings or protections.

**Write down this:** Reuse account and responsibility answers. List several repeated tasks. Choose one to investigate or defer the choice to the meeting. Record unknowns for follow-up in the agreed client location.

**If missing, do this next:** Ask the relevant owner, account holder or computer-support provider for the missing fact. Hold affected collection or action where handling permission is unclear. Do not request private examples, install anything or change accounts to finish the form.

**After discovery:** Clarity Engine assesses suitable options, including a process change or existing software. Prepare a proposed plan with expected work, learning support, costs, exclusions and remaining checks. The business reviews it and separately grants any necessary permission. Before relying on a chosen task, use the full assessment for authoritative sources, exact allowed data/actions, exceptions, evidence, checking, recovery/manual fallback, effort and dated authority. Initial intake does not waive those requirements.

## Checks and limits

CE-S048 fictional checks: solo/team routing, account-control versus user-count distinction, conditional paid/manager/access details, answer preservation, account/task Remove and Undo, separate task details when switching, multi-select/unknown exclusivity, save/reopen, v0.1 import and removed-answer history, malformed import rejection, inert markup, correction saving and acknowledgement reset, keyboard radio use, mobile width and conditional printing. Staff/full-form regression passed. Source maps retain full 137 questions plus 14 setup checks and staff’s 18 questions.

Desktop and mobile screenshots inspected. No participant trial, measured completion time, screen-reader trial, client data, provider/settings verification, account change, installation, sending or production hosting. Next action is Brad’s content/interaction review. Rewritten content stays Review until explicitly approved.
