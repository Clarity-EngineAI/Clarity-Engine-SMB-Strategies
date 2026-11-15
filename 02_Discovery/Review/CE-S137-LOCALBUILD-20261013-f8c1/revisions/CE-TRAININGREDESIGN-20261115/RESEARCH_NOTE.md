# Training plan redesign: research note

In plain words: nine sources agree that a lesson should show one small task at a time, cut anything the learner does not need right now, and write each step as one command.

Status: For Brad's review, 15 November 2026. Feeds [DESIGN_BRIEF.md](DESIGN_BRIEF.md).
How checked: each quote below was read on 15 November 2026, either by fetching the page named or in a search-result excerpt of that page. "Secondary" means a summary written by someone other than the author. Full books were not read.

## 1. Adults need the why, and a real problem (Knowles)

- Secondary (Brilliant Learning Systems summary): "Adults need to know why they need to learn something" and "Adults are ready to learn if training solves an immediate problem."
- Caution, carried from our 14 Nov note: reviewers say the evidence for andragogy is weak. Used lightly.
- Means for us: open each lesson with what the person can do after it and why it helps their work. One line.

## 2. Real task, recall, show, do, use (Merrill 2002)

- Primary (Merrill, ETR&D 50(3), p. 44): "Learning is promoted when learners are engaged in solving real-world problems." Also: "...when existing knowledge is activated", "...when new knowledge is demonstrated to the learner", "...applied by the learner", "...integrated into the learner's world."
- Means for us: a lesson runs in that order. Show a finished example before any doing.

## 3. Nine events (Gagne)

- Secondary (Northern Illinois University teaching guide): "Provide objectives before instruction begins." Under 'Stimulate recall of prior learning': "Help students make sense of new information by relating it to something they already know." Events 4 to 9 are present content, guide, practise, give feedback, assess, help it stick.
- Means for us: goal first, a short recall, then content. Recall can be one question. It does not need its own box.

## 4. Cognitive load and Mayer's principles

- Primary (Mayer and Moreno 2003, Educational Psychologist 38(1), table 1):
  - Weeding: "Eliminate interesting but extraneous material." Coherence effect: "Better transfer when extraneous material is excluded."
  - Signaling: "Provide cues for how to process the material ..."
  - Segmenting: "Better transfer when lesson is presented in learner-controlled segments rather than as continuous unit."
  - Pretraining: "Better transfer when students know names and behaviors of system components."
- Means for us: cut every line the person does not need at that moment. Show one step at a time, opened by the person. Teach the two or three key words before the steps, briefly.
- Limit: these studies mostly used science explanations (brakes, pumps), not software tasks.

## 5. Minimalism (Carroll)

- Secondary (Kearsley, InstructionalDesign.org, citing Carroll 1990 and van der Meij and Carroll 1995): "Allow learners to start immediately on meaningful tasks." "Minimize the amount of reading and other passive forms of training." "Include error recognition and recovery activities." "Make all learning activities self-contained."
- Primary heading only (contents page of Carroll 1998): "Principle 3: Support Error Recognition and Recovery." "Principle 4: Support Reading to Do, Study, and Locate."
- Means for us: get to the first action fast. Every step says what you should see, and what to do if you do not.

## 6. Progressive disclosure and accordions (Nielsen Norman Group)

- Primary (NN/g, Progressive Disclosure): "the very fact that something appears on the initial display tells users that it's important." "By hiding the advanced settings, progressive disclosure helps novice users avoid mistakes."
- Primary (NN/g, Loranger 2014, Accordions): "Accordions are more suitable when people need only a few key pieces of content on a single page." Costs: accordions "increase the interaction cost by requiring people to decide on topic headings", and "are often not well suited for printing."
- Means for us: the screen shows only what the person needs to act. Background goes in a collapsed section with a clear heading. Do not hide the steps themselves behind vague headings. Print must open every section.

## 7. How to write a step (Microsoft and Google)

- Primary (Microsoft Writing Style Guide, Learn page): "Use a separate step for each instruction." "Start each sentence with an imperative verb." "Make sure that customers know where the action should take place before you describe the action." "Try to fit all the steps on the same screen."
- Microsoft's GitHub source of the same guide says "Limit a procedure to seven steps, and preferably fewer." The live page no longer says seven.
- Primary (Google developer style guide, Procedures): "Tell the reader where to complete an action ... before you state the action." "For an optional step, at the beginning of the step, type Optional followed by a colon." The page's own summary box adds: "Steps should begin with an imperative verb" and "Prioritize clarity, conciseness, and one best way to complete the task."
- Means for us: one action per step, verb first, place before action, five steps or fewer per block (our rule, inside Microsoft's seven).

## 8. Plain language (NZ)

- Primary (Public Service Commission guidance on the Plain Language Act 2022, citing s 5): plain language is "clear, concise, well-organised and appropriate to the intended audience."
- Means for us: the audience is office staff who have not used AI. Short words, short lines, no jargon left unexplained.

## 9. Accessibility (W3C)

- Primary (WCAG 2.2, SC 2.4.6, Level AA): "Headings and labels describe topic or purpose." "Labels and headings do not need to be lengthy."
- Primary (W3C, Making Content Usable for People with Cognitive and Learning Disabilities): "In instructions, separate each step. State each step clearly." "Use short blocks of text." "Try to put the aim or purpose at the beginning of each chunk or paragraph." Its list of patterns includes "Avoid too much content" and "Use white spacing."
- Means for us: every section heading says what is in it. The aim comes first. White space between blocks.

## What I did not find or did not check

- No source gives a research-proven "maximum per screen". Five steps per block is our rule.
- I did not test whether the collapsed sections print in Safari, Chrome and Edge. NN/g warns they often do not. The build must test it.
- Sweller's original cognitive load papers were not read. Mayer and Moreno is the cognitive load source here.
