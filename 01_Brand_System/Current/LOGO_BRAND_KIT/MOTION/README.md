# Animated mark (Part B4)

CE-S307-LOGOKIT-20261028-9d2c, built 29 October 2026 (S314). Status: REVIEW. Brad picked Sweep on 29 October 2026 (D-ANIMMARK-325-9d2c). Pulse and Burst are kept for history; do not use them in finished work.

## What is here

- `make_animated_mark.html`: draws the master mark (`MASTER_FILES/svg/ce-mark-*.svg`) as frames. Only the opacity of the 27 rays changes. The centre ring and the side dot (drawn three times on top of itself in the master) never change. The first and last frames are the master SVG with nothing added.
- `build_animated_mark.sh`: makes every file below with Chrome and ffmpeg (already installed, nothing downloaded) and writes `check_results.txt`. Needs the kit server on port 18309.
- `signature/ce-mark-anim-<option>-96.gif`: 96 x 96, black on white, for showing at 48 px. 2 second rest, the animation, 6 second rest; plays three times, then stays on the full mark.
- `signature/ce-lockup-anim-sweep-96.gif`: the chosen Sweep as the full logo with the name, for the email signature. Made by the same script (`logo=lockup`).
- `preview/ce-mark-anim-<option>-240.gif`: the same at 240 px, loops, for the kit page only.
- `social/ce-mark-anim-<option>-1080-white-ground.mp4` and `-ink-ground.mp4`: 1080 x 1080, 30 frames a second, 5.7 seconds. Ink ground is white mark on Tidal ink #051C1F. All four colour details are written into the file (BT.709, limited range), so players do not shift the colour.
- `social/ce-mark-anim-sweep-1080x1350-<ground>.mp4` (post, 4:5) and `-1080x1920-<ground>.mp4` (story, 9:16): the chosen Sweep only, the square animation centred on the ground colour. Made by the same script (F6, finding 6.11).
- `make_gif.html` and `ce-mark-animated-240.gif`: the earlier draft. Kept as history. It loops forever and for part of each loop shows only the centre ring. Do not use. (An earlier note said its first frame was blank; S321 found frame 0 is the full mark.)

## The three options

1. Sweep: a soft shadow passes once around the rays, clockwise from the top. 2.2 seconds. Same shape as the kit waiting state (`KIT/motion.js`, `.rayload`). Signature file 47 KB.
2. Pulse: all rays dim together and relight, inner ends a moment before outer. 2.2 seconds. Signature file 96 KB (close to the 100 KB limit).
3. Burst: rays fade out, leaving the centre ring and dot, then all return at once. 1.5 seconds. Signature file 67 KB.

Chosen: Sweep (Brad, 29 October 2026). The email signature now uses `signature/ce-lockup-anim-sweep-96.gif` (the mark with the name, 396 x 96, shown at 198 x 48 like the still logo; 61.7 KB, 205 frames). Only the rays move; the name is the same in every frame (checked S325). Reason it was recommended: Smallest file, matches the waiting state already in the kit, and reads as an engine turning over. Con: it is the least eye-catching of the three. If Brad picks Pulse or Burst, the waiting state's keyframes in `KIT/kit.css` (`ray-sweep`) change to match.

## Checks (29 October 2026, from `check_results.txt`)

- All 9 GIFs: first and last decoded frame equal the master render pixel for pixel ("maxdiff=0").
- Signature GIFs, rebuilt 29 October 2026 (S325): Sweep 47.1 KB and Pulse 95.7 KB, 205 frames, 10.25 seconds; Burst 39.8 KB, 191 frames, 9.55 seconds.
- MP4s cannot be pixel exact (video compression). Mean difference from the master is 1.8 (white) and 2.0 (ink) out of 255. Tidal ink decodes to #051C20 in the video (one level off in blue, not visible), checked 29 October 2026 (F6, finding 6.12) by decoding with the BT.709 matrix the file is tagged with. The earlier #03191E came from converting to RGB with the wrong matrix, in the encode and in the check; the encode now uses BT.709 throughout.
- Watched playing in the kit page (`KIT/10-movement.html#animated-mark`) and in frames taken from each video.
- Fault found and fixed (S325, audit finding 6.1): the build never emptied its frame folder, so Burst kept Pulse's last 14 frames and flickered a second time. The script now empties the folder and stops if any file's frame count is not animation frames plus hold frames. Burst brightness now falls and rises once.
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
