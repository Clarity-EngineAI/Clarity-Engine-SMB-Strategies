# Wordmark options: recommendation

Status: Review. CE-S307-LOGOKIT-20261028-9d2c, Stage 2. 28 October 2026. Nothing here is approved. The mark is unchanged; every option uses the original vector from `../SOURCE_VECTOR/` as it is.

Look first: [OPTIONS.html](OPTIONS.html), opened from a local server so the fonts load (command at the end). Numbers: [results/checks.json](results/checks.json), made by [checks.html](checks.html) and [run_checks.sh](run_checks.sh). Pictures: `pictures/options_1x.png` and `options_2x.png`.

## The four options

- **A. Heading voice.** PP Frama Regular, "Clarity Engine". The name matches every heading. Calm and round.
- **B. Quiet lowercase.** PP Neue Montreal Medium, "clarity engine", set tight. Reads as one solid shape, friendly and modern.
- **C. Editorial.** PP Editorial New Regular, "Clarity Engine". A sharp serif; feels like an adviser, not software.
- **D. Echo dot.** PP Neue Montreal Medium, "Clarity Engine", with both dots on the letter i replaced by perfect circles the exact size of the small dot in the mark. The name repeats the mark, so it is ownable.

All four put the name to the right of the mark, centred on it, with a gap of 28 to 30% of the mark's height.

## Recommendation: D, Echo dot

Why:
1. It is the only option that belongs to Clarity Engine alone. A, B and C are fonts anyone can type. D carries a detail from the mark, so a copy is easy to spot.
2. It is the best weight match. The name is 65% as dark as the mark, the highest of the four (A 56%, B 64%, C 51%). The letter strokes are 5.0% of the mark's height, inside the ray width (3.4% inner end, 6.5% outer end).
3. It stays inside the locked fonts. PP Neue Montreal Medium is already the brand's weight for labels and buttons, so no new font family.
4. It holds up small. With the name at 16 px, the main stroke is 1.6 px and the thinnest 1.36 px, and the dot is about 3 px wide. Nothing fades on an ordinary screen.

Honest cons:
- It can only be used as a logo file, never typed. That is the right fix for the "seven different ways" problem, but every place the name appears (website, form, documents, email signature) has to use the file.
- The customised dots need to be drawn as proper outlines in Stage 3. Today's page fakes them with a circle laid over a dotless i. The final file may look very slightly different.
- The dots are larger than normal i dots and sit just above the capitals. Some people may read it as a quirk at first. That is the point, but it is a taste call.
- It changes letters from a commercial font, which is the option most likely to need a licence check (see below).
- The weight figure for D was measured without the custom dots, so the real figure is a little higher.

## Why the others lost

- **A, Heading voice.** Clean and safe, but the lightest sans of the four (56%), so the mark can overpower it. Not ownable. Best runner-up if you want no custom letters.
- **B, Quiet lowercase.** Good weight match (64%), but lowercase sans names are very common for tech start-ups, and it is not ownable.
- **C, Editorial.** The most distinctive feel, but its thinnest strokes drop to 0.8 px with the name at 16 px, so they fade on ordinary screens. It also adds a third font family that is not in the locked set, which needs a new font decision from you.

## Checks run

- Stroke against the rays, optical weight (ink per box), capital and lowercase height against the mark, and the smallest sizes: all measured by `checks.html` on the real fonts and the real SVG. Results in `results/checks.json`.
- Mark figures: rays 3.4% to 6.5% of the mark's height, the gap between rays 2.1% at the inner end (1.34 screen pixels at a 64 pixel mark), small dot 9.7%, solid centre 23.8%, ink 46.7%.
- Minimum size: rays merge below about 64 screen pixels. For the lockup that means a mark 32 px tall in code (64 on sharp screens), with the name at about 16 px. Below that the rays run together in every option.
- No faked bold: every weight on the page is loaded (checked in the browser: Frama 400, Neue Montreal 400 and 500, Editorial New 400).

## Licence needs, per option

Not verified for any option. The Pangram order number, plan and licence terms are still unknown (`../../FONT_DECISION.md`), and an online check of Pangram's terms failed this session (the search service refused the request).

- **A and B.** Uses a locked font. Making a logo needs the licence to allow logo or artwork use. Master files will turn the letters into shapes, so no font file is shipped.
- **C.** Same as A and B, plus PP Editorial New is outside the locked set: it needs your new font decision and its own licence check.
- **D.** Same as B, plus it modifies letter shapes. Some foundry licences forbid changing the font itself but allow changing outlined artwork; some ask for a separate logo licence. This must be checked before Stage 3 makes the master file.

Before Stage 3: please find the Pangram order email (order number and plan name). Without it, Stage 3 can draft files but they cannot be marked safe to use.

## Not checked

A real phone, a real 1x monitor, Safari and Firefox (headless Chrome only), print, email programs, a screen reader, a person looking at it, and any font licence.

## Open the page

From the repo root: `python3 -m http.server 18308 --bind 127.0.0.1`, then open `http://127.0.0.1:18308/01_Brand_System/Current/LOGO_BRAND_KIT/WORDMARK_OPTIONS/OPTIONS.html`.
