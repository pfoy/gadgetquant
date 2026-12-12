#!/usr/bin/env python3
"""GadgetQuant.com hits desk scanner (modelled on MLQ.ai and GrowthEngineer's hitscan.py).

Free feeds, no keys, no AI. Reads consumer tech / silicon / security Discover-machine outlets,
Google News Top/Tech + hardware/security hit packs, and Google Trends US.
Clusters identical stories across sources (xN = velocity), scores MLQ hit traits, and tags
coverage (new / maybe / COVERED) against src/data/news.json (last 60 days).

DEMAND signals only: never cite aggregator rewrites; always trace back to the primary source.
Usage: python3 desks/hitscan.py <OUT_DIR> [--hours 8] [--top 50]
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import gzip
import html
import json
import re
import time
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
from pathlib import Path

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/130 Safari/537.36"
NOW = dt.datetime.now(dt.timezone.utc)
ROOT = Path(__file__).resolve().parent.parent

FEEDS = {
    # Consumer tech, silicon, and device security Discover machines
    "The Verge": "https://www.theverge.com/rss/index.xml",
    "Ars Technica": "https://feeds.arstechnica.com/arstechnica/index",
    "Tom's Hardware": "https://www.tomshardware.com/feeds/all",
    "Wccftech": "https://wccftech.com/feed/",
    "9to5Mac": "https://9to5mac.com/feed/",
    "MacRumors": "https://feeds.macrumors.com/MacRumors-All",
    "9to5Google": "https://9to5google.com/feed/",
    "Android Authority": "https://www.androidauthority.com/feed/",
    "Windows Central": "https://www.windowscentral.com/rss",
    "Engadget": "https://www.engadget.com/rss.xml",
    "Gizmodo": "https://gizmodo.com/rss",
    "TechCrunch": "https://techcrunch.com/feed/",
    "The Register": "https://www.theregister.com/headlines.atom",
    "BleepingComputer": "https://www.bleepingcomputer.com/feed/",
    "CNBC Tech": "https://www.cnbc.com/id/19854910/device/rss/rss.html",
    "Hacker News 250+": "https://hnrss.org/frontpage?points=250",
    # General velocity
    "GN Top US": "https://news.google.com/rss?hl=en-US&gl=US&ceid=US:en",
    "GN Technology": "https://news.google.com/rss/topics/CAAqJggKIiBDQkFTRWdvSUwyMHZNRGRqTVhZU0FtVnVHZ0pWVXlnQVAB?hl=en-US&gl=US&ceid=US:en",
    "Trends US": "https://trends.google.com/trending/rss?geo=US",
    # Hardware, silicon, security, and recall hit packs (last 24h)
    "GN Silicon/GPU": "https://news.google.com/rss/search?q=(NVIDIA+OR+AMD+OR+Intel+OR+Qualcomm+OR+TSMC)+(GPU+OR+CPU+OR+chip+OR+memory+OR+shortage+OR+benchmark)+when:1d&hl=en-US&gl=US&ceid=US:en",
    "GN Flagship Launch": "https://news.google.com/rss/search?q=(Apple+OR+Samsung+OR+Google+OR+Sony+OR+Valve+OR+OpenAI)+(launches+OR+unveils+OR+delays+OR+hardware+OR+iOS+OR+macOS)+when:1d&hl=en-US&gl=US&ceid=US:en",
    "GN Zero-Day/KEV": "https://news.google.com/rss/search?q=(CISA+OR+%22zero-day%22+OR+CVE-2026+OR+%22Patch+Tuesday%22)+(Windows+OR+Apple+OR+Android+OR+Chrome+OR+WhatsApp)+when:1d&hl=en-US&gl=US&ceid=US:en",
    "GN Battery Recall": "https://news.google.com/rss/search?q=(CPSC+OR+recall)+(%22power+bank%22+OR+%22lithium-ion%22+OR+battery+OR+charger+OR+e-bike)+when:3d&hl=en-US&gl=US&ceid=US:en",
    "GN Hardware Price": "https://news.google.com/rss/search?q=(%22price+hike%22+OR+%22price+increase%22+OR+shortage+OR+tariff)+(GPU+OR+RAM+OR+DDR5+OR+SSD+OR+iPhone+OR+laptop+OR+console)+when:2d&hl=en-US&gl=US&ceid=US:en",
}

BIG3 = r"apple|nvidia|amd\b|intel|qualcomm|samsung|microsoft|google|openai|sony|playstation|valve|tesla|meta\b|cisa\b|cpsc\b"
BIG2 = (
    r"tsmc|arm\b|garmin|anker|dell|hp\b|lenovo|asus|logitech|sonos|nintendo|steam|iphone|macbook|ipad|macos|ios\b|"
    r"windows|android|chrome|whatsapp|geforce|rtx|radeon|ryzen|snapdragon|pixel|galaxy|thinkpad|cisco|fortinet|"
    r"broadcom|micron|sk hynix|jony ive|altman|musk|cook|huang"
)
EVERYDAY = (
    r"price|pricing|shortage|memory|ram\b|ddr5|ssd|battery|lithium|power bank|charger|usb-c|wi-fi 7|oled|display|"
    r"gpu|cpu|chip|zero-day|cve-|patch|security|update|firmware|driver|recall|fire|overheat|ban|cutoff|deadline|"
    r"shipments|benchmark|spec|launch|delay|bug|flaw|breach|outage"
)
SURPRISE = (
    r"first|record|lawsuit|sues|sued|ban|bans|banned|warns|warning|alert|deadline|cutoff|ends|ending|shut|cut|cuts|"
    r"hike|soar|surge|jump|plunge|drop|doubles|biggest|never|only|quietly|caught|fined|probe|exposed|leak|"
    r"delay|delays|delayed|recall|recalls|recalled|no longer|retire|kills|admits|reveals|bug|flaw|defect|emergency|"
    r"launch|launches|unveils|releases"
)
NUM = r"(\$\s?\d[\d,.]*\s?(billion|million|trillion|bn|m|k)?|\d[\d,.]*\s?(%|percent|x\b|times|years|days|weeks|months|units|flaws|cves|gb|tb|wh|w\b|mah|hz|nm)|one-eighth|one-third|cve-\d{4}-\d+)"
JUNK = (
    r"price cut on (its|the|this)|new low price|low price of|heavily discounted|discounted on amazon|"
    r"record-low price|set includes|stock is up|maintains .* at|outperform|underperform|shares (rise|fall|jump)|"
    r"price target|price prediction|cathie wood|could .* stock|buy (now|before)|dividend|promo code|bonus code|"
    r"\$\d[\d.,]* (off|discount)|\bsave \$|\bdiscount\b|\bdeals?\b|gift guide|at woot|my top picks|"
    r"cyber monday|black friday|deal of the day|best .* deals|\bdeal:|% off|coupon|sale\b|"
    r"review:|hands-on|how to watch|wordle|connections|horoscope|podcast|newsletter|quiz|giveaway|sponsored|"
    r"\b(raises|raised|secures)\b.{0,30}\$\d|\bseries [a-h]\b|funding round"
)


def get(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(req, timeout=15) as r:
        raw, enc = r.read(), (r.headers.get("Content-Encoding") or "").lower()
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    elif enc == "deflate":
        raw = zlib.decompress(raw)
    return raw.decode("utf-8", "ignore")


def strip(s: str) -> str:
    return html.unescape(re.sub(r"<!\[CDATA\[|\]\]>|<[^>]+>", "", s or "")).strip()


def when(s: str):
    s = (s or "").strip()
    for f in (lambda x: parsedate_to_datetime(x), lambda x: dt.datetime.fromisoformat(x.replace("Z", "+00:00"))):
        try:
            t = f(s)
            return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)
        except Exception:
            pass
    return None


def feed(name: str, url: str, hours: float):
    xml, err = None, "error"
    for attempt in range(3):
        try:
            if "news.google.com" in url:
                time.sleep(1.2 * attempt + 0.3 * (hash(name) % 5))
            xml = get(url)
            break
        except Exception as e:
            err = f"error:{str(e)[:50]}"
            if "429" not in err:
                break
    if xml is None:
        return name, [], err
    out = []
    for blk in re.findall(r"<item\b.*?</item>|<entry\b.*?</entry>", xml, re.S)[:60]:
        t = re.search(r"<title[^>]*>(.*?)</title>", blk, re.S)
        l = re.search(r'<link[^>]*?href="([^"]+)"|<link[^>]*>(.*?)</link>', blk, re.S)
        d = re.search(
            r"<pubDate>(.*?)</pubDate>|<updated>(.*?)</updated>|<published>(.*?)</published>|<dc:date>(.*?)</dc:date>",
            blk,
            re.S,
        )
        traffic = re.search(r"<ht:approx_traffic>(.*?)</ht:approx_traffic>", blk)
        title = re.sub(r"\s+", " ", strip(t.group(1) if t else ""))
        if name.startswith("GN "):
            title = re.sub(r" - [^-]+$", "", title)
        ts = when(strip(next((g for g in (d.groups() if d else []) if g), "")))
        if not title or (ts and (NOW - ts).total_seconds() / 3600 > hours):
            continue
        if re.search(JUNK, title, re.I):
            continue
        out.append(
            dict(
                src=name,
                title=title,
                url=strip((l.group(1) or l.group(2)) if l else ""),
                age_h=round((NOW - ts).total_seconds() / 3600, 1) if ts else None,
                traffic=strip(traffic.group(1)) if traffic else None,
            )
        )
    return name, out, f"ok {len(out)}" if out else "empty"


STOP = set(
    "the a an and or of to in on for with at by from as is are was were be its it this that after over new says said "
    "us how what why your you will can could would has have just now get gets more than about into out up".split()
)


def toks(s: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP and len(w) > 2}


def score(title: str):
    t = title.lower()
    s = 0.0
    why = []
    if re.search(BIG3, t):
        s += 3.0
        why.append("big3")
    elif re.search(BIG2, t):
        s += 2.0
        why.append("big")
    if re.search(EVERYDAY, t):
        s += 1.5
        why.append("everyday")
    if re.search(NUM, t, re.I):
        s += 1.5
        why.append("number")
    if re.search(r"\b(" + SURPRISE + r")", t):
        s += 1.5
        why.append("surprise")
    return s, why


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("W", help="output directory")
    ap.add_argument("--hours", type=float, default=8)
    ap.add_argument("--top", type=int, default=50)
    a = ap.parse_args()

    W = Path(a.W)
    W.mkdir(parents=True, exist_ok=True)
    t0 = time.time()

    with ThreadPoolExecutor(12) as ex:
        res = list(ex.map(lambda kv: feed(kv[0], kv[1], a.hours), FEEDS.items()))
    items = [i for _, its, _ in res for i in its]
    health = {n: h for n, _, h in res}

    clusters = []
    for it in items:
        tk = toks(it["title"])
        placed = False
        for c in clusters:
            if len(tk & c["tok"]) >= max(3, int(0.5 * min(len(tk), len(c["tok"])))):
                c["items"].append(it)
                c["tok"] |= tk
                placed = True
                break
        if not placed:
            clusters.append(dict(tok=set(tk), items=[it]))

    covered = []
    news_path = ROOT / "src" / "data" / "news.json"
    cut = (NOW - dt.timedelta(days=60)).date().isoformat()
    if news_path.exists():
        try:
            articles = json.loads(news_path.read_text(encoding="utf-8"))
        except Exception:
            articles = []
        for d in articles:
            if (d.get("publishedAt") or "")[:10] < cut:
                continue
            slug = d.get("slug", "")
            covered.append((slug, toks(" ".join([d.get("title", ""), d.get("excerpt", ""), slug.replace("-", " ")]))))

    df = collections.Counter(w for _, ct in covered for w in ct)

    rows = []
    for c in clusters:
        best = max(c["items"], key=lambda i: score(i["title"])[0])
        s, why = score(best["title"])
        srcs = sorted({i["src"] for i in c["items"]})
        s += min(len(srcs) - 1, 4) * 1.0
        if any(i.get("traffic") for i in c["items"]):
            s += 1.0
            why.append("trends")
        tk = toks(best["title"])
        wt = lambda ws: sum(1 / (1 + df[w]) ** 0.5 for w in ws)
        m = max(((wt(tk & ct) / max(wt(tk), 1e-9), sl) for sl, ct in covered if tk & ct), default=(0.0, ""))
        cov = "COVERED" if m[0] >= 0.55 else "maybe" if m[0] >= 0.35 else "new"
        rows.append(
            dict(
                score=round(s, 1),
                why=why,
                n_src=len(srcs),
                srcs=srcs,
                title=best["title"],
                url=best["url"],
                age_h=best["age_h"],
                cov=cov,
                match=m[1] if m[0] >= 0.35 else "",
                also=[i["title"] for i in c["items"] if i is not best][:3],
            )
        )

    rows.sort(key=lambda r: (r["cov"] == "COVERED", -r["score"]))
    out = dict(
        generated=NOW.isoformat(),
        hours=a.hours,
        n_items=len(items),
        clusters=rows,
        health=health,
        runtime_s=round(time.time() - t0, 1),
    )
    (W / "hits_scan.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")

    print(f"== hits: {len(items)} items -> {len(rows)} stories (top {a.top}, uncovered first)")
    for r in rows[: a.top]:
        match = f"  -> {r['match'][:50]}" if r["match"] else ""
        print(f"  {r['score']:4} [{r['cov']:7}] x{r['n_src']} {','.join(r['why'])[:28]:28} | {r['title'][:110]}{match}")
    ok = [n for n, h in health.items() if h.startswith("ok")]
    bad = [f"{n} ({h})" for n, h in health.items() if not h.startswith("ok")]
    print(f"== health: {len(ok)} ok, {len(bad)} empty/error, {out['runtime_s']}s" + (f" | {'; '.join(bad[:8])}" if bad else ""))


if __name__ == "__main__":
    main()
