# GadgetQuant research and baseline

December 14, 2026 · [Roadmap](README.md) · [First sprint](RECALLS.md)

## Position and evidence

The strongest starting point is the product a reader already owns. Recall notices, vendor policy pages and releases all refer to devices, but each uses different labels. A reviewed model index can connect those sources and later support comparisons, service prices, repair options and upgrade decisions. Keep each claim traceable to its own evidence.

- [CPSC recall directory](https://www.cpsc.gov/Recalls) and [recall API](https://www.cpsc.gov/th/node/5808) supply source records. Build model lookup and history around them. The regulator and manufacturer own eligibility decisions.
- [iFixit’s smartphone repairability scores](https://www.ifixit.com/repairability/smartphone-repairability-scores) demonstrate the value of comparable ownership evidence. Link independent work and use original, documented methods for any scoring. No copied proprietary scores or implied teardown testing.
- [Google’s phone support policies](https://support.google.com/pixelphone/answer/4457705?hl=en) give a model for tracking commitments by generation. [Apple security releases](https://support.apple.com/en-us/100100) are a different kind of evidence. A release to an older device cannot establish a future end date.
- [CISA catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) and [federal directive](https://www.cisa.gov/news-events/directives/bod-22-01-reducing-significant-risk-known-exploited-vulnerabilities) anchor historical reporting and defensive updates. Avoid conflating a federal remediation date with an individual consumer deadline.
- [SEC company disclosures](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) support a separate financial track. Keep device claims distinct from consolidated financial metrics.

The existing evergreen plan requires official or licensed price and benchmark data. No commercial feeds or rights were established here. No traffic, conversion, rankings or revenue data was reviewed. Treat each proposed return habit as a hypothesis.

## What is here

The [homepage](https://gadgetquant.com/), [recalls](https://gadgetquant.com/recalls/), [security hub](https://gadgetquant.com/security/), [company directory](https://gadgetquant.com/companies/), [ownership calculator](https://gadgetquant.com/calculators/device-tco/) and [news sitemap](https://gadgetquant.com/news-sitemap.xml) returned HTTP 200 on December 14. These were HTML/XML checks. Browser tests covered only the offline pilot.

Local inventory included 41 stories, six guides, five calculators, 12 company profiles, 12 glossary entries and ten security vendor pages. The six desks cover silicon, devices, security, battery safety, operating systems and earnings. The evergreen queue puts historical power-bank recalls first, followed by catalog statistics, federal due dates and five-year company histories. The evergreen setup marked 24 thin profiles and glossary entries noindex pending deeper content. Retain the existing quality gate.

## Current gaps

1. **Recall coverage.** At 14:27:07 UTC scripts/fetch_data.py saw 558 CPSC records from a query starting January 1, 2026. A keyword filter selected 170, of which 92 matched battery-related terms. The code only saves the latest 80, including 40 battery matches. The UI discloses 80 shown. Its search cannot find the missing 90. The earliest retained item in this snapshot was July 2.
2. **Category accuracy.** The 92 includes matches on battery, batteries, lithium, power bank, button cell and coin battery in title, description or hazard. The live introduction narrows these to lithium-ion or power banks without evidence. A keyword can refer to an accessory or packaging. The first-product-only mapping and generic fallback hazard also need review.
3. **Historical discovery.** The [product-name query](https://www.saferproducts.gov/RestWebServices/Recall?format=json&ProductName=power%20bank) returned 34 records. A separate [date query](https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallDateStart=2025-01-01) returned 978 rows. Screening the latter by title and description surfaced [Baseus portable chargers](https://www.cpsc.gov/Recalls/2025/Baseus-Portable-Chargers-Recalled-Due-to-Fire-Hazard-Sold-on-Amazon-com-by-Shenzhen-Baseus-Technology), which the product-name query missed. Neither candidate list surfaced [Anker 25-466](https://www.cpsc.gov/Recalls/2025/Anker-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Manufactured-by-Anker-Innovations-1). This does not establish that the raw API omits it. Cross-check official pages and record query provenance.
4. **Security scope.** The local catalog version 2026.12.11 counted 1,826 entries, 342 added in 2026 and 364 with known ransomware use. The global recent list stores 100. Do not compute historical distributions from that sample. Vendor stats cover the top ten dynamically while src/pages/security/[vendor].astro renders a fixed list and defaults missing stats to zero. Test a vendor dropping out and show unknown or compute full statistics.
5. **Maintenance.** The year is hard-coded in several fetches and templates. Test December to January rollover with preserved archive views. src/pages/news-sitemap.xml.ts selects 50 by count. The December 14 response still listed December 11. Coordinate with the newsroom to filter original publication times by [Google’s two-day guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap), reject future or invalid times, keep a 1,000-entry cap and refresh static XML. Preserve general discovery. No indexing diagnosis follows from this.
