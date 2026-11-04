# Line endings: the sentence wrap rule

Status: Review. Proposal for Brad's approval. CE-S307-LOGOKIT-20261028-9d2c, Stage 5 Part A1, 28 October 2026.

In plain words: every line of text should end at a natural place. A new sentence never starts in the last few words of a line, a number never loses its unit, and no word sits alone on a last line.

## Why

Brad found these in the first brand kit (28 October 2026), and has struggled to get AI to avoid them:
- "Print: 10 / mm (print a proof first)." The number and its unit were split across two lines.
- "Only these seven backgrounds. The logo / itself is only ever black or white." A new sentence started at the end of a line, left two words there, then carried on below.
- "Email: the 2x PNG shown at half size, 48 / px tall." Number and unit split again.

## The three rules

1. **A sentence that does not fit on the rest of the line starts on a new line.** A sentence never leaves its first words alone at the end of a line. A short sentence that fits in the space left is fine.
2. **Never split pairs that belong together.** A number and its unit (10 mm, 48 px, 6 months, 4.5 to 1, 1920 x 1080), a label and its number (Step 2, Part A), a date (28 October 2026) and short set phrases (Kia ora, Ngā mihi, Clarity Engine).
3. **No single word alone on the last line** of a sentence, paragraph or heading.

## On web pages (checked by a script)

1. Write the page normally.
2. Run `python3 TESTS/wrap_sentences.py page.html`. It puts each sentence of a multi-sentence block in `<span class="sent">`, joins the pairs in rule 2 with `&nbsp;`, and joins the last two words of every sentence. Running it twice changes nothing.
3. The page's CSS must hold these lines (they are in `KIT/kit.css`):
   ```css
   .sent{display:inline-block;max-width:100%}
   p,li,dd,dt,td,th,figcaption,blockquote,label{text-wrap:pretty}
   h1,h2,h3,h4{text-wrap:balance}
   ```
   `inline-block` is what makes a sentence that does not fit move down whole. A long sentence still wraps inside itself.
4. Add the page to `KIT_PAGES` in `TESTS/kit_check.js`, then run `TESTS/wrap_check.html` in headless Chrome (command inside the file). It measures every sentence at 375, 768 and 1200 px and must say `TOTAL fails 0`. Its first line also runs a deliberately bad page (`TESTS/fixtures/wrap_bad.html`), which must fail, to prove the checker still works.
5. A deliberate bad example (for teaching) carries `data-wrapcheck="skip"` on its block, so neither tool touches it.

The tool only adds spans and no-break spaces, so copying the text still gives normal sentences, and a screen reader reads it in the same order.

What the tool does not know: new pairs it has no rule for. If the checker reports `split`, add the pair to `UNITS`, `PREFIX` or `PHRASES` in `wrap_sentences.py` and to `WRAP_PAIRS` in `wrap_check.js`.

## In documents, slides and email (checked by eye)

A script cannot see how Word, PowerPoint or an email app breaks a line. Check each one by hand after the layout is final:

1. Do this: read only the last two or three words of every line, top to bottom.
2. Check this: does a new sentence start there? Is a number at the end of a line with its unit on the next? Is there one word alone on the last line of a paragraph or heading?
3. Fix it, in this order:
   - Reword slightly (shorter or longer) so the line breaks elsewhere.
   - Put a no-break space between pairs: Word and PowerPoint, Ctrl+Shift+Space on Windows or Option+Space on a Mac; in HTML email, `&nbsp;`.
   - Last resort: a manual line break (Shift+Enter) before the sentence.
4. Expected result: every line ends at a natural pause.

Email: phones and desktops break lines in different places, so the sentence spans do not help. Use `&nbsp;` for pairs and keep paragraphs short. Check on a phone and a desktop.

## Not checked

Safari and Firefox (`text-wrap: pretty` is newer there; the spans and `&nbsp;` still work without it), a real screen reader, copy and paste into Word, Outlook and Gmail line breaking.
