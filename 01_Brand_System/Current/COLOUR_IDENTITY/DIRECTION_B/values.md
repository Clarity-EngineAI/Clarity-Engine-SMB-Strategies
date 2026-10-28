# Direction B: The Dot values

Task CE-S306-COLOURIDENTITY-20261028-9d2c. Proposal only. Hex values are computed from the OKLCH rule in [../TESTS/directions.py](../TESTS/directions.py); test output in [../TESTS/results.txt](../TESTS/results.txt).

Idea: Black and white, like the mark itself, with one hot dot. The brand is the logo's own idea: a field of radiating light and one separate point of attention. Colour appears only as that dot, never as a fill.

| Name | HEX | RGB | HSL | OKLCH | Role | Rule |
|---|---|---|---|---|---|---|
| White | #FFFFFF | 255 255 255 | 0 0% 100% | 1.000 0.000 90 | Page, print page, inputs | Fixed pure white. |
| Paper | #F7F7F7 | 247 247 247 | 0 0% 97% | 0.976 0.000 90 | Web and form page | Neutral, chroma 0, lightness 0.975. |
| Fog | #EBEBEB | 235 235 235 | 0 0% 92% | 0.940 0.000 90 | Quiet fill, hover, selected row | Neutral, lightness 0.94. |
| Rule | #D4D4D4 | 212 212 212 | 0 0% 83% | 0.870 0.000 90 | Lines and dividers (decoration only) | Neutral, lightness 0.87. |
| Ink | #0F0F0F | 15 15 15 | 0 0% 6% | 0.168 0.000 90 | Text, headings, dark panels, primary button | Neutral, lightness 0.17. Matches the black mark. |
| Graphite | #555555 | 85 85 85 | 0 0% 33% | 0.450 0.000 90 | Supporting text, text-box borders, disabled text | Neutral, lightness 0.45. |
| Ember | #E84E10 | 232 78 16 | 17 87% 49% | 0.631 0.200 38 | The signature: the dot. Marker, bullet, one underline. Never a fill larger than a coin. | Hue 38 (flame, between red and orange), lightness 0.63, chroma 0.20. |
| Ember pressed | #CC3F00 | 204 63 0 | 19 100% 40% | 0.568 0.186 38 | Dot hover or pressed | Signature lightness minus 0.063. |
| Ember deep | #AF2F02 | 175 47 2 | 16 98% 35% | 0.500 0.171 36 | Links on white or paper (text version of Ember) | Hue 36, lightness 0.50, chosen to clear 4.5 on white. |
| Deep red | #8D1925 | 141 25 37 | 354 70% 33% | 0.420 0.150 22 | Problem: red words plus a 2 px red border plus the word Problem | Hue 22, lightness 0.42. Must always carry the word. |
| Leaf | #236436 | 35 100 54 | 138 48% 26% | 0.449 0.099 150 | Done: green words plus the word Done | Hue 150, lightness 0.45. |

Colour count: 11. Logo rule: Black mark on white, paper, fog and Ember. White mark on Ink.

Proportion (upper limits by area): White and paper 86 percent, Ink 12 percent, Ember 1 percent, Fog, Rule, states 1 percent.

One-view rule: One Ember dot per view. It marks the one thing that matters. It is never a fill.

Honest cons:
- Flame sits close to the orange used by some well-known AI products. I could not verify exact values or any rights. The dot-only rule is the difference, and it is a rule people can break.
- A red dot is also the famous mark of a camera maker. I could not check trademark reach. Showing it on a page with the mark may need a legal look.
- With no tinted panels, a notice is a border and a dot. It is clean, and it is plainer than the other two.
- It is the least colourful. On a weak layout it will look unfinished, not restrained.
- Deep red (errors) and Ember are close in hue. They are kept apart by tone and by the word "Problem".
