#!/usr/bin/env python3
"""
Pre-deploy quality and accuracy gate for GadgetQuant.
Checks built dist/ HTML and src/data/facts.ts for:
  1. Rendered NaN / undefined leaks
  2. Em dashes (\u2014 or &mdash;)
  3. Broken internal links
  4. Evergreen pages under the minimum word-count threshold (--min-words, default 500)
  5. Primary-source URL and verification date presence in src/data/facts.ts
"""
import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
FACTS_TS = os.path.join(ROOT, "src", "data", "facts.ts")

# Utility / legal / dynamic-news paths exempt from evergreen word-count floor
EXEMPT_PREFIXES = (
    "/news/",
    "/404.html",
    "/about/",
    "/contact/",
    "/editorial-policy/",
    "/methodology/",
    "/privacy/",
    "/terms/",
    "/search/",
)
EXEMPT_EXACT = {"/", "/calculators/", "/companies/", "/guides/", "/glossary/"}


def extract_main_text(html: str) -> str:
    m = re.search(r"<main[^>]*>(.*?)</main>", html, re.S | re.I)
    body = m.group(1) if m else html
    body = re.sub(r"<script[^>]*>.*?</script>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<style[^>]*>.*?</style>", " ", body, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", body)
    text = re.sub(r"&\w+;", " ", text)
    return text


def check_facts_module():
    errors = []
    if not os.path.isfile(FACTS_TS):
        return ["Missing src/data/facts.ts primary-source facts module"]
    content = open(FACTS_TS, encoding="utf-8").read()
    urls = re.findall(r"sourceUrl:\s*'([^']+)'", content)
    dates = re.findall(r"verifiedDate:\s*'(\d{4}-\d{2}-\d{2})'", content)
    if len(urls) < 5:
        errors.append(f"src/data/facts.ts has only {len(urls)} sourceUrl entries (expected >= 5)")
    if len(dates) != len(urls):
        errors.append(f"src/data/facts.ts mismatch: {len(urls)} sourceUrl vs {len(dates)} verifiedDate")
    for u in urls:
        if not u.startswith("https://"):
            errors.append(f"Invalid non-HTTPS sourceUrl in facts.ts: {u}")
    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-words", type=int, default=500, help="Minimum <main> words for evergreen pages")
    parser.add_argument("--strict-words", action="store_true", help="Exit non-zero if any evergreen page is under --min-words")
    args = parser.parse_args()

    if not os.path.isdir(DIST):
        print("ERROR: dist/ not found. Run `npm run build` first.")
        sys.exit(1)

    fact_errors = check_facts_module()
    em_hits = []
    nan_hits = []
    broken_links = []
    thin_evergreen = []
    total_pages = 0

    for root, _, files in os.walk(DIST):
        for f in files:
            if not f.endswith(".html"):
                continue
            total_pages += 1
            path = os.path.join(root, f)
            rel = "/" + os.path.relpath(path, DIST).replace("index.html", "")
            html = open(path, encoding="utf-8", errors="replace").read()
            main_text = extract_main_text(html)

            if "\u2014" in html or "&mdash;" in html:
                em_hits.append(rel)

            if re.search(r"\b(NaN|undefined)\b", main_text):
                nan_hits.append(rel)

            for href in re.findall(r'href="(/[^"#?]*)"', html):
                target = os.path.join(DIST, href.lstrip("/"))
                exists = (
                    os.path.isfile(os.path.join(target, "index.html"))
                    if href.endswith("/")
                    else (os.path.isfile(target) or os.path.isfile(os.path.join(target, "index.html")))
                )
                if not exists:
                    broken_links.append((rel, href))

            words = [w for w in re.split(r"\s+", main_text.strip()) if w]
            wcount = len(words)
            is_exempt = rel in EXEMPT_EXACT or any(rel.startswith(p) for p in EXEMPT_PREFIXES)
            if not is_exempt and wcount < args.min_words:
                thin_evergreen.append((wcount, rel))

    thin_evergreen.sort()

    print(f"GadgetQuant Pre-Deploy Check ({total_pages} HTML pages)")
    print(f"  facts.ts errors      : {len(fact_errors)}")
    print(f"  Em-dash hits         : {len(em_hits)}")
    print(f"  NaN/undefined hits   : {len(nan_hits)}")
    print(f"  Broken internal links: {len(broken_links)}")
    print(f"  Thin evergreen (<{args.min_words}w): {len(thin_evergreen)}")

    for e in fact_errors:
        print("  [FACT ERROR]", e)
    for r in em_hits[:10]:
        print("  [EM DASH]", r)
    for r in nan_hits[:10]:
        print("  [NAN/UNDEF]", r)
    for src, href in broken_links[:10]:
        print(f"  [BROKEN LINK] {src} -> {href}")
    for w, r in thin_evergreen[:25]:
        print(f"  [THIN {w:4d}w] {r}")

    failed = bool(fact_errors or em_hits or nan_hits or broken_links or (args.strict_words and thin_evergreen))
    if failed:
        sys.exit(1)
    print("PASS: Hard quality gates succeeded.")


if __name__ == "__main__":
    main()
