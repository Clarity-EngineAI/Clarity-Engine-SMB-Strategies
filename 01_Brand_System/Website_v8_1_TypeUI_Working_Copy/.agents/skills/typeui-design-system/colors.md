# Clarity Engine colours

Direction A, Kōwhai. Approved current brand colours. Source: `01_Brand_System/Current/COLOUR_IDENTITY/DIRECTION_A/values.md`. The older yellow #ffd64e, charcoal #1c1b1f, warm white #f9f6f0, pale purple #cec8f4 and the lilac, green and pink accents are retired.

## Website tokens

Set once in `style.css` `:root`. Old names are kept and hold kit values.

| Token | Value | Kit name | Role |
| --- | --- | --- | --- |
| `--ink` | `#051C1F` | Tidal ink | Text, headings, dark panels, footer |
| `--paper` | `#F8FAFD` | Chalk | Page, header notch, fields |
| `--yellow` | `#FCBB20` | Kōwhai | The one gold moment per view |
| `--kowhai-pressed` | `#E5A700` | Kōwhai pressed | Gold button hover and pressed |
| `--sand` | `#EBF1F4` | Mist | Quiet fill, hover, supporting bands |
| `--line` | `#D0D9DD` | Rule | Lines and dividers only, never a background |
| `--muted` | `#445D60` | Slate | Supporting text, field borders, dark-button hover |
| `--foam` | `#D7F4F3` | Foam | Quiet notice panel, hero accent words |
| `--tide` | `#005860` | Tide | Links, secondary actions, focus ring on light |
| `--leaf` | `#276438` | Leaf | Done state, with the word Done |
| `--on-dark` | `#D0D9DD` | Rule | Outline-button border on dark |
| `--lime`, `--blue`, `--coral` | aliases | | Legacy names: point at `--yellow` and `--foam` |

Kit colours with no website token yet: White `#FFFFFF` (used as `#fff` for text on dark) and Deep red `#8D1B19` (Problem state: red words, a 2 px red border and the word Problem).

See-through shadows and overlays use Tidal ink with alpha, such as `#051c1f12` to `#051c1fcf`. Two older shadow values remain in `experience.css` (`#2d27331a`, `#533b0710`) on the illustrated documents.

## Proportion and pairing

- Upper limits by area: Chalk and white 78 percent, Tidal ink 12 percent, Kōwhai 7 percent, Tide, Foam and states 3 percent.
- Kōwhai on white is only 1.7 to 1. Always pair gold with ink text. Never a thin gold line on its own.
- Amber means warning to most people, so warnings have no colour of their own. The words "Check this" carry it.
- Focus ring: Tide on light, Kōwhai on Tidal ink.
