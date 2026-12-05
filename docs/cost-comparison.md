# Keepdear — Storage Cost Comparison

_Prices checked on the official pages on 2026-12-04. Prices change, so check them again before deciding._
_USD is converted at about 0.9 €/$ (an assumption). Scenario totals **include 19% VAT** so all options compare fairly: iCloud and Google already include it, the others add it for private customers (assumed for Backblaze, Cloudflare and AWS, not checked)._

## Verified price list

| Option | Official price | Notes |
|---|---|---|
| **iCloud+** (Euro tier) | 50 GB €0.99 · 200 GB €2.99 · 2 TB €9.99 · 6 TB €29.99 · 12 TB €59.99 /month | VAT included. Includes phone backup. |
| **Google One** (DE) | 100 GB €1.99 · 2 TB €9.99 · 5 TB €21.99 /month | VAT included. Yearly billing saves up to 16%. The 2 TB and 5 TB plans come bundled with Gemini AI. |
| **Backblaze B2** | $6.95 / TB / month | First 10 GB free. Free downloads up to 3× stored data. No minimum storage period. |
| **Hetzner Object Storage** | €6.49 / month base (includes 1 TB storage + 1 TB download), then €0.0087 per TB-hour ≈ **€6.35 / extra TB / month** | Excluding VAT. Data centers in Germany and Finland. |
| **Cloudflare R2** | Standard $0.015/GB ($15/TB) · Infrequent Access $0.01/GB ($10/TB) per month | Free downloads. Infrequent Access charges $0.01/GB to read and has a 30-day minimum. |
| **AWS S3 Standard** (Frankfurt) | $0.0245/GB ≈ **$24.50/TB/month** | Too expensive. |
| **AWS Glacier Deep Archive** (Frankfurt) | ≈ **$0.0018/GB ≈ $1.84/TB/month** | Taken from the Intelligent-Tiering Deep Archive tier, because the plain class wasn't listed in the price file. Retrieval takes 12–48 h. 180-day minimum. |
| ↳ Deep Archive retrieval | Bulk $0.005/GB · Standard $0.024/GB, **plus** $0.09/GB to download to the internet | The first 100 GB/month of downloads are free (AWS-wide). |
| ↳ Deep Archive upload | $0.036 per 1,000 files | One-time cost: about $11 for 300,000 photos. |

### What changed after checking

- **Hetzner got more expensive.** It's €6.49 base plus €6.35 per extra TB, not the ~€4.99/TB I assumed before.
- **Google 5 TB is cheaper.** It's €21.99, not €24.99.
- **Deep Archive in Frankfurt costs almost twice the US price** ($1.84/TB instead of $0.99/TB).
- **With VAT included, plain object storage costs more than iCloud or Google for 1.5 TB.**

## What it costs per scenario (€/month, VAT included, approx.)

| Scenario | iCloud | Google One | Backblaze B2 | Hetzner | Cloudflare R2 | **Hybrid\*** |
|---|---|---|---|---|---|---|
| **Favorites only, ~100 GB** | 2.99 (200 GB) | 1.99 | **~0.70** | 7.72 (base) | ~1.45 | — |
| **Everything, ~500 GB** | 9.99 (2 TB) | 9.99 (2 TB) | **~3.65** | 7.72 (base) | ~7.90 | **~1.85** |
| **Everything, ~1.5 TB** | 9.99 | 9.99 | ~11.10 | ~11.50 | ~23.90 | **~3.90** |
| **Everything, ~3 TB** | 29.99 (6 TB) | 21.99 (5 TB) | ~22.25 | ~22.85 | ~47.70 | **~6.80** |

\* Hybrid: 100 GB of favorites plus ~30 GB of small previews on Backblaze B2, with every original in AWS Deep Archive (Frankfurt).

## Takeaways

1. **Plain object storage isn't cheaper than iCloud or Google.** With VAT included, B2 and Hetzner cost slightly *more* than the 2 TB plans. Building an app just for that isn't worth it.
2. **Keepdear only saves money in two setups:**
   - **Favorites only on B2:** under €1/month for ~100 GB.
   - **Hybrid:** about €4–7/month even for several TB, which is roughly a third of iCloud's price.
3. **Getting everything out costs money once.** Bringing back 1.5 TB from Deep Archive costs about €130 (mostly download fees) and takes up to 48 h. Single photos cost practically nothing. That's fine for a "forever" archive you rarely touch, but it's the price of leaving.
4. **Hidden costs:**
   - You'll probably still keep a small iCloud plan (€0.99–2.99) for phone backup.
   - A small server, if the app needs one, adds roughly €4–5/month.
   - Uploading to Deep Archive costs about $11 once per 300,000 files.
5. **Measure your library.** Find out how many GB are on the hard drive, in Google Photos and in Apple Photos. That decides which row applies.

## Decision: hybrid (2026-12-04)

Use the **hybrid** setup: favorites plus previews on Backblaze B2, with every original in AWS Deep Archive as the "forever" copy. It's the only setup that is clearly cheaper than iCloud and Google. It also matches the product: favorites are what you browse, and the rest is a safety net you rarely touch.

## Sources

- [Apple: iCloud+ plans and pricing (DE)](https://support.apple.com/de-de/108047)
- [Google One plans (DE)](https://one.google.com/about/plans?gl=DE&hl=de)
- [Backblaze B2 pricing](https://www.backblaze.com/cloud-storage/pricing)
- [Hetzner Object Storage pricing (FAQ section)](https://www.hetzner.com/storage/object-storage/pricing/)
- [Cloudflare R2 pricing](https://developers.cloudflare.com/r2/pricing/)
- [AWS S3 price list, eu-central-1 (JSON)](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/eu-central-1/index.json)
- [AWS data transfer price list, eu-central-1 (JSON)](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSDataTransfer/current/eu-central-1/index.json)
