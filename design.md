# Keepdear — Design

_Status: draft v1 (2026-12-05). Open topics are marked ❓._

## Feel
- **Warm but clean.** Warm oranges, yellows and a clean red, held together by white and gray-black.
- Sleek and simple, with nothing complex. The photos are the main content, and the interface stays quiet around them.
- **Both light and dark mode** (decided).
- Inspiration: two photos from the Berlin U-Bahn.
  - The yellow train with yellow and orange gerberas.
  - An orange-red tiled stairwell with a white ceiling, a black base and a slate floor.

## Color palette ❓ (pick one)

Three candidates. Contrast ratios are checked against the WCAG 4.5:1 minimum for normal text.

### A · Sunflower platform (from the U-Bahn and gerberas)
| Role | Name | Hex |
|---|---|---|
| Primary | Gerbera orange | `#EE8A1A` |
| Secondary | U-Bahn yellow | `#F2BC1B` |
| Soft highlight | Petal cream | `#FCEBB5` |
| Background (light) | Warm white | `#FAF6F0` |
| Neutral | Platform gray | `#6E6A66` |
| Ink / background (dark) | Coat black | `#1F1C1A` |

Sunny and optimistic. ⚠️ Orange and yellow need **dark text** on top (white on orange is only 2.5:1).

### B · Tiled stairwell (from the stairwell)
| Role | Name | Hex |
|---|---|---|
| Primary | Tile vermilion | `#C8401E` |
| Deep accent | Brick shadow | `#9A2F16` |
| Background (light) | Ceiling white | `#F5F4F1` |
| Light neutral | Steel rail | `#BDBFBF` |
| Neutral | Slate floor | `#61676A` |
| Ink / background (dark) | Tile black | `#131415` |

Bold, graphic and confident. White text on vermilion passes (5.0:1).

### C · Combined: warm but clean (favorite so far)
The neutrals come from the stairwell: ceiling white, slate and tile black. Orange and yellow are used sparingly as warm highlights, e.g. progress and the rediscovery suggestion. Two versions of the lead red are being tried:

| Role | Name | Light mode | Dark mode |
|---|---|---|---|
| Primary (buttons, favorite heart) | **C1: Tile vermilion** | `#C8401E` | `#E5603A` (lifted) |
| | **C2: Brick shadow** | `#9A2F16` | `#D4705A` (lifted to terracotta) |
| Warm highlight | Gerbera orange | `#EE8A1A` | `#EE8A1A` |
| Sunny highlight | Sun yellow | `#F2BC1B` | `#F2BC1B` |
| Background | Ceiling white / tile black | `#F5F4F1` | `#131415` |
| Secondary text, borders | Slate | `#61676A` | `#A3A8AA` |
| Text | Tile black / ceiling white | `#131415` | `#F5F4F1` |

Contrast checks (WCAG minimum for normal text is 4.5:1):

| Pair | C1 · Vermilion | C2 · Brick |
|---|---|---|
| White on the red | 5.0:1 | 7.5:1 |
| The red as text on ceiling white | 4.5:1 | 6.8:1 |
| Dark-mode red on tile black | 5.3:1 | 5.5:1 |

Both pass. The original reds can't be used as text in dark mode (vermilion 3.7:1, brick 2.5:1), which is why the dark-mode reds are lifted.

The other pairs:
- slate on ceiling white: 5.2:1
- body text: about 16.8:1 in both modes

**Decided (2026-12-05):** palette C with **C1 · Vermilion**. It replaces the original Bordeaux idea.

### Color roles ❓
Red as the *primary* color (every button) felt odd. Vermilion becomes the **accent**: the favorite heart, swipe-right and favorite counts. Three options for the primary color (buttons, main actions):

| Option | Primary (buttons) | Vermilion | Other highlight | Feel |
|---|---|---|---|---|
| **R1 · Black primary** | Tile black `#131415` (light) / ceiling white `#F5F4F1` (dark) | favorites | orange + yellow for progress | cleanest, most editorial, photos stand out most |
| **R2 · Orange primary** | Gerbera orange `#EE8A1A` with black text (7.3:1) | favorites | yellow for progress | warmest, friendliest |
| **R3 · Yellow primary** | Sun yellow `#F2BC1B` with black text (10.5:1) | favorites | orange for progress | most playful, most "Berlin U-Bahn" |

## Logo
- Idea: a **hand-drawn bouquet of flowers**. Gerberas would tie it to the inspiration photo.
- ❓ To be explored after the palette is settled.

## Still to define (later)
Typography, photo presentation, swipe interaction feel, motion, iconography, tone of voice.
