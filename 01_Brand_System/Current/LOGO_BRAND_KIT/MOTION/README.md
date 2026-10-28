# Animated mark (Part B4)

CE-S307-LOGOKIT-20261028-9d2c, built 29 October 2026 (S314). Status: REVIEW, not approved. Brad picks one option.

## What is here

- `make_animated_mark.html`: draws the master mark (`MASTER_FILES/svg/ce-mark-*.svg`) as frames. Only the opacity of the 27 rays changes. The centre ring and the side dot (drawn three times on top of itself in the master) never change. The first and last frames are the master SVG with nothing added.
- `build_animated_mark.sh`: makes every file below with Chrome and ffmpeg (already installed, nothing downloaded) and writes `check_results.txt`. Needs the kit server on port 18309.
- `signature/ce-mark-anim-<option>-96.gif`: 96 x 96, black on white, for showing at 48 px. 2 second rest, the animation, 6 second rest; plays three times, then stays on the full mark.
- `preview/ce-mark-anim-<option>-240.gif`: the same at 240 px, loops, for the kit page only.
- `social/ce-mark-anim-<option>-1080-white-ground.mp4` and `-ink-ground.mp4`: 1080 x 1080, 30 frames a second, 5.7 seconds. Ink ground is white mark on Tidal ink #051C1F.
- `make_gif.html` and `ce-mark-animated-240.gif`: the earlier draft. Kept as history. Its first frame is blank, so Outlook would show nothing. Do not use.

## The three options

1. Sweep: a soft shadow passes once around the rays, clockwise from the top. 2.2 seconds. Same shape as the kit waiting state (`KIT/motion.js`, `.rayload`). Signature file 47 KB.
2. Pulse: all rays dim together and relight, inner ends a moment before outer. 2.2 seconds. Signature file 96 KB (close to the 100 KB limit).
3. Burst: rays fade out, leaving the centre ring and dot, then all return at once. 1.5 seconds. Signature file 67 KB.

Recommendation: Sweep. Smallest file, matches the waiting state already in the kit, and reads as an engine turning over. Con: it is the least eye-catching of the three. If Brad picks Pulse or Burst, the waiting state's keyframes in `KIT/kit.css` (`ray-sweep`) change to match.

## Checks (29 October 2026, from `check_results.txt`)

- All 9 GIFs: first and last decoded frame equal the master render pixel for pixel ("maxdiff=0").
- Signature GIFs: 47.1, 95.7 and 66.8 KB; 205 frames; 10.25 seconds each play.
- MP4s cannot be pixel exact (video compression). Mean difference from the master is 1.8 (white) and 2.0 (ink) out of 255. Tidal ink comes out about #03191E in the video.
- Watched playing in the kit page (`KIT/10-movement.html#animated-mark`) and in frames taken from each video.
- Fault found and fixed: the first build, and the kit waiting state from S313, treated the centre ring or side dot as rays. Both now keep them still; `TESTS/motion_check.html` checks it.

Not checked: Gmail, Outlook (Windows or Mac), Apple Mail, phones, real social posting, Safari, Firefox, a person's view of which is best.

## Putting it in a Gmail signature (Brad's go needed, nothing hosted yet)

Gmail needs the GIF at a public web address. The website is not changed in this task.

1. Brad picks the option.
2. Upload `signature/ce-mark-anim-<option>-96.gif` to the website, for example at `/assets/email/ce-mark-anim-96.gif`, so it has an address starting `https://`.
3. Open the address in a private browser window. Check it plays and that the full mark shows when it stops.
4. In `EMAIL_SIGNATURE/signature.html`, change the image `src` to that address and set `width="48" height="48"`. It still points at the old draft GIF at 72 px.
5. Open the signature page in a browser, select the signature, copy it.
6. In Gmail: Settings, See all settings, General, Signature, paste, Save changes at the bottom of the page.
7. Send a test email to yourself and to an Outlook address. Outlook on Windows shows only the first frame, which is the full mark.
