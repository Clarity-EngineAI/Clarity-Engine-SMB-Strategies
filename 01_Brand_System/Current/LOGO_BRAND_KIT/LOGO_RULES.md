# Clarity Engine logo rules

Status: Approved by Brad, 28 October 2026 (D-LOGORULES-307-9d2c). CE-S307-LOGOKIT-20261028-9d2c, Stage 3. 28 October 2026.

In plain words: always use the master files, never retype or redraw the logo. Black logo on light colours, white logo on dark colours. Never smaller than 32 px tall on screen. Leave space around it. Do not stretch, recolour or decorate it.

Pictures of every rule: [LOGO_CHAPTER.html](LOGO_CHAPTER.html). How to put it on a web page or in an email: [HTML_EMAIL_STANDARD.md](HTML_EMAIL_STANDARD.md). The files: [MASTER_FILES/](MASTER_FILES/README.md).

## 0. Licence warning (read first)

The name in the logo is drawn in PP Neue Gstaad Regular, a Pangram font. Pangram's licence (EULA section 2.8) needs a separate Logo Licence to use one of its fonts in a logo. Brad confirmed on 28 October 2026 that there is no Logo Licence. He told me to carry on with the work.

What that means:
- The files and these rules are finished work for review.
- Do not put the lockup (mark plus name) on anything public until either a Logo Licence is bought from Pangram, or the name is redrawn in a font that allows logo use.
- The mark on its own is Brad's own drawing, so it carries no font licence issue.
- The same question may affect PP Frama and PP Neue Montreal on the website. Those are text fonts, not logo use, so the Starter Pack's web use may cover them. Not checked.

## 1. The parts of the logo

- **The mark:** the round sunburst symbol. Brad's own drawing (D-MARKMASTER-307-9d2c). Never redrawn, simplified or changed.
- **The name:** "Clarity Engine" in PP Neue Gstaad Regular, Title case (D-WORDMARK-307-9d2c, D-CASE-307-9d2c). In the files it is turned into shapes, so no font is needed to show it.
- **The lockup:** the mark with the name to its right. This is the only approved arrangement. There is no stacked version (name under the mark) and no version with the name on the left.

## 2. Which file to use

| Need | File |
|---|---|
| Website, web app, form | `MASTER_FILES/svg/ce-lockup-black.svg` or `-white.svg` |
| Email, Word, PowerPoint, anything that cannot show SVG | `MASTER_FILES/png/ce-lockup-<colour>-<size>px@2x.png`, shown at half its pixel size |
| Small space, app icon, social avatar | `MASTER_FILES/svg/ce-mark-black.svg` or `-white.svg` (mark alone) |
| Browser tab icon | `MASTER_FILES/favicon/` (all files) |
| Print | The SVG. Not tested on a real printer yet. |

Never use the old files in `01_Brand_System/Current/assets/`, `Brand_Kit_v3/` or any `ce-lockup-*` or `ce-roundel-*` file in older folders. They are blurry or belong to the wrong brand.

## 3. Measurements (built into the files)

The mark's height is called H.
- Name size: the font is set at 0.46 H. That makes the capital letters 0.35 H tall (109 units in a 314 unit drawing).
- Gap from the edge of the mark to the edge of the "C": 0.28 H.
- The capitals are centred on the mark's height (their middle sits at 157 of 314).
- Width of the lockup: 4.12 H. So a lockup 32 px tall is 132 px wide.

You never set these by hand. They are in the files. These numbers are here so anyone can check a file is the real one.

## 4. Clear space

Leave empty space around the logo of at least **0.5 H** on every side (half the mark's height). Nothing goes in that space: no text, no edges of photos, no lines, no other logos.

Example: a lockup 48 px tall needs 24 px of empty space all round.

The edge of a page, card or button counts as something. Keep the logo 0.5 H from it.

## 5. Minimum sizes

| Use | Smallest mark height |
|---|---|
| Screen, lockup or mark alone | 32 px. 48 px or more is better. |
| Email | 48 px (many email apps show at 1x on a desktop, where the rays merge sooner) |
| Print | 10 mm (not tested on paper; print a proof first) |
| Browser tab icon | 16 px is allowed only as the favicon. The rays merge at that size. |

Below 32 px the fine rays of the mark start to run together. Do not use a smaller logo. If the space is too small, use the mark alone at 32 px or leave the logo out.

## 6. Colour: which logo on which background

Only two colours of logo exist: black (#000000) and white (#FFFFFF). Backgrounds come from the Kōwhai palette (`COLOUR_IDENTITY/DIRECTION_A/values.md`). The contrast numbers come from `COLOUR_IDENTITY/TESTS/results.txt`; logos need 3 to 1 or more.

**Black logo on:**
- White #FFFFFF (21.00)
- Chalk #F8FAFD (20.08)
- Mist #EBF1F4 (18.42)
- Foam #D7F4F3 (18.12)
- Kōwhai #FCBB20 (12.27)

**White logo on:**
- Tidal ink #051C1F (17.61)
- Tide #005860 (8.19)

**Never on:**
- Rule #D0D9DD (lines only, never a background)
- Kōwhai pressed, Deep red, Leaf, Slate (state and text colours, not backgrounds)
- Any colour outside the palette
- A busy photo or pattern. On a photo, only use it on a large, plain, even area that passes the same 3 to 1 test, and keep the clear space.

The logo is never shown in Kōwhai, Tide, ink or any other colour. Black or white only.

## 7. How the name is set

- PP Neue Gstaad Regular (weight 400). Never Medium, Bold or a faked bold.
- Title case: "Clarity Engine". Never all capitals, never all lowercase.
- Tracking -0.01 em, with the font's own kerning.
- Always use the outlined file. Never type the name in a font beside the mark to make a logo.

**Writing the name in a sentence** is different from the logo. In body text, write "Clarity Engine" in the normal text font and weight, like any other word. No bold, no special colour, no capitals.

## 8. Never do this

1. Retype the name beside the mark in any font (this is how seven versions appeared).
2. Make the name bold, or use `<b>` or `<strong>` on it. If the weight is not loaded, the browser fakes a bold, which is heavy and blurry (failure 1 below).
3. Stretch or squash it. Always keep the width and height in proportion.
4. Rotate or tilt it.
5. Recolour it, add a gradient, or make it see-through.
6. Add an outline, shadow, glow or blur.
7. Crop it, or cut the mark in half at a page edge.
8. Rearrange it: name above, below or left of the mark, or change the gap or size between them.
9. Put the black logo on a dark background or the white logo on a light one.
10. Put it on a busy photo or on the Rule colour.
11. Show it smaller than 32 px tall on screen (failure 2 below).
12. Use a CSS filter (such as `invert`) to make the white logo. Use the white file.
13. Shrink a large PNG down in the browser. Use the SVG or the PNG made for that size.
14. Put it in a box, circle or badge shape that is not part of the mark.
15. Add words, a tagline or a date into the clear space as if they are part of the logo.

### The two failures Brad spotted (real examples)

**Failure 1. Fake bold name, stacked badly.** In the colour pages' document sample, `COLOUR_IDENTITY/TESTS/build_kits.py` line 208 wrote `<b>Clarity Engine</b><br>`. The page loaded only weights 400 and 500, so Chrome faked a bold. The `<br>` pushed the name to the top of the mark. Picture: `AUDIT/pictures/c3_before_after.png`. Rule broken: 2, 8.

**Failure 2. Blurry mark in the website sample.** The mark was shown at 28 px. On a phone screen that leaves too few pixels for the rays to stay apart. Picture: `AUDIT/pictures/c2_before_after.png`. Rule broken: 11.

## 9. Mark alone

Use the mark without the name only when:
- the space is too small or square for the lockup (app icon, social avatar, favicon), or
- "Clarity Engine" is already written clearly nearby on the same view.

The same colour, size, clear space and "never" rules apply.

## 10. Placing it on a page

- Website header: lockup, left, 32 to 40 px tall.
- Website footer: white lockup on Tidal ink, 32 px tall.
- Documents and reports: lockup at top left of the first page, 10 to 12 mm tall in print.
- Email signature: lockup PNG, 48 px tall.
- Social avatar: white mark centred on Tidal ink, or black mark on Kōwhai, with clear space of at least 0.5 H inside the circle.

These placements are proposals for the brand kit (Stage 4). Nothing on the website or form has been changed.

## 11. The background mark (proposal, not approved)

Status: Review. Proposed 28 October 2026 (Stage 5, A3) at Brad's request. Sections 1 to 10 stay approved as they were. This section waits for Brad's approval.

In plain words: the mark can also be used very large and faded behind a page, cropped by the page edge. This is a background picture, not the logo. The real logo still appears on the same page, normally.

Rules 5 (see-through) and 7 (cropping) in section 8 apply to the logo. The background mark is a separate graphic device with its own rules:

1. **Only the master mark file**, `MASTER_FILES/svg/ce-mark-black.svg` or `-white.svg` (in Word or PowerPoint, the 256 px PNG at 3x). Never the lockup, never the name, never a redrawn or recoloured mark.
2. **Large.** At least 60 percent of the height of the page, slide or panel it sits in.
3. **Cropped only by the page edge.** Let it run off one edge (right is the default) or one corner. Never cropped by a box inside the page. At least half the mark stays visible, including the centre dot.
4. **Faded to one fixed strength:**
   - Light grounds (white, chalk, mist, foam): black mark at 6 percent opacity.
   - Tidal ink: white mark at 8 percent opacity.
   - Not on Kōwhai, Tide or a photo.
5. **Text stays readable.** Measured over the darkest part of the faded mark (the solid rays), every approved text pair still passes 4.5 to 1:
   - 6 percent on chalk gives ground #E9EBEE: Tidal ink 14.75, Slate 5.90, Tide 6.86.
   - 8 percent on Tidal ink gives ground #192E31: Chalk 13.60, Kōwhai 8.31.
   Stronger than this is not allowed, even though 10 percent still passes, so that it never competes with the content.
6. **One per page or view.** Never two, and never on every page of a long document: the cover and the end page only.
7. **Never behind small text** (under 16 px or 11 pt), form fields, tables or charts. Put it behind a heading, a large number or empty space.
8. **The real logo still appears** on the same page or view, at full strength, following sections 4 to 6.
9. **It never moves.** No animation, no parallax.

How to place it on a web page (the kit CSS has it as `.bgmark`):

```html
<section class="has-bgmark ink">   <!-- position:relative; overflow:hidden; isolation:isolate -->
  <img class="bgmark" src="MASTER_FILES/svg/ce-mark-white.svg" alt="" aria-hidden="true">
  ...content...
</section>
```

`alt=""` and `aria-hidden` because it is decoration: a screen reader skips it.

How to place it in PowerPoint or Word: insert the 3x PNG of the mark, make it at least 60 percent of the slide or page height, drag it so part of it runs off the right edge, then set picture transparency to 94 percent (light) or 92 percent (Tidal ink). Send it to the back.

## Not checked

A real phone, Safari, print on paper, email apps (Outlook, Gmail, Apple Mail), dark mode in email, a person reading these rules for the first time.
