# AI policy (staff agreement): template

6 November 2026, 11:55 PM NZDT. Version 0.1. Status: Approved as a master standard 7 November 2026 (D-AIPOLICY-B1-20261107). Not cleared for a first paying client until Brad confirms his own assessment.

In plain words: this is the reusable AI policy Clarity Engine drafts for each client in stage 2. Part A tells whoever fills it in what to ask and write. Part B is the policy the team reads and signs. Filled example: [example/AI_POLICY_EXAMPLE_BUILDER_v0.1_Review.html](example/AI_POLICY_EXAMPLE_BUILDER_v0.1_Review.html). Sources, requirements and checks: [BACKGROUND.md](BACKGROUND.md).

## Part A. Filling it in

Fill this in from the setup plan and the owner's answers. Do not invent answers. If something is not known yet, leave the field marked and ask the owner before the team signs.

| Field | Ask this | Write down this | If it's missing |
|---|---|---|---|
| `{{business.name}}` | What name does the team know the business by? | The trading name. | Use the name on the setup plan. |
| `{{business.owner_name}}` | Who decides what happens if something goes wrong? | First name the team uses. | The owner. Do not name anyone else without the owner saying so. |
| `{{policy.contact_name}}` | Who should people ask before trying something new? | One first name. Often the owner. | Use the owner. |
| `{{policy.tools}}` | Which AI accounts did we set up for work? | Product and plan, one per line. Example: "ChatGPT Business". | Stop. The policy cannot be signed until the work accounts exist. |
| `{{policy.ok_examples}}` | What will people use AI for, from the setup plan? | Three to five everyday tasks in the team's own words. | Use the tasks agreed in the setup plan. Do not add new ones. |
| `{{policy.never_in_business}}` | What would hurt the business if it got out? | Two to four things, such as margins or supplier prices. | Ask the owner. "I don't know yet" means leave the line out and come back to it. |
| `{{policy.checks}}` | For each task, who reads the AI's work before it is used? | One row a task: what it's for, who checks. | No checker named means that task is not ready. Leave it out. |
| `{{policy.kept_human}}` | What should never be done with AI here? | Short list, such as pricing or measuring. | Use the "keep it human" steps from the workflow map. |
| `{{policy.version}}`, `{{policy.start_date}}` | When does this start? | Version 1 and the date the owner signs. | Use the owner's signing date. |
| `{{policy.review_date}}` | When will we look at it again? | A date no more than six months away. | Six months from the start date. |

Check this before the team sees it:
1. Every field is filled, or the line is removed with the owner's agreement.
2. Every task in "Who checks" has a named person or role.
3. The accounts listed are the ones actually set up and checked (security baseline S03 and S05).
4. The owner has read it and agreed it, before anyone else signs.

## Part B. The policy

The text below is what the team reads. Keep it to two printed pages. Do not add codes, sources or tracking to it.

---

# {{business.name}} AI policy

How we use AI at work. Version {{policy.version}}, from {{policy.start_date}}.

AI can save us time on writing and admin. It can also get things wrong, and anything we type into it leaves our hands. This policy says what goes in, what stays out and who checks. It applies to everyone who does work for {{business.name}}.

## 1. Use our work accounts only

- Use AI for work only in these accounts:
  {{policy.tools}}
- Sign in with your work email.
- Don't use a personal account, a free app or a browser add-on for work.
- Ask {{policy.contact_name}} before you try a new AI tool.
- Ask {{policy.contact_name}} before you connect AI to email, files or other software.
- Keep your login to yourself, and use the two-step sign-in.

Good to know: our work accounts are set up so our information isn't used to train the AI. Personal and free accounts often are, unless someone has switched it off.

## 2. What goes in

These are fine to use with AI:

- {{policy.ok_examples}}
- Our own templates, examples and wording.
- Information that is already public, like our website.

## 3. What stays out

Never put these into AI:

- Passwords, login codes and security answers.
- Bank account, card and payment details.
- IRD, driver licence and passport numbers.
- Anyone's health information.
- Staff pay, performance or personal matters.
- {{policy.never_in_business}}
- Anything a customer asked us to keep private, or a contract says stays confidential.

Customer details: use only what the task needs. A first name, or "the customer", is often enough. Leave out addresses, phone numbers and emails unless the task can't be done without them.

Not sure? Leave it out and ask {{policy.contact_name}}.

## 4. Who checks

AI can sound sure and still be wrong. A person reads everything before it is used.

- Check names, numbers, dates, prices and anything we promise.
- AI never sends, pays, signs or agrees to anything for us. A person does.
- Decisions about people are made by people, not AI.

| What it's for | Who checks |
|---|---|
| {{policy.checks}} | |

We don't use AI for: {{policy.kept_human}}

## 5. Be honest about it

- If a customer asks whether we use AI, tell them: yes, to help with writing, and a person checks it.
- Don't use AI to make anything that misleads people.

## 6. If something goes wrong

Speaking up quickly matters more than the mistake.

If something went in that should have stayed out, or AI work caused a problem:

1. Stop. Don't share it any further.
2. Tell {{policy.contact_name}} the same day.
3. Write down what went in, which account, and when.

{{business.owner_name}} decides what happens next, including whether anyone else must be told.

Good to know: if personal information gets out and could cause someone serious harm, the business must tell the Privacy Commissioner and the people affected. See privacy.org.nz.

## 7. Agreement

- {{business.owner_name}} reviews this policy by {{policy.review_date}}.
- We review it sooner if we add an AI tool or change how we use it.
- Questions any time: {{policy.contact_name}}.

I have read this policy, asked about anything I wasn't sure of, and I agree to follow it.

Name: ______  Date: ______

Agreed for {{business.name}} by {{business.owner_name}}. Date: ______

Prepared with Clarity Engine.
