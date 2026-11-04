# Colour identity: recommendation

Task CE-S306-COLOURIDENTITY-20261028-9d2c. 28 October 2026. Status DRAFT until Brad decides.

Look first: [COMPARE.html](COMPARE.html) (all three side by side), then [Direction A](DIRECTION_A/kit.html), [Direction B](DIRECTION_B/kit.html), [Direction C](DIRECTION_C/kit.html). Open them from a local server so the PP fonts load (command at the end).

## Recommendation: Direction A, Kōwhai

**What it is.** A deep gold, #fcbb20, on a clean cool-white page (#f8fafd), with a sea-teal ink (#051c1f text, #005860 for links). No purple, no beige. Gold is used once per view, always beside ink text. 12 colours in total, including the states.

**Why it wins.**
1. It fixes the exact thing you said. The old yellow was in the same colour family as the warm greys, so they read as dirty yellow. The new page has no yellow or brown in it. Gold against it is clean (hue gap 176 degrees, test says no mud).
2. It stays in the family you already know. The yellow is deeper and warmer, not new. The form, website and guide keep their feel, so the form session that is waiting can start straight away.
3. It is the most readable. Lowest approved text pair is 6.08 to 1 (needs 4.5). Weakest approved pair in all three colour-blind simulations is 6.01 to 1 or better.
4. The black mark sits on gold at 12.27 to 1 and the white mark sits on the ink at 17.61 to 1. Both marks have clear grounds.

## Honest cons

- It is the safest of the three, not the boldest. Gold plus dark ink is used by other brands, including trades and hazard signs. What stops that look is the rule: one gold moment per view, never stripes or a big flood.
- Gold on white is only 1.71 to 1. It must always sit beside ink. It can never be a thin line or text on its own.
- Amber is the usual "warning" colour, so Warning has no colour of its own. The words "Check this" carry it.
- Red and green states (Deep red and Leaf) are hard to tell apart for green-blind readers (contrast 1.08). Every state therefore carries its word: Done, Problem, Check this.
- On a weak projector or in strong glare, the weakest approved pair drops to 3.32 and 2.36 (glare). Use large text only there.
- Print is unproven. No print recipe exists. Print a proof of the gold before relying on it.

## Runner-up: Direction C, Bush

Strongest at a glance. A deep green field is the most ownable single-colour idea of the three, and the white mark on it reads as light in a dark place (white mark 10.92 to 1). It lost because deep green is common among established brands (food, coffee, outdoors, banking), because it moves away from the yellow and light feel you already have, and because it would mean redoing more of the website and form. If you want the most distinct look and are willing to redo more, pick C.

## Why B lost

The Dot is the cleverest idea and the closest to the mark. It lost because a one percent colour is not a palette that defines a brand at scale. It would also feel plain on most pages. The flame colour is near the orange some AI products use, and a red dot is a camera maker's mark. I could not verify either, so it carries legal and recognition risk. Its notice panels also have no tint, so it feels thinner.

## What each direction scores (from the tests)

| | A Kōwhai | B The Dot | C Bush |
|---|---|---|---|
| Colours | 12 | 11 | 11 |
| Lowest approved text pair | 6.08 | 5.05 | 5.37 |
| Weakest on projector | 3.32 | 1.97 | 3.22 |
| Signature on its page | 1.64 (needs ink) | 3.55 | 10.20 |
| Mud flags | none | none | none |

(Signature on page is contrast of the signature against the page colour. A and B need ink beside them. C is a dark field and reads on its own.)

## One question

Do you confirm Direction A, Kōwhai, as the colour identity? If not, say B or C, or name what to change.

## What a yes permits, and what still waits

A yes lets me write the proposed `BS1-draft-3` colour sections, `COLOUR_DECISION.md` ready for your lock, and update `CONFLICTS.md` (1, 2, 3, 7). It does not change the website, the form, any pointer file or any logo. The whole specification still needs your acceptance, and the form restyle (CE-S305-FORMSTYLE-20261028-4e7a) starts after that.

## Not checked

Real print, email dark mode, a person reading the sheets, screen readers. See `00_Governance/Reviews/CE-S306-COLOURIDENTITY-20261028-9d2c/REVIEW.md`.

## To view the pages

```bash
cd "/Users/admin/Developer/____Clarity Engine Business Setup/01_Brand_System/Current" && python3 -m http.server 8765
```

Then open `http://localhost:8765/COLOUR_IDENTITY/COMPARE.html`.
