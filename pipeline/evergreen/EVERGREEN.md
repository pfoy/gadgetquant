# GadgetQuant evergreen push: runbook

Trigger: the owner says "next evergreen push" (or similar). Ongoing, never "done".
Goal: topical authority for consumer tech: free data pages first (KEV, recalls, filings), then explainers a reader
would bookmark. Write every step so any model can run it. Never deploy or push from a sub-agent; the owner's main
chat deploys. The newsroom (`desks/SLOT.md`) is separate: evergreen pushes never touch `src/data/news.json`.

## How indexing works (read first)
- Glossary (`/glossary/<slug>/`) and company profiles (`/companies/<ticker>/`) render from templates. Audit
  2026-12-13: all 12 glossary terms and all 12 company profiles had under 250 unique words, so they are
  `noindex, follow` and left out of `sitemap-index.xml`.
- A page is re-indexed automatically when `src/data/deep/<section>/<slug>.json` exists (`src/lib/deep.ts`;
  rendered by `src/components/DeepContent.astro` with a "Last reviewed" date and FAQ schema). Glossary slugs are
  from `src/data/glossary.ts`; company slugs are lowercase tickers from `src/data/hardware_companies.json`.
- Merges are 301s in `public/_redirects` (EVERGREEN MERGES block, both slash forms). Keep the deeper page and remove
  the merged entry from its data file and every internal link to it.
- Gate for any evergreen page: no paragraph may appear on 3+ pages of its section (nav cards and source lines are
  fine). Measure with `dupe_check.py` before shipping.

## Each push (about 30-45 min)
1. **Sync.** `git log --oneline -15`; compare with the last line of `log.md`. Note new pages.
2. **Facts sweep.** `npm run build && python3 scripts/check_facts.py`. Fix every finding. Figures in new copy must
   match `src/data/facts.ts` (each entry cites its primary source); add a fact there with its source before using it.
3. **Duplicates.** `python3 pipeline/evergreen/dupe_check.py dist glossary companies security guides calculators`.
   Remove any template block repeated on 3+ pages. Merge true duplicates (same concept, two URLs) with 301s.
4. **P1 slice.** Build or extend one data page (list below). Data comes from a fetch script under `scripts/`
   (like `scripts/fetch_data.py`) writing JSON into `src/data/`, refreshed every newsroom slot.
5. **P2 slice: deepen ~12 pages** from `queue.md` ("Next 12"). Launch 4 general-purpose writer agents in parallel,
   3 slugs each: "Follow pipeline/evergreen/DEEP_BRIEF.md exactly for these pages: glossary/a, glossary/b,
   companies/c. Today is YYYY-MM-DD." Writers may use WebFetch/WebSearch for primary sources; they never use the
   owner's Chrome and never work around a site that blocks them (use another official source or drop the claim).
6. **Review.** `npm run build && python3 pipeline/evergreen/check_deep.py`. Spot-read at least 2 entries end to
   end and redo one worked example's arithmetic. Fix or delete anything wrong.
7. **Ship.** `npm run build`, `python3 desks/qa_news.py --dist`, commit only evergreen files (deep JSON, data page,
   merges, fixes) with the Peter Foy identity and the Co-Authored-By trailer. The owner deploys.
8. **Log.** Append one line to `log.md`: date, push #, facts fixed, merges, pages deepened, commit.
9. **Report** in plain words: what changed, what is next, counts left (`queue.md`).

## Priority order
- **P1. Free data pages (from public data the site already pulls or can pull):**
  1. `/recalls/power-bank-recalls/`: every US CPSC power bank / lithium-ion battery-pack recall (SaferProducts
     REST API, all years): units, hazard, incidents, remedy, official product photo (CPSC `Images`, public domain),
     yearly recall counts chart, "check what you own" steps, FAA carry-on context from facts.ts. Dated, sourced.
  2. `/security/kev-stats/`: CISA KEV additions per month since 2021 from the full catalog JSON (extend
     `cisa_kev.json` beyond the latest 100), median days to federal due date, ransomware share, top products,
     consumer-device slice (phones, browsers, routers, NAS).
  3. `/security/kev-due-dates/`: open federal due dates for the next 30 days, grouped by consumer device type.
  4. Company profiles: multi-year 10-K history (revenue, R&D, margin; 5 fiscal years from XBRL CompanyFacts) so
     each `/companies/<ticker>/` has a chart and trend table, then a deep file per ticker.
  No price/benchmark tracker without a licensed or official data source; never invent prices.
- **P2. Rewrite thin pages** (~12 per push from `queue.md`): glossary terms first, then company profiles.
- **P3. Guides** (`src/data/guides.json`, 6): re-verify figures against facts.ts, add sources and a reviewed date,
  cut anything generic; add new guides only where a calculator or data page needs an explainer.
- **P4. Calculators/tools** (5): check every constant against facts.ts, add worked examples and sources.
- **Every push:** facts sweep, duplicate check, merges.

## Known issues (oldest first; delete when fixed)
- Several cover images from the launch (`/images/laptop-desk.jpg`, `gpu-hardware.jpg`, `smartphone-lab.jpg`,
  `silicon-wafer.jpg`) look like Wikimedia Commons photos stored without author/license credit; still used by
  guides and older stories. Replace (or credit via `imageCredit`) with `desks/news_figures.py --cover-commons`.
- Company profile prose is formulaic ("Accounts for X% of combined..."); deep files should replace that framing,
  not repeat it.
