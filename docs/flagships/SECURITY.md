# Security and support evidence

[Phase 1 roadmap](README.md) · B0 · December 14, 2026

## B0 catalog statistics

The [CISA feed](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) returned version 2026.12.11, released December 11 and retrieved December 14 at 16:08:12 UTC. The local input preserves the complete release under catalog, with its source version, timestamp and checksum of canonical JSON. The latest 100 global summaries and latest 25 per vendor remain available for newsroom figures. All 305 vendor labels contribute counts regardless of the top ten. The public statistics page uses aggregates and links to the source.

The [June 10 directive](https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk) superseded BOD 22-01. The KEV dates describe federal obligations for covered systems. Consumer guidance needs the vendor's actual affected versions, installed build and available remedy. Catalog inclusion cannot establish applicability, an active attack on a reader or the date a particular device was patched.

The retained release contains 1,826 distinct entries with 342 added in 2026 through December 11, 364 Known and 1,462 Unknown ransomware flags. The all-entry median interval was 21 days. The monthly table covers November 2021 through partial December 2026. The current snapshot can incorporate revised dates or flags. Historical groups cannot reconstruct prior catalog versions. The selected phone, browser, router and storage label rules are in src/lib/kev.ts and on the page. A shared component can affect more devices than the label suggests.

### Hand reconciliation

November 2025 in the raw download had two additions on November 4, one on the 10th, three on the 12th, and one each on the 14th, 18th, 19th, 21st and 28th. The November 14 and 18 entries had federal dates of November 21 and 25. The other nine intervals were 21 days, including those spanning the month boundary. The sixth of eleven ordered values was 21 days. All eleven flags were Unknown. The static table agrees.

### Replay

In an isolated copy run `npm run build` then `python3 -B scripts/test_kev.py`. Check every monthly count, median, flag denominator, links and release metadata. The tests include a month with no additions, a vendor falling outside the top ten, a year rollover, duplicate records, missing rows, a bad flag, invalid dates and a failed refresh. A removed row requires review. The fetch routine retains the last valid snapshot and timestamp on errors. Keep the existing newsroom refresh schedule.

## B1 federal calendar

The December 14 retrieval includes six deadlines through January 12, 2027. Filter the entire release by UTC retrieval date through day 30 inclusive. The December 14 pair are [TYPO3](https://news.typo3.com/security/advisory/typo3-core-sa-2026-029) and [Vite](https://github.com/vitejs/vite/security/advisories/GHSA-p4f5-76q4-ffq7). [Acronis](https://security-advisory.acronis.com/advisories/SEC-12645) follows December 17, [WhatsApp](https://www.whatsapp.com/security/advisories/2026) and [F5](https://my.f5.com/manage/s/article/K000163962) December 23, then [PAN-OS](https://security.paloaltonetworks.com/CVE-2026-0342) December 24.

All six links match CISA's notes. Four vendor advisories matched the identifier and supplied readable guidance on December 14. Acronis and F5 returned page shells. Their version ranges remain unverified. Check those again at refresh. Do not copy guidance to a different product or link. New entries default to the catalog until reviewed. The date beside a link is our review date. The due date is CISA's and says nothing about installation.

The isolated build grew from 104 pages in B0 to 105 in B1. Both newsroom checks passed on 41 articles. The offline test independently filters the original records and checks each rendered identifier, product, date, vendor URL and source gap, as well as site discovery. A later retrieval moves the window even if the release stays the same.

## B2 model registry

Use src/lib/devices.mjs for public keys. Each gq number is permanent, scoped to one reviewed US configuration and independent of its display label. Preserve retired keys and never reassign them. Unknown revisions stay null. Only add a revision with explicit manufacturer evidence. Keep installed software, account information and device-specific identifiers outside the registry. Version records should describe published releases with their own scope and date. A broader family release cannot prove delivery to an individual phone.

The December 14 review matched [Apple's US model list](https://support.apple.com/en-us/108044) to A2649, A2846 and A3081 for base iPhones 14, 15 and 16. [Google's Pixel 7 specifications](https://support.google.com/pixelphone/answer/7158570?hl=en) list GQML3 with mmWave and sub-6 GHz and footnote 16 identifies US sales channels. [Samsung's US June 2025 price sheet](https://image-us.samsung.com/SamsungUS/business/solutions/industries/government/msrp-price-sheets/07142025/Samsung-HHP-MSRP-Price-File-%28June-2025%29.pdf) identifies SM-S921UZKAXAA as the unlocked black 128 GB Galaxy S24 SKU. No inference about carrier firmware or a regional model suffix. This source is for identification only.

Run `node scripts/test_devices.mjs` to check frozen ID associations, duplicate identifiers, unexpected fields, null identifiers and renamed labels. Five records passed in isolation and the CISA regression suite passed. No page imports the registry until the comparison is built.

## B3 support observations

The December 14 review in src/lib/support.mjs attaches evidence by permanent ID. Append a dated observation when a promise changes and keep the prior record. A release entry records the scope and date of an example we verified. Do not equate that with delivery to a given SKU. US end-of-support statements remain unknown for all five. No forecast from release frequency.

* [Apple](https://support.apple.com/en-us/100100) listed iOS 27.2.1 on November 9 for iPhone 11 and later. The release log supplies no guaranteed remaining months.
* [Google policy](https://support.google.com/pixelphone/answer/4457705?hl=en) and [US availability](https://support.google.com/pixelphone/answer/15738422?hl=en) give October 2022 plus five years. [December rollout](https://support.google.com/pixelphone/thread/479958812) confirms the global Pixel 7 build at month precision.
* Samsung changed its commitment from [S23](https://news.samsung.com/us/samsung-new-galaxy-s23-series-take-passions-further-designed-premium-experience-today-beyond-unpacked-2023/) to [S24](https://news.samsung.com/us/enter-new-era-of-mobile-ai-samsung-galaxy-s24-series/). This is a generational change. No retroactive extension was inferred. The indexed [Knox directory](https://www.samsungknox.com/en/knox-platform/supported-devices) listed January 2031 for base S24. Direct retrieval returned an empty response. Recheck before treating that month as independently confirmed. The [monthly list](https://security.samsungmobile.com/workScope.smsb) and [SM-S921U1 release](https://doc.samsungmobile.com/SM-S921U1/028715240131/eng.html) describe distinct evidence. The SKU match is unresolved.

Isolated device and CISA tests passed, including unavailable historical views, missing durations, and a year boundary.

## B4 timeline and comparison

The static /security/phone-support/ page has five model anchors and a comparison table. Security months are measured from December 2026 to October 2027 for Pixel 7 (10 months), provisionally to January 2031 for S24 (49 months), and unknown for iPhone. The S24 figure needs a direct recheck. The Pixel timeline links availability, a global update and the policy calculation. Samsung history compares the original promises across generations. No claim of a revision to the same device. Do not silently transplant a new generation's coverage to another.

Run `node scripts/test_support_render.mjs` after building. Verified all five identifiers, evidence links in the HTML, scoped versions, durations, source dates, search and sitemap in an isolated 106-page build. Twenty existing thin warnings. Keep unknowns visible and revisit a changed or removed source in a new observation.
