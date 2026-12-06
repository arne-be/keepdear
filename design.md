# Keepdear — Design

_Status: draft v2 (2026-12-05). Open topics are marked ❓._

**Overview with example screens:** [design/summary.html](design/summary.html)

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

The values live in one place: [`design/tokens.json`](design/tokens.json). The logo generator reads it, and the web and iPhone apps will too (TypeScript can import JSON directly). Change a color there, not in code.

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

## Logo ✅ (decided 2026-12-05)
**P5 without the sun:** a single watercolor gerbera with orange petals and a vermilion heart. The full description, variants, files and usage rules are in **[logo.md](logo.md)**.

![Keepdear logo with wordmark](design/logo/keepdear-lockup.svg)

<details>
<summary>How we got here</summary>

- A **bouquet of flowers that looks painted in watercolor** (decided 2026-12-05): soft translucent washes, uneven edges, a little paper grain. No hard ink outlines.
- Gerberas, which tie it to the inspiration photo, in the palette colors: orange, yellow and vermilion. The stems and leaves are a muted sage green.
- Watercolor needs a **light background**. On tile black the washes lose their glow, so the app icon will most likely be ceiling white or white.
- The final logo should ideally be **painted for real** (by hand or by an illustrator), then scanned and cleaned up. The SVG sketches only set the direction.

### Directions
| | Concept | Feel |
|---|---|---|
| **W1** | Three gerberas (yellow, orange, vermilion) in a kraft-paper cone | the most "bouquet". The red flower is the favorite. |
| **W2** | A single orange gerbera on a stem | simplest, most legible as a small app icon |
| **W3** | Five small flowers tied with a vermilion ribbon | delicate, a hand-picked bunch |

**Shortlist (2026-12-05):** W1 (paper cone) and W2 (one gerbera). Each was explored in five painting styles:

| Style | Paper cone | One gerbera | What it is |
|---|---|---|---|
| Loose | C1 | G1 | few big, wet strokes that bleed into each other. Airy and spontaneous. |
| Bold | C2 | G2 | thick, saturated pigment with dark edges, almost gouache. Strong at small sizes. |
| Fine | C3 | G3 | many thin petals in two layers. Detailed and delicate. |
| Bloom | C4 | G4 | each flower is one round wash with a darker rim. Abstract and very simple. |
| Tilted | C5 | G5 | flowers seen at an angle. More natural, like a real bouquet. |

Feedback: **Loose** (few petals, simple) and **Fine** (thin petals, not crowded) are liked, but Loose was too blurry. Round 3 combines fewer or thinner petals with sharp edges and bold color:

| Version | Paper cone | One gerbera | What it is |
|---|---|---|---|
| A · Loose, sharp | C-A | G-A | 7 broad petals, crisp edges |
| B · Loose, saturated | C-B | G-B | 7 broad petals, strong pigment, darker edges |
| C · Sparse fine | C-C | G-C | 12 thin petals in one layer, golden ring around the center |
| D · Fine, saturated | C-D | G-D | 18 thin petals, strong color, fine dark edges |
| E · Layered | C-E | G-E | pale wash of 6 broad petals with 12 thin saturated ones on top |
| F · Starburst | C-F | G-F | 9 long, thin petals, the most open |

**Direction (2026-12-05): one gerbera.** Experiment: bring the main palette colors into the single flower.

| Version | Name | Idea |
|---|---|---|
| P1 | Sunset rings | orange outer petals, vermilion inner petals, yellow center |
| P2 | Alternating petals | petals take turns: orange, yellow, vermilion |
| P3 | Color sweep | petal color moves around the flower: yellow → orange → vermilion |
| P4 | Dipped tips | orange petals with yellow tips and a vermilion base |
| P5 | Sun behind | orange flower with a vermilion heart over a soft yellow wash |
| P6 | Palette only | no green. Slate stem and leaves, and an orange, vermilion and yellow flower. |

The color sweep (P3) is reminiscent of the color circle in photography: the color wheel, a camera aperture, and Apple's Photos icon. That led to exploring how to bring the **photography angle** into the gerbera:

| Version | Name | Idea |
|---|---|---|
| L1 | Aperture petals | the flower head is a lens aperture: 8 blades in the color sweep, the dark opening as the center |
| L2 | Lens heart | the color-sweep gerbera with a camera lens as its center (dark disc, ring, glint) |
| L3 | Viewfinder | the gerbera framed by four viewfinder corners |
| L4 | Instant photo | the gerbera painted inside a tilted instant-photo frame |
| L5 | Shutter swirl | broad petals overlapping in a pinwheel like shutter blades, in the color sweep |

⚠️ **Stay clear of Apple's Photos icon.** It is a pinwheel of rainbow petals. A pinwheel or color-sweep flower (L5, and to a degree L1) could look like a copy, which is a trademark risk and confusing next to it on the home screen. Keeping to the palette colors (no full rainbow) and the watercolor texture helps.

**Shortlist (2026-12-05):** P3 · Color sweep, L5 · Shutter swirl, P5 · Sun behind, G-B · Loose saturated.

Combinations of the shortlist:

| Version | Name | Idea |
|---|---|---|
| M1 | Loose sweep | G-B's 7 broad saturated petals, colored in the P3 sweep |
| M2 | Swirl in the sun | L5's shutter swirl over P5's yellow sun, with a vermilion heart |
| M3 | Saturated sun | G-B's loose saturated orange flower over P5's sun, with a vermilion heart |

**Final comparison:** P5 · Sun behind vs. **P5 · Without sun** (same orange flower and vermilion heart, no yellow wash).

**Final pick:** P5 without the sun.

The wordmark is lowercase **keepdear** next to the flowers. The typeface will be chosen together with typography.

</details>

## The brand in the app (exploration, 2026-12-05)
Based on logo **P5**. The sun is dropped everywhere (decided 2026-12-05).

### Logo in dark mode
- On dark backgrounds, watercolor can't use the "multiply" look (pigment soaking into white paper). The pigment sits **on top** instead, in slightly lighter shades:
  - petals `#F29A3A`
  - heart in the dark-mode vermilion `#E5603A`
  - a **yellow** center dot instead of black
  - stems `#9DAE72`
  - the sun wash at lower opacity (22%)
- There's a faint light paper grain on dark.

### Two levels of flower
- **Watercolor logo:** for brand moments. The header wordmark, the app icon, the splash screen and the pull-to-refresh animation.
- **Flat gerbera glyph:** for small UI icons. 8 petals plus a center, filled orange with a vermilion center when active, outlined when inactive. Watercolor turns muddy at 16–24 px.

### Ideas being explored
| Where | Idea |
|---|---|
| Header | small watercolor flower + **keepdear** wordmark, profile icon on the right, Favorites / All toggle (active = orange) |
| Tab bar (footer) | ~~Favorites = flower glyph, All = grid, Map = pin, Albums = stacked cards~~ → no tab bar, replaced by the side menu (see Navigation) |
| Favorites | **a flower instead of a heart.** Tapping makes the petals pop open one by one ("bloom"). |
| Pull to refresh | ~~bobbing watercolor flower~~ → replaced by the petal-by-petal loader (see Motion) |
| Swipe ritual | dragging a card right shows a "Keep" stamp with the flower, and left shows "Pass" |
| Rediscovery progress | a flower of 12 petals that fill in one by one. The center turns vermilion when your whole past is rediscovered. |
| Loading | petals light up in turn, like a spinner |

More ideas (not drawn yet):
- **Splash screen:** the flower blooms open when the app starts.
- **End of the swipe ritual:** each new favorite adds a flower to a **bouquet** that grows, a nod to the paper-cone concept.
- **Map:** pins are small flowers, and clusters are bouquets with a count.
- **Empty state:** a lone stem with no bloom. "Nothing new since last time."
- **Whole year rediscovered:** a short shower of petals.
- Respect "reduce motion": the animations turn off.

## Typography ✅ (decided 2026-12-05)
**Georgia + Nunito.** Preview: [design/typography-options.html](design/typography-options.html) (card G7).

| Role | Font | Examples |
|---|---|---|
| **Voice:** wordmark, titles, dates as headings, names of places in the app | **Georgia** Regular | "keepdear", "December 2011", "Your last 3 weeks", menu items like "Timeline", "Look back", "Albums" |
| **Worker:** everything functional | **Nunito** Regular / SemiBold | buttons, counts, labels, body text, settings |

- Georgia's oldstyle numbers ("2011" at lowercase height) are part of the look. Keep them.
- Nunito's rounded ends make the small text soft and cozy, which fits the watercolor flower.
- **Availability:**
  - Georgia is built into iOS and macOS.
  - Nunito is free (SIL Open Font License) and gets bundled with the app and served on the web.
  - On the web, Georgia is missing on Android and Linux. Use **Gelasio** (a free Georgia look-alike) as the fallback: `font-family: Georgia, Gelasio, serif`.
- ❓ Type scale (exact sizes and weights) is defined during prototyping.

<details>
<summary>How we got here</summary>

- **Georgia** (decided 2026-12-05) for the **wordmark** and for **titles** such as "December 2011".
- **Why two typefaces:** a serif with personality for the few big, emotional moments (the name, dates, titles), and a quiet partner for the many small functional bits (buttons, counts, labels). The partner is plain on purpose: at 11–14 px, a font with lots of character gets harder to read and starts competing with the photos. Contrast between the two also makes the hierarchy clear without extra colors or sizes.
- The generic partners (Inter, SF Pro, DM Sans) felt too basic. Options with more character, all with Georgia:

| Option | Partner | Feel |
|---|---|---|
| G1 | Georgia everywhere (italic for secondary text) | printed photo album |
| G2 | Gill Sans (built into iOS) | classic 1920s British, bookish |
| G3 | Avenir Next (built into iOS) | warm geometric, clean |
| G4 | Jost | Futura-like, vintage travel poster |
| G5 | Karla | slightly quirky, handmade |
| G6 | Georgia + DM Mono for dates and counts | film-camera date stamp, the photography angle |
| G7 | Nunito | rounded, cozy |

- **Licensing:** Georgia is built into iOS and macOS, so the iPhone app can use it directly. On the web it's missing on Android and Linux, and serving it as a webfont needs a license. Plan a close fallback (e.g. Gelasio, a free Georgia look-alike).


</details>

## Photo grid ✅ (decided 2026-12-05)
**A · Tight, soft corners:** 3 px gaps and 4 px corner radius, three columns, grouped by month under a Georgia month title. The month title is clearly the biggest text (about 22 pt on the phone, 28 px on the computer). The count and place below it are small Nunito in slate (about 10–12). On the computer the grid has more columns (about 7). Preview: [design/ui-options.html](design/ui-options.html).

## Tone of voice ✅ (decided 2026-12-05)
**Warm and quiet.** Inviting, like a small wind-down ritual: "Take a few minutes to keep the best ones."
- Short and gentle, no exclamation marks, no hype.
- **Invite, don't ask.** Use calm suggestions, not hesitant questions.
  - ✅ "Take a look back at December 2011."
  - ✅ "Look back at December 2011."
  - ❌ "December 2011 is waiting, if you feel like looking back."
  - ❌ "Want to look back further?"
- Avoid the word "reminisce". Prefer plain words like *look back*, *revisit*, *remember*.
- Examples:
  - opening the app: "47 new photos since 12 November. Take a few minutes to keep the best ones."
  - after swiping: "Your last 3 weeks. 9 favorites kept."
  - nothing new: "Nothing new since last time. Take a look back at December 2011."
- **Language: English only** (decided 2026-12-05). All texts live in one file, so German can be added later.

## Motion ✅ (decided 2026-12-05)
**Almost none.** The app is static and instant. The simplest option.
- **The one exception is loading:** a small flower whose **petals fill in one by one** (like the rediscovery progress), then the center turns vermilion and it starts again. This replaces the bobbing flower and floating petals.
- The swipe movement itself stays, because it's the core interaction.
- With "reduce motion" on, the loader shows a static flower.

## Icons ✅ (decided 2026-12-05)
**Hand-drawn.** Rounded line icons with a slight wobble, like ink on paper, so they belong with the watercolor logo. Line width 1.6 on a 24 px grid. The wobble is **light** (chosen over two stronger levels): barely there, like clean lines with a human touch. In the preview the wobble comes from an SVG displacement filter (see [design/nav-icons-options.html](design/nav-icons-options.html)). For the real app the icons should be drawn once as fixed paths, so they look the same everywhere and stay sharp.

## Navigation ✅ (decided 2026-12-05)
**Timeline first.** The timeline is the app. Everything else (look back, map, albums, import, settings) sits in a **side menu you can hide**. There's no tab bar.
- **On the phone, the menu opens as a "tilted print"** (chosen over slide-over, icon rail and the other push-aside variations). The **whole screen** moves to the right, shrinks a little and tilts about 5°, like a photo pushed aside on a table. The menu sits underneath.
- **It follows your finger.** Like the iPhone app switcher (pulled up from the bottom), but pulled from the **left edge**: the screen moves, shrinks and tilts continuously with the finger. Let go past about 40% and it settles open. Otherwise it falls back. Tap the pushed screen or drag it back to close.
- **Menu items are in Georgia** with the hand-drawn icons. The current item gets a soft orange pill.
- **On the computer: a sidebar, not the tilted print.** On a computer you want to keep scrolling the timeline while the menu is open, which the tilted print doesn't allow. Closed, the timeline fills the window. Open, the menu is a sidebar on the left and the timeline sits next to it, still fully usable. It opens with the menu icon or a keyboard shortcut.
- **The tilted print is for the phone** (and small windows).
- Try it: [design/nav-icons-options.html](design/nav-icons-options.html) (drag the phone).

## Swipe ritual screen ✅ how many at once (decided 2026-12-06) · ❓ the rest
**Decided: prototype 8 · moments in pages, snap down, with zoom.** Photos from one moment are packed onto pages (up to 6 by default). Swipe up and the next page pops into place; swipe down to go back. The magnifiers top right switch between 1, 4, 6 or 12 per page. Tap a photo to see it large, tap its flower to keep, press and hold to peek. Still open: the finish screen, and which of the older options below still apply now that there's no one-by-one swiping.

**First question: how many photos at once?** Eight working prototypes in [design/swipe-prototypes.html](design/swipe-prototypes.html): one at a time, blocks of 6, smart groups + Next, smart groups as a vertical scroll (TikTok-like), scroll and tap (a feed where scrolling past means pass), and big photo + filmstrip. **Current favorites (2026-12-06): blocks of 6 combined with smart groups**, without a Next button:
- **7 · Moments of 6, snap down:** whole moments are packed onto pages of up to six photos; a big moment continues on the next page. A quick flick up (or one scroll) and the next page pops into place with a small overshoot. The page stays still while you decide, and moving on is fast.
- **Tiles (2026-12-06):** tap a photo to see it large, tap the flower on it to keep. Press and hold for an iPhone-like peek: the photo grows out of its tile over a blurred screen, with "Keep as favorite" and "See full screen" below. No corner arrows. You can always scroll back up, also from the finish.
- **8 · Same, with zoom:** zoom buttons top right switch between one photo, up to 4, 6 or 12 per page. The photo you're on stays on screen.

"Smart groups" are photos taken within a few minutes of each other (one moment). The goal: see each photo properly and decide easily, without endless swiping.

Options in [design/swipe-options.html](design/swipe-options.html): the layout (full photo / print on the table / calm card), the buttons (round icons / words / just swiping), how a swipe looks while dragging (stamp / blooming flower / quiet tilt), and the finish screen (collage / prints on the table / bouquet).

## Still to define (later)
- **Map style:** explicitly postponed (2026-12-05).
- **Swipe ritual details:** the finish screen, five options to try next to prototype 8 (A collage / B prints on the table / C bouquet / D by moment / E then look back), and the default zoom level.
