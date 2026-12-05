# Keepdear — Problem Statement

_Status: draft v2 (2026-12-04)_

## The problem

My life in photos is scattered:
- about half in **Google Photos**, half in **Apple Photos**
- a big part only on an **external hard drive**, which I never look at

The cloud parts cost more every year and keep running out of space. The drive part is effectively invisible. There is no single place where I can scroll through the moments that mattered to me.

On top of that, I take far more photos than I'll ever look at. Taking pictures has become thoughtless.

## What Keepdear is

One personal home for the favorite photos of my life:
- stored in **cheap storage I own**, so it lasts forever and I'm never locked in
- organized by **time** and **place**, so I can look back on my life
- kept current by a **swipe ritual**: each time I open the app, I swipe through the photos taken since my last visit and choose favorites

## Principles

1. **Reminiscing first.** Opening the app should feel like flipping through a personal album, not like managing files.
2. **Swiping costs effort on purpose.** Every photo taken has to be swiped once. Swiping 800 holiday photos should hurt a little, so next time I take fewer and more deliberate ones. Mindful photography is a goal, not a side effect.
3. **Rediscovery as a ritual.** The backlog (the hard drive, old Google and Apple photos) is swiped bit by bit, for example: "Now look back at December 2011."
4. **Favorites are what matter.** The default view shows favorites. Everything else is secondary.
5. **I own the files.** They are stored as plain originals with open metadata, so I can leave the app at any time without losing anything.
6. **Sleek and simple.** Few screens, no complexity. Bordeaux red is the accent color.

## Success looks like

- All three sources are merged into one timeline.
- The storage bill is clearly lower than iCloud or Google One. If it isn't, the project isn't worth it (see [cost-comparison.md](cost-comparison.md)).
- The hard drive photos are visible and browsable again.
- I open the app because I want to, not because I have to.
- Over time, I take fewer but better photos.

## Not the goal (for now)

Sharing, editing (except dates), replacing the phone's camera roll, shared libraries.

## Decisions

- **Storage: hybrid** (decided 2026-12-04). Favorites and small previews of every photo go on fast storage (Backblaze B2). Every original goes into AWS Glacier Deep Archive (Frankfurt) as the "forever" copy. The "all photos" view shows previews, and a full-resolution original can be requested when needed. See [cost-comparison.md](cost-comparison.md).
- **Platform: web app + native iPhone app, web app first** (decided 2026-12-05).
  - The **web app** handles setup, the backlog import (hard drive, Google Takeout), browsing and swiping.
  - The **iPhone app** comes second. It reads the Apple library directly, including favorites, and syncs new photos from the phone. No Mac and no iCloud in the daily loop.
  - Until the iPhone app exists, new phone photos don't sync automatically.
  - See [sync-and-import.md](sync-and-import.md).
- **Google Photos: one-time Takeout import** (decided 2026-12-04). No ongoing Google sync.
- **Accounts** (decided 2026-12-05). Sign-up and log-in from day one, with email + password. Each user has their own separate library, and there are no shared libraries. For now there's only one user.
- **Storage is invisible to users** (decided 2026-12-05). We set up Backblaze and AWS in the background. "Bring your own storage" is a [future feature](future-features.md).
- **Albums are in scope** (decided 2026-12-05). Album photos are kept in full size on fast storage, like favorites, but they are not automatically favorites. Albums can be created, renamed and deleted.
- **The only edit is the date** (decided 2026-12-05). Dates come from metadata, then from folder or file names, otherwise "Date unknown" for the user to fill in.
- **The daily suggestion can always be ignored** (decided 2026-12-05). New photos lead to the swipe ritual. No new photos and X hours since the last visit lead to rediscovery of a random unfinished month. See [user-journeys.md](user-journeys.md).

## Open questions

- **Library size:** how many GB are on the hard drive, in Google Photos and in Apple Photos?
- **Scope of media:** photos only, or also videos and Live Photos?
- **Google Takeout favorites:** test whether the `favorited` flag really appears in the JSON files.
