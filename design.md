# Keepdear — Design

_Status: draft v2 (2026-12-05). Open topics are marked ❓._

## Feel
- **Warm but clean.** Warm oranges, yellows and a clean red, held together by white and gray-black.
- Sleek and simple, with nothing complex. The photos are the main content, and the interface stays quiet around them.
- **Both light and dark mode** (decided).
- Inspiration: two photos from the Berlin U-Bahn.
  - The yellow train with yellow and orange gerberas.
  - An orange-red tiled stairwell with a white ceiling, a black base and a slate floor.

## Color palette ✅ (decided 2026-12-05)

![Keepdear color palette in light and dark mode](design/palette.svg)

| Role | Name | Light mode | Dark mode | Used for |
|---|---|---|---|---|
| **Primary** | Gerbera orange | `#EE8A1A` | `#EE8A1A` | buttons, main actions. Always with **black text** (7.3:1). |
| **Accent** | Tile vermilion | `#C8401E` | `#E5603A` (lifted) | everything "favorite": the heart, swipe-right, favorite counts |
| **Highlight** | Sun yellow | `#F2BC1B` | `#F2BC1B` | progress (e.g. "23% of your past rediscovered"), small moments of joy |
| **Background** | Ceiling white / tile black | `#F5F4F1` | `#131415` | app background |
| **Secondary** | Slate | `#61676A` | `#A3A8AA` | secondary text, borders, outline buttons |
| **Text** | Tile black / ceiling white | `#131415` | `#F5F4F1` | body text, headings |

Rules:
- **Red means favorite.** Vermilion is never used for buttons, warnings or decoration, only for what you love.
- **Orange is for doing.** Every main action is orange with black text. Never put white text on orange (only 2.5:1).
- Yellow is used sparingly and never as text on light backgrounds.
- Keep the interface mostly neutral (white, slate, black). The warmth comes from the photos and small highlights.

Contrast checks (WCAG minimum for normal text is 4.5:1):

| Pair | Ratio |
|---|---|
| Black text on orange | 7.3:1 |
| Vermilion as text on ceiling white | 4.5:1 |
| Lifted vermilion on tile black | 5.3:1 |
| Slate on ceiling white | 5.2:1 |
| Light slate on tile black | 7.7:1 |
| Body text, both modes | 16.8:1 |

<details>
<summary>How we got here</summary>

- Inspiration: two Berlin U-Bahn photos, a yellow train with gerberas and an orange-red tiled stairwell.
- Three candidate palettes:
  - **A · Sunflower platform:** orange, yellow, cream, warm white
  - **B · Tiled stairwell:** vermilion, brick, ceiling white, slate, black
  - **C · Combined**
- Palette C was refined with ceiling white and tile black. **Vermilion** won over **brick** (`#9A2F16`) and replaced the original Bordeaux idea.
- Red as the primary color felt odd, so vermilion became the accent. Three primaries were compared: black, **orange** and yellow. Orange won as the warmest and friendliest.

</details>

## Logo
- Idea: a **hand-drawn bouquet of flowers**. Gerberas would tie it to the inspiration photo.
- ❓ To be explored after the palette is settled.

## Still to define (later)
Typography, photo presentation, swipe interaction feel, motion, iconography, tone of voice.
