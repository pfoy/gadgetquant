#!/usr/bin/env python3
"""Validate evergreen deep-content files: src/data/deep/<section>/<slug>.json (sections: glossary, companies).
Usage: python3 pipeline/evergreen/check_deep.py [section/slug ...]   (default: every file). Run after npm run build
so internal links can be checked against dist/. Exit 1 on any problem."""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEEP = os.path.join(ROOT, 'src', 'data', 'deep')
MIN_WORDS = {'glossary': 600, 'companies': 600}


def live_slugs(section):
    if section == 'glossary':
        return set(re.findall(r"^    slug: '([a-z0-9-]+)',", open(os.path.join(ROOT, 'src/data/glossary.ts')).read(), re.M))
    if section == 'companies':
        hw = json.load(open(os.path.join(ROOT, 'src/data/hardware_companies.json')))
        return {c['ticker'].lower() for c in hw['companies']}
    return set()


targets = sys.argv[1:] or [os.path.relpath(p, DEEP)[:-5] for p in sorted(glob.glob(os.path.join(DEEP, '*', '*.json')))]
bad = 0
for t in targets:
    section, slug = t.split('/', 1)
    p = os.path.join(DEEP, section, slug + '.json')
    errs = []
    try:
        e = json.load(open(p))
    except Exception as x:
        print(f'FAIL {t}: {x}')
        bad += 1
        continue
    live = live_slugs(section)
    if section not in MIN_WORDS:
        errs.append(f'unknown section {section}')
    if e.get('slug') != slug:
        errs.append('slug field does not match filename')
    if slug not in live:
        errs.append(f'{slug} is not a live {section} page')
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', e.get('updated', '')):
        errs.append('updated must be YYYY-MM-DD')
    if e.get('title') and len(e['title']) > 65:
        errs.append(f"title {len(e['title'])} chars (max 65)")
    md = e.get('metaDescription', '')
    if md and not (110 <= len(md) <= 165):
        errs.append(f'metaDescription {len(md)} chars (110-165)')
    secs = e.get('sections', [])
    words = sum(len(re.sub('<[^>]+>', ' ', x).split()) for s in secs for x in s.get('paras', []))
    words += sum(len(' '.join(c for r in s['table']['rows'] for c in r).split()) for s in secs if s.get('table'))
    if not (3 <= len(secs) <= 8):
        errs.append(f'{len(secs)} sections (3-8)')
    if words < MIN_WORDS.get(section, 600):
        errs.append(f'{words} words in sections (min {MIN_WORDS.get(section, 600)})')
    if len(e.get('faqs', [])) < 3:
        errs.append('need 3+ faqs')
    srcs = e.get('sources', [])
    if len(srcs) < 2:
        errs.append('need 2+ sources')
    for s in srcs:
        if not s.get('url', '').startswith('https://'):
            errs.append(f"source url not https: {s.get('url')}")
    for r in e.get('related', []):
        if r not in live:
            errs.append(f'related slug not live: {r}')
    for sec in secs:
        for para in sec.get('paras', []):
            if re.search(r'<(?!/?(a|strong)\b)[a-z]', para):
                errs.append('paras may only contain <a href> and <strong>')
            for href in re.findall(r'href="([^"]+)"', para):
                if href.startswith('/') and not os.path.exists(os.path.join(ROOT, 'dist', href.strip('/').split('#')[0], 'index.html')):
                    errs.append(f'internal link not found in dist: {href}')
    blob = json.dumps(e, ensure_ascii=False)
    if '—' in blob:
        errs.append('contains em dash')
    for w in ('game-changer', 'insane', 'unlock', 'supercharge', 'ultimate guide', 'revolutionary'):
        if w in blob.lower():
            errs.append(f'hype word: {w}')
    # Paragraph reuse across deep files (scaled-content guard)
    others = [q for q in glob.glob(os.path.join(DEEP, '*', '*.json')) if os.path.abspath(q) != os.path.abspath(p)]
    mine = {x.strip() for s in secs for x in s.get('paras', []) if len(x) > 80}
    for q in others:
        theirs = {x.strip() for s in json.load(open(q)).get('sections', []) for x in s.get('paras', [])}
        if mine & theirs:
            errs.append(f'paragraph reused from {os.path.relpath(q, DEEP)}')
    if errs:
        bad += 1
        print(f'FAIL {t}:\n  - ' + '\n  - '.join(errs))
    else:
        print(f'ok   {t} ({words} words, {len(secs)} sections, {len(srcs)} sources)')
if not targets:
    print('no deep files yet')
sys.exit(1 if bad else 0)
