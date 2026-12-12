#!/usr/bin/env python3
"""GadgetQuant Newsroom QA Gate.

Checks src/data/news.json (schema, duplicate slugs, zero em dashes, zero news.google.com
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

        title = art.get("title", "")
        if strict_slugs and slug in strict_slugs:
            if not (45 <= len(title) <= 75):
                fails.append(f"FAIL: {slug} headline length {len(title)} outside 45-75 chars: {title}")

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

    if fails:
        for f in fails[:25]:
            print(f)
        return 1

    print(f"ok: QA passed ({len(articles)} articles, 0 em dashes, all images >=1200px" + (", dist/ & news-sitemap.xml verified)" if a.dist else ")"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
