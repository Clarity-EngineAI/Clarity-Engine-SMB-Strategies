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

1. No readable words, letters, numbers, signs or logos anywhere, zoomed in.
2. No clear faces; hands and people look natural, with no extra fingers or odd joints.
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
| T1 | `INBOX/ChatGPT Image 29 Oct 2026, 01_45_04.png` | 29 Oct 2026 | Hero, version 1 | Not recorded | Failed: empty and styled, blank notebook, luxury harbour view, no gold, flat light (checks 4, 6 and style guide "What to show") | Not written | Test only | Failed |
| T2 | `INBOX/ChatGPT Image 29 Oct 2026, 01_53_48.png` | 29 Oct 2026 | Hero, version 1 with plumber subject | Not recorded | Failed: blank paper looks fake, gold across half the frame, large fluoro vest pulls the eye (checks 4, 6) | Not written | Test only | Failed |
| T3 | `INBOX/ChatGPT Image 29 Oct 2026, 02_30_40.png` | 29 Oct 2026 | Hero, version 2 | Not recorded | Passed, but warmer wall; kept T4 instead | Not written | None | Retired |
| T4 | `INBOX/ChatGPT Image 16-9 29 Oct 2026, 02_33_04.png` | 29 Oct 2026 | Hero, version 2, cooler wall | Not recorded | Passed checks 1 to 9; too small (1672 x 941) | See 1 | Source for 1 | Retired |
| 1 | `CHECKED/ce-img-hero-plumber-office-20261029-01.jpg` | 29 Oct 2026 | T4 enlarged in ChatGPT to 7680 x 4320 (`INBOX/plumbing-office-16x9-8k.png`), saved by Claude as JPG at 2560 x 1440 | Not recorded | Passed 1 to 9 at full size: paper text unreadable, hand natural, no clear face. Notes: man sits central, not right; gold wider than one patch, accepted; enlarged detail is soft up close | A man in a navy work jacket, seen from behind, reads a job sheet with a mug of tea at a cluttered office bench in early morning sun. | Website hero candidate | Checked (waits for Brad's yes) |

Only item 1 is kept in git. The `INBOX/` pictures stay on this Mac and are not saved to git (the 8K original is 15 MB).
