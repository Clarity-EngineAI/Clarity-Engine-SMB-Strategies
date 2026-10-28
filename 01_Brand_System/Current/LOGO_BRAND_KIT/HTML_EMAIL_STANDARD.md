# Logo on web pages and in email, and the email rules

Status: Approved by Brad, 28 October 2026 (D-LOGORULES-307-9d2c). CE-S307-LOGOKIT-20261028-9d2c, Stage 3. 28 October 2026. Part of [LOGO_RULES.md](LOGO_RULES.md).

In plain words: on web pages use the SVG file with its width and height written in. In email use the 2x PNG shown at half its size. Never shrink a big picture and never use a filter to change the colour.

## Web pages

1. Use the SVG from `MASTER_FILES/svg/` with an `<img>` tag.
2. Always write `width` and `height` as whole numbers. Work the width out from the height: width = height x 4.12 for the lockup, height x 0.97 for the mark. Round to a whole number.
3. Always write `alt="Clarity Engine"`. If the logo is a link to the home page, use `alt="Clarity Engine home"`.
4. Never use `height:auto` with a percentage width. It gives part-pixel sizes (for example 32.98 px), which blur.
5. Never use a CSS `filter`, `opacity`, `transform: scale()` or `mix-blend-mode` on the logo.
6. For the white logo, use `ce-lockup-white.svg`. Never `filter: invert(1)`.

```html
<a href="/" class="brand">
  <img src="/brand/ce-lockup-black.svg" width="132" height="32" alt="Clarity Engine home">
</a>
```

Common sizes for the lockup: 32 tall = 132 wide, 40 = 165, 48 = 198, 64 = 264, 96 = 396.

Pasting the SVG straight into the page (inline) is allowed when the colour must change with dark mode. Keep the `viewBox` and the paths exactly as they are. Only the `fill` may change, and only between #000000 and #FFFFFF.

## Browser tab icon

Copy the whole `MASTER_FILES/favicon/` folder to the site and put this in the `<head>`:

```html
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
```

## Email

Many email apps (Outlook especially) do not show SVG. Use PNG.

1. Use the `@2x` PNG and set its width and height to half the file's pixel size. For example `ce-lockup-black-48px@2x.png` (396 x 96 pixels) shown at `width="198" height="48"`.
2. Use 48 px tall for an email signature or header. Not smaller.
3. Host the PNG at a fixed web address. Do not paste the picture in as an attachment.
4. Write `alt="Clarity Engine"` and `style="display:block;border:0"`.
5. Email dark mode can turn a white background dark. The black logo then disappears. Until this is tested, put the black logo inside a cell with a set white background (`bgcolor="#FFFFFF"`).

```html
<img src="https://example.co.nz/brand/ce-lockup-black-48px@2x.png" width="198" height="48" alt="Clarity Engine" style="display:block;border:0">
```

## Email rules

Status: Review. Added 29 October 2026 (F3b, finding 5.4). The logo rules above are approved; this section is not yet. It writes down what `KIT/examples/email/newsletter.html` already does, so the next email follows it.

1. Width: one column, 600 px wide, built with tables and inline styles. Under 620 px wide the column goes full width and the side space drops to 20 px.
2. Fonts: write `'PP Neue Montreal',Arial,Helvetica,sans-serif` (headings `'PP Frama'` first). Most readers do not have the brand fonts, so they see Arial. That is the normal view, so check every email in Arial before sending. A hosted web font waits until the font terms are read.
3. Colour: a light body (white inside a chalk page). Set `color-scheme` to light. Black logo on a white cell (see Email rule 5 above).
4. Preview text: a hidden line first in the body, 40 to 90 characters, saying what is inside. Without it the inbox shows the logo's alt text and the first heading.
5. Links and buttons: a button at least 48 px tall; a link that stands on its own needs padding so its tap area is at least 44 px tall (a link inside a sentence is exempt). Never rely on colour alone to show a link.
6. Sender and stopping: the footer names Clarity Engine, says why the reader is getting the email, and has a stop link. Check the exact wording needed against New Zealand's marketing email rules before the first send.
7. Pictures: hosted at a public web address, with `width`, `height` and `alt` written in. Meaningful pictures get a short description; decoration gets `alt=""`.
8. Fields: every `{{field}}` in the file is listed in a comment at the top, with who fills it (the sending tool or the person).
9. Text: sentence case, no bold, no more than about 120 words before the first button.

## Word, PowerPoint, PDF

Insert the SVG if the program accepts it (current Word and PowerPoint do). Otherwise use the `@3x` PNG and size it down in the program, keeping the proportions locked. Never stretch it by dragging one side.

## Checks before publishing anything with the logo

- The file comes from `MASTER_FILES/`.
- Width and height are whole numbers and in proportion.
- At least 32 px tall (48 px in email).
- Black on light, white on dark (see LOGO_RULES.md section 6).
- Clear space of half the mark's height all round.
- No filter, shadow, outline or bold.

## Not checked

Outlook, Gmail, Apple Mail, email dark mode, Safari, a real phone, Word and PowerPoint import. The email rules section is not tested in any sending tool.
