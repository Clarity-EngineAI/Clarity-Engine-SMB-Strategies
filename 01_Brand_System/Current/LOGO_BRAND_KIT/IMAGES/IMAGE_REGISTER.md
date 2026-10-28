# Image register

Status: Review. Set up 29 October 2026 by Claude (Opus 5.5). No pictures yet.

In plain words: one line for every picture we keep. It says where the picture came from, whether it passed the brand check, and where it may be used.

## How a picture moves through

1. Brad runs a prompt from [CHATGPT_IMAGE_PROMPTS.md](CHATGPT_IMAGE_PROMPTS.md) and drops the result in [INBOX/](INBOX/README.md).
2. Claude checks it against the list below and writes a line here.
3. Passed pictures are renamed and moved to `IMAGES/CHECKED/`. Failed ones stay out of use, with the reason written here.
4. Brad says yes before any picture is used outside the kit. Then its status becomes Approved.

## File names

`ce-img-<use>-<subject>-<yyyymmdd>-<nn>.jpg`

- use: `hero`, `article`, `social`, `slide`
- subject: two or three words, lower case, with hyphens
- example: `ce-img-hero-desk-window-20261030-01.jpg`

## Brand check (Claude runs this on every picture)

1. No words, letters, numbers, signs or logos anywhere, zoomed in.
2. No people, faces or hands.
3. Nothing a person could recognise as a real business, place or person.
4. Colour: cool whites and grey-blues, sea-green shadows, one small gold touch only. No beige or yellow cast.
5. Light: soft daylight from one side, no glow or flare.
6. One clear subject, with plain space where the words or logo will go.
7. Survives its final crop (hero 16 by 9, article 1200 by 630, social 1080 by 1080 or 1350, slide 1920 by 1080).
8. No stock-photo clichés from the style guide's Never list.
9. No odd AI faults: bent straight lines, melted objects, extra legs on furniture, garbled shapes where text would be.
10. Any logo area passes the 3 to 1 contrast test and keeps its clear space.

## Status words

Inbox, Checked, Failed, Approved, Retired.

## Register

| ID | File name | Received | Prompt and changes | ChatGPT plan | Check result | Alt text | Use | Status |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

No pictures yet. The first line is added when the first picture arrives.
