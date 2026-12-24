# A0–A3 · Can a reader find every relevant official notice?

[Plan](README.md) · [Audit](RESEARCH.md) · [Open the offline finder](finder.html)

## Reproduce first

From the repository root run these read-only commands.

    node docs/flagships/test.mjs --audit
    node docs/flagships/finder.mjs | cmp - docs/flagships/finder.html

The audit reads the current production input separately. The frozen sample has 34 reduced CPSC product-search records plus two supplementary notices (25-248 and 25-466). It spans 2014–2026. There are 43 distinct model codes across 25 notices. Eleven more have name or recall-number lookup only. It is an incomplete historical sample including bundled accessories. No serial checks, claim submission, unit-level assurance or live updates. Open the HTML directly. No external runtime or tracking required.

Use exact code search for a code alone and optionally enter a brand in the other field. Name search supports product text, indexed aliases, formatted recall IDs and standalone model codes. Combined unstructured input, punctuation beyond supported separators, SKU aliases, unindexed models and source revisions all require additional work before production. Model codes were manually selected from descriptions and official notices. Preserve the original wording and source evidence per mapping when promoting to production.

## A0 · Make the existing board accurate

Read scripts/fetch_data.py, src/data/cpsc_recalls.json, src/pages/recalls/index.astro, homepage, methodology, src/data/facts.ts and the evergreen queue. Preserve current public routes. Do not refresh over concurrent newsroom data.

1. Add frozen cases representing 170 candidate notices with 80 rows available, including 40 of 92 battery keyword matches. Show partial coverage with an official directory link. Never imply that a missing result establishes safety. Correct the broad battery description and misleading fallback hazard before expanding coverage.
2. Separate discovery tags from confirmed categories. Keep dedicated power banks, bundled batteries, lithium-ion packs, button cells, powered devices and accessories distinct. Record why a candidate was included. Preserve all products, parties, full official hazard, remedies and raw units text. Do not manufacture a hazard, manufacturer or count when missing. A product sold with a recalled adapter need not itself be the recalled component.
3. Derive search, counts, filters, charts and summaries from the same scoped dataset. Limit display after search. Keep a small homepage preview. Remove hard-coded current-year assumptions without silently altering the archive. Label action count, affected product and approximate units separately.
4. Verify rendered HTML, metadata and filter behavior with January and December fixtures. Test a matching record outside the first 80. Preserve official links with scripts disabled.

## A1 · Reconcile the historical ledger

Stage dated CPSC API responses outside tracked production files. Check status, bounds, year coverage, duplicates, schema drift and missing fields. Test known notices in each window and compare across overlapping queries. Search names, descriptions and aliases such as portable charger, power pack and battery charger. Review accessory-only cases and incidental mentions. A search result is a candidate. Document exclusions and outstanding gaps.

Use RecallID plus the displayed RecallNumber, publication date, last update and canonical URL. Store versions and distinguish an amended notice from a newly numbered expansion. Preserve all product rows, official remedies, source photos with rights review, incident wording and units by geography. Never sum cumulative expansion totals without evidence of disjoint scope. Use actual dates for yearly charts. HALO notice 27-131 is dated December 10, 2026.

Store each manufacturer, model, regional variant, date code and restriction with a source pointer and review status. Keep printable codes intact. Only normalize reviewed formatting changes. Detect collisions, preserve leading zeros and suffixes, and require review for OCR or fuzzy candidates. Avoid collecting serials, order IDs or photos. Link through the official notice for private checks.

## A2 · Worked acceptance cases

| Input | Expected result |
|---|---|
| Anker A1647 or A1652 | Two distinct notices with dates, different listed remedies and separate official links. Never choose one automatically. |
| A1263 | Notice 25-338. Qualifying US serials only. Leave verification to the official process. |
| ESR 2G505 | Expansion 26-011, with related earlier notice. |
| ESR 2G505B | Earlier 25-437, with the expansion linked separately. Preserve the B. |
| HAL-PBK-0060 versus HAL-PBK-0065 | First appears in the sample. Second cannot be inferred from neighboring codes. |
| BS-30KP365 | Baseus 25-248, with serial restrictions. |
| Unknown, conflicting brand or partial model | Show limitations, remove filters easily, offer brand-only search and the CPSC directory. |

Primary evidence includes [Anker 25-011](https://www.cpsc.gov/Recalls/2025/Anker-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Manufactured-by-Anker-Innovations), [25-466](https://www.cpsc.gov/Recalls/2025/Anker-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Manufactured-by-Anker-Innovations-1), [25-338](https://www.cpsc.gov/Recalls/2025/More-than-One-Million-Anker-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Manufactured-by-Anker-Innovations), [ESR original](https://www.cpsc.gov/Recalls/2025/ESR-HaloLock-Wireless-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Distributed-by-Waymeet), [ESR expansion](https://www.cpsc.gov/Recalls/2026/ESR-HaloLock-Wireless-Power-Banks-Recall-Expanded-to-Include-Additional-Model-Due-to-Fire-and-Burn-Hazards-Distributed-by-Waymeet) and [HALO](https://www.cpsc.gov/Recalls/2027/Alliance-Sports-Group-Recalls-HALO-Power-Banks-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-or-Burn-Hazards).

## A3 · Production gates

The offline suite checks all notice numbers, model lookups, suffix distinctions, related cases, intersections, invalid records, reset and HTML parity. Headless Chromium passed preset counts and width checks at 360 and 1280 pixels. These checks do not certify official link availability, model exhaustiveness or production behavior.

Recheck every official link and mapped model before launch. Verify accessible labels, keyboard navigation, empty and stale states, real mobile layout and no-script access. Use validated atomic snapshots with rollback. Replay a changed remedy, an expansion, a blocked feed and a year rollover. Retain the previous snapshot with its timestamp when refresh fails. Respect blocked sources.

In an isolated build follow the existing evergreen gates for npm run build, scripts/check_facts.py, pipeline/evergreen/check_deep.py, duplicate checks and desks/qa_news.py --dist. Add recall-specific rendered assertions. Update this log and the roadmap with reproduced evidence and remaining gaps. Leave deployment to Peter.

## A0 delivery

December 14, 2026 · Local implementation only. The original audit reproduced 80 of 170 candidates and 40 of 92 battery keyword hits. The [date feed](https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallDateStart=2026-01-01) retrieved at 15:28:40 UTC contained 558 unique records. All 80 previous IDs survived. The same discovery rules now retain all 170 candidates including all 92 hits. These are keyword matches within this response. The feed and filter can miss notices, include incidental matches or identify a companion product. The screen does not determine eligibility.

- The January 2026 starting point stays fixed through year changes. Year filters use notice dates. Labels in scripts/recall_reviews.json reflect product, description and hazard review of 14 CPSC records. Labels overlap. A changed record loses its labels until reviewed again. [Flaunt 26-610](https://www.cpsc.gov/Recalls/2026/Flaunt-Recalls-Magsafe-Battery-Chargers-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-and-Burn-Hazards) illustrates why the power bank label can differ from a product name.
- Each selected row retains its full official object, including unmodified unit text, all parties, hazards, remedies and original URL. The board repairs the missing slash in the [Minka link](https://www.cpsc.gov/Recalls/2026/Minka-Lighting-Group-Recalls-Bardon-Series-Pendant-Light-Fixtures-Due-to-Risk-of-Serious-Injury-or-Death-from-an-Impact-Hazard), checked against the page title. No image republication. A failed refresh or missing prior candidate preserves the dated snapshot and logs a warning. A legitimate withdrawal requires manual review.
- Run `python3 -B scripts/test_recall_board.py` from the root. Three temporary Astro builds exercise the current snapshot, synthetic December partial data and January rollover. The rendered script runs against a lightweight DOM fixture. Tests cover filters, reset, no match, pagination, source links without script execution, metadata, multiple product rows, missing fields, invalid input and a timeout. [VEEKTOMX 26-399](https://www.cpsc.gov/Recalls/2026/Shenzhen-Baihang-Recalls-VEEKTOMX-Mini-Power-Banks-Due-to-Fire-and-Burn-Hazards-Sold-on-Amazon) at position 128 is searchable by VT103 and recall ID.
- Isolated build of 102 pages passed hard fact gates and newsroom QA for 41 stories. Existing 20 thin-page warnings, repeated navigation and no deep files remain with evergreen. Offline pilot tests and HTML parity passed. Browser unavailable for this pass. Verify the actual layout, keyboard interaction, all destinations and model evidence before launch. The board uses partial text search. Exact model lookup, cross-notice relationships, revisions and rollback drills remain A1–A3.

## A1 delivery

December 14, 2026 · Research dataset only. The A0 board still uses the API snapshot starting January 2026. Its keyword totals cannot describe the entire CPSC directory. Do not silently add directory-only records to that denominator.

### Source reconciliation

The [full API query](https://www.saferproducts.gov/RestWebServices/Recall?format=json) returned 10,126 distinct IDs and numbers from June 1973 through December 10, 2026. Every intervening year was represented. The [directory CSV](https://www.cpsc.gov/s3fs-public/recall-data/recalls_recall_listing.csv) returned 10,178 rows, including repeated numbers and blanks. Subtracting these totals cannot measure omissions. The [manifest](ledger/manifest.json) records the source URLs, file timestamps, SHA-256 hashes, annual API coverage, missing fields, number differences and duplicates. Every staged request returned HTTP 200.

- The query starting January 2025 returned 978 rows. September 2025 returned 20. Both matched the corresponding API slices exactly. Neither slice contained [Anker 25-466](https://www.cpsc.gov/Recalls/2025/Anker-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Manufactured-by-Anker-Innovations-1). The [number query](https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallNumber=25466) returned zero rows while [25-338](https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallNumber=25338) returned one. The CSV and official page confirm the September 18, 2025 notice. A1647 and A1652 appear in both 25-011 and 25-466. Keep both remedies visible.
- [Casely 26-418](https://www.cpsc.gov/Recalls/2026/Casely-Reannounces-Recall-of-Wireless-Portable-Power-Banks-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-and-Burn-Hazards-One-Fatality-Reported-After-2025-Recall) was also missing from the full API and direct number query. The April 16, 2026 reannouncement refers to 25-227. These two API gaps have null RecallID and update time. Each keeps its displayed number, official URL, page evidence and directory fields. E33A also appears on [Flaunt 26-610](https://www.cpsc.gov/Recalls/2026/Flaunt-Recalls-Magsafe-Battery-Chargers-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-and-Burn-Hazards). Never merge on code.
- The [ESR expansion](https://www.cpsc.gov/Recalls/2026/ESR-HaloLock-Wireless-Power-Banks-Recall-Expanded-to-Include-Additional-Model-Due-to-Fire-and-Burn-Hazards-Distributed-by-Waymeet) adds 2G505. The three prior codes belong to the earlier notice. Cross-link both ways. [Yoto 25-065](https://www.cpsc.gov/Recalls/2025/Yoto-Reannounces-Recall-of-Yoto-Mini-Speakers-for-Children-Due-to-Burn-and-Fire-Hazards-New-Full-Battery-Replacement-Kit-Now-Available) changed the remedy from a cable to a battery kit even though both source labels say Repair. This is a host-device test case outside the dedicated pack totals.
- The five product queries returned 34 power bank, 49 battery pack, 4 portable charger, 8 power pack and 24 battery charger results. All 117 distinct hits received a scope decision. Text screening and related notices brought the [candidate queue](ledger/candidates.json) to 317. The screen includes terms such as lithium battery that can refer to an entire device, a coin cell or packaging. It may miss synonyms and records filed under other names. The API text for 23-167 contains an unrelated pack reference. The CSV describes a hair styler. The Dell 19-060 notice concerns the adapter sold with a power bank.
- Of 185 reviewed records, 118 had matching dates, 30 disputed dates were resolved against individual CPSC pages and two came from the directory and official pages alone. The other 35 have null resolved dates outside the four main categories. The [Tumi page](https://www.cpsc.gov/Recalls/2010/Mobile-Power-Packs-Recalled-By-Tumi-Due-to-Fire-Hazard) gives March 17, 2010 while the CSV gives March 16. Never assume a fixed offset. The API year in the URL or number is unsuitable for annual counts.

### A2 input and remaining work

Use [records.jsonl](ledger/records.jsonl) and the [review decisions](ledger/reviews.json). The four initial categories contain 45 power bank, 4 mixed power bank, 53 battery pack and 10 bundled pack notices. They include repeat actions. Count each displayed number once by resolved date. Keep the six multifunction cases separately labeled. Other records cover unresolved scope or chemistry, host devices, accessories, other chemistry and incidental mentions. Do not promote the remaining 132 unscreened-by-hand candidates. Prioritize older notebook batteries, portable charging cases and devices whose batteries were sold separately in follow-up review.

The 68 distinct codes across 42 notices are an incomplete exact-match index. Use the reviewed spelling and brand, including spaces, suffixes and leading zeros. Each mapping points to the source description in its record. Check model-specific dates and scope notes alongside the original restrictions. Keep manufacturer and importer roles separate. Unknown classifications, dates, US variants and restrictions remain unknown. The US region refers to the source jurisdiction. Preserve raw unit wording, including other countries and prior recalls. Never sum unit estimates. Treat all source text as untrusted plain text, especially HTML in directory fields. Photo rights remain unreviewed. Link to CPSC instead of displaying images until cleared.

### Reproduce and correct

Run `python3 -B scripts/test_recall_history.py` for offline checks. To stage a fresh comparison in new directories outside the project, run `python3 -B scripts/recall_history.py --fetch /private/tmp/gq-cpsc-STAMP /private/tmp/gq-ledger-STAMP` with a unique timestamp. Omit `--fetch` to reuse an existing stage. Supplying the original stage path to the test also checks byte-for-byte regeneration of all four derived files. Raw downloads are temporary. The retained ledger contains the reviewed source rows and the manifest identifies the full inputs.

Each review pins a source digest. On a changed field, inspect both sources, record the correction and recheck all mappings before changing the digest and review date. Keep prior versions in history.json. An unchanged replay adds no version. Compare changesFromBaseline, inspect omissions, then promote the reviewed files together. No automatic publication. A synthetic remedy edit was rejected before output, and a separate numbered action remained distinct. Rerun model, official-link, layout, failure and rollback checks before M1 acceptance.

## A2 delivery

December 14, 2026 · [Finder template](../../src/pages/recalls/power-bank-recalls.astro) implemented at /recalls/power-bank-recalls/ in an isolated build. The electronics board, methodology, search index and sitemap link to it. Public deployment remains with the site owner.

- The timeline covers 112 selected CPSC notices from 2005–2026. The annual chart and accessible table count 49 bank or mixed notices and 63 separate or bundled pack notices. The chart always covers the full index. Product and year filters affect only the timeline. No combined estimate of units. The 132 remaining candidates, six multifunction devices and other out-of-scope records remain outside this finder.
- The model field uses case-insensitive equality after trimming outer whitespace. It preserves punctuation, inner spaces, leading zeros and suffixes. The other field matches brand, company, product, heading, formatted or compact recall number, or an indexed code following a brand. Search stays local. All reviewed notices and source links are present before JavaScript. After filtering, show twelve at a time. A code is a candidate for official verification. The other 70 notices still support product or ID searches.
- [CPSC copyright guidance](https://www.cpsc.gov/About-CPSC/Policies-Statements-and-Directives/Privacy-Policy) permits distribution of recall notices with their photos. We keep 25 unchanged product photos with ten corresponding credited CPSC notices only. The original source image URLs and captions live in the ledger. Local file hashes are in the [generated data](../../src/data/power_bank_notices.json). The source ledger retains its original unreviewed image flags. The narrower A2 decision applies only to these credited notices. No standalone image library, unrelated illustrations or endorsement.
- [Page checks](ledger/page-checks.json) cover 112 HTTP 200 responses. Compared numbers, publication dates, product, hazard, incident and unit wording, and available remedy labels. Checked photo references, descriptions and full remedy text for the ten reproduced notices. The [2016 Sony page](https://www.cpsc.gov/Recalls/2016/Sony-Recalls-VAIO-Laptop-Computer-Battery-Packs) lacks VGP-BPS26 in its current text. The CPSC API and [expansion](https://www.cpsc.gov/Recalls/2017/Sony-Expands-Recall-of-VAIO-Laptop-Computer-Battery-Packs) support the code. A reader-facing note records this distinction. [12-702](https://www.cpsc.gov/Recalls/2012/Electric-Motion-Systems-LLC-Recalls-Lithium-Poly-Battery-Pack-Due-to-Fire-Hazard) reports a closed firm and unavailable remedy. [08-297](https://www.cpsc.gov/Recalls/2008/Simmons-Kids-Recalls-Crib-Mattresses-Due-to-Entrapment-Hazard1) identifies the Polycom replacement in prose despite the misleading URL slug and empty remedy label.

### Verification and refresh

Run `python3 -B scripts/power_bank_data.py --check` to confirm parity with the reviewed ledger. Generate with the same command without `--check` only after review. Stage official pages outside the project under compact notice numbers such as 25466.html. Run `python3 -B scripts/check_power_bank_sources.py STAGE` to recheck the rendered facts against the source pages. Review any discrepancies before updating the dated report. File hashes cover original HTML including changeable site markup.

After an isolated build run `node scripts/test_power_bank_finder.mjs` there. The suite parses static HTML and exercises the inline filter with test controls. All 68 codes, both ID formats for every notice, collisions, intersections, year and product filters, no matches, reset, examples, pagination, image digests, source links, chart and annual table passed. A0 and A1 regression checks passed. The 103-page build passed hard fact gates and newsroom QA for 41 stories. Twenty preexisting thin-page warnings, navigation duplicates and no deep files remain. No production files were published.

The browser connection was unavailable. Visual layout, actual keyboard and assistive-technology behavior, a genuine second refresh, correction, failure and rollback remain A3 checks. Do not mark M1 accepted until those checks and coverage review are complete.

## A3 verification

December 14, 2026 · No deployment. The second download ran from 16:01:22 to 16:01:33 UTC. All 44 staged inputs (52,578,015 bytes) matched the first download by SHA-256. A separate [board query](https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallDateStart=2026-01-01) at 16:01:56 UTC returned the same 558 source records as the full query for 2026. Its 170 filtered rows matched the board byte for byte after identical serialization. The comparison ran outside newsroom inputs. No source revision is inferred from this same-day repeat.

Ten reviewed mappings were missing from the finder. Verified their codes in the descriptions and staged notice pages, then preserved the previous decisions in [history](ledger/history.json). The [manifest](ledger/manifest.json) separates these editorial changes from agency changes. The [2005 Apple notice](https://www.cpsc.gov/Recalls/2005/CPSC-Apple-Announce-Recall-of-iBook-and-PowerBook-Computer-Batteries) and [2006 Apple notice](https://www.cpsc.gov/Recalls/2006/Apple-Announces-Recall-of-Batteries-Used-in-Previous-iBook-and-PowerBook-Computers-Due-To-Fire-Hazard) both include A1061, A1078 and A1079. Keep the two serial-range tables separate. A1148 appears only in 2006. Other additions include [Tekkeon MP3750](https://www.cpsc.gov/Recalls/2010/Tekkeon-Inc-Recalls-MyPower-ALL-Plus-External-Laptop-Batteries-Due-to-Fire-Hazard), [Vibe FB-Bar](https://www.cpsc.gov/Recalls/2014/DGL-Group-Recalls-Vibe-USB-Mobile-Power-Bars) and [two Fujitsu packs with different serial restrictions](https://www.cpsc.gov/Recalls/2015/Fujitsu-America-Recalls-Battery-Packs-for-Fujitsu-Notebook-Computers). All 112 staged pages were rechecked using the revised index. The earlier Sony exception remains disclosed. Coverage is 83 distinct codes in 52 notices. All 112 support name and ID lookup. The other 60 need product or name searches. There are still 132 candidates awaiting scope review.

### Local recovery

Both generators now lock the destination, validate against the current data and atomically replace a single public input. The local backup in src/data/.recall-backups is keyed to the exact active file. It retains one previous snapshot and its timestamp, including after an interrupted write. These backups stay out of version control. The historical ledger and images have separate review history. A JSON restore alone cannot restore changed image files or ledger decisions.

- Run `python3 -B scripts/test_recall_recovery.py` for offline drills. Add the staged board JSON path as an argument to replay a real refresh. The tests reject missing records, unreviewed changes and damaged backups. They also simulate a blocked download, an interrupted commit, an approved remedy correction and restoration of the ESR expansion. Both public JSON inputs were restored byte for byte in temporary directories.
- For a local rollback, choose `python3 -B scripts/recall_snapshots.py --rollback board` or `python3 -B scripts/recall_snapshots.py --rollback finder`. Pause the affected refresh while investigating. Reconcile the corresponding source review and images before regeneration, rebuild in isolation and repeat QA. Never use rollback to silently discard a new official notice.
- The 103-page isolated build passed hard fact gates and newsroom QA for 41 stories. Existing 20 thin-page warnings and repeated navigation remain with evergreen. Finder tests passed all product names, IDs, model codes, ambiguous cases, age display, labels, Enter and pagination focus handlers, clear and recovery controls, chart totals and no-script markup. Separate builds verified empty indexes, the partial archive and year rollover. Linked from the battery calculator and the USB-C guide.

### Remaining M1 gate

The browser skill reported no available browser. HTML parsing and simulated controls do not establish actual layout, keyboard focus or screen-reader behavior. With a browser connected, test widths 320, 360 and 1280, zoom, focus visibility, live result announcements, all filters, the chart table, disabled scripts, and return from CPSC. Use E33A with Casely and Flaunt, Apple A1061, ESR 2G505 and 2G505B, HAL-PBK-0065 and a conflicting brand. Verify that Enter and View results move to the timeline, more notices place focus on the next heading link and reset returns to the model field. Check the general board too. M1 remains open.

## Label coverage · December 15, 2026

Rechecked the CPSC [AmazonBasics product IDs](https://www.cpsc.gov/Recalls/2018/Amazon-Recalls-Portable-Power-Banks-Due-to-Fire-and-Chemical-Burn-Hazards-Recall-Alert), [Tumi packaging style number](https://www.cpsc.gov/Recalls/2010/mobile-power-packs-recalled-by-tumi-due-to-fire-hazard) and [Spare PO number](https://www.cpsc.gov/Recalls/2020/PCNA-Recalls-Power-Banks-Due-to-Fire-and-Burn-Hazards). The eight label codes are a separate editorial supplement to the December 14 source snapshot. The generator checks the brand, identifier type and complete codes against the preserved directory descriptions. The model-only ledger remains at 83 distinct codes in 52 notices.

The finder now supports exact identifiers in 55 of 112 notices. The other 57 still require name or notice lookup. The standalone saved catalog includes the label type and location. A partial product ID or a letter O substituted for the final zero in B00LRK8IV0 must fail. A five-digit style number can look like a compact recall ID, so a recognized notice number takes precedence in the browse field. Use the exact field for the style number. Do not collect serials.

## Paired codes and battery parts

December 15, 2026 · Added 17 searchable identifiers across six more cases from the December 14 snapshot. This is an editorial review. The CPSC feed date stays unchanged.

| CPSC source | Indexed identifiers | What to check |
|---|---|---|
| [Bead Landing](https://www.cpsc.gov/Recalls/2020/Michaels-Recalls-Tassel-Keychain-Mobile-Power-Banks-Due-to-Fire-and-Burn-Hazards) | Four SKUs and four UPCs | Keep each pair with its color. Verify all four rows against both agency exports and check the UPC check digits. |
| [Re-fuel by Digipower](https://www.cpsc.gov/Recalls/2018/Mizco-International-Recalls-Power-Bank-Charging-Stations-Due-to-Fire-and-Burn-Hazards-Sold-at-The-Container-Store) | RF-TRIP | Look under the charging station. |
| [Fujitsu](https://www.cpsc.gov/Recalls/2018/Fujitsu-Recalls-Battery-Packs-for-Fujitsu-Notebook-Computers-and-Workstations-Due-to-Fire-and-Burn-Hazards) | CP556150-03, CP579060-01, CP629458-03 | Use the serial table privately. Keep CP556150-03 separate from CP556150-1 and CP556150-2. |
| [Gateway](https://www.cpsc.gov/Recalls/2007/Gateway-Inc-Recalls-Notebook-Computer-Batteries-Due-to-Fire-Hazard) | 6500760, 6500761 | Check the SMP marking and computer series. |
| [Lenovo](https://www.cpsc.gov/Recalls/2007/Lenovo-Recalls-ThinkPad-Notebook-PC-Extended-Life-Batteries-Due-to-Fire-Hazard) | 92P1131 | Confirm the nine-cell pack and ThinkPad model. |
| [JAKKS Pacific](https://www.cpsc.gov/Recalls/2007/Battery-Packs-for-Toy-Vehicles-Recalled-by-JAKKS-Pacific-Due-to-Fire-Hazard) | 73904, 73906 | Packaging identifies the charger or toy bundle. The exchange covers the battery. |

Coverage now includes 83 model codes and 25 other identifiers across 61 of 112 notices. The other 51 retain name and notice lookup. Next, review the [Hi-Capacity part, lot and date combinations](https://www.cpsc.gov/Recalls/2005/CPSC-Battery-Biz-Announce-Recall-of-Notebook-Computer-Batteries) as a table. Do not infer recall coverage from an isolated lot or date code.

## Hi-Capacity combination lookup

December 15, 2026 · [CPSC 05-204](https://www.cpsc.gov/Recalls/2005/CPSC-Battery-Biz-Announce-Recall-of-Notebook-Computer-Batteries) covers battery labels with three identifiers. Checked the [CPSC table](https://www.cpsc.gov/es/Noticias/2005/cpsc-battery-biz-announce-recall-of-notebook-computer-batteries) against both archived agency exports. The generator compares the complete ordered source table before collapsing the repeated B-5346 / 10098 row and carrying forward the two blank part cells. A changed table requires review. This editorial addition leaves the December 14 feed date intact.

The 13 table parts have 15 part and lot rows and 72 distinct combinations. Keep 040 exactly as printed for B-5942/LI. The B5461 spelling in the summary opens the notice without preselecting B-5461. B-5933 is in the table alone. Check uncertain labels directly with CPSC. A missing match gives no assurance of safety. The 2005 replacement program’s current availability has not been confirmed.

Directory and online saved links can preselect a reviewed public part. Lot and date choices stay in the current page. The static table and offline saved details preserve the rows. A change to one part’s dates changes that part’s saved fingerprint. Reordering the same dates does not. In the next browser review, open B-5333, compare 04O for lots 10098 and 10198, change parts, check that the selections clear and try the B-5942/LI link with scripts disabled.

## Acer notebook battery lookup

December 15, 2026 · [CPSC 07-167](https://www.cpsc.gov/Recalls/2007/Acer-America-Corporation-Recalls-Notebook-Computer-Batteries-Due-to-Previous-Fires) links seven battery part numbers to 14 TravelMate and Aspire notebook series prefixes. Check the printed week code in the specified location for that part. The three columns distinguish a code within the barcode, one in front of it and one on a red sticker. The directory preserves empty cells that the API text omits. The generator compares both exports with the reviewed rows and stops on a moved column or changed interval. The December 14 feed date stays unchanged.

The finder compares codes of the same length and character pattern to the printed bounds, including endpoints. Separate ranges stay separate. A match does not establish that a code was issued, that a particular battery qualifies or that the original replacement program is still available. No calendar conversion is assumed. The checker requests only the short code. Links and saved selections carry the public part alone. The table remains readable without JavaScript.

For the live review, follow BT00604002 from the directory. Choose TravelMate C20x and the code in front of the barcode. Compare 619, 620 and 621. Switch to BT00604001 and check that all other fields clear. Compare 0521 against 521 for TravelMate 321x on the red sticker. Verify the table, status announcements and return path at narrow widths.

## Sony notebook manufacturer lists

December 15, 2026 · [CPSC 07-011](https://www.cpsc.gov/Recalls/2007/Sony-Recalls-Notebook-Computer-Batteries-Due-to-Previous-Fires) was published October 23, 2006. Use 2006 in the notice year filter. The agency groups computers and batteries by manufacturer. A shared row is a reason to check with the notebook manufacturer. It cannot establish an exact pairing, hardware compatibility or current remedy availability.

| Computer manufacturer | Notebook identifiers | Battery models | Same-row comparisons |
|---|---:|---:|---:|
| Fujitsu | 9 | 10 | 90 |
| Gateway | 18 | 5 | 90 |
| Sony | 12 | 2 | 24 |
| Toshiba | 14 | 6 | 84 |
| Total | 53 | 23 | 288 |

The generator compares the complete ordered table against both preserved exports before splitting the Toshiba slash pairs into separately searchable names within the same family. All 23 public battery keys are distinct. Notebook names stay inside the manufacturer groups. The aggregate counts represent search combinations only. This review leaves the December 14 feed date unchanged.

For the next browser pass, enter Fujitsu P1510 and compare CP229720-01 with W230. Check the different-row warning and the manufacturer link. Confirm that P1510D stays distinct. Search Toshiba M405 and confirm Portege M405 is selected. Verify keyboard reset, static lists with scripts disabled, saved W230 and an offline copy without a saved notebook choice.

## Rowenta vacuum and battery lookup

December 16, 2026 · Compared [CPSC 26-595](https://www.cpsc.gov/Recalls/2026/Rowenta-Recalls-Cordless-Vacuum-Cleaners-Due-to-Risk-of-Serious-Injury-from-fire-and-Burn-Hazards) with the [Rowenta US campaign](https://www.rowentausa.com/recall-campaign-xforce) and both archived CPSC descriptions. The editorial review leaves the December 14 feed date unchanged.

| Identifier | Scope |
|---|---|
| RH99A2U1 | X-Force Flex 14.60 Animal vacuum |
| RH99F2U1 | X-Force Flex 15.60 Animal vacuum |
| ZR0097U2 | Battery included with the vacuum or sold separately |

A vacuum lookup leaves the battery and date fields empty. A battery lookup preselects only the battery. Both sources identify date prefixes 23 and 24. CPSC’s photo caption also specifies manufacture before December 2024. The prefix screens candidates only. Rowenta reviews the full label photograph to establish eligibility. The finder links directly to the campaign and CPSC disposal guidance. No submission, photograph, full date code or serial number enters GadgetQuant.

For the live review, open RH99A2U1, compare prefixes 23 and 24 with Other and Unreadable, then switch to RH99F2U1 and verify the selections clear. Follow a saved ZR0097U2 link and verify the prefix remains empty. Check the static instructions without scripts. No registration is needed for testing.

## VIVI e-bike battery lookup

December 17, 2026 · Compared the complete [CPSC 25-391 table](https://www.cpsc.gov/Recalls/2025/VIVI-E-Bikes-Lithium-ion-Batteries-Sold-with-VIVI-E-Bikes-Recalled-Due-to-Fire-and-Burn-Hazards-Risk-of-Serious-Injury-or-Death-Sold-by-VIVI) with the two preserved exports. [VIVI’s recall instructions](https://viviebikes.com/pages/recall) direct owners to get manufacturer confirmation before disposal and retain disposal proof for a replacement battery and charger. The finder collects neither orders nor photos. The December 14 historical snapshot date is unchanged.

The table contains 15 e-bikes, 34 distinct battery labels and 59 listed combinations. Compare both labels. Case folds only after checking the original rows. Keep punctuation, spacing and suffixes intact. Store a public bike or battery key independently. The offline detail lists the other side of the pairing. An unlisted combination cannot establish safety.

For browser review, select WT0261. Compare C26 and MT20 with H7, then select an unreadable label. Check the reset button and static table. Follow a saved ZBL-36V8AH ZK link and check the suffix. In the browse field confirm that Tecra S3 still finds the notebook notice. Use the exact field for the VIVI S3.

## DR Power LiPRO lookup

December 17, 2026 · Compared [CPSC 25-355](https://www.cpsc.gov/Recalls/2025/DR-Power-Recalls-Lithium-Ion-Battery-Packs-Due-to-Fire-and-Burn-Hazards) with [DR Power’s recall and refund schedule](https://www.drpower.com/5AHB-recall). The reviewed feed snapshot remains December 14.

The standalone model 414240 and CPSC label marking 41424 open the same notice. Six equipment identifiers lead to the pack check with both fields empty. The manufacturer excludes the 2.5 Ah pack. Only a listed battery marking plus the 5.0 Ah selection returns an initial match. Never infer the installed pack from the equipment alone.

CPSC’s photo caption uses T4X3062XEN. The written descriptions from both sources give T4X3062XENR. The shorter spelling opens a caption warning and has no separate save key. The refund schedule preserves the manufacturer’s overlapping age boundaries. Refer anniversary and bundled-price questions to DR Power. The site accepts no claims or photos.

For live review, follow 524340, check that the capacity starts blank and try each pack marking. Compare 2.5 Ah with 5.0 Ah and clear the filters. Compare the two trimmer spellings, the offline schedule and the no-script instructions. Do not submit a claim.

## Victory Innovations and Protexus sprayer batteries

December 17, 2026 · Compared [CPSC 21-073](https://www.cpsc.gov/Recalls/2021/Victory-Innovations-Recalls-Electrostatic-Sprayers-with-Lithium-ion-Battery-Packs-Due-to-Fire-and-Explosion-Hazards) with both archived descriptions and the agency photo captions. The December 14 feed date is unchanged. The generator rejects a changed model assignment or physical description. All three linked CPSC images returned PNG files.

| Logo | Sprayer exterior | Battery label |
|---|---|---|
| Victory Innovations | Green and white | [VP-20A or VP-20B](https://www.cpsc.gov/s3fs-public/6-85203AM.png) |
| Protexus | Black and white | [PX20A or PX20B](https://www.cpsc.gov/s3fs-public/10-85236AM.png) |

Compare the [CPSC battery case photo](https://www.cpsc.gov/s3fs-public/7-85213AM.png). A positive screen requires the corresponding brand and battery code, visible screw heads and no case parting lines. Exterior color helps identify the sprayer. Unclear or conflicting evidence requires confirmation. CPSC describes a replacement program. Current fulfillment has not been independently verified with Victory Innovations.

For browser review, open PX20B, compare both logos, toggle each case feature and change to VP-20A. Check that the old observations clear. Review the static instructions, photo links, live announcements and offline detail. Only the public battery identifier and record fingerprints are saved.

## Anker speaker and speakerphone lookup

Reviewed December 17, 2026 against [CPSC 25-056](https://www.cpsc.gov/Recalls/2025/Anker-Soundcore-Lithium-Ion-Battery-Powered-Bluetooth-Speakers-Recalled-Due-to-Fire-Hazard-Sold-Exclusively-on-Amazon-com-by-Anker-Innovations) and both manufacturer checkers. The historical snapshot remains December 14. The December 5, 2024 notice covers battery packs in specified speakers. Use the underside model to find the appropriate checker. Only Anker can confirm an individual unit from its SN Code.

| Device | Family on underside | Full models in CPSC description | Official verification |
|---|---|---|---|
| Soundcore speaker (black) | A3102 | A3102016 | [Soundcore](https://us.soundcore.com/pages/a3102-recall) |
| PowerConf S3 speakerphone | A3302 | A3302011, A3302031 | [AnkerWork](https://us.ankerwork.com/pages/a3302-recall) |

CPSC reports US Amazon sales from March through October 2023. Soundcore describes outreach for purchases from March 1, 2023 through June 6, 2024. Neither window is used to screen owners out. CPSC directs owners to stop using recalled units immediately, power them off, disconnect external power and contact Anker for a free replacement. No serial was submitted and fulfillment remains unverified.

For browser review, search PowerConf S3, then S3 alone. Verify the second search returns the VIVI bike. Follow each of the five public code links, listen for family versus model guidance, change the selection and check that clearing filters resets it. Verify the two manufacturer links without JavaScript and inspect saved details offline. GadgetQuant stores no serial or eligibility result.

## Bose S1 battery prefix lookup

Reviewed December 18, 2026 against [CPSC 27-065](https://www.cpsc.gov/Recalls/2027/Bose-Recalls-Lithium-Ion-Battery-Packs-for-S1-Pro-and-S1-Pro-Bluetooth-Speaker-Systems-Due-to-Risk-of-Injury-from-Fire-and-Overheating-Hazards-0) and [Bose’s US recall instructions](https://www.bose.com/support/s1-battery-recall). The historical finder snapshot remains December 14. Both sources list the same seven six-digit prefixes for S1 Pro and S1 Pro+ battery packs, including accessory and replacement packs.

| Where to look | What to compare |
|---|---|
| Bottom of the battery pack, below the barcode | First six digits of the 17-digit battery serial |
| Listed prefixes, preserving leading zeros | 083723, 078352, 084105, 078591, 078592, 084106, 086409 |

A search selects a public prefix. The owner must confirm the pack label before the checker reports a match. Choosing the speaker housing clears and disables the prefix. Each battery requires its own check. Follow Bose’s illustrated removal directions after switching off and unplugging the speaker. Stop using recalled packs immediately and retain the serial for Bose’s free replacement request. Follow local recalled lithium-ion battery disposal procedures. No replacement was requested or fulfillment tested.

For browser review, open 078352 from the directory and confirm the battery label. Switch to the speaker housing and back, then try an unreadable label and a different prefix. Verify keyboard focus and status announcements, the static seven-code list, and offline guidance. Saved records use only public prefix identifiers and record fingerprints. The checker has no full serial field.

## Quad Lock MAG Battery Pack

December 24, 2026 · [CPSC 25-035](https://www.cpsc.gov/Recalls/2025/Quad-Lock-MAG-Battery-Pack-Recalled-Due-to-Fire-Hazard-Imported-by-Quad-Lock) identifies the front logo and rear model stamp. The [rear photograph](https://www.cpsc.gov/s3fs-public/MAG-2.png) does not establish a reliable exact model for indexing. Search by product name or notice number. [Quad Lock](https://support.quadlockcase.com/hc/en-us/articles/11186788258191-MAG-Battery-Pack-Product-Recall) directs owners to stop use, photograph the pack, file for a refund or store credit and follow local disposal instructions.
