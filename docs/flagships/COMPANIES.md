# Five fiscal years

## D2 filing reconciliation

December 14, 2026. Start with the [SEC CompanyFacts and submissions APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces). Match by CIK and fiscal start and end. Ignore quarterly and segmented contexts. Each selected USD fact must independently appear in the accession's primary filing with the same taxonomy tag, dates, scale and sign. The latest annual comparative or 10-K/A wins for that period. Retain prior different figures for the same tag. A changed comparative alone does not establish an error. Empty R&D stays missing. The dated history is independent of the existing headline refresh.

The initial Apple and NVIDIA run reconciled 40 figures. [Apple](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm) reported $45.765 billion in R&D through September 26, 2026. [NVIDIA](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm) reported $18.497 billion through January 25, 2026. Their annual periods have different exposure to the same calendar year.

Stage each ten-digit CIK as CIKNUMBER.json from CompanyFacts and CIKNUMBER-sub.json from submissions. Save each required primary document from the EDGAR Archives under its dashed accession plus .htm. Use the existing identifying User-Agent and serial requests. Run `python3 -B scripts/company_history.py STAGE STAGE/verified.json` with optional space-separated ticker filters for inspection. Use the complete set for replacement. Check the latest headline dates and any changed values before copying to src/data/company_history.json. Preserve the last reviewed copy if retrieval or matching fails. Run `python3 -B scripts/test_companies.py` in the isolated copy. The test checks calendar continuity, conflicting duplicates, amended losses, zeros and missing values.

## D3 coverage

All 12 existing profiles have five annual periods, 235 current figures and eight earlier different values. The [GoPro amendment](https://www.sec.gov/Archives/edgar/data/1500435/000150043526000068/gpro-20251231.htm) changed the 2025 net loss from $93.487 million to $92.645 million. Corrected the headline margin to negative 14.2 percent and included amended annual forms in the headline fetcher. HP, Garmin and Dell also show earlier comparatives. Five missing Best Buy R&D values remain unknown. The [AMD filing](https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/amd-20251227.htm) describes the combination of Client and Gaming. The notes explain where old segment totals are unsuitable for direct comparison.

The isolated render check covers each source URL, accession, filing date and dollar value. All 12 profiles kept existing noindex gates. The 107-page build reported 12 existing glossary thin warnings. Refresh the dated series independently whenever a new annual filing arrives.
