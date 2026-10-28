# ChatGPT image prompts

Status: Review. Not approved. CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part B2. Written 29 October 2026 by Claude (Opus 5.5). Not yet run in ChatGPT.

In plain words: four ready-made prompts, one for each common picture. Copy one whole box, paste it into ChatGPT, and save what comes back into [INBOX/](INBOX/README.md). Claude checks it from there.

## How to use one

1. Open ChatGPT and start a new chat.
2. Pick the prompt for the picture you need.
3. If you want a different subject, change only the line that starts "Subject:". Pick from the examples under the prompt, or write your own in the same style.
4. Copy the whole box and paste it into ChatGPT.
5. If you like the picture, download it and drop it into `IMAGES/INBOX/`. Write in the chat to Claude which prompt you used and any change you made.
6. If you do not like it, say what is wrong in plain words in the same ChatGPT chat, for example "less yellow" or "more empty space on the left". Try up to three times, then stop and tell Claude.

Never type client names, places, numbers or anything private into these prompts. Never ask ChatGPT to add the logo, the name or any words. Those go on afterwards.

Sizes: ChatGPT gives a square or a landscape picture. The final crop is made afterwards, so every prompt asks for empty space around the subject.

## 1. Website hero

Used at the top of a web page. Final crop 16 by 9, at least 1920 pixels wide. Words sit on the left.

Paste into ChatGPT:

```
Make a landscape photograph.

Subject: a tidy wooden desk by a window in a small New Zealand business, with a closed laptop, an open paper notebook and a cup of tea.

Place the subject in the right third of the picture. Keep the left half plain and calm, a soft out-of-focus wall or window with nothing in it, so words can sit there later.

Light: soft early-morning daylight from the right, gentle shadows.
Colours: mostly cool clean whites and pale grey-blue. Shadows lean deep sea-green, not grey or brown. One small warm touch of golden yellow only, such as a patch of sunlight. No beige, cream or yellow tint over the whole picture.
Camera: eye level or a little above, natural lens, background softly out of focus.

Do not include: any people, faces or hands; any words, letters, numbers, signs or logos; screens or papers with readable content; robots, glowing effects, holograms, circuit boards or light bulbs; gradients, glows, lens flare or filters.
```

Other subjects to swap in:
- a workbench in a small workshop with a few hand tools laid out neatly
- a café counter before opening, with a clean coffee machine and stacked cups
- a kitchen table set up as a home office, with a notebook and pen

## 2. Article header

Used at the top of a blog article and when the link is shared. Final crop 1200 by 630. Nothing important near the edges, because some apps crop it more.

Paste into ChatGPT:

```
Make a landscape photograph.

Subject: an open paper diary and a pen on a desk, early in the morning, ready to plan the day.

Place the subject in the centre, small enough that there is wide plain space on every side. Nothing important near the edges.

Light: soft early-morning daylight from the left, gentle shadows.
Colours: mostly cool clean whites and pale grey-blue. Shadows lean deep sea-green, not grey or brown. One small warm touch of golden yellow only, such as a patch of sunlight. No beige, cream or yellow tint over the whole picture.
Camera: looking down at a gentle angle, natural lens, background softly out of focus.

Do not include: any people, faces or hands; any words, letters, numbers, signs or logos; screens or papers with readable content; robots, glowing effects, holograms, circuit boards or light bulbs; gradients, glows, lens flare or filters.
```

Other subjects to swap in, matched to the article:
- choosing a tool: three different notebooks side by side on a plain table
- better results: a single sharpened pencil next to a neat stack of paper
- keeping things private: a closed folder with a plain paperclip on a clean desk

## 3. Social post background

Used behind a short message on a square or portrait post. Final crop 1080 by 1080, or 1080 by 1350. The words and the logo go on top later, so the picture must be very plain.

Paste into ChatGPT:

```
Make a square photograph.

Subject: a corner of a clean, pale wall with soft morning sunlight falling across it, and the edge of a small plant at the bottom right.

Keep at least two thirds of the picture plain, even and calm, with almost no detail, so words can sit on top later. The subject stays small and near one corner.

Light: soft early-morning daylight, gentle shadows.
Colours: mostly cool clean whites and pale grey-blue. Shadows lean deep sea-green, not grey or brown. One small warm touch of golden yellow only, such as the patch of sunlight. No beige, cream or yellow tint over the whole picture.
Camera: straight on, natural lens.

Do not include: any people, faces or hands; any words, letters, numbers, signs or logos; robots, glowing effects, holograms, circuit boards or light bulbs; gradients, glows, lens flare or filters.
```

Other subjects to swap in:
- the edge of a plain table with a single cup at the bottom left
- a window sill with soft light and nothing else on it

## 4. Slide image

Used on a slide beside or behind a few words. Final crop 16 by 9, 1920 by 1080. Words sit on the left or on a colour band next to it.

Paste into ChatGPT:

```
Make a landscape photograph.

Subject: a neat stack of paper folders and a closed laptop on a desk, in a calm small office.

Place the subject in the right half of the picture. Keep the left half plain and calm, a soft out-of-focus wall, so words can sit there later.

Light: soft early-morning daylight from the right, gentle shadows.
Colours: mostly cool clean whites and pale grey-blue. Shadows lean deep sea-green, not grey or brown. One small warm touch of golden yellow only, such as a patch of sunlight. No beige, cream or yellow tint over the whole picture.
Camera: eye level, natural lens, background softly out of focus.

Do not include: any people, faces or hands; any words, letters, numbers, signs or logos; screens or papers with readable content; robots, glowing effects, holograms, circuit boards or light bulbs; gradients, glows, lens flare or filters.
```

Other subjects to swap in:
- a phone face down beside a notebook (for a slide about email or messages)
- a set of keys on a plain shelf (for a slide about passwords and access)
- a wall calendar with blank squares, slightly out of focus (for a slide about planning)

## Background

- Why each rule is there: [IMAGE_STYLE_GUIDE.md](IMAGE_STYLE_GUIDE.md).
- What happens after you drop a picture in: [IMAGE_REGISTER.md](IMAGE_REGISTER.md).
- Who owns the picture: [OPENAI_TERMS_CHECK.md](OPENAI_TERMS_CHECK.md).
- Sizes come from the kit examples: social sizes from `../KIT/examples/social.html`, slide size from `../KIT/examples/slides.html`. The 1200 by 630 article size is the common link-preview size; it was not checked against each app.
