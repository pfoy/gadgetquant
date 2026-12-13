# Evergreen rewrite brief (for writer agents)

You turn one thin GadgetQuant page into the page a reader would bookmark: the clearest plain-English explanation of
this spec, or the most useful profile of this hardware company, with real numbers, a worked example and the
primary source.

## What you write
One file per page: `src/data/deep/<section>/<slug>.json` (`section` is `glossary` or `companies`; company slugs are
lowercase tickers). Write nothing else. Do not edit templates, `src/data/glossary.ts`, or other agents' files.

```json
{
  "slug": "usb-pd-3-1-epr",
  "updated": "YYYY-MM-DD (today)",
  "title": "USB-PD 3.1 EPR: 140 W to 240 W Charging Explained",
  "metaDescription": "110-165 chars, says what the reader gets",
  "sections": [
    { "h": "Plain heading or question", "paras": ["...", "..."],
      "table": { "headers": ["..."], "rows": [["..."]] } }
  ],
  "faqs": [ { "q": "Real question people search", "a": "2-4 sentence direct answer" } ],
  "sources": [ { "title": "USB Power Delivery Specification Revision 3.1", "url": "https://www.usb.org/...", "publisher": "USB-IF" } ],
  "related": ["other-live-slug-in-the-same-section"],
  "links": [ { "href": "/calculators/battery-charge-time/", "label": "USB-C charge time calculator" } ]
}
```
- `paras` may contain `<a href="/...">` links to real GadgetQuant pages (check `dist/<path>/index.html` exists) and
  `<strong>`. No other HTML. `title` at most 65 characters, no "Ultimate", "Complete Guide" or year stuffing.

## What good looks like
- 700-1,200 words across 4-7 sections, every paragraph specific to THIS page (if a paragraph would fit on another
  term or company with the names swapped, cut it):
  1. What it is, in two plain sentences.
  2. How it works: the rule, formula, spec limit or business model, with current figures.
  3. At least one worked example with real numbers, step by step (a table is ideal). Do the arithmetic yourself
     and check it twice. Glossary: e.g. 20 V x 5 A = 100 W vs. 48 V x 5 A = 240 W. Companies: e.g. R&D per $100 of
     revenue from the latest 10-K in `src/data/hardware_companies.json`.
  4. Who it matters for and when it bites (buying decisions, compatibility traps, risk).
  5. Common mistakes or misconceptions.
  6. What to do next, linking our calculator, tracker or guide.
- 4-6 FAQs that differ from the headings, each answered in the first sentence.
- 2-5 sources, primary first: standards bodies (USB-IF, PCI-SIG, VESA, JEDEC, Wi-Fi Alliance, Intel ATX spec),
  government (CISA, NIST NVD, CPSC, FAA/PHMSA, FCC, EIA), SEC EDGAR filings, the manufacturer's own spec page or
  10-K. Only cite a URL you actually opened and that says what you claim.
- Companies: numbers come from `src/data/hardware_companies.json` (latest 10-K) or the 10-K itself on sec.gov;
  say which fiscal year. No stock tips, price targets or "buy/sell".

## Facts and style
- Every figure must match `src/data/facts.ts` where it covers it; if you need a figure that is not there, take it
  from the primary source and cite it; if you cannot verify it, leave it out. Never write a figure from memory.
- Plain American English, short sentences, no em dashes, no hype (game-changer, insane, unlock, supercharge,
  revolutionary), no brand puffery, no personalized advice.
- "updated" is today's date; the page shows it as "Last reviewed".

## Before you finish
Run `npm run build && python3 pipeline/evergreen/check_deep.py <section>/<slug>` and fix everything it reports.
Report back: page, word count, sources used, anything you could not verify.
