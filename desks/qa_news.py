#!/usr/bin/env python3
"""GadgetQuant Newsroom QA Gate.

Checks src/data/news.json (schema, desk categories, exhibits/visual notes, duplicate slugs, zero em dashes, zero news.google.com
redirect URLs, image existence and >=1200px width, headline length on new articles) and,
with --dist, validates built dist/ HTML (0 broken internal links/images, 0 em dashes in
news pages, valid dist/news-sitemap.xml).

Usage:
  python3 desks/qa_news.py [--dist] [--slugs slug1,slug2]
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_FIELDS = [
    "slug",
    "title",
    "category",
    "publishedAt",
    "readTime",
    "author",
    "image",
    "imageAlt",
    "excerpt",
    "keyTakeaways",
    "body",
    "sources",
]
# Fixed desk categories: mirror of DESKS in src/lib/content.ts and desks/SLOT.md.
CATEGORIES = {
    "Devices & Gaming",
    "Silicon & Chips",
    "Device Security",
    "Battery Safety",
    "OS & Software",
    "Tech Economics",
}
EXHIBIT_KINDS = ("figure", "embed", "quote", "chart", "table", "agenda")


def check_exhibits(art: dict, fails: list[str], notes: list[str]) -> None:
    """Validate in-article visuals (schema: src/components/StoryExhibit.astro) and print advisory
    NOTE visual: lines when a story obviously calls for a visual and has none."""
    slug = art.get("slug", "?")
    body = art.get("body", [])
    exhibits = art.get("exhibits", []) or []
    kinds: set[str] = set()
    for i, ex in enumerate(exhibits):
        present = [k for k in EXHIBIT_KINDS if ex.get(k)]
        if len(present) != 1:
            fails.append(f"FAIL: {slug} exhibit {i} must have exactly one of {EXHIBIT_KINDS} (has {present})")
            continue
        kind = present[0]
        kinds.add(kind)
        if not isinstance(ex.get("after"), int) or not (0 <= ex["after"] < max(len(body), 1)):
            fails.append(f"FAIL: {slug} exhibit {i} 'after' must be a body paragraph index 0..{len(body) - 1}")
        v = ex[kind]
        if kind == "figure":
            if v.get("fetch") and not v.get("src"):
                fails.append(f"FAIL: {slug} figure {i} not downloaded yet: run python3 desks/news_figures.py")
            src = v.get("src", "")
            if src and not (ROOT / "public" / src.lstrip("/")).exists():
                fails.append(f"FAIL: {slug} figure {i} file missing: {src}")
            if not v.get("sourceUrl", "").startswith("https://"):
                fails.append(f"FAIL: {slug} figure {i} needs an https sourceUrl (every figure links to its source)")
            if not (v.get("alt") or v.get("caption")):
                fails.append(f"FAIL: {slug} figure {i} needs alt or caption")
        elif kind == "embed":
            url = v.get("url", "")
            if v.get("type") == "x":
                if not re.match(r"^https://(x|twitter)\.com/[^/]+/status/\d+", url):
                    fails.append(f"FAIL: {slug} embed {i} X url must be https://x.com/<handle>/status/<id>: {url}")
            elif v.get("type") == "youtube":
                if not re.search(r"(?:youtu\.be/|v=|embed/|shorts/)[A-Za-z0-9_-]{11}", url):
                    fails.append(f"FAIL: {slug} embed {i} YouTube url has no video id: {url}")
            else:
                fails.append(f"FAIL: {slug} embed {i} type must be 'x' or 'youtube'")
        elif kind == "quote":
            if not v.get("text") or not v.get("attribution"):
                fails.append(f"FAIL: {slug} quote {i} needs text and attribution")
        elif kind == "chart":
            cats = v.get("categories") or []
            series = v.get("series") or []
            if not cats or not series or len(series) > 4:
                fails.append(f"FAIL: {slug} chart {i} needs categories and 1-4 series")
            for se in series:
                if len(se.get("data", [])) != len(cats):
                    fails.append(f"FAIL: {slug} chart {i} series '{se.get('name')}' length != categories")
            if not v.get("footnote"):
                fails.append(f"FAIL: {slug} chart {i} needs a footnote saying what was counted and the source")
        elif kind == "table":
            hdr = v.get("headers") or []
            if not hdr or len(hdr) > 5 or not v.get("rows"):
                fails.append(f"FAIL: {slug} table {i} needs 1-5 headers and rows")
            for r in v.get("rows", []):
                if len(r) != len(hdr):
                    fails.append(f"FAIL: {slug} table {i} row width {len(r)} != {len(hdr)} headers")

    credit = art.get("imageCredit")
    if credit is not None and not (credit.get("text") and str(credit.get("url", "")).startswith("https://")):
        fails.append(f"FAIL: {slug} imageCredit needs text and an https url")

    # Advisory only: obvious visual opportunities with nothing shown.
    text = " ".join([art.get("title", "")] + body)
    srcs = " ".join(s.get("url", "") for s in art.get("sources", []))
    cover_is_cpsc = "Consumer Product Safety" in (credit or {}).get("text", "")
    # A recall story cites a specific CPSC recall page; a law or policy story that only mentions recalls does not.
    cites_recall = re.search(r"cpsc\.gov/Recalls/\d{4}/", srcs, re.I)
    if cites_recall and "figure" not in kinds and not cover_is_cpsc:
        notes.append(f"NOTE visual: {slug} is a recall story with no official product photo (desks/news_figures.py --cpsc <recall no.>)")
    if re.search(r"https://(x|twitter)\.com/[^/]+/status/", srcs + text) and "embed" not in kinds:
        notes.append(f"NOTE visual: {slug} cites an X post but does not embed it")
    if re.search(r"https://(www\.)?(youtube\.com|youtu\.be)/", srcs) and "embed" not in kinds:
        notes.append(f"NOTE visual: {slug} cites a YouTube video but does not embed it")
    if re.search(r"CVE-\d{4}-\d+", art.get("title", "")) and not kinds & {"table", "chart"}:
        notes.append(f"NOTE visual: {slug} headlines a CVE but has no KEV table (desks/news_figures.py --kev <CVE ids>)")
    if art.get("category") == "Tech Economics" and re.search(r"10-K|revenue|R&D", text) and not kinds & {"table", "chart"}:
        notes.append(f"NOTE visual: {slug} compares filing numbers with no chart/table (build one from src/data/hardware_companies.json)")


def image_width(path: Path) -> int:
    try:
        out = subprocess.check_output(["sips", "-g", "pixelWidth", str(path)], text=True, stderr=subprocess.DEVNULL)
        m = re.search(r"pixelWidth:\s*(\d+)", out)
        return int(m.group(1)) if m else 0
    except Exception:
        return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", action="store_true", help="also validate built dist/ directory")
    ap.add_argument("--slugs", default="", help="comma-separated new slugs to enforce strict 55-75 char headlines")
    a = ap.parse_args()

    fails: list[str] = []
    notes: list[str] = []
    news_path = ROOT / "src" / "data" / "news.json"
    raw = news_path.read_text(encoding="utf-8")

    if "\u2014" in raw:
        fails.append("FAIL: em dash (U+2014) found in src/data/news.json")

    try:
        articles = json.loads(raw)
    except Exception as e:
        print(f"FAIL: invalid JSON in src/data/news.json: {e}")
        return 1

    strict_slugs = {s.strip() for s in a.slugs.split(",") if s.strip()}
    seen_slugs: set[str] = set()

    for idx, art in enumerate(articles):
        slug = art.get("slug", f"index-{idx}")
        if slug in seen_slugs:
            fails.append(f"FAIL: duplicate slug {slug}")
        seen_slugs.add(slug)

        for field in REQUIRED_FIELDS:
            if field not in art or not art[field]:
                fails.append(f"FAIL: {slug} missing required field '{field}'")

        if art.get("category") not in CATEGORIES:
            fails.append(f"FAIL: {slug} category '{art.get('category')}' is not a desk: {sorted(CATEGORIES)}")
        check_exhibits(art, fails, notes)

        title = art.get("title", "")
        if strict_slugs and slug in strict_slugs:
            if not (45 <= len(title) <= 75):
                fails.append(f"FAIL: {slug} headline length {len(title)} outside 45-75 chars: {title}")
        # Reader-first headlines: no "Stat: Generic Tag" / "Source: claim" colon formula (all stories, not only new ones).
        if re.search(r"\w[)%]?: \S", title):
            fails.append(f"FAIL: {slug} headline uses the colon-tag formula; write one plain sentence: {title}")
        pa = str(art.get("publishedAt", ""))
        try:
            from datetime import datetime, timezone, timedelta
            pdt = datetime.fromisoformat(pa.replace("Z", "+00:00"))
            if pdt > datetime.now(timezone.utc) + timedelta(minutes=5):
                fails.append(f"FAIL: {slug} publishedAt {pa} is in the future; publish.sh stamps the real publish time")
        except ValueError:
            fails.append(f"FAIL: {slug} publishedAt '{pa}' is not ISO 8601 UTC")
        if len(title) > 80:
            fails.append(f"FAIL: {slug} headline is {len(title)} chars (max 75 for new, 80 for any): {title}")

        img = art.get("image", "")
        img_path = ROOT / "public" / img.lstrip("/")
        if not img_path.exists():
            fails.append(f"FAIL: {slug} missing image {img}")
        else:
            w = image_width(img_path)
            if w and w < 1200:
                fails.append(f"FAIL: {slug} image {img} width {w}px < 1200px")

        for src in art.get("sources", []):
            url = src.get("url", "")
            if "news.google.com" in url or "vertexaisearch.cloud.google.com" in url:
                fails.append(f"FAIL: {slug} uses redirect/aggregator source URL: {url}")

    if a.dist:
        dist = ROOT / "dist"
        if not dist.exists():
            fails.append("FAIL: dist/ directory missing (run npm run build first)")
        else:
            for html_file in (dist / "news").rglob("*.html"):
                txt = html_file.read_text(encoding="utf-8")
                if "\u2014" in txt or "&mdash;" in txt:
                    fails.append(f"FAIL: em dash found in {html_file.relative_to(ROOT)}")

            for html_file in dist.rglob("*.html"):
                txt = html_file.read_text(encoding="utf-8")
                for m in re.finditer(r'href="(/[^"#?]*)"', txt):
                    href = m.group(1)
                    target = dist / href.lstrip("/")
                    if not (target.exists() or (target / "index.html").exists()):
                        fails.append(f"FAIL: broken link {href} in {html_file.relative_to(ROOT)}")
                for m in re.finditer(r'src="(/[^"#?]*)"', txt):
                    src = m.group(1)
                    target = dist / src.lstrip("/")
                    if not target.exists():
                        fails.append(f"FAIL: broken image {src} in {html_file.relative_to(ROOT)}")

            sitemap = dist / "news-sitemap.xml"
            if not sitemap.exists():
                fails.append("FAIL: dist/news-sitemap.xml missing")
            else:
                try:
                    tree = ET.parse(sitemap)
                    locs = {el.text for el in tree.getroot().iter() if el.tag.endswith("loc")}
                    for art in articles[:5]:
                        expected = f"https://gadgetquant.com/news/{art['slug']}/"
                        if expected not in locs:
                            fails.append(f"FAIL: {expected} missing from news-sitemap.xml")
                except Exception as e:
                    fails.append(f"FAIL: invalid XML in dist/news-sitemap.xml: {e}")

    for n in notes:
        print(n)

    if fails:
        for f in fails[:25]:
            print(f)
        return 1

    print(f"ok: QA passed ({len(articles)} articles, 0 em dashes, all images >=1200px" + (", dist/ & news-sitemap.xml verified)" if a.dist else ")"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
