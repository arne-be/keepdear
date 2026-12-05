# Keepdear — Getting Photos In: Google, Apple, Phone Sync

_Researched 2026-12-04._

**Decided:**
- Google Photos is history. One Google Takeout import, no ongoing Google sync.
- Keepdear is a native iPhone app that syncs directly from the phone (see 3b).

## Summary

| Source | Live sync possible? | Favorites carried over? | Proposed way |
|---|---|---|---|
| **Google Photos** | ❌ No | ✅ Probably (via Takeout) | One-time **Google Takeout** import |
| **Apple Photos / iPhone** | ✅ Yes | ✅ Yes (`isFavorite`) | Keepdear iPhone app reads the library directly |
| **External hard drive** | — | ❌ No favorites | One-time import from the Mac, then sort by swiping |

## 1. Google Photos favorites

### What doesn't work anymore
- **Library API:** since 31 Mar 2025, apps can only read photos *they uploaded themselves*. Reading your library returns an error, so a live sync is impossible.
- **Picker API:** you can hand-pick photos in a Google window, but only **up to 2,000 per session**, and you can't pick "all favorites" automatically. It's fine for topping up a few photos, not for a full import.
- **Data Portability API (the EU export API):** Google Photos isn't among its covered data types, so this doesn't help either.

### What works: Google Takeout (one-time)
- Export Google Photos at takeout.google.com. You get the originals plus a **JSON file per photo** with the date, location, album and, according to community tools, a **`favorited` flag**.
- Takeout can also run **automatically every 2 months for a year**. That's a crude "sync" if you keep using Google Photos.
- Known quirks:
  - JSON and photo files can be split across different zip files.
  - File names don't always match.
  - Dates and locations are often missing from the photos themselves and only exist in the JSON file.
  - Proven tools handle this (e.g. GooglePhotosTakeoutHelper, exiftool).

**To verify:** do a small test Takeout of a single album and check that `favorited: true` really appears in the JSON files.


## 2. Apple Photos favorites (the old library)
- The iPhone app can read the whole Apple Photos library through Apple's photo framework (PhotoKit). Each photo says whether it's a favorite (`isFavorite`) and includes its date and location.
- With iCloud Photos set to "Optimize iPhone Storage", the originals live in iCloud. PhotoKit downloads them when the app asks for them. That's slower, but it works.
- **First run:** import the full Apple library, with favorites already marked as favorites.
- **Ongoing:** PhotoKit keeps a change history, so the app also notices photos you mark as favorites later in Apple Photos.
- Alternative for a big first import: a Mac tool such as `osxphotos` exports the library including favorites, which is faster on a desktop.

## 3. Uploading from the phone automatically

### Option A: Apple's new background upload extension (iOS 26.1+)
- Apple has offered this for backup apps since iOS 26.1 (`PHBackgroundResourceUploadExtension`). iOS uploads the photos itself, even when the app is closed.
- It uploads to a URL the app provides. That fits presigned upload links for Backblaze or S3, so no server of your own is needed.
- ⚠️ **Risks:**
  - Developer forums report that it is **never scheduled when iCloud Photos is enabled**. That's likely your setup.
  - Developers also report bugs on iOS 26.2.
  - It's new and may not be reliable yet.

### Option B: upload when the app is opened (plus nightly background tasks)
- The **swipe ritual** brings you into the app regularly anyway. Upload the new photos while you swipe:
  - originals → Deep Archive
  - favorites and previews → Backblaze
- Add iOS background tasks (`BGProcessingTask`). They usually run at night while charging, but iOS decides when.
- This is simple, proven, and fits the product idea: **photos enter Keepdear when you swipe them.**

**Proposal:** start with **B**, and add **A** later once it's stable.

### What "sync" means for Keepdear
1. A new photo appears on the phone.
2. It's uploaded (all originals go to the archive; that's the hybrid decision).
3. It waits in the swipe queue.
4. Swiping it right makes it a favorite, which puts it on fast storage.

You never delete anything on the phone by swiping. Freeing up phone space is a separate, deliberate step (later).

## 3b. Do we need an iOS app? (platform options)

| | Native iPhone app | Web app (browser / home-screen app) | Mac uploader + web app |
|---|---|---|---|
| Reads the Apple library automatically | ✅ | ❌ only photos you pick by hand | ✅ via the Mac's Photos library (`osxphotos`) |
| Sees Apple favorites | ✅ | ❌ | ✅ |
| Uploads automatically | ✅ on app open, at night, or via iOS 26.1 background upload | ❌ | ✅ when the Mac is on |
| Still needs iCloud Photos | ❌ reads the phone directly | — | ⚠️ yes, iCloud is the pipe from phone to Mac |
| Extra cost / effort | Apple Developer Program ~€99/year (free builds expire after 7 days) | none | Mac must be on; Mac needs disk space for originals |

- **A browser alone isn't enough** for automatic syncing. A web page can't read your photo library on its own. It can't see favorites and can't upload in the background.
- **Mac uploader + web app** works without an iOS app. But it keeps iCloud Photos as the transport, which goes against the goal of escaping iCloud costs.
- **Native iPhone app** is the clean way. It reads the phone directly, needs no iCloud, and swiping feels best when native.
- A hacky middle way exists: an **iOS Shortcuts automation** ("find favorite photos → upload"). It's possible, but fragile.

**Decided (2026-12-05):** a **native iPhone app**. Everything runs on the phone: reading the Apple library, swiping and uploading. No Mac in the loop.

## 4. Problems we'll have to solve
- **Duplicates.** Many photos exist in both Google and Apple. They need to be detected by file hash, with "near duplicates" (resized or re-compressed) matched by date and visual similarity.
- **Conflicting favorites.** If a photo is a favorite in Google but not in Apple, does it become a favorite? Proposal: favorite in either source = favorite.
- **Missing dates and locations.** Old hard drive photos and Takeout files need cleanup, with the Takeout JSON files as the source of truth.
- **Live Photos and videos.** These depend on the open scope question.

## Sources
- [Google Photos API updates (Library API changes)](https://developers.google.com/photos/support/updates)
- [Google Photos Picker API: sessions (maxItemCount 2,000)](https://developers.google.com/photos/picker/reference/rest/v1/sessions)
- [Data Portability API schema reference (no Photos)](https://developers.google.com/data-portability/schema-reference)
- [ExifTool forum: Takeout `Favorited` field](https://exiftool.org/forum/index.php?msg=77126)
- [Immich discussion: importing Takeout metadata](https://github.com/immich-app/immich/discussions/21392)
- [Apple: Uploading asset resources in the background](https://developer.apple.com/documentation/photokit/uploading-asset-resources-in-the-background)
- [9to5Mac: iOS 26.1 opens background backup to third-party apps](https://9to5mac.com/2025/10/24/ios-26-1-third-party-photos-backup-background/)
- [Apple forums: extension not scheduled with iCloud Photos enabled](https://developer.apple.com/forums/thread/822256)
- [Apple forums: background upload bug on iOS 26.2](https://developer.apple.com/forums/thread/815316)
