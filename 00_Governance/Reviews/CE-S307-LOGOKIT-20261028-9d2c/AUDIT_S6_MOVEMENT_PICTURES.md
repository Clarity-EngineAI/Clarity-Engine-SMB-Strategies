In plain words: the icons and the logo picture files are well made, but the Burst moving mark has a glitch in every file, the logo with the name is not cleared for public use yet sits in the signature, newsletter, Word and slide templates, and the picture prompts cannot make pictures big enough for the website hero or a slide.

# Audit session 6: movement and pictures

CE-S307-LOGOKIT-20261028-9d2c, Stage 5 independent audit, session 6 of 7. 29 October 2026 (S323). Claude (Opus 5.5), no helper agents. Read-only: only this file, the ledger and the handoff files were changed.

Done: 3 moving-mark options checked frame by frame in all 13 files (GIF and video), loop flags read, the movement chapter seen at 375 and 1200 px, Reduce motion tested in headless Chrome, both inbox pictures checked against the brand check, prompts and style guide read against each other, all 24 icons compared with the Lucide originals and their contrast recalculated, the favicon set and all 48 logo PNGs measured, the lockup review page seen at both widths.
Next: Claude runs audit session 7, across all media.
Decision needed: none to start session 7. Brad later: the animated mark choice (do not choose Burst from the current files, finding 6.1), and the logo licence (finding 6.2).

Not checked: Safari, Firefox and real phones; a real browser tab with the favicon on a dark tab bar; the videos posted to a real social account; Reduce motion in a full browser (headless Chrome only, because Chrome DevTools would not connect); a screen reader.

## Findings, most serious first

**6.1 Burst has a second, unplanned flicker in every file (serious).** In all four Burst files (`MOTION/preview/ce-mark-anim-burst-240.gif`, `MOTION/signature/ce-mark-anim-burst-96.gif`, both `MOTION/social/ce-mark-anim-burst-1080-*.mp4`) the rays fade out, come back to full at frame 65, then suddenly drop to grey at frame 71 (frame 76 in the videos) and fade back. Brightness per frame, 240 px GIF: "65:181 71:197 72:194 73:192 ... 81:181". Frames 71 to 81 are identical to the end of Pulse ("71:197 72:194 73:192"). Cause: `MOTION/build_animated_mark.sh:29` writes frames into a folder it never empties (`os.makedirs(out,exist_ok=True)`), so Burst (31 frames) keeps Pulse's frames 31 to 44. That is also why every signature GIF has 205 frames whatever its length. `check_results.txt` passed it because it only compares the first and last frame. Why it matters: Brad is choosing between three options and one of them is shown broken; if Burst were picked, the glitch would ship in the signature and social posts. Fix: empty the frame folder before each option, rebuild, and add a check on the frame count. Seen by eye: frames 68 to 75 tiled, full black then sudden grey.

**6.2 The logo with the name is not cleared for public use, but every ready-to-use piece carries it (serious).** `MASTER_FILES/README.md:3`: "NOT SAFE TO USE IN PUBLIC. ... Pangram's licence needs a separate Logo Licence for a logo. Brad confirmed on 28 October 2026 there is none." `LOGO_RULES.md:15` says the same. The lockup PNG is in `EMAIL_SIGNATURE/signature.html:11`, `KIT/examples/email/newsletter.html:21` and `:58`, `TEMPLATES/build_word.js:70` and `TEMPLATES/build_slides.js:48`, and `KIT/examples/signature.html:42` onwards tells Brad how to paste it into Gmail. Session 5 raised it for the signature only (finding 5.3, "It also uses the lockup"); the newsletter, Word and slide templates were not named. Why it matters: the first real email or document sent from these templates breaks the font licence. Fix: Brad buys the Logo Licence or approves a redrawn name; until then, the set-up steps say "mark only" and the templates use `ce-mark-*` files. Session 7 should follow this through every medium.

**6.3 ChatGPT pictures come out too small for the hero and slide sizes the prompts ask for (medium).** `IMAGES/CHATGPT_IMAGE_PROMPTS.md:22`: "Final crop 16 by 9, at least 1920 pixels wide"; `:88`: "1920 by 1080". Both inbox pictures measure 1672 x 941. Why it matters: a hero picture stretched to 1920 px goes soft on large screens. Fix: say in the prompts file that pictures must be enlarged (and checked after enlarging) or lower the stated size; check the size ChatGPT gives today before the first real run.

**6.4 The slide prompt asks for a picture the style guide bans (medium).** `CHATGPT_IMAGE_PROMPTS.md:95`: "two people ... looking at a laptop together, ... one pointing at the screen." `IMAGE_STYLE_GUIDE.md:49` lists "people pointing at screens" under Never. Fix: change the moment to something like "one turning the laptop towards the other".

**6.5 The browser tab icon is a grey blob at 16 px, and the small files can vanish on a dark tab bar (medium).** `MASTER_FILES/favicon/favicon-16.png` seen enlarged: rays merge to grey, the side dot is gone. The README already lists it as not checked (`MASTER_FILES/README.md:44`). The 16, 32 and 48 px PNGs and the ICO are black on a clear background (38, 259 and 726 clear pixels), so a browser that uses them instead of the SVG shows a black mark on a dark tab bar. Only `favicon.svg` switches to white in dark mode. The logo is fixed by the brand, so the fix is Brad's call: allow a simpler small-size version, or put the small files on a white rounded square like the app icons.

**6.6 The small moving marks on the movement page ignore Reduce motion (medium).** `KIT/10-movement.html:178`, `:183`, `:188`: the three 48 px signature GIFs are plain `<img>` tags, while the three large ones use a `<picture>` with a still SVG for `prefers-reduced-motion: reduce`. Chrome does not stop GIFs for this setting. Fix: wrap the small ones the same way. Everything else on the page passed: in headless Chrome with reduced motion forced, `motion.js` did not add `mv-ready`, and `kit.css:188-191` stops the waiting state, the fade and rise, and the colour fades.

**6.7 The image register says "No pictures yet" while two pictures sit in the inbox (low).** `IMAGES/IMAGE_REGISTER.md:45` versus `IMAGES/INBOX/` (two PNGs). `CHATGPT_IMAGE_PROMPTS.md:115` says both are version 1 test pictures that failed. The register's own step 3 says failed pictures get a line with the reason. They are also not saved in git (untracked). Fix: add both as Failed with the reason, or delete them on Brad's say-so.

**6.8 The prompts and the colour rule pull in different directions (low).** `IMAGE_STYLE_GUIDE.md:29`: "One small warm touch of gold light ... One only." The hero prompt asks for "low early sun ... warm gold light" and a "hi-vis vest hanging on a hook" (`CHATGPT_IMAGE_PROMPTS.md:29-31`). Test picture `01_53_48.png` shows where that leads: gold light across half the frame and a large fluoro vest. Picture `01_45_04.png` is calm and cool but empty and styled, which the guide also rejects ("Mess is good", line 21). Fix: drop the hi-vis vest and say "one small patch of sun" in every prompt.

**6.9 The large preview GIFs loop forever (low).** All three `MOTION/preview/*-240.gif` files have loop count 0 (forever). `MOVEMENT_RULES.md:34`: "Nothing loops except the waiting state." The page itself says the signature "plays three times ... then stops" (`KIT/10-movement.html:191`). The signature files are correct (loop count 2, so three plays). Fix: allow an exception in the rule for the kit preview, or set the previews to play three times.

**6.10 The waiting state is described the wrong way round, and called the same as Sweep when it is not (low).** `KIT/10-movement.html:161`: "the rays of the mark light up in turn"; `MOVEMENT_RULES.md:24`: "brighten in turn". `kit.css:186` dims each ray to 0.25 and back. It runs 1.6 seconds a round (`kit.css:185`); Sweep is 2.2 seconds (`MOTION/README.md:16`), yet the page says "The waiting state already works this way." Fix: "the rays dim one after another", and match the timing once Brad picks an option.

**6.11 Social videos come only square (low).** All six videos are 1080 x 1080. The social examples page has a 1080 x 1350 post and a 1080 x 1920 story. Fix: add those sizes after the option is chosen.

**6.12 The Tidal ink ground shifts colour in the videos (low).** Frame 0 of `ce-mark-anim-sweep-1080-ink-ground.mp4` reads #03191E; the brand value is #051C1F. The README notes this. The file is tagged with only part of its colour details ("color_primaries=unknown", "color_transfer=unknown"), so players may shift it further. Fix: set all colour tags on the encode and recheck.

**6.13 The six video links are 16 px tall (low).** `KIT/10-movement.html:192`, measured at 375 px: each link is 16 px high, under the 44 px tap target. Fix: a short list of links with more space.

**6.14 Email copies of the icons do not exist (low, missing).** `ICONS/ICON_REGISTER.md` "Not checked": "email apps (many do not show SVG, so email needs PNG copies, not built)". Fix: build PNG copies before any icon goes into an email.

## Clean

- Signature GIFs: first and last frame are the full mark; loop count 2, so three plays then rest; sizes 47, 96 and 67 KB, all under 100 KB.
- Sweep and Pulse: smooth, no glitches (brightness curves and tiled frames).
- Icons: all 24 have the same 24-unit drawing, 1.75 line and `currentColor`; shapes identical to the Lucide originals; licence and credit present; all 13 contrast numbers recalculated and match the register; seen on every ground, with Kōwhai on white shown as Never.
- Logo PNGs: all 48 present; every 2x and 3x is exactly double and triple; none squashed (ink width to height 0.969 at 32, 64 and 256 px, master 0.97). The 32 px mark has one spare column of space on the right only.
- App icons (180, 192, 512 px): white background, no clear pixels.
- Lockup review page: all 47 pictures load, seen at both widths; rows scroll sideways inside their boxes at 375 px (an internal page).
- OpenAI terms note: quotes and sources given, limits stated.
- Detector: ran in reduced mode over five HTML files (1 result: font sizes 14, 16, 24 px close together in `KIT/09-icons.html:16`). An undercount, not clean.

## Background

- Ledger rows 187 to 224 in `AUDIT_LEDGER.md`.
- Tools: ffprobe and ffmpeg for frames, loop flags, sizes and brightness; headless Chrome with `--force-prefers-reduced-motion`; the built-in browser at 375 and 1200 px; Python for contrast and ink measurements.
- Finding 5.1 still stands: `MOTION/README.md:12` says the draft GIF's first frame is blank; S322 found it is not. The draft also loops forever.
