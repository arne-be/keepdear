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

### C · Combined: warm but clean
| Role | Name | Light mode | Dark mode |
|---|---|---|---|
| Primary (buttons, favorite heart) | Keepdear red | `#B83A1B` | `#E5603A` |
| Warm highlight | Gerbera orange | `#EE8A1A` | `#EE8A1A` |
| Sunny highlight | Sun yellow | `#F2BC1B` | `#F2BC1B` |
| Background | Warm white / warm black | `#F8F4EE` | `#141312` |
| Secondary text, borders | Slate | `#61676A` | `#9C9590` |
| Text | Ink | `#161515` | `#F3EEE8` |

Red leads, orange and yellow are used sparingly as warm highlights (e.g. progress, the rediscovery suggestion), and the neutrals keep it clean.

Contrast checks:
- white on red: 5.7:1
- dark red on warm black: 5.4:1
- slate on warm white: 5.2:1
- body text: about 16:1 in both modes

❓ **Bordeaux.** The first brain dump mentioned Bordeaux as the accent. The photos point to vermilion or orange-red instead. Does the vermilion replace Bordeaux, or should Bordeaux stay as the deep accent?

## Logo
- Idea: a **hand-drawn bouquet of flowers**. Gerberas would tie it to the inspiration photo.
- ❓ To be explored after the palette is settled.

## Still to define (later)
Typography, photo presentation, swipe interaction feel, motion, iconography, tone of voice.
