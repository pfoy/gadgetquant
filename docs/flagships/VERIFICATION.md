# Phase 1 local verification

December 14, 2026 · [Scorecard](README.md) · [Desk links](DESKS.md)

## Repeat the checks

From the repository root with installed dependencies, run `python3 -B scripts/check_flagships.py`. It copies the site, scripts and required evidence into a temporary directory, links installed dependencies and builds there. It runs the hard fact, link, duplicate content, device, finance, recovery, rendered control and newsroom checks. Use `--refresh-fixtures` to add six temporary builds for the recall archive and saved-model changes. No publishing or live feed requests are part of these tests.

The [recall log](RECALLS.md#a3-verification) records 44 staged inputs, 52,578,015 bytes and 11 seconds for a second network sample. Replaying the staged ledger took 4.7 seconds locally. Regenerating the checked public finder took 0.09 seconds. The [filing reconciliation](COMPANIES.md) used 12 CompanyFacts files, 12 submission indexes and 39 filing documents including changed comparatives. Replaying that local evidence took 3.4 seconds and reproduced the JSON byte for byte. These observations exclude human review, retries and future data growth. Full-site build time varied substantially between runs. Keep heavy reconciliation separate from desk refreshes.

The initial E3 isolated run took 60.6 seconds including a 14.72-second 109-page build. It reported no broken internal links or hard fact errors. All 41 newsroom articles passed. Thirteen soft thin-page warnings remained, twelve glossary pages and the standalone offline copy excluded from indexing. Separate runs passed the three board fixtures and three saved-device builds. The latter changed a model mapping and policy month in temporary inputs and verified that reordering the same model list produced identical fingerprints.

## Failure and correction

A partial company download previously could drop issuers from the scoreboard. A failed annual refresh now retains the existing set. The test replays the 12 SEC files and compares every current headline. The GoPro amendment provides a real correction case. A separate CISA test verifies a failed download retains the dated release. CPSC tests include an interrupted write, missing expansion, reviewed correction, duplicate codes and damaged backup.

The snapshot helper keeps one previous generation for each installed feed under src/data/.recall-backups. For an incident, identify the specific input and preserve its evidence before restoring. In an isolated copy with that backup present, run `python3 -B scripts/recall_snapshots.py --rollback FEED` with board, finder, kev or companies. This requires a matching backup and validates its checksum. Rebuild, check the original source, and retain the correct dates. Never suppress a newer warning to fix a display issue. The independent historical ledger, company history, reviewed support statements and images require their corresponding reviewed sources. A newly cloned checkout does not contain local rollback slots.

## Return visits

The local collection contains public model IDs and pairs of record identifiers and content fingerprints under gq.saved.v1. It stores no user text or installed software. Explicit review replaces the baseline. Repeated saves cannot dismiss a change. Removing a record from an index flags missing evidence. If a whole model disappears, its prior review remains available until removal. Clearing removes the collection key. When storage is denied, the view reports the limitation. An offline download contains no saved collection and uses memory only.

The scripted checks cover 88 selections, shared codes, no automatic save, denial, removal, new notices, expanded scope, changed support, missing data and reordered records. Offer data never enters the view. Refresh simulations are fixtures. They do not demonstrate two real-world changes at the source. Automated structural checks cover headings, landmarks, labels, image alternatives, references and tab order on ten routes. They cannot establish actual accessibility.

## Open browser review

The browser skill reported an empty browser list. Complete the [A3 checklist](RECALLS.md#a3-verification) first when a browser is available. Then test the five-variant table, calculator error recovery, annual tables, saved controls and offline download at 320, 360 and 1280 pixels, with zoom and keyboard only. Confirm status announcements with assistive technology. Save a phone and E33A, revisit, block storage, reopen the offline file, remove one item and clear the rest. Verify the downloadable file has no stored selections or external dependencies. Confirm that a browser profile shared with another person exposes only deliberately saved models.

## Next investment

Prioritize source maintenance and recall review. Resolve candidate gaps and confirm more model mappings before widening to other device categories. For support, obtain a direct Samsung policy recheck and a reliable regional firmware mapping. For ownership, add more dated service quotes only where the service scope is comparable. Keep live price monitoring deferred pending permission. Measure return usefulness only with appropriate consent. No analytics, push notifications or background tasks were installed.

## Related cases in My Devices

The December 14 follow-up compared all 83 public power-bank and battery codes with the original finder records. There are 91 direct code-to-notice pairs and nine additional links to related notices under separate model coverage. Links to the same official ID appear only once per model. The saved view provides the indexed codes for each related notice and keeps its remedy separate from the direct result. The offline copy uses the same catalog.

* [ESR’s expansion](https://www.cpsc.gov/Recalls/2026/ESR-HaloLock-Wireless-Power-Banks-Recall-Expanded-to-Include-Additional-Model-Due-to-Fire-and-Burn-Hazards-Distributed-by-Waymeet) added 2G505. The three earlier codes include 2G505B. Each now links to the other case without treating that notice as a second exact match.
* [Anker 25-011](https://www.cpsc.gov/Recalls/2025/Anker-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Manufactured-by-Anker-Innovations) and [25-466](https://www.cpsc.gov/Recalls/2025/Anker-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Manufactured-by-Anker-Innovations-1) both list A1647 and A1652. A1642 appears only in the first. A1257, A1681 and A1689 appear only in the second.
* Rechecked the staged [2005](https://www.cpsc.gov/Recalls/2005/CPSC-Apple-Announce-Recall-of-iBook-and-PowerBook-Computer-Batteries) and [2006](https://www.cpsc.gov/Recalls/2006/Apple-Announces-Recall-of-Batteries-Used-in-Previous-iBook-and-PowerBook-Computers-Due-To-Fire-Hazard) Apple tables. A1148 appears only in the latter. Three other model numbers appear in both. Serial ranges still require official verification.

The original fingerprint for a direct match stays stable. A related case receives a distinct fingerprint so a change from related to direct is reviewable. The coverage test compares IDs, dates and URLs against the source data. Check both direct and related groups during the pending browser review.

The full follow-up suite including refresh fixtures passed in 209.1 seconds. The 109-page build took 17.84 seconds. Twelve glossary warnings remained. The offline copy cleared the content-length warning. All 41 newsroom checks passed. Browser discovery remained empty.

## Production release

On December 14 the owner authorized production publishing. Built from the same source and public assets as local commit 3c45bfe after the newsroom's 3130f38 update. Used the existing Cloudflare Pages project gadgetquant and main branch. Deployment 88b20f04 replaced 6d3b6615. The release was a direct upload of the isolated build. No newsroom stamping or GitHub push occurred.

The release build generated 111 HTML files including the 404 page. All 43 news stories passed preflight and post-build QA. Twelve existing glossary warnings remained. The public domain returned all 110 index pages, the RSS feed, news sitemap, sitemap index and search index. The comparison required identical bytes or matching main content after accounting for Cloudflare's email protection markup and script. All 114 checks passed. The two production recall pages also passed the rendered HTML tests against all 170 board records, 112 historical notices and 83 model codes.

Chrome now connects. A saved block for the local preview prevented a browser session on that site. HTTP and scripted checks do not verify keyboard navigation, the mobile layout, zoom or assistive technology. Keep the remaining M1 review open.
