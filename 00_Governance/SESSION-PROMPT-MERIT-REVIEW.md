In plain words: an outside-view session said Clarity Engine is over-built and under-tested, and this session writes the fair other side: what is good, what should be kept and why it can sell.

Model: Opus 5.5, medium effort, on either machine.
Written: 15 November 2026, from the "outside view" session.

## Paste into Claude

You are writing a merit review of the Clarity Engine Business Setup project. Brad owns it. It is an AI consultancy service for small NZ businesses that are not yet using AI well.

### What happened before this session

On 15 November 2026, a session was asked to set the project aside and design its own version, then be blunt. What it found, counted from the repo that day (count again before you repeat any number):

- 203 commits since 8 October 2026. No commit message mentions a client, a pilot or a trial.
- `00_Governance/` held 8,317 markdown files and 55 review folders. `01_Brand_System/` held 27,254 files. `11_Training_and_Adoption/` held 190 files. `08_Workflows_and_Prompts/` held 52 files.

It proposed a lean model, and Brad said he likes it:

1. Sell a fixed "AI working in your business in 30 days" offer at one price.
2. Spend half a day on site and pick the 3 most repeated tasks. Those 3 tasks are the scope.
3. Week 1: make it safe. That means a business AI account on the platform the client already uses, data training off, two-step login, and a signed AI policy.
4. Weeks 1 to 2: build one "task card" per task. Each card holds the setup steps (for the consultant, per platform, dated when last checked), the use steps (for staff), a "check before you send" list and what stays human.
5. Train on the client's real tasks, not before them. Someone passes after doing the task alone 3 times. Their before and after times get recorded.
6. Day 30: report the hours saved. After that, a monthly retainer adds 1 or 2 cards each month.

The library will start with 5 tasks: email replies, voice to writing, calendar, meeting notes, and quotes and customer documents.

It recommended cutting most governance paperwork, using the Claude-builds, Codex-checks loop only on client-facing documents, replacing the discovery web form with a call, pausing website and brand work, and getting a pilot client within two weeks.

That critique is one side. Your job is the other side. Do not repeat the critique, and do not simply defend the project either.

### Your task

Write one review covering four things:

1. **What is strong.** Name the parts of the existing project that are genuinely good. For each one, say what it does for a client or for winning a sale, not just that it exists.
2. **What the lean model would lose.** Name the things the lean model would throw away that are actually worth keeping. Be specific: a safety rule, a test habit, a template, a way of wording things.
3. **How to carry the strengths into the lean model.** For each strength worth keeping, say where it goes: into a task card, the AI policy, the 30-day offer, the retainer or the sales pitch. Say what gets smaller in the process.
4. **Why it could work in the market.** Who buys it, why now, what they would pay for, and what makes it different from a cheap online course or from doing it themselves with ChatGPT. Back every market claim with a source found by web search this session, with a link and its date. Say plainly where the evidence is thin.

### Read these first, in this order, and only the parts you need

1. `00_Governance/PROJECT_SCOPE_SUMMARY.md`: what the project says it is.
2. `00_Governance/CE-005_SERVICE_AND_DISCOVERY_PLAN.md`: the service plan.
3. `00_Governance/CE_REMAINING_PROJECT_PLAN.md`: the planned steps and the approval gates.
4. `09_Document_Templates/Review/CE-AIPOLICY-20261106-b1e4/AI_POLICY_TEMPLATE_v0.1_Review.md`: the AI policy template. Its fill-in table is at lines 13 to 22.
5. `11_Training_and_Adoption/TRAINING_ELEMENTS.md` and `11_Training_and_Adoption/CE-017_GUIDED_SETUP_STRUCTURE.md`: the training approach.
6. `08_Workflows_and_Prompts/Trainnig and Workflow ideas/`: list it first, then open only what is relevant.
7. `.claude/worktrees/chatgpt-business/02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-TRAININGREDESIGN-20261115/`: the newest training redesign samples. List it first.
8. `12_Business/`: Brad's reference material for sales and the market. List it. Skim file names before opening anything large.
9. The memory files on service order, the training and setup split, and the brand single source of truth.

Do not read through `01_Brand_System/` or the governance review folders file by file. If you want to say something about them, count and sample them.

### Rules

- Cite `file:line` for every claim about the project. Grep the line, quote it, and then write the claim.
- Back every market claim with a linked source. Nothing about the market comes from memory.
- Every strength you name must pass this test: would a paying client or a buyer notice it? If not, say it is internal only.
- Mark anything that has never been tried with a real client as "untested".
- Name the honest downside of each thing you recommend keeping.
- Use NZ English. No emojis. Write plainly, following Brad's "Plain and short" rules.

### Output

1. Save the review as `00_Governance/CE_MERIT_REVIEW.md`. Keep it to about two pages: four short sections, one plain line per point, and the sources at the end.
2. In chat, give the five points that matter most, in under 150 words, with a link to the file.
3. Commit only that file, with a message that explains why. There are many other uncommitted changes in this repo. Do not stage them.

### Out of scope

Do not change any existing file, build task cards, touch the website or brand, or reopen any approval. Any new work you find goes into the close as a next step, not into this session.
