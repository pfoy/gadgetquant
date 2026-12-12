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
2. **Pick `new` hits that clear the bar:**
   - Big-name hardware launch, delay, cutoff, or confirmed silicon defect
   - Active zero-day / CISA KEV addition / major Patch Tuesday or iOS/Android/Chrome security release
   - US CPSC battery or electronics recall with unit count and refund/remedy steps
   - Major shipment/pricing/memory-shortage data release (JPR, IDC, Canalys, SEC 10-K/10-Q)
3. **Skip:**
   - Affiliate deals, Black Friday / Amazon discounts, coupons, price drops
   - Stock tips, price targets, analyst upgrades/downgrades
   - Pure opinion, rumors without credible primary/supply-chain backing, listicles, sponsored posts
   - Startup funding rounds / VC valuations (hard skip)
4. **Headline & Copy Rules:**
   - **55 to 75 characters**, single clear angle, big name + ONE concrete number front-loaded.
   - Payoff in paragraph 1. Reported-story depth (4 to 6 tight paragraphs, 350 to 650 words).
   - **Zero em dashes** anywhere.
   - **Literal 1200x675 JPG news cover** in `public/images/` (one high-contrast focal subject, natural color, zero embedded text or logos).
