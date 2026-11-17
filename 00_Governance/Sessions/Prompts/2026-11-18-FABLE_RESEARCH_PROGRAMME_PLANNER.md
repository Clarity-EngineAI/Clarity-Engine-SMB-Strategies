# Research programme planner: one plan, every prompt, and the Opus orchestrator brief

In plain words: before Clarity Engine writes any more guides, it needs proven facts about what Claude, ChatGPT, Gemini and Copilot can really do on the desktop. This prompt asks Fable 5.2 to plan that research, write every prompt Codex will run, and write the brief Opus 5.5 uses to check the results and then build the client materials.

Model: Fable 5.2, max effort, on Mac. Paste into Claude Code.
Folder: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business` (branch `claude/form-platforms-chatgpt-20261030`).
Written: 18 Nov 2026, from Brad's brief of the same day.

---

## 0. Who you are and what this session produces

You are the programme planner. You do not do the research. You design it so that other models can do it to a standard Brad can build a business on.

You produce four things, all as new files. Never overwrite an existing file in this project.

1. **The programme plan**: what is researched, in what order, by which model at which effort, in which tool, and how each result is checked.
2. **Every prompt** the plan needs, one file per session, ready to paste.
3. **Brad's project guide**: the whole project plan as a user guide for Brad, with flowcharts and diagrams, that he follows step by step.
4. **The Opus 5.5 orchestrator brief**: how Opus takes the finished research, checks it, fills gaps, and runs Phase 2 (building the client-facing materials and back-end tooling), passing work to OpenAI models where that saves tokens or adds a second set of eyes.

Stop after these four. Do not start the research yourself, and do not edit the field guides.

This whole programme is planning and new work. Nothing existing is overwritten or changed: not the guides, not the brand files, not the website.

**Session size.** Your plan must also schedule two more design jobs, workstreams F (brand and document template) and G (website). Both are too big to fit into this session alongside the plan. Write their prompts here, recommend Fable 5.2 or Opus 5.5 for each with a reason, and place them in the sequence. If you judge the brand assessment small enough to start here without crowding the plan, say so in the one-page summary and let Brad decide.

---

## 1. Background you need

### The business

Clarity Engine (CE) is a one-person business in New Zealand run by Brad. It sets up AI for NZ small and medium businesses (SMBs), trains their staff, and gives ongoing advice. Service order, always: assess, make safe, train, then workflows. CE never leads by asking a client to pick tasks.

### Why this programme exists

CE has field guides for Claude, ChatGPT, Copilot and Gemini (in `11_Training_and_Adoption/Field_Guide/`) and a storage explainer (`11_Training_and_Adoption/Storage_Explainer/storage_explainer.html`). The explainer's rule: company files live in the company's own storage (SharePoint and OneDrive, or Google Drive). The AI reads from that storage and saves into it. It never holds its own copies.

Updating the guides to that rule stalled on facts nobody has proven. The main one: **can one AI session use the company's shared library folder and the person's own folder at the same time, on the desktop app?** Brad will not write training on an assumption. His words: "we need to be 100% certain about the workflows and validate them as true before we start preparing documentation and training materials for them. If that means more research, so be it."

### Brad's hypothesis to test first

A shared company project that every relevant staff member belongs to, holding the company's instructions, library and capabilities, plus each person's own project tuned to their writing style and work. Test this for each provider. For each one, say whether it works, what breaks, and what the closest working pattern is.

Watch for a trap: "project" means different things. Claude has cloud Projects in claude.ai (shareable on Team and Enterprise) and separate Cowork projects that attach local folders on the desktop. ChatGPT has projects, shared projects and company knowledge. Copilot has notebooks and agents. Gemini has Gems and NotebookLM notebooks. Define each one before comparing them.

### Desktop first

Everything CE builds targets the **desktop apps**, because that is how staff reach internal documents, company storage and local folders:

- Anthropic: Claude Desktop (Chat and Cowork), plus Claude Code where it matters for CE's own tooling.
- OpenAI: ChatGPT desktop app and Codex desktop app.
- Google: Gemini (check whether a desktop app exists; if not, say what the desktop route is: browser, Drive for desktop, Workspace apps).
- Microsoft: Microsoft 365 Copilot in the Windows and Mac desktop apps, OneDrive and SharePoint sync.

Browser and cloud features count only where the desktop route depends on them, or where they replace a desktop gap.

### Facts already checked (18 Nov 2026), to re-verify rather than trust

- Claude Cowork projects let you "Attach the local folders Claude should have access to" and "attach more folders, links, or projects from Chat at any time from the project's settings" (claude.com/docs/cowork/guide/projects). **Not yet proven:** whether a single Cowork task outside a project can use two folders, how shared or synced folders behave, and whether files kept online only (OneDrive Files On-Demand, Drive streaming) are readable.
- A Google Drive file cannot be added to a shared Claude project; shared projects use uploaded files (storage explainer, "Good to know").
- Claude can save into SharePoint and OneDrive only after the Microsoft admin allows it.
- Uploading a file into an AI project makes a copy.
- Gemini in Drive would not create or move folders in Brad's live test (18 Nov 2026).
- The storage explainer's "Sources, checked 18 November 2026" list has the URLs. Start there.

### Read these first, in this order

1. `11_Training_and_Adoption/Storage_Explainer/storage_explainer_source.html` (the approved storage model)
2. `11_Training_and_Adoption/Field_Guide/field_guide_source.html` (the Claude guide, CE's format benchmark)
3. `11_Training_and_Adoption/Field_Guide/GEMINI_FACTS_AND_STEP_MAP.md` (an example of a fact check done well)
4. `11_Training_and_Adoption/Field_Guide/DIRECTION_NOTE.md`
5. `00_Governance/USER_GUIDE_FORMAT.md` and `00_Governance/WRITING_RULES.md`
6. `00_Governance/ROADMAP_TRAINING_PLAN.md`
7. In the main folder (not this worktree), `/Users/admin/Developer/____Clarity Engine Business Setup/`:
   - `00_Governance/CE_REMAINING_PROJECT_PLAN.md`
   - `00_Governance/CE-005_SERVICE_AND_DISCOVERY_PLAN.md`
   - `01_Brand_System/Current/GUIDE_AND_DOCUMENT_STYLE.md`
   - `AGENTS.md` (how Codex works in this project)
   - `12_Business/` (Finance, Marketing, Operations, Sales): skim for what exists, for workstream C
   - For workstreams F and G only (the prompts you write for them should list these): `01_Brand_System/CURRENT_DESIGN_GUIDE.md`, `01_Brand_System/BRAND_REGISTER.md`, `01_Brand_System/Current/`, `01_Brand_System/Website_Mockup_v13_Document_Style/`, `00_Governance/Reviews/CE-WEBSTRATEGY-20261029-4200/WEBSITE_STRATEGY.md`, `09_Document_Templates/`

Skim the field guides for the ChatGPT, Copilot and Gemini versions in the same folder. Read only what you need.

---

## 2. What the research must cover

Group these into workstreams. You may merge, split or reorder them. Say why in the plan.

### A. Provider knowledge, one track per provider

Tracks: Anthropic (Claude Desktop, Cowork, Claude Code), OpenAI (ChatGPT desktop, Codex desktop), Google (Gemini and Google Workspace setup), Microsoft (Copilot and Microsoft 365 setup). For each provider, cover:

1. Plans and prices for business (NZD where published, GST noted), and what each plan unlocks.
2. Desktop app: install, sign-in, what it can reach on the local machine, synced folders, online-only files.
3. Storage: how it reads and saves to SharePoint, OneDrive, Google Drive and local folders. Under whose permissions? Copy or live link?
4. **Multiple folders and shared plus personal setups:** the hypothesis in section 1, tested.
5. Shared environments: how to set up a team correctly (admin console, roles, shared projects or agents, organisation instructions, who can see what).
6. Instructions and memory: personal, project and organisation level, and which wins.
7. Skills, commands, automations, scheduled routines, connectors and agents. What each is called in that product.
8. Agentic integration: what the agent can do alone, approval steps, limits.
9. Privacy and security: training on data, retention, data residency (where data is stored, and whether NZ or Australia is an option), admin controls, audit logs, what CE must switch on or off at setup.
10. Limits: context size, file size, file counts, rate limits, in plain numbers where published.
11. Known failures and workarounds, from the provider and from credible users.
12. Roadmap: announced or credibly reported features coming next.

### B. Cross-provider knowledge (General Information)

1. Terminology businesses should know: tokens, context window, memory, project, agent, autonomous agent versus standard agent, connector, MCP, skill, hallucination, prompt injection, and any others you find.
2. Prompting best practice, agnostic and per provider.
3. Prompt library: agnostic prompts, plus prompts specific to each provider.
4. Examples of best-practice use, and proven workflows businesses run, each written as CE setup steps and then a client user guide.
5. Themes: what current best practice for businesses using AI has in common across sources.
6. Where we are heading: what is coming, what to prepare for, what to keep in mind as the tools change.
7. Training best practice: what works for teaching adults to use AI (self-paced courses, handouts, live sessions, video, paid courses), with evidence.
8. Delivering information through many kinds of media, not just written copy: diagrams, screenshots, short video, interactive checklists, live demos.
9. NZ AI policy development: best-practice approach for a NZ business's AI policy. Check the Privacy Act 2020, the Office of the Privacy Commissioner's AI guidance, the NZ Government's public-service AI framework, and any newer guidance. Quote the current official versions.
10. NZ privacy and security: best practice and must-do setup for an SMB, kept apart from what is merely recommended.

### C. Clarity Engine business

1. Pricing for CE's services: setup, staged rollout, ongoing training, advice retainers. NZ market rates with sources.
2. New revenue that scales: templates, online courses, paid downloads, memberships, anything one person can sell to unlimited buyers.
3. Financial plan for a one-person business: billing, cash flow, what to automate.
4. Client management framework: sales, marketing, delivery, upsell, support, admin, and a tool for running it all. Compare real tools and say which suits a one-person operator.

Workstream C depends on Brad's own numbers (hours available, income target, costs, current clients). List the inputs you need from him in his project guide. Never invent them. Where a figure is assumed, label it as an assumption.

### D. Instructional writing standard (run this early, before anything is written for learners)

Brad has struggled to get LLMs to write training material properly. They drift into paragraphs, explain instead of instruct, and write as if the document were selling something. CE's guides teach people how to do things. The output must be clean, professional instructional design, the standard of a top software manual or a good airline checklist.

This workstream needs a deep assessment, not a style sheet off the top of a model's head:

1. Research current best practice in instructional and procedural writing, with sources. Starting points to verify and quote: minimalism in technical communication (John Carroll), task topics in DITA, the procedures sections of the Microsoft Writing Style Guide and the Google developer documentation style guide, Mayer's multimedia learning principles, cognitive load research, action mapping (Cathy Moore), plain-language standards (including NZ's Plain Language Act 2022). Add better sources if you find them.
2. Read CE's existing rules and make the standard agree with them or say where it should change them: `00_Governance/USER_GUIDE_FORMAT.md`, `00_Governance/WRITING_RULES.md`, `11_Training_and_Adoption/Field_Guide/DIRECTION_NOTE.md`. Known CE rules: numbered action lines, one action per line, a "You should see" check after each step, a Done tick per step, no explaining paragraphs, plain "1." numbers, NZ English.
3. Produce **CE's Instructional Writing Standard**: one document covering each kind of content CE makes (step-by-step guide, quick reference card, explainer for a business owner, slide, video script, prompt library card, glossary entry). For each: its purpose, its structure, its line and length limits, and what it must never contain.
4. **Do and don't examples, side by side**, for every rule. Each "don't" is a real failure mode written the way LLMs actually write it (a paragraph where steps belong, a sales line, a hedge, a stack of reasons, a step with two actions, a vague "navigate to"). Each "do" is the same content fixed.
5. **A mechanical check.** Prose rules alone have not held, so specify checks a script can run over any guide: paragraph length in step sections, more than one verb per action line, lines that do not start with an action or a place, banned marketing and filler words, missing "You should see" per step, sentence length. Write the specification; Phase 2 builds the script.
6. **A self-check every writing prompt must include**, so the model reviews its own draft against the standard before handing it in, and reports what failed and what it fixed.

Every Phase 2 prompt that produces learner or client material must load this standard, include its do and don't examples, and run the mechanical check before the work counts as done. Codex is a good second reviewer for this check.

### E. Areas Brad did not list that you should consider

Add any that earn their place, and say why. Candidates: staff offboarding (what leaves with a person), backup and recovery, data residency, shadow AI (staff using personal accounts), measuring adoption and return on investment, accessibility, Māori data considerations, insurance and liability, CE's own terms and disclaimers, incident response, vendor lock-in and how to leave a provider, cost per seat compared across providers.

Also plan for these, which Brad has not asked for but the programme needs:

1. **Keeping it current.** The products change monthly. Who re-checks each topic after the programme ends, how often, and how a change flows into the guides.
2. **A decision log.** One file recording each approved decision (brand, template, writing standard, offer), so settled choices are not reopened. This is the cure for going round in circles.
3. **A budget and stop rule** for each phase: the most time and usage it may take before Brad reviews.
4. **A pilot.** Run the first setup playbook and guides with one friendly client before selling them.
5. **CE uses it first.** Brad's own business runs on the same setup, which proves the workflows and supplies the screenshots.
6. **The assess stage.** CE's service starts with assessing a client. Plan the discovery questions and assessment tool that come before setup.

### F. Brand assessment and the CE document template system

Brad's words: "We are building a solid base once and for all and going to get this thing right finally. No more going round in circles with document design, copy quality and style."

**Do not follow the project's current branding rules.** Assess them instead. This overrides the project's usual rule that brand choices come only from `01_Brand_System/Current/`. The output is a proposal for Brad to approve. Nothing in the brand folder changes.

1. **Assess the current brand as it stands:** logo, colours, fonts, the document and guide style, the slides, and how consistently they are used across the project's real documents. Say what works, what does not, and why, against professional brand and document-design practice, with sources. Recommend changes, each with its reason and its cost to apply.
2. **Design the CE document template system.** One base template every CE document uses, showing every element that can appear, each with the rules for its use: title block, document label, headings, body text, numbered steps, "You should see" check, Stop and safety note, tip, table, copy box for prompts, diagram frame, screenshot with step caption, glossary entry, prompt card, research credits, footer, page numbers, version and date.
3. **Provider marking.** A document about one provider carries that provider's logo at the top right and a clear label saying which provider and product it covers (for example "Anthropic: Claude Desktop and Cowork"). Use official logo files from each provider's brand or press page.
4. **Colour code per provider**, so Brad can tell at a glance which provider a document covers: one colour each for Anthropic, OpenAI, Google and Microsoft, plus one for General Information and one for CE's own business documents. Colour is never the only signal; the label and logo carry it too. Check every colour for contrast (WCAG AA) and for colour-blind readers. Say whether to echo each provider's own colours or keep CE's palette, and why.
5. **Formats.** Decide which formats the template must exist in, from how CE works and what clients use: likely HTML (guides in a browser), Word and Google Docs, PowerPoint and Google Slides, and PDF for print. Specify each. Phase 2 builds them.
6. **Client branding.** Decide how a document looks when CE delivers it to a client's staff: CE-branded, client-branded, or co-branded. Recommend one with reasons.
7. **The template specimen:** one page that shows every element in use with its rule beside it, in every provider colour. This is the reference all Phase 2 work is checked against.

The writing inside the template follows workstream D. F and D together make one standard: how it looks and how it reads.

### G. Website assessment

Assess the Clarity Engine website: its strategy, the offer, the content, the design, and what to improve or add. Brad is open to a restart with a new look and a fully rewritten content strategy if that is the better path.

1. Start from what exists: the v13 home page mockup, the written strategy (not yet approved), and the brand assessment from F. Check for a live site and say whether one exists.
2. Judge it as a buyer would: a NZ SMB owner who is new to AI. Can they tell what CE does, why it matters, what it costs, and what to do next?
3. Compare against credible competitors and good small-consultancy sites, with sources.
4. Recommend one path: keep and fix, or restart. Give the reasons, the cons, and the rough effort.
5. Order matters: the offer and prices come from workstream C, and the look from F. Schedule G's final strategy after both, with an early assessment of the current site allowed before them.

Planning only. No website page changes.


---

## 3. How sure a fact must be

Every claim carries one of these labels:

1. **Verified live**: someone did it in a real account on the desktop app, on a stated date, and kept a screenshot.
2. **Documented**: the provider's current official help page says so. Quote it and give the URL and the date read.
3. **Reported**: a credible third party says so (named expert, reputable publication, a vendor's partner). Give the URL, author and date.
4. **Unconfirmed**: no source found, or the sources disagree. Say what would settle it.

Rules:

1. Nothing below "Documented" goes into a client workflow. Nothing below "Verified live" goes into a step a staff member clicks through.
2. Workflows CE will teach (section 1's two-folder question first) need a **live validation** session, not just research. Plan those sessions. Say which accounts they need (Claude Team, ChatGPT Business, Microsoft 365 Business with Copilot, Google Workspace Business Standard, or trials of each) and who runs them.
3. Date every fact. These products change monthly. Set a re-check date for each topic.
4. When sources disagree, show both and say which is newer.

### Screenshots

Screenshots of the real UI and stepped sequences are wanted. Desk research cannot take them. Only someone in a signed-in account on the desktop can. Decide who does this: Brad by hand, a computer-use agent on Brad's Mac, or a Codex or Claude session with browser control. Check what each tool can actually do, and plan around Brad's time. Screenshots must not show client data, real email or personal details.

---

## 4. What each deliverable looks like

### The knowledge base

The research ends up in five knowledge projects, one per provider plus General Information, and a sixth for processed work:

1. Anthropic
2. OpenAI
3. Google
4. Microsoft
5. General Information (everything that applies to all providers, including sections 2B to 2E)
6. Processed Work (what Phase 2 builds from the research)

Before you fix the format, check the current limits on what a Claude Project, a ChatGPT project and Codex can hold (file count, file size, total size) and design to fit. Recommended default unless the limits rule it out:

1. Markdown is the master format: one topic per file, so a project can hold the topics it needs.
2. Each file starts with a header block: topic, provider, evidence labels used, date researched, re-check date, author model.
3. Each provider has an `INDEX.md` linking every topic. Each topic ends with "Back to index".
4. Each topic file ends with **Research credits**: every source, with URL, author or publisher, and date read.
5. Diagrams as Mermaid in Markdown, so they can be rendered or turned into SVG later. Screenshots as PNG files beside the topic, named `topic-step-01.png` and so on.
6. One glossary per project, plus a combined glossary in General Information.
7. Client-facing HTML is built in Phase 2 from these files, not during research.

Choose a home for it in this project and give the folder map. `12_Business/` already exists in the main folder, so check the top-level names in both the main folder and this worktree and pick a free one (for example `13_Research_Programme/`).

### The project content map

Map exactly what goes into each of the six projects at the end, in two stages:

1. **After Phase 1 (knowledge):** which research files load into the Anthropic, OpenAI, Google, Microsoft and General Information projects.
2. **After Phase 2 (business assets):** which finished assets go where: setup playbooks, client guides, training materials, prompt libraries, policy templates, pricing and service packages, back-end tools, the document template set. Say which project each belongs in, including Processed Work.

For each project: its purpose, its instructions (what the AI in that project should do with the files), the file list, and how it stays inside that product's limits. Show it as a table in the plan and as a diagram in Brad's project guide. Say how a file moves from research to processed work, and who updates a project when a product changes.

### The format reference pack (make this in this session)

Codex sessions need a model to copy, or each one will lay out its findings differently. Make a small pack of examples in the research folder, every file marked at the top "FORMAT EXAMPLE ONLY. Not facts. Do not cite.":

1. One complete topic file in the knowledge-base format: header block, body, "Back to index", research credits, evidence labels in use.
2. One workflow diagram in Mermaid, showing a person, the AI tool, the company library, their own folder and a work folder, with the direction each file moves.
3. One stepped screenshot sequence: numbered action lines, each paired with a placeholder image named `topic-step-01.png` and a "You should see" line.
4. One glossary entry and one prompt library card.
5. One short do and don't pair from workstream D, so the writing standard is visible from the first research session.

Every research prompt points at this pack and says "match this layout". Keep it short. It sets the format, not the visual polish. Polished client-facing explainers come in Phase 2, measured against CE's existing benchmarks: `11_Training_and_Adoption/Storage_Explainer/storage_explainer.html` and the Claude field guide.

### Each research prompt

Every prompt you write must state:

1. Model, effort and tool (for example Codex desktop, ChatGPT deep research, ChatGPT agent, Claude Code), and why that choice is the cheapest one that can do the job.
2. The single question set it answers, and what is out of scope.
3. Which files to read first.
4. Sources: official first, then credible experts. Name the sources to avoid (content farms, undated listicles, AI-written summaries).
5. Output files, names and template.
6. What to do: and what not to do (no invented URLs, no quoting from memory, no filling a gap with a guess, no prices from a third party presented as official).
7. **Self-check before claiming done**: open every URL cited and confirm the quote is on the page; count the claims and the labels; list every Unconfirmed item; re-read the output against the template. The prompt ends by having the model report what it checked, not that it checked.
8. Hand-off: where the output goes, and what the next session needs from it.
9. Size: small enough to finish in one session without running out of context. Split anything bigger.

### Brad's project guide (the run sheet)

This is the whole project plan, written as a user guide for Brad. He follows it from start to finish to bring the programme to life. It is the first real test of the writing standard, so write it the way CE's learner guides must be written.

Format:

1. One HTML page, self-contained, opened in Chrome. Use the CE guide layout from `11_Training_and_Adoption/Field_Guide/field_guide_source.html`: contents list, numbered steps, a time on each step, a Done tick on each step, a "You should see" line after each step, and saved progress. The new template (workstream F) does not exist yet, so use a plain temporary look: black on white, one readable font that is not Arial, and mark the page "temporary look". It moves into the new template once Brad approves it. No Arial. Must read at 320 px wide.
2. Workstream D has not run yet, so follow the instructional principles in section 2D now, plus `00_Governance/USER_GUIDE_FORMAT.md`, `00_Governance/WRITING_RULES.md` and the direction note. Numbered action lines, one action per line, no explaining paragraphs, no selling.
3. Steps grouped by phase. For each session step: which app to open, which model and effort to choose, which prompt file to paste (as a full path), where the output lands, and how Brad knows it worked.
4. Mark clearly the steps that need Brad's own accounts, money, decisions or numbers (the section 2C inputs).
5. Up front, an honest total: number of sessions, rough hours of Brad's time, rough usage cost on each side, and the order the phases run in.

Diagrams, drawn as inline SVG in the page (not images), each placed where Brad needs it and each replacing words, not decorating:

1. **The whole sequence:** one flowchart from start to finished client materials. Phases, the gates between them (Brad approves, Opus audits), and where live tests sit.
2. **Who does what:** Brad, Fable, Codex, ChatGPT deep research, Claude Code with Opus or Sonnet, and the files that pass between them.
3. **The review loop:** a task file going out, a result coming back, the second-set-of-eyes review, and where Brad decides.
4. **Where the knowledge goes:** the research folder feeding the six knowledge projects (section 4).
5. Any other diagram that saves Brad reading. Leave out any that does not.

Keep a Markdown copy of the steps beside the HTML page, so Opus and Codex can read the plan too. The HTML page is Brad's. Run `open` on it at the end so he sees it in Chrome.

### The Opus 5.5 orchestrator brief

Brad gives Opus the finished research when Phase 1 is done. Write Opus's brief so that it:

1. **Audits first.** Checks the research against the evidence rules in section 3: samples the citations, finds contradictions between tracks, lists gaps. Says whether the base is sound enough to build on before building anything.
2. **Re-plans Phase 2 from the real findings.** Your Phase 2 plan is a draft. Opus confirms or changes it once the facts are in, and shows Brad before building.
3. **Runs Phase 2:** CE's setup playbooks per provider (what CE does at a client, in order), the client user guides and training materials, the prompt libraries, the AI policy template for NZ businesses, the pricing and service packages, and the back-end tooling (client management, billing, templates for repeat delivery).
4. **Shares the work with OpenAI models** to save Anthropic tokens and get a second set of eyes. Say exactly which kinds of task go to Codex (for example bulk drafting, mechanical checks, link checking, first-pass reviews) and which stay with Opus or Sonnet (judgement, final structure, anything client-facing before sign-off).
5. **Uses a review loop both ways:** Codex checks Claude's work and Claude checks Codex's. Define the review format, what counts as a pass, and who decides when they disagree (Brad, with a recommendation).

### The Claude Code and Codex handoff

Brad wants a smooth back-and-forth between Claude Code and Codex. Design it around files in this git repo, which both tools can read:

1. A task file format: what to do, files to read, output, checks, model and effort.
2. A result file format: what was done, what was checked and how, open items.
3. A review file format: findings, each with file, line, the problem and a suggested fix.
4. Where these files live, how they are named, and how a session knows which one is next.
5. How `AGENTS.md` (Codex) and `CLAUDE.md` (Claude) point at this, without rewriting either file in this session. Propose the wording, do not apply it.

Check what Codex desktop and Claude Code can each do with a shared repo (branches, worktrees, running commands) before relying on it.

---

## 5. Models and effort

Recommend a model and effort level for every session, on both sides. Pick the cheapest that can do the job well.

1. **Anthropic:** Haiku 5.5, Sonnet 5.5, Opus 5.5, Fable 5.2. Effort levels low, medium, high, xhigh, max. Use Fable only where Opus has failed or Brad asks for it.
2. **OpenAI:** do not rely on memory for model names. Check OpenAI's current model list, and what Codex and ChatGPT deep research offer on Brad's plan, on the day you plan. Name each model and its reasoning effort exactly as the app shows it. Mark any name you could not confirm.
3. Say which tool suits which job: deep research for broad sourced reading, agent or computer use for live screens, Codex for repo work and checks.

---

## 6. Rules that apply to everything this programme produces

1. NZ English. Plain words a 10-year-old could follow in anything Brad or a client reads. Model-facing prompts may be technical.
2. Never tell a client's staff member to ask IT, a manager or CE for a call the AI policy or the setup already made.
3. Training teaches good AI use. Setup jobs (admin settings, connecting storage, shared projects) are done once by CE and are not taught as menu clicks.
4. Never tell a user to copy company files into their own AI space.
5. Field guides and other existing documents are never overwritten. Changes go into new, versioned files (Brad, 18 Nov 2026).
6. No emojis. Plain "1." numbers, no boxed numbers. No Arial in documents. Once Brad approves the template from workstream F, every document uses it. Until then, mark any styled output as temporary.
7. Anything a learner or client reads follows CE's Instructional Writing Standard (workstream D) and passes its mechanical check. It teaches. It never sells.
8. Say what is not checked and what could go wrong, every time.

---

## 7. Before you finish

1. Show Brad a one-page summary first: the workstreams, the number of sessions, the order, the live tests he must run, and the inputs he must supply for section 2C. Wait for his approval before writing all the prompts.
2. Once he approves, write the files, including the format reference pack. Then re-open each one and check: every prompt has all nine parts from section 4; the pack has all five examples, each marked format only; the project guide has its four diagrams, a Done tick and a "You should see" line on every step, and no sideways scroll at 320 px; workstream D is scheduled before any Phase 2 writing; the prompts for workstreams F and G exist and sit in the sequence; the project content map covers all six projects at both stages; every session has a model, effort and tool; no file overwrote an existing one (`git status` shows only new files).
3. Commit the new files with a message that says why, and push, following the project's git rules.
4. Close with the next session's prompt, model and effort.
