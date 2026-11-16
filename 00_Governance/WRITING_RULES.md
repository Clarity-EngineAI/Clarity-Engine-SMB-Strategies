# Writing rules for Clarity Engine guides and training

In plain words: every guide and lesson reads like a software manual. Short numbered actions, exact names, no explaining.

Status: draft for Brad to read, 16 November 2026. Not yet applied to any lesson. Layout and fonts are in [USER_GUIDE_FORMAT.md](USER_GUIDE_FORMAT.md).

Quality bar: Brad's `Claude Workspace Field Guide.html` (main folder, `Archive/Training/`).

## 1. The reader

A busy NZ tradie or small-business owner. An adult. Has never used AI at work. Wants the job done and the page closed.

Write for someone standing at a laptop with the app open. They read one line, do it, read the next.

## 2. The format

1. A step is: a heading, an optional why line, numbered action lines, a copy box if a prompt is needed, a "You should see" line, one Done tick.
2. Each action line starts with a verb and holds one action.
3. An action line may add one short sentence saying where the thing is or what appears.
4. Prompts go in a copy box, never inside an action line.
5. The copy box title says what the prompt does. Its small line says where to paste it.
6. Menu paths, buttons, file names and keys use the formats in USER_GUIDE_FORMAT.md.
7. No paragraph that explains. The why line is the only non-action sentence in a step.

## 3. Hard limits (a test can check these)

1. Action line: first sentence 12 words or fewer. Optional second sentence 12 words or fewer. No third sentence.
2. Why line: 30 words or fewer, two sentences at most, one per step at most.
3. Goal line: 20 words or fewer. Starts "At the end you have".
4. "You should see" line: 25 words or fewer. Names a thing on the screen.
5. Step heading: 2 to 6 words. Starts with a verb.
6. Section heading: 7 words or fewer.
7. Lesson title: 7 words or fewer.
8. One Done tick per step. No tick on an action line.
9. No heading that is a number word or a bare label. Banned headings: "Three words", "Overview", "Before", "After", "Notes", "Details", "More", "Extras".
10. Banned words and phrases anywhere in reader text: "like you" (as a comparison), "set up for you", "learn" or "learns" (when the AI is the subject), "journey", "unlock", "empower", "seamless", "leverage", "simply", "just", "easily", "ready prompt", "so it can help you better", "what your business already knows", "takes seconds".
11. No word ending in "-ify" except "verify" and "identify".
12. No em dashes. No emojis. No exclamation marks.
13. NZ English spelling: organise, colour, summarise, favourite, centre, programme (a plan), program (software).

## 4. Naming things

1. A heading says what is in the section. Read only the heading: you know what you will do.
2. A step heading names the action and its object: "Paste your sent emails", not "Your emails".
3. Name the real thing: the menu, the button, the folder. If the platform card has the name, use it. If nobody knows the name, leave the line out.
4. Every term the reader needs appears in the line where they first use it, in one plain sentence. Example: "Open Settings › Personalization. This holds the text the AI reads in every chat."
5. Copy menu and button names exactly as the screen shows them, even in US spelling ("Personalization"). Everything else is NZ English.
6. A term the reader never acts on is not used.
7. Never define a word with itself. "A long chat is a chat with many messages" fails.
8. Say the same thing the same way every time. One name per thing across all lessons.

## 5. Goal lines

Shape: "At the end you have [a thing you can see], and [a second thing you can see]."

The things must be on screen or in a file at the end. Not a skill, a feeling or a promise.

Three good goal lines for this project:
1. Email voice: "At the end you have your email style saved in {ai}, and one test email written in it."
2. Privacy: "At the end you have a customer email draft from a prompt with no names, addresses or prices."
3. Repeat jobs: "At the end you have a saved booking-text prompt with [blanks] for the day and length."

## 6. Language

1. NZ English. Everyday words. Second person: "you".
2. Active voice. Name who does it.
3. No emojis.

---

## Before and after (real copy from `training_lessons.py` and `training.py`)

1. Goal, email voice.
   Before: "After this lesson, you can get the AI to write emails that start like you, sign off like you and sound like you."
   After: "At the end you have your email style saved in {ai}, and one test email written in it."

2. Explain block, email voice (67 words).
   Before: "Your email voice is how you write: how you start, how you sign off, your usual words, and how friendly or formal you sound. The AI learns it from emails you sent..."
   After: cut. Step 3 line: "Save the block in Personal instructions. {ai} reads this text in every chat."

3. Check, email voice.
   Before: "The draft starts like you, signs off like you and sounds like you."
   After: "You should see: your usual greeting at the top and your usual sign-off at the end."

4. Shared check line.
   Before: "It sounds like the emails and texts you send."
   After: "It uses your usual greeting, sign-off and length."

5. Start page heading.
   Before: "Three words"
   After: "Words used in these lessons" (or move each word into the step that uses it).

6. Start page definition.
   Before: "Work account: the {ai} login setup made for work."
   After: "Work account: the {ai} login that uses your business email address."

7. Lesson title, privacy (13 words).
   Before: "How to use AI and meet the privacy rules in our AI policy"
   After: "Keep private details out of prompts"

8. Goal, privacy.
   Before: "After this lesson, you can get a useful draft from {ai} without putting anything private into it."
   After: "At the end you have a customer email draft from a prompt with no names, addresses or prices."

9. Goal, projects.
   Before: "After this lesson, you can ask inside the right project, so {ai} uses what your business already knows."
   After: "At the end you have a customer reply that {ai} wrote from your project's files."

10. Lesson title, projects.
    Before: "Working in projects"
    After: "Ask questions inside a project"

11. Lesson title, memory.
    Before: "Memory habits"
    After: "Check what {ai} remembers about you"

12. Explain, memory.
    Before: "Memory is what {ai} keeps from your chats, so it can help you better next time."
    After: "Memory is the list of notes {ai} keeps about you between chats."

13. Check, memory (29 words).
    Before: "Look in the list there for a customer name, a price or a staff matter. You find none. It may also say it remembers nothing yet. That passes too."
    After: "You should see: no customer names, prices or staff matters. An empty list also passes."

14. Goal, asking.
    Before: "After this lesson, you can write a short, clear prompt, so the first draft needs fewer changes."
    After: "At the end you have a booking text you would send after changing one word at most."

15. Lesson titles, asking and ongoing.
    Before: "Asking well", "Ongoing work"
    After: "Write a clear prompt", "Get a plan before a long job"

16. Explain, ongoing.
    Before: "A long chat is a chat with many messages. The AI can forget the early ones."
    After: "Long chat? {ai} forgets the first messages. Start a new chat and paste in a summary."

17. Goal, repeat jobs.
    Before: "After this lesson, you can turn a prompt that worked into one you use again, so a weekly job takes seconds."
    After: "At the end you have a saved booking-text prompt with [blanks] for the day and length."

18. Explain, checking (51 words).
    Before: "A claim is one fact, number or name in an answer. It could be right or wrong. A source you trust is the official page of..."
    After, as an action line: "Check one name, number or date on the official website it comes from."

19. Goal, checking.
    Before: "...so you only use what is true."
    After: "At the end you have one fact from an AI answer checked against its official website."

20. Box labels, files.
    Before: "Not yet" and "Safe"
    After: "Asks the AI to change the file" and "Asks the AI to read only"

21. The shared place.
    Before: "the one place your business keeps things it reuses (not sure where? Ask at the next check-in)"
    After: the place's real name from the setup record, for example "the Shared Prompts folder". If the record has no name, leave the line out.

22. Step title used in every lesson.
    Before: "Send a ready prompt"
    After: "Send a prompt from this page"
