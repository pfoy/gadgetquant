# GadgetQuant Slot Runbook (MLQ-Style Desk Rotation + Hits)

Modelled on MLQ.ai and GrowthEngineer's desk rotation architecture, adapted for GadgetQuant's static Astro site (`src/data/news.json`, `public/images/`, Cloudflare Pages, IndexNow).

## Desks and Rotation (`desks/desks.json`)
Six desks across 3 groups plus the always-on **Hits Desk**:
- **Group A (Silicon & Devices):** `silicon` (Silicon & Chips), `hardware` (Devices & Gaming)
- **Group B (Security & Battery Safety):** `security` (Device Security), `safety` (Battery Safety)
- **Group C (OS Ecosystems & Tech Economics):** `os` (OS & Software), `earnings` (Tech Economics)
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

**Coverage, not a quota.** Take every hit that clears `desks/HITS.md` step 2 (being too cautious costs us the Discover day 0-1 window). Publish 3 to 5 strong stories on an active slot (more on a major FULL anchor, fewer on a quiet overnight slot). Never pad thin stories to hit a number. Never touch evergreen guides, calculators, or layout files during a newsroom run.

## 0. Start of Slot
1. `git status --short`: another session may be working here; only ever stage your own files. (Never push, so no pull is needed.)
2. Refresh live government and SEC feeds: `python3 scripts/fetch_data.py`
3. Check `desks/carryover.txt` for any scheduled events now live.

## 1. Scan (Two Layers + Hits)
Run the scans into a run folder (any temp dir):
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
- Deduplicate against `src/data/news.json` (never duplicate an existing slug or story angle). Also check what other publishers shipped: `git log --since="12 hours ago" --format="%h %an %s" -- src/data/news.json` and `git status --short` (another session may be mid-batch). Anything there is covered; a real new development is an update, not a new story.
- Writers: launch general-purpose agents in parallel (1-2 leads each) told to follow `desks/WRITER_BRIEF.md`, each writing a JSON file you merge into `news.json`. Review their `verification` notes, drop anything unverified, then strip the `verification`/`coverCommons` keys.
- Trace every candidate back to a **primary source** (CISA, CPSC, NVD, SEC EDGAR, official vendor newsroom/support doc or status page, Jon Peddie Research). A named company spokesperson quoted in a reputable outlet, and original exclusive reporting by Bloomberg/Reuters/WSJ/FT/Nikkei/The Information, also count (attribute them). Never cite `news.google.com` redirects. Do not drop a big-name hit just because the company has no page of its own yet: see `desks/HITS.md` step 2.
- Hard skips: affiliate deals/discounts, stock tips/price targets, startup VC funding rounds, opinion/reviews.

## 3. Write & Generate Covers
- Prepend new `NewsArticle` objects to `src/data/news.json` matching `src/lib/content.ts`.
- **publishedAt = the real publish time (UTC), never back-dated to the event and never staggered or invented.** `desks/publish.sh` stamps it automatically on every slug that is not live yet, and `qa_news.py` fails future dates. Never edit publishedAt on a live story; a correction or update gets a dated note in the body instead.
- **Category = desk.** `category` must be exactly one of the six desk names (homepage sections, `DESKS` in `src/lib/content.ts`, `CATEGORIES` in `desks/qa_news.py`): `Devices & Gaming` (hardware), `Silicon & Chips` (silicon), `Device Security` (security), `Battery Safety` (safety), `OS & Software` (os), `Tech Economics` (earnings). Never invent a new one.
- **Headlines (Additive Headline Upgrade):** Check the last 10 headlines in `src/data/news.json` first. Keep headlines 55 to 75 characters, active Subject-Verb-Object (>=80% of the time, no `: What It Means` / `: Full Breakdown` / `: Key Math` colon crutches), one concrete reader-first angle (real number, entity, CVE, payout, or deadline), varied opening words and cadence across consecutive stories, zero em dashes, zero hype verbs (`skyrockets`, `crashes`, `shocks`, `stuns`, `game-changer`), and pass the senior-human-editor homepage test. Write one plain sentence about what changed for the reader (their device, their data, their money): "US Computer Prices Jump 10.5% in a Year, Nearly 3x Overall Inflation", not "BLS CPI: US Computer Prices Up 10.5%". **Banned:** the colon formula ("Number: Generic Tag", "Source: claim", "X: What It Means"), and unexplained jargon such as OOB, SMR or KEV in the headline (spell it out). qa_news.py fails colon headlines.
- **Body:** Reported-story depth (4 to 6 concise, fact-dense paragraphs), concrete specs/prices/dates/remedies, and natural mentions of relevant GadgetQuant trackers or calculators.
- **Zero em dashes (`—`)** anywhere in `src/data/news.json`.
- **Covers (MLQ literal news photo rule):** every story needs a 1200x675 JPG cover in `public/images/`. One high-contrast focal subject, natural color, zero embedded text, zero logos, zero abstract wallpaper. The device must match the story: never another brand's product, never reuse an existing cover. Order of preference:
  1. A good licensed photo of the real subject: `python3 desks/news_figures.py --cover-commons "File:<name>" <slug>` (Wikimedia Commons, free licenses only, sets `imageCredit`), or a US government image (CPSC, NIST, CISA) with `imageCredit`. Famous people: always a real credited photo, never generated.
  2. **No good photo (wrong device, generic office building, tiny/portrait source, wallpaper-ish): generate one with Gemini in the owner's Chrome** (owner 2026-12-15; same workflow as GrowthEngineer/DollarQuant, see "Gemini covers" below).

### Gemini covers (owner's Chrome)
- **Accounts:** MAIN = `peter.foy5` (gmail), usually `https://gemini.google.com/u/0/app`; BACKUP = `peter@mlq.ai`, usually `/u/1`. **NEVER the dealroom account.** Confirm the account by its email in the account menu before the first image (indexes shift after logins). If MAIN shows a limit, use BACKUP; if both do, publish with the best Commons photo, add `COVER <slug>` to `desks/carryover.txt` and backfill next slot. Never click Upgrade, never sign in or type credentials.
- **Workflow, one image at a time at human pace (~20-30s apart):** `tabs_context_mcp`, then `tabs_create_mcp` (your OWN tab), navigate to the account URL, check the prompt box is empty, type `Create an image, 16:9 landscape: <prompt>`. Click the image, open the "..." menu top right, Download (full size). If Gemini refuses (named landmark etc.), rephrase generically in a new chat.
- `~/Downloads` is SHARED with other newsrooms (MLQ, DollarQuant, GrowthEngineer...). Never take "the newest file": `touch` a marker file before clicking Download, then list `~/Downloads/Gemini_Generated_Image*` newer than it (names vary, e.g. `Gemini_Generated_Image (12).jpeg`), Read the image, confirm it matches your prompt and has no fake lettering/logos.
- `python3 desks/attach_cover.py <slug> <file>` (crops to 1200x675, sets `image`, drops `imageCredit`, moves the original to `~/.gq-desk/covers/`). Close only the tab you created. Then re-run `publish.sh` for those slugs (live slugs keep their publishedAt).
- **Prompt style:** a literal news photo of the story's real subject: the place, the machine, the scene (a router flaw -> a home Wi-Fi router on a shelf with blinking LEDs; a GPU price story -> a graphics card in an open PC case; an outage -> a phone showing a spinning loading wheel). One focal subject that reads at thumbnail size, natural colour. BANNED: papers, folders, desks with props, hourglasses, chess, abstract wallpaper, brand-colour tints, logos, embedded text, invented recognizable people, exact real branded products.

### 3b. Visuals where they fit (enrichment; MLQ.ai model)
Not a quota: a routine brief with nothing visual to show needs nothing. But never skip a visual on the stories that obviously call for one. Every visual is official or primary-source, never decorative, links to its source, and sits after the paragraph it supports (`exhibits: [{"after": <paragraph index>, ...}]`, schema in `src/components/StoryExhibit.astro`, types in `src/lib/content.ts`).
1. **CPSC recall:** the official product photo so readers can check what they own: `python3 desks/news_figures.py --cpsc <recall no., e.g. 27116> <slug> --after 0` (CPSC API `Images`, US government work, public domain).
2. **CISA KEV / exploited CVE:** a KEV table (CVE, product, date added, federal due date, ransomware use) straight from `src/data/cisa_kev.json`: `python3 desks/news_figures.py --kev CVE-2026-1,CVE-2026-2 <slug> --after 1`. Vendor advisory screenshots are not needed.
3. **The launch or post is the story:** when a company account or named executive announced it on X, embed the original post: `{"embed": {"type": "x", "url": "https://x.com/<handle>/status/<id>", "caption": "..."}}`. Official launch or keynote video on the company's own YouTube channel: `{"embed": {"type": "youtube", "url": "..."}}`. Never a repost, a fan upload or a screenshot.
4. **Product photos:** only official press images whose terms allow editorial use, or Wikimedia Commons (CC0/PD/CC BY/CC BY-SA) via `--commons "File:<name>" <slug> --after N` which records author + license. No uncredited images, ever.
5. **Spec comparisons:** a `table` (<= 5 columns, no sentences in cells): old vs. new model, chip vs. chip, affected models and fixed versions.
6. **Numbers over time or rankings:** a `chart` (bar for magnitudes, line for change over time, hbar for rankings; <= 4 series; footnote says what was counted and the source). Earnings/R&D/margins: build it from `src/data/hardware_companies.json`; KEV counts from `src/data/cisa_kev.json`; shipment shares from the cited report.
6b. **Dates in order** (outage timeline, deadlines, rollout or court schedule): an `agenda` block, never a table.
6a. **Source visuals, every slot (MLQ rule):** every launch, product, update, data or earnings story gets 1-3 credited official visuals from the primary source when one exists (feature screenshot or product photo from the company's post, its chart, an investor-deck page via `fetch` + `page`), as `figure` exhibits, fetched by `python3 desks/news_figures.py`. Skip only when the source has none, and say so in the log.
6c. **Editor check before merge:** a table is not the default. If a draft's only visual is a table that holds a ranking, a time series or a timeline, convert it (hbar / line / agenda). For launches and reveals, check the company newsroom media page for an official image and the company's X/YouTube for the announcement itself.
7. **A strong verbatim quote** from a named official or executive, from a page you actually read: `{"quote": {"text": "...", "attribution": "Name", "role": "Title, Company"}}`. Never paraphrase inside quote marks.

Pending `figure.fetch` specs are downloaded by `python3 desks/news_figures.py` (no args). `desks/qa_news.py` fails broken exhibits and prints `NOTE visual:` when a recall has no product photo, a CVE headline has no KEV table, an X/YouTube source is not embedded, or an earnings story has no chart. In the slot log, say which visual each story got, or "none (why)".

## 4. QA, Build, Deploy & IndexNow
First run `python3 desks/news_figures.py` if any story has a pending `figure.fetch`. Then run the all-in-one publish script with the new slugs:
```bash
bash desks/publish.sh <slug1> <slug2> ...
```
**If `git status` shows uncommitted non-newsroom changes (another session's site work), never build from this tree: it would deploy their unreleased pages.** Publish from a clean worktree instead: `git worktree add --detach <scratch>/gq-clean HEAD`, copy in `src/data/news.json` and the new `public/images/*.jpg`, symlink `node_modules`, run `publish.sh` there, copy the stamped `news.json` back, then `git worktree remove --force`.

This automatically runs:
1. `python3 desks/qa_news.py` (JSON schema, desk categories, exhibit schema + `NOTE visual:` advisories, 55-75 char headlines, zero em dashes, zero `news.google.com` links, 1200px JPG check)
2. `npm run build`
3. `python3 desks/qa_news.py --dist` (0 broken internal links/images, valid `dist/news-sitemap.xml`)
4. `CI=true npx --yes wrangler@4 pages deploy dist --project-name gadgetquant --branch main --commit-dirty=true`
5. Live HTTP `200` checks on all new article URLs + `/news/` + `/news-sitemap.xml`
6. IndexNow ping (`gq61e48b2d9a7c3f05e12b8a4d6c9f7e`)

## 5. Commit & Log (never push)
1. Stage ONLY newsroom files touched in this slot (`src/data/news.json`, updated data JSONs, new `public/images/*.jpg` and `public/images/news/fig/*.jpg`, and `desks/log.md` — never commit unrelated untracked files from other workflows).
2. Append one summary line to `desks/log.md` (slot, stories + visual each got, drops and why, deploy result).
3. Commit with `GIT_AUTHOR_NAME="Peter Foy" GIT_AUTHOR_EMAIL="peterfoy@Peters-MacBook-Pro.local" GIT_COMMITTER_NAME="Peter Foy" GIT_COMMITTER_EMAIL="peterfoy@Peters-MacBook-Pro.local"`, message `newsroom: <slot> <YYYY-MM-DD HH:MM> (N new, M updated)` and the Co-Authored-By trailer. Do not push.

## 6. Top up the schedule
Run CronList. Make sure every slot in the next 24 hours has a one-shot cron (`recurring: false`) at its :27 CET time, prompt: `GadgetQuant newsroom slot <HH:27> <group>: read /Users/peterfoy/code/gadgetquant/desks/SLOT.md and follow it exactly.` Create any that are missing. Never ask questions in pop-up dialogs during a slot; put questions in the final report.
