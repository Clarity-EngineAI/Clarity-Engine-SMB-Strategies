# Clarity Engine icon register

Status: Review. Not approved. CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part B1. Built 28 October 2026 by Claude (Opus 5.5), no subagents.

In plain words: 24 small line icons for Clarity Engine pages and documents. Each one has one meaning. They come from Lucide, a free icon set that businesses may use. Nothing here was drawn by AI.

## Where they come from

- Source: Lucide, version 1.56.0 (released 13 October 2026), package `lucide-static`, downloaded from unpkg.com on 28 October 2026 with Brad's yes.
- Licence: ISC, read on 28 October 2026 from https://raw.githubusercontent.com/lucide-icons/lucide/main/LICENSE and saved in `lucide/LICENSE`. It says: "Permission to use, copy, modify, and/or distribute this software for any purpose with or without fee is hereby granted, provided that the above copyright notice and this permission notice appear in all copies."
- What that means: we may use and change the icons in paid work. Keep `lucide/LICENSE` with the files, and keep the one-line credit comment at the top of each SVG.
- Some Lucide icons came from the older Feather set (MIT licence, (c) Cole Bemis). Of ours, these seven are on Lucide's Feather list: `calendar`, `clock`, `lock`, `info`, `search`, `arrow-right`, `download`. The MIT text is in the same `lucide/LICENSE` file, so keeping that file covers both.
- Fallback set, not used: Phosphor (MIT).

## Files

- `lucide/` the 24 original files, untouched, plus `LICENSE`.
- `svg/ce-icon-<name>.svg` our copies. Only change: line width 2 to 1.75. Colour is `currentColor`, so the icon takes the text colour around it.
- `ce-icons.svg` all 24 in one file for web pages: `<svg class="ico" aria-hidden="true"><use href="ce-icons.svg#ce-email"/></svg>`.
- `build_icons.py` makes `svg/` and `ce-icons.svg` from `lucide/` and prints the contrast numbers below. Run from `LOGO_BRAND_KIT`: `python3 ICONS/build_icons.py`.
- Shown in the kit: `KIT/09-icons.html`.

## Line and size (proposal)

- One line width: 1.75 on the 24-unit drawing. At 24 px that is 1.75 px; at 20 px it is about 1.46 px. Chosen to sit with PP Neue Montreal Regular, since the brand never uses bold.
- Two sizes: 24 px beside headings and on their own in lists; 20 px inside a line of body text, buttons and table cells.
- Never fill, never change the line width, never squash.

## Colour (proposal, numbers from `build_icons.py`)

Icons need at least 3 to 1 against their background (WCAG 1.4.11).

- Tidal ink on White 17.61, Chalk 16.84, Mist 15.45, Foam 15.20, Kōwhai 10.29.
- Tide on White 8.19, Chalk 7.83, Mist 7.18, Foam 7.07.
- Chalk on Tidal ink 16.84, Tide 7.83.
- Never: Kōwhai on White 1.71 (fails). Tide on Kōwhai is 4.78 and passes, but is not used: on a kōwhai panel the icon is Tidal ink, so the panel keeps two colours.

Short form: Tidal ink or Tide on light grounds, Tidal ink on Kōwhai, Chalk on dark grounds. An icon takes the same colour as the words beside it.

## The 24 icons

One line each: meaning; where to use; where never.

1. **setup** (Lucide `settings`). Setting up an account, tool or setting. Use: setup plan steps, the setup service. Never: a menu of options on the website.
2. **done** (`circle-check`). A step finished or a check passed. Use: finished steps, check results, the Done notice. Never: as a list bullet, or to mean "approved" when only checked.
3. **checklist** (`list-checks`). A list of things to check. Use: checklists, "Check this" sections. Never: for a list that is not checked off.
4. **team** (`users`). The staff or people in a business. Use: who will use AI, staff training. Never: for one person.
5. **person** (`user`). One person: the owner or a contact. Use: owner details, contact name, one account. Never: as a stand-in for a photo of a real person.
6. **email** (`mail`). Email. Use: email address, email tasks, newsletters. Never: for chat messages.
7. **date** (`calendar`). A date or a booking. Use: dates, booking a chat, the monthly support rhythm. Never: to show a time of day.
8. **time** (`clock`). How long something takes, or a time of day. Use: "about 20 minutes", the morning report time. Never: beside a time saved figure that has not been measured.
9. **document** (`file-text`). A document or written file. Use: plans, letters, guides, attachments. Never: for a download button (use download).
10. **writing** (`pen-line`). Writing or drafting words. Use: writing tasks, voice guide, drafting with AI. Never: to mean "edit this form" or "sign here".
11. **chat** (`message-circle`). A conversation with an AI assistant. Use: ChatGPT chats, "ask it like this" prompts. Never: as a "chat with us now" button, since there is no live chat.
12. **tip** (`lightbulb`). A useful tip. Use: tips in cheat sheets and guides. Never: for warnings or rules.
13. **learning** (`graduation-cap`). Learning and training. Use: lessons, training sessions, guides for staff. Never: for a qualification or certificate we do not hold.
14. **private** (`lock`). Information that must stay protected. Use: "keep this out of AI", private client details, passwords. Never: to suggest a page or tool is secure when that has not been checked.
15. **safety-check** (`shield-check`). A privacy or safety check done by a person. Use: privacy and permission checks, setup checks. Never: as a badge claiming certified security.
16. **sign-in** (`key-round`). Signing in or account access. Use: accounts, two-step sign-in, who has access. Never: next to an actual password or code.
17. **help** (`circle-help`). A question, or "I don't know yet". Use: help sections, frequently asked questions, the "I don't know yet" option. Never: as a button that only shows more text with no help.
18. **note** (`info`). Good to know. Use: the info notice (Foam), side notes. Never: for a warning.
19. **take-care** (`triangle-alert`). Take care, something could go wrong. Use: the Problem notice, privacy warnings. Never: on its own without words, or for a tip.
20. **find** (`search`). Find or look something up. Use: search boxes, "find the setting" steps. Never: to mean "look into" or "review".
21. **phone** (`phone`). A phone call or number. Use: contact details. Never: for a mobile app or text message.
22. **place** (`map-pin`). A place: where we are or where a meeting is. Use: Auckland, meeting address. Never: on a client's home address in shared material.
23. **next** (`arrow-right`). Go on to the next thing. Use: after a link's words, Next links, the end of a button label. Never: at the start of a label, or more than once in a line.
24. **download** (`download`). Download a file. Use: download links and buttons for PDFs and templates. Never: for a link that opens a web page.

## Rules for every icon (proposal)

Do:
- Put words with every icon. The words carry the meaning; the icon helps the eye.
- Use one icon for one meaning, everywhere.
- Hide the icon from screen readers (`aria-hidden="true"`) when words sit beside it.
- Line the icon up with the first line of its words.

Do not:
- Use an icon on its own as a button. If space forces it, give it a label for screen readers and a tooltip.
- Use icons as decoration, or more than one per line of text.
- Put an icon in or beside the logo, or use one as a logo.
- Draw new icons, ask AI for icons, or take icons from another set without adding them here first.

## Not checked

Real phone, Safari, Firefox, print on paper, Word or PowerPoint with these SVGs, email apps (PNG copies for email are built, see below, but not sent in a real email), screen reader, a person reading it.

## PNG copies for email (F6, finding 6.14, 29 October 2026)

- `png/ce-icon-<name>-24px@2x.png`: all 24 icons, 48 x 48 pixels, shown at 24 px (2x), Tidal ink #051C1F on a clear background. Made by `make_email_png.py` from `svg/`. Checked: 24 files, 48 x 48, clear corner, ink colour.
- In an email, set `width="24" height="24"` and a short `alt` that says what the icon means. White versions are not made; make them only when an email needs one.
