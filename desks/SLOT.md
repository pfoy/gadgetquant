# GadgetQuant Slot Runbook (MLQ-Style Desk Rotation + Hits)

Modelled on MLQ.ai and GrowthEngineer's desk rotation architecture, adapted for GadgetQuant's static Astro site (`src/data/news.json`, `public/images/`, Cloudflare Pages, IndexNow).

## Desks and Rotation (`desks/desks.json`)
Six desks across 3 groups plus the always-on **Hits Desk**:
- **Group A (Silicon & Hardware):** `silicon`, `hardware`
- **Group B (Security & Battery Safety):** `security`, `safety`
- **Group C (OS Ecosystems & Tech Economics):** `os`, `earnings`
- **FULL slots** deep-check all 6 desks.

Schedule (every 3h at **:27 CET**, offset from sister newsrooms):
| CET | Slot | Focus |
|---|---|---|
| 00:27 | **FULL** | US day done, after-close hardware earnings, late CISA/CPSC |
| 03:27 | **A** | Asia silicon supply chain, GPU/CPU launches & leaks |
| 06:27 | **B** | Overnight CVE disclosures, firmware advisories, recall updates |
| 09:27 | **FULL** | Overnight catch-up + Europe morning hardware/regulatory |
| 12:27 | **C** | OS betas/RCs, SEC premarket filings, shipment data |
| 15:27 | **A** | US morning flagship launches, benchmarks, silicon |
| 18:27 | **FULL** | West Coast launch window (Apple, NVIDIA, AMD, Intel, Valve) |
| 21:27 | **B** | Afternoon CISA KEV updates, Patch Tuesday / OOB fixes, CPSC recalls |

**Coverage, not a quota.** Publish 3 to 5 strong stories on an active slot (more on a major FULL anchor, fewer on a quiet overnight slot). Never pad thin stories to hit a number. Never touch evergreen guides, calculators, or layout files during a newsroom run.

## 0. Start of Slot
1. `git pull --rebase --autostash origin main`
2. Refresh live government and SEC feeds: `python3 scripts/fetch_data.py`
3. Check `desks/carryover.txt` for any scheduled events now live.

## 1. Scan (Two Layers + Hits)
Run all three commands into `S=/tmp/gq-desk/$(date +%Y%m%d-%H)`:
```bash
S=/tmp/gq-desk/$(date +%Y%m%d-%H)
mkdir -p "$S"
python3 desks/deskscan.py --slot auto --out "$S"
python3 desks/hitscan.py "$S" --hours 8 > "$S/hits.txt"
```
- Check the `== health` block in both outputs; swap any consistently broken RSS feed to a working official feed or `site:` Google News query in `desks/desks.json`.
- Always check `src/data/cisa_kev.json` (newest CVEs) and `src/data/cpsc_recalls.json` (newest battery/electronics recalls) directly alongside the scan outputs.

## 2. Triage & Deduplicate
- Review `[no]` / `new` and `[maybe]` rows in `$S/desk_digest.md` and `$S/hits.txt`.
- Deduplicate against `src/data/news.json` (never duplicate an existing slug or story angle).
- Trace every candidate back to a **primary source** (CISA, CPSC, NVD, SEC EDGAR, official vendor newsroom/support doc, Jon Peddie Research). Never cite `news.google.com` redirects.
- Hard skips: affiliate deals/discounts, stock tips/price targets, startup VC funding rounds, opinion/reviews.

## 3. Write & Generate Covers
- Prepend new `NewsArticle` objects to `src/data/news.json` matching `src/lib/content.ts`.
- **Headlines:** 55 to 75 characters, front-loading the big name + ONE concrete number or CVE/deadline.
- **Body:** Reported-story depth (4 to 6 concise, fact-dense paragraphs), concrete specs/prices/dates/remedies, and natural mentions of relevant GadgetQuant trackers or calculators.
- **Zero em dashes (`—`)** anywhere in `src/data/news.json`.
- **Covers (MLQ literal news photo rule):** Generate a fresh 16:9 editorial photograph for every story and save as a `1200x675` JPG in `public/images/<slug-or-topic>.jpg` via `sips -Z 1200 -s format jpeg -s formatOptions 85`. One high-contrast focal subject, natural color, zero embedded text, zero logos, zero abstract wallpaper.

## 4. QA, Build, Deploy & IndexNow
Run the all-in-one publish script with the new slugs:
```bash
bash desks/publish.sh <slug1> <slug2> ...
```
This automatically runs:
1. `python3 desks/qa_news.py` (JSON schema, 55-75 char headlines, zero em dashes, zero `news.google.com` links, 1200px JPG check)
2. `npm run build`
3. `python3 desks/qa_news.py --dist` (0 broken internal links/images, valid `dist/news-sitemap.xml`)
4. `CI=true npx --yes wrangler@4 pages deploy dist --project-name gadgetquant --branch main --commit-dirty=true`
5. Live HTTP `200` checks on all new article URLs + `/news/` + `/news-sitemap.xml`
6. IndexNow ping (`gq61e48b2d9a7c3f05e12b8a4d6c9f7e`)

## 5. Commit, Push & Log
1. Stage ONLY newsroom files touched in this slot (`src/data/news.json`, updated data JSONs, new `public/images/*.jpg`, and `desks/log.md` — never commit unrelated untracked files from other workflows).
2. Commit, `git pull --rebase --autostash origin main`, and `git push origin main`.
3. Append one summary line to `desks/log.md`.
