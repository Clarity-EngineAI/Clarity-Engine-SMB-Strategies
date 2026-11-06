# Workflow map and AI-fit rating: template

7 November 2026, 1:05 AM NZDT. Version 0.1. Status: Review (not yet a master standard; Brad approves).

In plain words: the workflow map shows one piece of a client's main work, step by step, and rates each step for how well AI fits. Part A tells whoever makes the map what to ask, how to rate each step and what to check. Part B is the map the owner reads. Filled example: [example/WORKFLOW_MAP_EXAMPLE_BUILDER_v0.1_Review.html](example/WORKFLOW_MAP_EXAMPLE_BUILDER_v0.1_Review.html). Sources, requirements and checks: [BACKGROUND.md](BACKGROUND.md).

## Part A. Making the map

When: make the first map, of the main work, during the business assessment. The AI policy and the setup plan both use it. In stage 5, map more of the work alongside the roadmap.

Make the map with the owner, from the business assessment answers. Do not invent steps, people or tools. If something is not known yet, write it under "Still to find out" and ask.

### A1. Choose the work to map

- Ask the owner: "What's the work that keeps the business going, from start to finish?" For a builder, that is usually from enquiry to paid invoice.
- Map one piece of work at a time. Start with the one the owner names first.
- Write down where it starts and where it finishes, in the owner's words.
- If the owner can't choose, use the work that came up most often as slow, repeated or frustrating in the assessment answers.

### A2. Each step

Write the steps in the order they happen. Use the team's own words for each step. Aim for 5 to 10 steps. Split a step if two different people do it; join steps if the same person does them together.

| Field | Ask this | Write down this | If it's missing |
|---|---|---|---|
| `{{step.name}}` | What happens next? | A short name in their words. Example: "Site notes to job note". | Ask the person who does it. |
| `{{step.who}}` | Who does this step? | A role, not a name. Example: "Office". | Leave it unrated and list it under Still to find out. |
| `{{step.how_often}}` | How often does this happen? | Their words. Example: "Most days". | "Not known yet". Don't guess a number. |
| `{{step.tool_now}}` | What do you use for it now? | Software, paper or phone. Example: "Estimating spreadsheet". | "Nothing yet" is a fine answer. |
| `{{step.in}}` | What do you start with? | What goes in. Example: "A voice memo or rough notes". | Leave it unrated and list it. |
| `{{step.out}}` | What do you end up with? | What comes out. Example: "A tidy job note". | Leave it unrated and list it. |
| `{{step.checker}}` | Who looks over it before it's used or sent? | One role. | No checker means AI can't be used on this step yet. List it. |
| `{{step.private}}` | Is there anything here that must not leave your systems? | What stays out of AI. Example: "The client's address stays in the job system". | "Nothing sensitive needed", only if the owner says so. |
| `{{step.if_wrong}}` | What happens if this goes wrong? | The cost or harm in plain words, and who catches it. | Ask. This decides the rating. |

### A3. Rate each step

Ask these four questions in order. The first "yes" gives the rating. Write one line saying why.

1. **Is this step where something gets decided: a judgement on site, a price, a promise to a customer, or a decision about a person? Or does it need information that must stay out of AI and can't be left out?**
   Yes: **Keep it human.** AI stays out of this step.
2. **Does software the business already pays for do this step, or could it with a setting?**
   Yes: **Use your software.** AI isn't needed here.
3. **Will the AI's draft tell someone outside the business facts, prices, dates or promises they will rely on?**
   Yes: **Fit with checks.** AI drafts. A named person checks facts, money and promises before anything is sent.
4. **Otherwise: Good fit.** AI drafts. A person checks quickly.

Writing up a decision is not the same as making it. A variation note can be Fit with checks, because the price and the customer's sign-off stay with people.

Rules:
- A step with a missing who, in, out, checker or if-it's-wrong answer is **Not rated yet**. List what to ask under Still to find out. Never guess a rating.
- No rating ever lets AI send, pay, sign or agree to anything. A person does that, as the AI policy says.
- If a step could be two ratings, use the more careful one.
- A rating is a suggestion. It does not set anything up. Each change goes in the setup plan and waits for the owner's yes.
- Where to start: suggest one or two Good fit steps that happen often and are quick to check. Don't promise time saved.

### A4. Check this before the owner sees it

1. Every step has who, in and out, or is listed under Still to find out.
2. Every Good fit and Fit with checks step names who checks.
3. Nothing listed under "Stays private" appears in that step's "In".
4. The counts in the summary match the ratings in the steps.
5. Every Keep it human step also appears in the AI policy's "We don't use AI for" line.
6. No time savings, prices or results are promised.
7. No codes, sources or tracking appear in Part B.

### A5. Where the map is used

- AI policy: Good fit and Fit with checks steps fill "What goes in" and "Who checks". Keep it human steps fill "We don't use AI for".
- Setup plan: which tasks the AI accounts are set up for.
- Training: the first lessons come from the suggested starting steps.
- Roadmap: steps rated Use your software or Keep it human are not roadmap projects. Larger jobs found while mapping go on the roadmap, each scoped and quoted on its own.

## Part B. The map

The text below is what the owner reads. Keep it to three printed pages or fewer. Do not add codes, sources or tracking to it.

---

# {{business.name}} workflow map

From {{map.start}} to {{map.finish}}. Version {{map.version}}, {{map.date}}.

We mapped this work with {{business.owner_name}}, step by step, and rated where AI helps and where it stays out. Nothing changes until you agree.

## 1. At a glance

{{map.step_count}} steps: {{map.counts}}.

What the ratings mean:
- **Good fit:** AI drafts, a person checks quickly.
- **Fit with checks:** AI drafts, a named person checks facts, money and promises.
- **Keep it human:** judgement, money and promises stay with people.
- **Use your software:** software you already pay for does this.

| Step | Who | Rating |
|---|---|---|
| {{step.name}} | {{step.who}} | {{step.rating}} |

## 2. Step by step

Repeat for each step.

### {{step.number}}. {{step.name}}

{{step.rating}}. {{step.why}}

- Who: {{step.who}}
- How often: {{step.how_often}}
- Used now: {{step.tool_now}}
- In: {{step.in}}
- Out: {{step.out}}
- Who checks: {{step.checker}}
- Stays private: {{step.private}}
- If it's wrong: {{step.if_wrong}}

For Keep it human and Use your software steps, give only Who, How often, Used now and the reason.

## 3. Still to find out

- {{map.gaps}}

If there's nothing to find out, remove this section.

## 4. What happens next

- Where we suggest starting: {{map.start_with}}
- Agreeing this map doesn't set anything up.
- Each change goes in your setup plan, and you say yes or no to each one.
- AI never sends, pays, signs or agrees to anything for you. A person does.

[ ] These ratings are right for how we work today.

Agreed for {{business.name}} by {{business.owner_name}}. Date: ______

Prepared with Clarity Engine.
