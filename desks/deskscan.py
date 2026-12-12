#!/usr/bin/env python3
"""GadgetQuant.com desk scanner (modelled on MLQ.ai and GrowthEngineer's deskscan.py).

Free sources only: outlet RSS/Atom feeds + Google News search RSS. No API keys, no AI.
Config and rotation: desks/desks.json. Runbook: desks/SLOT.md.

Every run executes:
  1. GENERAL SWEEP (sweep feeds + queries, window = since last slot, default 6h)
  2. DEEP DESK CHECK for the active slot group (A/B/C/FULL, min 12h window per desk)
Every item is tagged [no] / [maybe] / [yes] against src/data/news.json (rare-token overlap).

Usage:
  python3 desks/deskscan.py [--slot auto|FULL|A|B|C] [--desks silicon,security] [--hours N] [--out DIR] [--no-state]
"""
from __future__ import annotations

import argparse
import datetime as dt
import gzip
import html
import json
import os
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "desks" / "desks.json").read_text(encoding="utf-8"))
STATE = Path.home() / ".gq-desk" / "desks"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/130 Safari/537.36"
NOW = dt.datetime.now(dt.timezone.utc)

STOP = set(
    "the a an of to in on for and or with at by from as is are was were be its it this that after over new says say "
    "will has have had not but into about more than how why what who just first million billion year years "
    "company companies users customers launches launch announces update tech report".split()
)

SKIP_URL = re.compile(r"finance\.yahoo\.com/quote/|/careers?/|/jobs?/|/webinars?/|/events?/", re.I)
SKIP_TITLE = re.compile(
    r"\b(raises|raised|secures|lands|closes)\b.{0,40}\$?\d|\bseries [a-h]\b|\bseed (round|funding)|\bpre-seed\b|"
    r"funding round|venture capital fund|\bVC fund|best deals?|black friday deal|cyber monday|coupon|promo code|"
    r"% off\b|\$\d[\d.,]* (off|discount)|\bsave \$|\bdiscount\b|gift guide|deal of the day|webinar|wordle|"
    r"crossword|careers at|is hiring|job opening|sponsored|price target|stock prediction",
    re.I,
)
GN_LOCK = threading.Semaphore(4)


def get(url: str, timeout: int = 20) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": UA,
            "Accept": "application/rss+xml, application/xml, text/xml, */*",
            "Accept-Encoding": "gzip",
        },
    )
    gn = "news.google.com" in url
    for attempt in range(3):
        try:
            if gn:
                with GN_LOCK:
                    with urllib.request.urlopen(req, timeout=timeout) as r:
                        raw = r.read()
                        enc = (r.headers.get("Content-Encoding") or "").lower()
            else:
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    raw = r.read()
                    enc = (r.headers.get("Content-Encoding") or "").lower()
            if raw[:2] == b"\x1f\x8b":
                raw = gzip.decompress(raw)
            elif enc == "deflate":
                raw = zlib.decompress(raw)
            return raw.decode("utf-8", "replace")
        except Exception as e:
            retry = isinstance(e, urllib.error.URLError) and (getattr(e, "code", None) in (429, 503) or not hasattr(e, "code"))
            if attempt == 2 or not retry:
                raise
            time.sleep(2 * (attempt + 1))
    raise RuntimeError("unreachable")


def tag(s: str, t: str) -> str:
    m = re.search(rf"<{t}[^>]*>(.*?)</{t}>", s, re.S)
    if not m:
        return ""
    v = m.group(1).strip()
    v = re.sub(r"^<!\[CDATA\[(.*)\]\]>$", r"\1", v, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", " ", v)).strip()


def parse_date(s: str):
    if not s:
        return None
    try:
        d = parsedate_to_datetime(s)
    except Exception:
        try:
            d = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
        except Exception:
            return None
    return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)


def parse_feed(xml: str):
    out = []
    items = re.findall(r"<item[\s>](.*?)</item>", xml, re.S)
    if items:
        for it in items:
            link = tag(it, "link")
            if not link:
                gm = re.search(r"<guid[^>]*>(.*?)</guid>", it, re.S)
                link = gm.group(1).strip() if gm else ""
            out.append(
                {
                    "title": re.sub(r"\s+", " ", tag(it, "title")),
                    "url": link.strip(),
                    "published": tag(it, "pubDate") or tag(it, "dc:date"),
                    "source": tag(it, "source"),
                    "summary": re.sub(r"\s+", " ", tag(it, "description"))[:260],
                }
            )
    else:
        for it in re.findall(r"<entry[\s>](.*?)</entry>", xml, re.S):
            m = re.search(r'<link[^>]*href="([^"]+)"', it)
            out.append(
                {
                    "title": re.sub(r"\s+", " ", tag(it, "title")),
                    "url": m.group(1) if m else "",
                    "published": tag(it, "updated") or tag(it, "published"),
                    "source": "",
                    "summary": re.sub(r"\s+", " ", tag(it, "summary"))[:260],
                }
            )
    return out


def gn_url(q: str, hours: float) -> str:
    when = f"when:{max(1, round(hours / 24))}d" if hours > 30 else f"when:{max(1, int(hours))}h"
    return "https://news.google.com/rss/search?" + urllib.parse.urlencode(
        {"q": f"{q} {when}", "hl": "en-US", "gl": "US", "ceid": "US:en"}
    )


def keys(t: str) -> set[str]:
    t = re.sub(r"\s+-\s+[^-]+$", "", t)
    return {w for w in re.findall(r"[a-z0-9$][a-z0-9$.'-]+", t.lower()) if w not in STOP and len(w) > 2}


def load_ours():
    rows = []
    news_path = ROOT / "src" / "data" / "news.json"
    if news_path.exists():
        try:
            articles = json.loads(news_path.read_text(encoding="utf-8"))
        except Exception:
            articles = []
        for d in articles:
            slug = d.get("slug", "")
            text = " ".join([d.get("title", ""), slug.replace("-", " "), d.get("excerpt", "")])
            rows.append((keys(text), slug, (d.get("publishedAt") or "")[:10]))
    df = Counter(w for r in rows for w in r[0])
    return rows, df


def mark(items, rows, df):
    for x in items:
        kx = {w for w in keys(x["title"]) if df[w] <= 8}
        best, ov = None, 0
        for r in rows:
            n = len(r[0] & kx)
            if n > ov:
                best, ov = r, n
        x["covered"] = "yes" if ov >= 3 else ("maybe" if ov == 2 else "no")
        x["our_match"] = f"{best[1]} ({best[2]})" if best and ov >= 2 else ""


def last_run(desk: str):
    p = STATE / f"{desk}.last"
    return float(p.read_text().strip()) if p.exists() else None


def resolve_slot(slot_arg: str) -> str:
    if slot_arg != "auto":
        return slot_arg.upper()
    cet_hour = (NOW + dt.timedelta(hours=1)).hour
    slots = sorted((int(k), v["group"]) for k, v in CFG["slots"].items())
    chosen = slots[-1][1]
    for h, grp in slots:
        if cet_hour >= h:
            chosen = grp
    return chosen


def fetch_source(label: str, url: str, hours: float):
    try:
        xml = get(url)
        raw_items = parse_feed(xml)
    except Exception as e:
        return label, [], f"ERR:{str(e)[:45]}"
    kept = []
    for it in raw_items[:50]:
        if not it["title"] or SKIP_URL.search(it["url"]) or SKIP_TITLE.search(it["title"]):
            continue
        ts = parse_date(it["published"])
        if ts and (NOW - ts).total_seconds() / 3600 > hours:
            continue
        it["feed"] = label
        it["age_h"] = round((NOW - ts).total_seconds() / 3600, 1) if ts else None
        kept.append(it)
    return label, kept, f"ok {len(kept)}" if kept else "empty"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slot", default="auto", help="auto|FULL|A|B|C")
    ap.add_argument("--desks", default="", help="comma-separated desk names override")
    ap.add_argument("--hours", type=float, default=0, help="override window hours")
    ap.add_argument("--out", default=str(Path(os.environ.get("TMPDIR", "/tmp")) / "gq-desk"))
    ap.add_argument("--no-state", action="store_true")
    a = ap.parse_args()

    out_dir = Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    STATE.mkdir(parents=True, exist_ok=True)

    slot = resolve_slot(a.slot)
    if a.desks:
        active_desks = [d.strip() for d in a.desks.split(",") if d.strip() in CFG["desks"]]
    elif slot == "FULL":
        active_desks = list(CFG["desks"].keys())
    else:
        active_desks = CFG["groups"][slot]["desks"]

    sweep_last = last_run("sweep")
    sweep_h = a.hours if a.hours > 0 else (min(24.0, max(4.0, (time.time() - sweep_last) / 3600)) if sweep_last else 8.0)

    tasks = []
    for name, url in CFG["sweep"]["feeds"].items():
        tasks.append(("sweep", name, url, sweep_h))
    for i, q in enumerate(CFG["sweep"]["queries"], 1):
        tasks.append(("sweep", f"Sweep Q{i}", gn_url(q, sweep_h), sweep_h))

    for dname in active_desks:
        dcfg = CFG["desks"][dname]
        dlast = last_run(dname)
        dh = a.hours if a.hours > 0 else (min(48.0, max(12.0, (time.time() - dlast) / 3600)) if dlast else 24.0)
        for fname, furl in dcfg.get("feeds", {}).items():
            tasks.append((dname, fname, furl, dh))
        for i, q in enumerate(dcfg.get("queries", []), 1):
            tasks.append((dname, f"{dname} Q{i}", gn_url(q, dh), dh))

    t0 = time.time()
    results = {}
    health = {}
    with ThreadPoolExecutor(12) as ex:
        futs = [(bucket, ex.submit(fetch_source, label, url, hrs)) for bucket, label, url, hrs in tasks]
        for bucket, fut in futs:
            label, items, status = fut.result()
            health[f"{bucket}:{label}"] = status
            results.setdefault(bucket, []).extend(items)

    rows, df = load_ours()
    digest_lines = [
        f"# GadgetQuant Desk Digest ({NOW.strftime('%Y-%m-%d %H:%M UTC')} | slot={slot} | desks={','.join(active_desks)})",
        "",
    ]

    scan_out = {"generated": NOW.isoformat(), "slot": slot, "desks": active_desks, "buckets": {}, "health": health}

    for bucket in ["sweep"] + active_desks:
        raw = results.get(bucket, [])
        seen = set()
        dedup = []
        for it in raw:
            norm = re.sub(r"[^a-z0-9]+", "", it["title"].lower())[:60]
            if norm in seen:
                continue
            seen.add(norm)
            dedup.append(it)
        mark(dedup, rows, df)
        dedup.sort(key=lambda x: ({"no": 0, "maybe": 1, "yes": 2}[x["covered"]], x["age_h"] if x["age_h"] is not None else 999))
        scan_out["buckets"][bucket] = dedup

        digest_lines.append(f"## {bucket.upper()} ({len(dedup)} items)")
        for it in dedup[:35]:
            age = f"{it['age_h']}h" if it["age_h"] is not None else "?"
            match = f"  -> {it['our_match']}" if it["our_match"] else ""
            digest_lines.append(f"- [{it['covered']:5}] ({age:>5}) [{it['feed']}] {it['title']}{match}\n  {it['url']}")
        digest_lines.append("")

    (out_dir / "desk_scan.json").write_text(json.dumps(scan_out, indent=1, ensure_ascii=False), encoding="utf-8")
    (out_dir / "desk_digest.md").write_text("\n".join(digest_lines), encoding="utf-8")

    if not a.no_state:
        now_ep = str(time.time())
        (STATE / "sweep.last").write_text(now_ep)
        for dname in active_desks:
            (STATE / f"{dname}.last").write_text(now_ep)
        with (STATE / "slots.log").open("a", encoding="utf-8") as f:
            f.write(f"{NOW.isoformat()} slot={slot} desks={','.join(active_desks)} items={sum(len(v) for v in scan_out['buckets'].values())}\n")

    ok = [k for k, v in health.items() if v.startswith("ok")]
    bad = [f"{k} ({v})" for k, v in health.items() if v.startswith("ERR")]
    empty = [k for k, v in health.items() if v == "empty"]
    total_items = sum(len(v) for v in scan_out["buckets"].values())
    print(f"== deskscan slot={slot} desks={','.join(active_desks)}: {total_items} dedup items in {time.time()-t0:.1f}s -> {out_dir / 'desk_digest.md'}")
    print(f"== health: {len(ok)} ok, {len(empty)} empty, {len(bad)} err" + (f" | {'; '.join(bad[:6])}" if bad else ""))


if __name__ == "__main__":
    main()
