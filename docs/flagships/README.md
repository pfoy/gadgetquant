# GadgetQuant product desk

[Phase 2 roadmap and scorecard](PHASE2.md) · 29 sprints from F0 through K4.

December 14, 2026 · All 22 named sprints are represented in the [production release](https://gadgetquant.com/). **7 of 8 outcomes accepted locally (M2–M8).** M1 awaits the A3 browser review. M8 passed controlled refreshes. Real device accessibility and independent live source changes remain unverified. [Verification and next checks](VERIFICATION.md) · [Manual desk links](DESKS.md) · [Offline finder sample](finder.html). Cloudflare Pages deployment 88b20f04 is live.

**While the Phase 1 goal is active, continue between sprints without waiting for “next”.** At each checkpoint, read [research](RESEARCH.md), [first build](RECALLS.md), pipeline/evergreen/EVERGREEN.md, queue.md and log.md. Check git status and recent commits for concurrent work. Resume at the next action in the latest release log entry. Complete a coherent slice, verify it, update the scorecard and leave one precise next action. Reorder when evidence changes. This is the dedicated product track. Coordinate with evergreen before touching overlapping files. Keep desks, news.json and newsroom publishing under their existing owners. The December 14 production release was separately authorized. No changes to MLQ or sibling sites.

## Founder context and audience

Peter runs independent, free specialist publications. At MLQ timely news unlocked ad revenue after years of financial software work. The product hypothesis is that people who discover useful reporting will return for data tools between headlines. Agents can ship quickly. Spend the time on deeper coverage, reproducible calculations, source maintenance and products people want to bookmark. Avoid arbitrary page quotas. No ranking or revenue outcome is assumed.

**Reader promise** · Look up a device and see what changed, what to check today and what owning it for another year could cost.

A recall story brings someone with an Anker power bank to GadgetQuant. They enter a model code, see which official notices mention it and follow the manufacturer’s verification process. They can come back to check another product or save the model locally. A used-phone buyer can check support commitments, repair options and annual cost before deciding whether to upgrade. A separate industry view explains the companies making those devices.

Keep device ownership, hardware and support evidence here. DollarQuant handles general consumer money recovery. FlightQuant handles travel operations. Add portfolio referrals only if Peter later approves a specific reader benefit. Keep affiliate offers away from recall and security decisions. No sponsored ranking or assumed data rights.

## Phase 1 decisions

| ID | Reader question and existing assets | Acceptance |
|---|---|---|
| M1 · Browser checks open | Does an official recall mention my device? CPSC board and pilot | Search all retained in-scope notices by name, code and recall ID, preserve related cases and route to official verification. Coverage gaps explicit. |
| M2 · Accepted locally | What changed in device security? CISA hub and ten vendor pages | Reproduce monthly catalog additions and federal deadlines from a complete snapshot, link dated vendor guidance, distinguish unknown applicability. |
| M3 · Accepted locally with stated gaps | How long is this model supported? Five US variants | Verified device families, variants, support-policy dates and actual releases with revision history. Show unknowns explicitly. |
| M4 · Accepted locally | Should I keep, repair or replace it? Existing TCO tool | Compare future costs for the same horizon with transparent inputs, support caveats and repair evidence. No invented prices. |
| M5 · Accepted locally | What changed between generations? News covers launches | Compare three well-documented generations with dated official specs, compatibility constraints, announcement versus availability and source links. |
| M6 · Historical scope accepted locally | Is this offer worthwhile? Requires verified data rights | A historical official-price record or permitted offers with precise variant, currency, terms and timestamp. No deal claims from launch price alone. |
| M7 · Accepted locally | How are hardware companies investing? Twelve annual profiles | Reconcile five fiscal years where filings permit, explain R&D, margins and changing segments, provide source-linked examples. |
| M8 · Accepted in local simulations | What changed for the devices I own? Local saved view | Local model-only collection with dated changes across two refreshes, explicit source gaps, removable saves and no sensitive identifiers. |

## Sprint queue

Budget roughly 22–28 focused passes. Treat that as a planning estimate. Checkpoint after each wave, report accepted outcomes, data gaps and the next decision. Never expand weak coverage to meet a milestone.

### A · Ownership and safety, 4–5 passes

- A0 · Implemented and tested locally on December 14. Follow [RECALLS.md](RECALLS.md). First fix misleading battery classification, truncated coverage and unsupported fallbacks. Protect current URLs and news publishing.
- A1 · First ledger reconciled on December 14. Broader candidates remain open. Build the historical US power-bank and battery-pack ledger with official-source reconciliation. Review potential misses, companion accessories, repeat announcements, expansion notices and changed remedies.
- A2 · Implemented and verified against dated sources on December 14. Extend /recalls/ and ship /recalls/power-bank-recalls/ with distinct browsing and exact-code search, official photos where rights permit, a timeline and source links. Add a useful yearly action chart with coverage limits. Never sum overlapping units blindly.
- A3 · Refresh, recovery and scripted tests passed. Live browser checks remain open. Test ambiguous models, older releases, mobile and no-match behavior. Connect appropriate existing pages. Close M1 after a refresh, a correction and a failed-feed drill.

### B · Support and updates, 5–6 passes

- B0 · Implemented locally and reconciled on December 14. Extend the existing catalog ingestion to preserve all rows and version metadata. Publish /security/kev-stats/ with monthly additions, federal deadline intervals, known ransomware flags and denominator notes. Reconcile one sample month manually. Avoid judging vendor quality by raw counts.
- B1 · Reconciled on December 14. Build /security/kev-due-dates/ per evergreen queue. Show the next 30 days with an explicit as-of date and federal scope. Explain that catalog inclusion alone cannot determine a reader’s installed version or patch state. Point to original defensive vendor updates.
- B2 · Five US records verified December 14. Define stable device IDs separate from display names. Model family, generation, US variant, hardware revision, identifiers, region and source. Keep model-level evidence separate from OS and app versions. No serial numbers or device scanning.
- B3 · Initial observation set December 14. Pilot Google Pixel, Apple iPhone and Samsung Galaxy families with official evidence where available. Separate minimum commitments, last verified release, cadence and end-of-support statements. Do not extrapolate a promised end date from past releases. Track changes to prior promises.
- B4 · Comparison built and checked December 14. Publish one support timeline and a side-by-side remaining-support comparison. Show a documented commitment, an unknown and a changed policy. Close M2 and M3 independently.

### C · Keep, repair or upgrade, 4–5 passes

- C0 · Forward calculator checked December 14. Extend /calculators/device-tco/ around a real decision. Ignore sunk purchase cost for forward comparisons. Example over two years, keeping a device costs $100 in repairs minus $30 final resale, or $70 net. Replacing costs $600 less $150 sale today and $220 final resale, or $230 net. These are hypothetical user inputs. Include optional taxes, fees, insurance and financing without double counting.
- C1 · Threshold and sensitivity checked December 14. Show break-even repair cost, monthly difference and sensitivity to resale changes. Keep eligibility, support and functional requirements visible ahead of cost. Never rank keeping an affected device as a safety recommendation.
- C2 · US service evidence checked December 14. For one phone family, source manufacturer service prices by region, warranty context, repair type and observation date where permitted. Allow user-provided quotes at all times. Distinguish part availability from ease of repair.
- C3 · Base iPhone comparison checked December 14. Compare three generations using a shared field dictionary. Start with display density, battery specifications, storage, ports, OS support and service options. Distinguish measured results from vendor claims. Link existing PPI, charging and storage tools only where inputs are comparable.
- C4 · US chronology checked December 14. Build a dated launch and availability calendar including source, US preorder, release, revision and cancellation states. Keep rumor coverage in news. Close M4 and M5 after end-to-end comparisons.

### D · Price and company history, 5–7 passes

- D0 · Historical facts checked December 14. Confirm availability and permitted reuse before designing a price feed. Start with official US launch MSRP history for a small verified family. Preserve storage, condition, region, seller, date, tax treatment and bundle terms. No continuous price curve between observations.
- D1 · Historical scope accepted December 14. Add current offers only under licensed or official terms. Separate trade-in, bill credits, activation, membership, refurbished and unlocked prices. Report comparable observed history and missing intervals. If rights are unavailable keep live deals deferred. Document the narrower M6 outcome explicitly.
- D2 · Annual series matched December 14. Preserve SEC CompanyFacts values, fiscal periods, units, accession, form and filing date. Start with two issuers with different fiscal calendars. Reconcile to filings, handle restatements and distinguish missing R&D from zero.
- D3 · All 12 profiles checked December 14. Add five-year company trend tables and matched commentary. Scale to the 12 existing profiles with the evergreen team. Preserve thin-page indexing rules. Explain consolidated versus segment results, especially when comparing hardware margins. Close M7 independently of offer licensing.

### E · Return visits and handoff, 4–5 passes

- E0 · Local and offline views tested December 14. Save public model IDs locally with opt-in and delete-all. Include an informative first view, a return view with evidence changes, source timestamps, storage denial and an offline fallback. Never imply background safety monitoring.
- E1 · Two synthetic refreshes passed December 14. Test a new official notice, expanded scope, changed support statement, stale offer and no change. Keep distinct official records visible and avoid duplicate notifications from re-ingestion.
- E2 · Manual linking guide checked December 14. Give the six desks a manual linking guide for fast reporting. Use a single relevant next step per story where useful. No automated publishing.
- E3 · Scripted review complete December 14. Live browser checks open. Verify accessibility, source failure, correction, refresh cost and rollback. Close M8, review accepted outcomes and decide what deserves a second phase.

## Measurement and later bets

Review weekly by entry type, sample size and device. Track searches leading to useful results, official source visits, comparison completions, repeat visits and updates viewed where consent permits. Avoid collecting raw searches, serials or a personal device inventory. Track unresolved model coverage, source age and corrections. No analytics were installed in this sprint.

Later candidates include charger and cable compatibility, power adapters, documented PC component compatibility, repair catalogs, trade-in histories and used-device buying guides. A single high-quality lookup can be more valuable than thousands of templated device pages.

## Release log

2026-12-14 · Baseline audit, CPSC pilot and local tests completed. Public site unchanged. Next A0, beginning with the 170 versus 80 coverage fixture and separate battery classifications.

2026-12-14 · A0 · [Board repair and verification](RECALLS.md#a0-delivery). Indexed 170 of 170 candidates from 558 feed records, including 92 battery keyword matches. Reviewed labels cover 14 notices. No historical completeness claim. Visual and device checks pending. Score remains 0 of 8. Next A1, reconcile Anker 25-466 against overlapping date windows, product searches and the official page, then use that evidence to guide historical collection.


2026-12-14 · A1 · [Historical ledger](RECALLS.md#a1-delivery). Screened both US feeds. Reviewed 185 records including 112 power bank, mixed and pack notices. Left 132 candidates pending. Tests reproduced the ledger and rejected an unreviewed remedy change. M1 remains open, 0 of 8 outcomes accepted. Next A2, build /recalls/power-bank-recalls/ over the scoped ledger with distinct code and text searches, related notices and a coverage-aware action timeline. Start with E33A across two brands and three notices. Keep the unreviewed queue separate.


2026-12-14 · A2 · [Power bank finder](RECALLS.md#a2-delivery) implemented locally at /recalls/power-bank-recalls/. All 112 official destinations, dates and identifiers checked. Model lookup covers 68 codes in 42 notices. Static layout and filter tests passed. No deployment. M1 remains open, 0 of 8 outcomes accepted. Next A3, verify E33A, 2G505B and an unknown model at mobile and desktop widths with keyboard and no-script access, then run a second source refresh, correction, blocked-feed and rollback drill before deciding M1.

2026-12-14 · A3 · [Refresh and recovery](RECALLS.md#a3-verification). Reconciled the second snapshot. Model coverage rose from 68 codes in 42 notices to 83 in 52. Rollback and failure drills passed. Browser unavailable, so M1 remains open and 0 of 8 outcomes are accepted. Next B0, stage the complete CISA catalog and reconcile a sample month against the official snapshot. Revisit the final A3 browser checks when a browser is connected.

2026-12-14 · B0 · [Catalog evidence](SECURITY.md). Implemented /security/kev-stats/ and preserved all 1,826 entries, 62 months and 305 vendor labels. Hand-checked November 2025. Updated directive references and verified failure and rollover fixtures. M2 needs the defensive guidance and deadline view. M1 still awaits browser checks. 0 of 8 outcomes accepted. Next B1, reconcile each row of the dated 30-day window to CISA and check the vendor guidance for it. Continue the active Phase 1 goal without a new prompt.

2026-12-14 · B1 · [Federal calendar](SECURITY.md#b1-federal-calendar). Six dates and links reconciled, four readable vendor advisories, two explicit evidence gaps. 105 pages built, 20 existing thin warnings, 41 newsroom stories passed. M2 accepted locally, 1 of 8. M1 still needs browser checks. Next B2, define stable public model keys and test US variant boundaries.

2026-12-14 · B2 · [Registry](SECURITY.md#b2-model-registry). Five permanent keys across three families. Identity, duplicate and CISA regressions passed. 1 of 8 accepted. Next B3, attach dated commitments and release evidence with separate scopes and preserve policy revisions.

2026-12-14 · B3 · [Support observations](SECURITY.md#b3-support-observations). Staged three families, documented policy changes between Galaxy generations, retained unknown Apple duration and unconfirmed Samsung SKU mapping. 1 of 8 accepted. Next B4, render a month-level comparison and dated timeline and verify every evidence link.

2026-12-14 · B4 · [Phone comparison](SECURITY.md#b4-timeline-and-comparison). M3 accepted for the five-variant pilot. Policy change is between generations. S24 month provisional, carrier mapping unresolved, Apple duration unknown. 2 of 8 accepted. Browser discovery still empty for A3. Next C0, add forward ownership costs at the existing TCO URL with the $70 and $230 fixture.

2026-12-14 · C0 · Added a separate forward comparison to /calculators/device-tco/ and retained the full-cycle calculator. The $70 versus $230 example, zero, signed totals, invalid entries, optional charges and reset passed in the isolated 106-page build. Corrected four-year example savings to $699. 2 of 8 accepted. Next C1, calculate the repair threshold and expose the effect of lower resale.

2026-12-14 · C1 · $260 repair threshold, tie and one-cent crossover, $6.67 monthly difference and separate 20% resale reductions ($154 and $204 gaps) passed in the isolated build. Safety, eligibility and support checks precede the inputs. C0 newsroom checks passed on 41 stories. 2 of 8 accepted. Next C2, attach US service evidence to the editable repair quote.

2026-12-14 · C2 · [Samsung US](https://www.samsung.com/us/support/cracked-screen-repair/) suggested front-screen repair of $174, $199 and $259 for S24, Plus and Ultra before fees and tax. Module pricing unknown for the base phone. Covered inspection and warranty limits, retained user quotes. 106-page build, calculation and 41-story checks passed. 2 of 8 accepted. Next C3, compare US base iPhone 14, 15 and 16 specifications.

2026-12-14 · C3 · /iphone-comparison/ compares three US base models with official specs, measured rectangle dimensions for density estimates, vendor playback claims, support records and service links. No charge-time estimate from runtime. 107 pages built. Card, source, discovery, calculator and support tests passed. 2 of 8 accepted. Next C4, link each announcement to US preorder and separate arrival evidence.

2026-12-14 · C4 · Reconciled all three US launches with separate Apple announcements and store arrival reports. Revision and cancellation fixtures, calculator and repair path, support links, 107-page checks and 41 stories passed. M4 and M5 accepted locally, 4 of 8. Next D0, document reuse boundaries and conditional launch prices. No live feed without permission.

2026-12-14 · D0 · [Reuse review](PRICES.md). Three US starting prices at announcement with carrier conditions, no assumption of unlocked MSRP. 107 pages built. Price, launch and ownership tests passed. 4 of 8 accepted. Next D1, state what cannot be compared and finalize the narrower historical outcome.

2026-12-14 · D1 · [Historical scope](PRICES.md#d1-historical-scope). No licensed offer feed established. Accepted M6 for three dated official starting prices only, 5 of 8. 107 pages built and 41 news stories passed. Next D2, match five annual periods for Apple and NVIDIA directly to the filed inline XBRL contexts.

2026-12-14 · D2 · [SEC reconciliation](COMPANIES.md). Apple and NVIDIA passed the two-calendar pilot. Staged all 12 issuers from SEC data and matched 235 annual facts plus eight earlier figures directly to filings. 5 of 8 accepted. Next D3, expose source-linked fiscal periods, segment caveats and revisions while retaining indexing gates.

2026-12-14 · D3 · [Annual tables](COMPANIES.md#d3-coverage). All 60 fiscal periods matched. Corrected the GoPro amended margin, kept missing research figures unknown and preserved indexing rules. 6 of 8 accepted. Next E0, opt-in public model saves, dated changes, storage denial and offline fallback.

2026-12-14 · E0 · /my-devices/ offers opt-in saves for five phone variants and 83 public battery codes. The standalone file contains no selections. Return, delete, shared-code, offline and denied-storage fixtures passed in a 109-page build. 6 of 8 accepted. Next E1, simulate two refreshes, changes and source loss.

2026-12-14 · E1 · Simulated a new notice, expanded scope, changed support, missing model, removed record, expired offer exclusion and unchanged second refresh. Re-saving did not hide pending changes. 109-page and newsroom checks passed. 6 of 8 accepted. Next E2, document one optional manual next step for each desk.

2026-12-14 · E2 · [Manual desk guide](DESKS.md) checked against six desk names and all built links and anchors. No newsroom files edited. 6 of 8 accepted. Next E3, run the final recovery, accessibility, cost and rollback review and identify unresolved checks.

2026-12-14 · E3 · [Verification report](VERIFICATION.md). Isolated run passed 109 pages, 41 newsroom stories, 10 structural accessibility checks by route and the source and recovery suites. Six additional builds covered current, truncated and rollover boards and two controlled saved-model refreshes. M8 accepted locally for the tested behavior. No live accessibility claim. 7 of 8 accepted. No publication. Next action when browser access is available, run A3 at mobile and desktop widths with keyboard and assistive technology, then check saved devices and the downloaded file. Keep M1 open until that review passes.

2026-12-14 · A3 and E1 follow-up · [Related cases in My Devices](VERIFICATION.md#related-cases-in-my-devices). Checked 91 direct code-to-notice pairs and nine separately labeled links across all 83 codes. The initial fixture expected only a direct match. Corrected it to verify the companion case and separate fingerprints. The complete isolated suite with refresh fixtures then passed in 209.1 seconds, including 41 news stories. Browser discovery still returned no browser. 7 of 8 outcomes accepted locally. Next action remains the live A3 checklist, including ESR’s original and expanded notices in the saved view.

2026-12-14 · Production release · Deployed 3c45bfe to the GadgetQuant Cloudflare Pages main branch as [88b20f04](https://88b20f04.gadgetquant.pages.dev). The release includes the newsroom’s latest 43 stories. Checked 110 public HTML routes and four feeds and indexes against the build. Production recall markup passed scripted tests. 7 of 8 accepted. Chrome connected, but the saved permission for the local preview denied access. Next action after that preference changes is the remaining live A3 review. [Release evidence](VERIFICATION.md#production-release)

2026-12-15 · [Post-K4 review](PHASE2.md#post-k4-review--december-15). Added eight exact CPSC label identifiers across three previously name-only cases. The directory now offers 91 battery keys and eight phones. Tested an [Apple release](https://support.apple.com/en-us/100100) transition using the archived observation and the current rendered catalog. Phase 1 remains 7/8 accepted locally. Next, complete the A3 browser checklist when the saved preview block is lifted. No release in this pass.

2026-12-15 · [A3 and G1 coverage follow-up](RECALLS.md#paired-codes-and-battery-parts). Six additional cases now support exact lookup. Coverage is 61 of 112 notices, 108 battery identifiers and 116 selections including phones. M1 remains pending browser verification. Next independent task is the Hi-Capacity combination table.

2026-12-15 · [Hi-Capacity lookup](RECALLS.md#hi-capacity-combination-lookup). Coverage reached 121 battery keys and 129 total selections. Fifty historical notices still require name or ID lookup. M1 remains open for real browser verification. Next independent task is to verify the Acer part, production week and notebook combinations in 07-167.

2026-12-15 · [Acer battery lookup](RECALLS.md#acer-notebook-battery-lookup). Coverage reached 128 battery identifiers across 63 of 112 historical notices and 136 selections including phones. Forty-nine notices still require name or ID lookup. M1 remains open for browser review. Next independent task is to verify the Sony 07-011 manufacturer, notebook and battery table, keeping separate lists distinct where no one-to-one pairing is documented.

2026-12-15 · [Sony notebook manufacturer lists](RECALLS.md#sony-notebook-manufacturer-lists). Coverage reached 151 battery identifiers across 64 of 112 historical notices and 159 total selections. Forty-eight notices still require name or ID lookup. M1 awaits real browser verification. Next independent task is to verify the battery and appliance identifiers in Rowenta notice 26-595 and preserve any separate eligibility conditions.

2026-12-16 · [Rowenta lookup](RECALLS.md#rowenta-vacuum-and-battery-lookup). Coverage reached 154 battery and appliance identifiers across 65 of 112 historical notices and 162 selections including phones. Forty-seven notices still require name or ID lookup. M1 awaits real browser verification. Next independent task is to verify the distinction between e-bike and battery model numbers in 25-391.

2026-12-17 · [VIVI e-bike battery lookup](RECALLS.md#vivi-e-bike-battery-lookup). Coverage reached 203 identifiers across 66 of 112 historical notices and 211 selections including phones. Forty-six notices still require name or ID lookup. M1 awaits real browser verification. Next independent task is to review the differing DR Power battery and equipment identifiers in 25-355 against both CPSC and manufacturer evidence.

2026-12-17 · [DR Power LiPRO lookup](RECALLS.md#dr-power-lipro-lookup). Coverage reached 211 recall identifiers across 67 of 112 historical notices and 219 selections including phones. Forty-five notices still require name or ID lookup. M1 awaits real browser verification. Next independent task is to verify the Victory Innovations and Protexus battery markings in 21-073.

2026-12-17 · [Sprayer battery lookup](RECALLS.md#victory-innovations-and-protexus-sprayer-batteries). Coverage reached 215 recall identifiers across 68 of 112 historical notices and 223 selections including phones. Forty-four notices still require name or ID lookup. M1 awaits real browser verification. Next independent task is to verify the Anker speaker and speakerphone identifiers and eligibility limits in 25-056.

2026-12-17 · [Anker speaker and speakerphone lookup](RECALLS.md#anker-speaker-and-speakerphone-lookup). Coverage reached 220 recall identifiers across 69 of 112 historical notices and 228 selections including phones. Forty-three notices still require name or ID lookup. M1 awaits real browser verification. Next independent task is to verify the Bose S1 Pro and S1 Pro+ battery identification rules in 27-065 without collecting full serial numbers.

2026-12-18 · [Bose S1 battery prefix lookup](RECALLS.md#bose-s1-battery-prefix-lookup). Coverage reached 227 recall identifiers across 70 of 112 historical notices and 235 selections including phones. Forty-two notices still require name or ID lookup. M1 awaits real browser verification. Next independent task is to verify the Quad Lock MAG Battery Pack marking in 25-035 against the CPSC label photos and manufacturer instructions.

2026-12-24 · Phase 2 release scope closed. The device directory covers eight phones and 227 public recall identifiers. Removed the saved-device manager and offline download, redirected old bookmarks, and added [Quad Lock identification guidance](RECALLS.md#quad-lock-mag-battery-pack). Historical tasks for saved selections are retired.
