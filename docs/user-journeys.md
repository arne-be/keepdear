# Keepdear — User Journeys

_Status: draft v3 (2026-12-05). The open questions are marked ❓._

The 🌐 web app comes first. The 📱 iPhone app follows.
Storage (Backblaze and AWS) is set up by us in the background. Users never see storage keys.

## Overview

| # | Journey | Where | How often |
|---|---|---|---|
| 0 | Sign up and log in | 🌐 📱 | once, then stay logged in |
| 1 | First setup: bring your photos home | 🌐 (Apple live sync: 📱) | once, maybe in chunks |
| 2 | Opening the app: what greets you | 🌐 📱 | every visit |
| 3 | The swipe ritual: "since last time" | 📱 🌐 | when new photos arrived |
| 4 | Rediscovery: "Now look back at December 2011" | 🌐 📱 | when nothing new arrived |
| 5 | Reminiscing: scrolling through favorites | 🌐 📱 | whenever |
| 6 | Browsing by place: the map | 🌐 📱 | whenever |
| 7 | Albums | 🌐 📱 | whenever |
| 8 | Fixing a date | 🌐 📱 | as needed |
| 9 | Changing your mind and getting originals back | 🌐 📱 | rarely |

---

## 0. Sign up and log in 🌐 📱
- Each user has their **own account and their own library**. There are no shared libraries and no multiple people on the same photos.
- For now, the only user is me, but sign-up and log-in exist from day one.
- **Log-in: email + password** (decided). Other methods are a [future feature](future-features.md).

## 1. First setup: bring your photos home 🌐
1. Welcome: "All your favorite moments, in one place you own."
2. Choose where your photos are. You can do several, one after the other:
   - **Google Photos**
   - **iCloud / Apple Photos**
   - **Hard drive / folder**
3. Keepdear reads each photo's date, location and favorite flag. It skips duplicates and shows progress: "4,213 of 18,940 photos · 3 duplicates skipped".
4. Behind the scenes:
   - Originals go to the archive.
   - Previews go to fast storage.
   - Favorites go to fast storage in full size.
5. When it's done: "18,940 photos are home. 612 were already favorites. 18,328 are waiting to be rediscovered."

### What "connect" really means per source

| Source | Truly "connect" (live link)? | What the user actually does |
|---|---|---|
| **Google Photos** | ❌ Google closed its API in 2025 | A guided **Google Takeout**: "Click here → export → drop the zip files here". The `favorited` flag comes along in the JSON files. |
| **iCloud** (web) | ❌ No public iCloud Photos API | A guided **Apple data export** (privacy.apple.com → "Get a copy of your data" → iCloud Photos). This includes `Photo Details.csv` with a `favorite` column. ⚠️ Doesn't work with Advanced Data Protection turned on. |
| **iCloud / Apple Photos** (📱) | ✅ | The iPhone app reads the library directly and keeps syncing new photos. |
| **Hard drive** | — | Drop a folder in the browser. |

So in the web app, "connect Google / iCloud" is a **guided export and upload** that should feel as close to "connect" as possible. A real live connection to Apple only comes with the iPhone app.

- Imports can be paused and resumed. The browser tab has to stay open while uploading.

### How a photo gets its date
1. From the photo's own metadata (EXIF), or from the Takeout JSON or Apple CSV.
2. If that's missing and the photo came from a folder: from the folder or file name (e.g. `2011/12 Barcelona/`, `IMG_20111224_…`).
3. If that fails too: **"Date unknown"**. These photos collect in a "When was this?" pile so you can add the date (→ journey 8).

## 2. Opening the app: what greets you 🌐 📱
On every opening, Keepdear suggests one thing. You can always **ignore it** and go straight to your favorites.

| Situation | Suggestion |
|---|---|
| New photos since last time | → **Swipe ritual** (journey 3): "47 new photos since 12 November" |
| No new photos, and at least **X hours** since the last opening | → **Rediscovery** (journey 4): "Now look back at December 2011" |
| Otherwise | → Straight to the home screen (favorites) |

- ❓ What should X be? Kept open on purpose, to be tuned in prototyping.

## 3. The swipe ritual: "since last time" 📱 (🌐 too)
1. The suggestion: "47 new photos since 12 November". **Start** or **Later**.
2. You go through the new photos, oldest first:
   - **Right** = favorite ❤️
   - **Left** = not a favorite
   - **Undo** the last swipe.
3. On purpose, there's no "favorite all" and no "skip the rest". Every photo gets decided once (principle 2 in the problem statement).
4. You can leave at any point. The queue remains and continues next time.
5. Finish screen: a small collage of the favorites you just picked, e.g. "Your last 3 weeks: 9 favorites."

- ❓ **Single photo or grouped?** Open on purpose, to be decided in prototyping. Options:
  - one photo at a time
  - grouped by moment or burst (pick favorites within a group)
  - a mix
- Until the iPhone app exists, this queue only fills from imports.

## 4. Rediscovery: "Now look back at December 2011" 🌐 📱
1. Offered when you open the app with **no new photos** and **at least X hours since the last opening**. It's also always reachable from the home screen.
2. Keepdear picks **one random month** among the months not yet rediscovered: "December 2011 · 214 photos". Each opening can suggest a different one.
3. Same swiping as journey 3.
4. Finish screen: "December 2011: 11 favorites." Plus overall progress: "You've rediscovered 23% of your past."

## 5. Reminiscing: scrolling through favorites (home screen) 🌐 📱
1. The home screen is your favorites: a calm, full-width scroll, newest first, grouped by month.
2. A **Favorites / All** toggle at the top. "All" shows previews of every photo.
3. A year scrubber on the side for jumping quickly to, say, 2014.
4. Tap a photo to open it full screen, with the date, place and a small map pin.

## 6. Browsing by place: the map 🌐 📱
1. A map view shows favorites as clusters.
2. Zoom into a place to see the photos taken there, sorted by time.
3. The same Favorites / All toggle applies.

## 7. Albums 🌐 📱
A separate view next to Favorites and Map (in the side menu or tab bar).
1. **Album overview:** a grid of albums, each with a cover photo, name and photo count.
2. **Create an album:** give it a name, then add photos.
3. **Add photos to an album:**
   - from a photo's full-screen view ("Add to album"), or
   - by selecting several photos in a grid.
4. **Inside an album:** photos sorted by date, with the option to remove a photo from the album (the photo itself stays in your library).
5. Album photos are kept **in full size on fast storage**, just like favorites. But being in an album does **not** make a photo a favorite. The two are independent. Adding a photo that is only in the archive triggers the 12–48 h restore (→ journey 9).
6. **Rename or delete an album.** Deleting an album never deletes its photos.

## 8. Fixing a date 🌐 📱
- The **only editing feature** for now. Everything else (cropping, filters, captions) is out.
- From a photo's full-screen view: tap the date and change it.
- From the "When was this?" pile: go through photos without a date and give each one a date.
- Select several photos and give them the same date in one go (e.g. a whole scanned album).
- Photos with a new date move to the right place in the timeline and the rediscovery months.

## 9. Changing your mind and getting originals back 🌐 📱
- Toggle ❤️ on any photo at any time. Becoming a favorite moves its full-size version to fast storage.
- **Full resolution of a non-favorite:**
  1. Tap "Get original".
  2. See: "Ready in about 12–48 h."
  3. Get a notification when it's ready, with the download available for a few days.

## Not in these journeys (for now)
Sharing, search, editing (except dates), deleting photos, shared libraries.
For later ideas, see [future-features.md](future-features.md).
