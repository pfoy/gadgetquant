# GadgetQuant Hits Desk (MLQ.ai Discover Standard)

The hits lane runs inside **every** rotation slot (`desks/SLOT.md` Step 1) so trending consumer tech, silicon, device security, and battery-safety stories are caught fast while they are still in the Discover 0-1 day window.

## What a Hit Looks Like (MLQ Discover Data)
- The top 10 stories typically drive about half of all Discover clicks. Speed and framing matter most in the first 24 hours.
- **Shared traits of GadgetQuant hits:**
  - **A big name:** Apple, NVIDIA, OpenAI, Google, Microsoft, Meta, Samsung, AMD, Intel, Qualcomm, Sony, Tesla, Valve, Garmin, Anker, CISA, CPSC.
  - **An everyday reader stake:** hardware price hikes or RAM/GPU shortages, device launch or delay, active zero-day or mandatory patch deadline, lithium-ion fire recall with refund details, or a major platform/media cutoff.
  - **ONE striking concrete number** front-loaded in the headline (e.g., `1,329 Flaws`, `9.9%`, `14,000 Speakers`, `One-Eighth`, `128GB`, `December 1, 2027`).
  - **Surprise or conflict:** a delay, bug disclosure, recall, deadline, ban, cutoff, record, or an "admits" / "reveals".
- **Reader-service angles carry the hits:** what changed, exact affected model/version/CVE, by when, and what to do.

## Run (Every Slot)
1. Run `python3 desks/hitscan.py /tmp/gq-desk --hours 8`.
   - **Sources read:** The Verge, Ars Technica, Tom's Hardware, Wccftech, 9to5Mac, 9to5Google, MacRumors, Android Authority, Windows Central, Engadget, Gizmodo, The Register, BleepingComputer, CNBC Tech, TechCrunch, HN 250+, Google News Top/Tech, Google Trends US, and 6 hardware/security hit packs.
   - **Clustering & coverage:** clusters matching stories across sources (`xN` = velocity), scores hit traits, and tags `new` / `maybe` / `COVERED` against `src/data/news.json` (last 60 days).
   - **Demand signals only:** NEVER cite aggregator or tech-blog rewrite URLs as your sole source. Trace every fact back to the primary source (CISA KEV, US CPSC, SEC EDGAR, official vendor advisory/pressroom, Jon Peddie Research, Apple/Microsoft/Sony support docs).
2. **Pick `new` hits that clear the bar (default is to take them; a slot with x2+ big-name `new` clusters and zero picks needs a logged reason per cluster):**
   - Big-name hardware launch, delay, cutoff, or confirmed silicon defect
   - Active zero-day / CISA KEV addition / major Patch Tuesday or iOS/Android/Chrome security release
   - US CPSC battery or electronics recall with unit count and refund/remedy steps
   - Major shipment/pricing/memory-shortage data release (JPR, IDC, Canalys, TrendForce, SEC 10-K/10-Q)
   - **Big-name outage with user impact** (WhatsApp/Instagram, iCloud, PSN, Xbox network, Google, Microsoft 365, Azure when it hits consumers): use the official status page or the company's statement, with how long, who, and what to do
   - **Big-name price or plan change** (subscriptions, Game Pass, iCloud+, console/phone/GPU price moves): the store price, the official page, or a company statement is enough
   - **Exclusive reports from top-tier outlets** (Bloomberg incl. Gurman, Reuters, WSJ, FT, Nikkei, The Information) about big-name devices or chips: their own original reporting IS the primary source; cite them, attribute in the headline or first sentence ("Bloomberg reports"), and add any official confirmation or denial
   - **Company statements carried by the press:** a named spokesperson quote in a reputable outlet counts. If an official X post returns 402, quote it as reported by a reputable outlet and attribute it.
   - **Follow-ups with an official move:** a congressional letter or hearing request, an agency action, a company response, a new number. Write it as an update to our live story when it is small, or a new story when it changes the picture.
3. **Skip:**
   - Affiliate deals, Black Friday / Amazon discounts, coupons, price drops
   - Stock tips, price targets, analyst upgrades/downgrades
   - Pure opinion, anonymous leaks and leaker/benchmark-database rumors (Weibo, Geekbench, unnamed tipsters), listicles, sponsored posts
   - AI model launches and chatbot business news with no device angle (MLQ.ai and GrowthEngineer own that beat; avoid cross-site duplicates)
   - Startup funding rounds / VC valuations (hard skip)
4. **Headline & Copy Rules (Additive Headline Upgrade):**
   - **Review the last 10 published headlines** in `src/data/news.json` before writing each new batch. Never publish two stories in a row with the same opening word, cadence, or grammatical pattern.
   - **Kill the "Event: Generic Tag" colon crutch:** Write natural, active Subject-Verb-Object headlines at least 80% of the time. Never append filler colon tags like `: What It Means`, `: Full Breakdown`, `: Key Math`, `: What Buyers Need to Know`, `: Market Impact`, or `: Complete Guide`.
   - **Lead with ONE concrete, reader-first angle:** Anchor on the sharpest real number, entity, location, payout, CVE, or deadline. Never cram 2-3 sub-stories into one headline.
   - **Mobile-first length:** **55 to 75 characters** so Google News and Google Discover cards display cleanly without truncation.
   - **Zero AI tells or hype fluff:** Zero em dashes, zero sensationalist verbs (`skyrockets`, `crashes`, `shocks`, `stuns`, `game-changer`), and zero clickbait. Final 3-second test: would a senior human editor at Ars Technica or The Verge run this exact headline on their homepage?
   - Payoff in paragraph 1. Reported-story depth (4 to 6 tight paragraphs, 350 to 650 words).
   - **Literal 1200x675 JPG news cover** in `public/images/` (one high-contrast focal subject, natural color, zero embedded text or logos).
