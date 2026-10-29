# Website proof v1

Status: Rejected by Brad, 29 October 2026 (giant mark, too much orange, his picture removed, numbered steps). History only; do not build from it. Built 29 October 2026 (S335) by Claude after Brad said "make the proof" and "get it right". Not the live website; `Website_v8_1_TypeUI_Working_Copy/` is unchanged.

In plain words: a new home page top, built only from the brand kit's colours, fonts, logo and icons, but used at full strength. It shows the promise, then the four steps, then a real task, and only then asks for the 15-minute intro.

## See it
- Proof: run the `website-proof` preview (port 18312), open `index.html`.
- Current site: port 18309. Older look (commit `34d38bf1`): `website-older`, port 18310 (served from the session scratchpad, so rebuild it with `git archive 34d38bf1 01_Brand_System/Website_v8_1_TypeUI_Working_Copy` if it is gone).
- Add `?still` to the address to switch motion off for screenshots.

## Files
- `index.src.html` is the page you edit. `python3 build.py` makes `index.html` with the logo mark and icons placed inline.
- `proof.css`, `proof.js`. Fonts are copied from the working copy and kept out of git (licensed).

## Kit rules this proof breaks (Brad decides)
- Colour amounts: the kit allows 78 percent near-white. The proof is mostly Tidal ink, Kōwhai and Tide.
- One gold moment per view: the hero has gold heading words, gold numbers and a gold button.
- Movement rules (still Review): the background mark changes colour in a slow loop (rays only, never moves); loops are otherwise not allowed.
- The mark appears in tints of Tide on ink, not only white on ink.

## Not done or not checked
- Only the hero, the task section and the closing ask. Other home sections and pages are not in the proof. Links to other pages do not work on the proof server.
- New wording to approve: hero line, step lines, "See it on a real task", "Pick a job you repeat every week...".
- Not seen: Safari, Firefox, a real phone, no-script view (checked by reading the code only), page speed.
