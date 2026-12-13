#!/usr/bin/env python3
"""Fetch in-article visuals and licensed covers for GadgetQuant news (primary sources, never decorative).

Stories live in src/data/news.json. In-article visuals are `exhibits` (schema: src/components/StoryExhibit.astro,
types: src/lib/content.ts Exhibit), each rendered after body paragraph `after` (0-based).

Writers may put a pending figure in a story:
  "exhibits": [{"after": 1, "figure": {"fetch": "<https image or PDF URL>", "page": 2, "alt": "...",
                "caption": "Fact-first caption.", "source": "Apple Newsroom", "sourceUrl": "https://..."}}]
Running this script downloads it to public/images/news/fig/<slug>-<n>.jpg (<=1400px JPEG), sets "src" and
removes "fetch"/"page". PDFs need "page" (1-indexed) and are rendered with pdftoppm.

Usage:
  python3 desks/news_figures.py                         # process every pending figure in news.json
  python3 desks/news_figures.py --cpsc 27131 SLUG [--after N]
        # CPSC's official product photo for that recall number (US government work, public domain)
  python3 desks/news_figures.py --commons "File:Name.jpg" SLUG [--after N] [--caption "..."]
        # Wikimedia Commons image as an in-article figure, with author + license credit (free licenses only)
  python3 desks/news_figures.py --cover-commons "File:Name.jpg" SLUG [--guide]
        # replace a story (or guide) cover with a Commons image cropped to 1200x675, sets imageCredit
  python3 desks/news_figures.py --kev CVE-2026-1,CVE-2026-2 SLUG [--after N]
        # table of CISA KEV rows (date added, due date, ransomware) from src/data/cisa_kev.json

Every figure links to its source. Never a logo wall, stock-style filler or a screenshot of someone else's article.
"""
from __future__ import annotations

import html
import json
import re
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEWS = ROOT / 'src' / 'data' / 'news.json'
GUIDES = ROOT / 'src' / 'data' / 'guides.json'
KEV = ROOT / 'src' / 'data' / 'cisa_kev.json'
FIG_DIR = ROOT / 'public' / 'images' / 'news' / 'fig'
COVER_DIR = ROOT / 'public' / 'images'
UA = {'User-Agent': 'GadgetQuantNewsroom/1.0 (in-article source figures; https://gadgetquant.com/about/)'}
MAX_W = 1400
FREE_LICENSES = ('cc0', 'public domain', 'pd', 'cc by', 'cc-by', 'cc by-sa', 'cc-by-sa')


def load(path: Path) -> list[dict]:
    return json.loads(path.read_text(encoding='utf-8'))


def save(path: Path, data: list[dict]) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def find(data: list[dict], slug: str) -> dict:
    for a in data:
        if a['slug'] == slug:
            return a
    sys.exit(f'no story with slug {slug}')


def fetch(url: str) -> tuple[bytes, str]:
    if not url.startswith('https://'):
        raise ValueError(f'not https: {url}')
    r = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60)
    return r.read(), (r.headers.get('Content-Type') or '').lower()


def sips_dims(p: Path) -> tuple[int, int]:
    out = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', str(p)], capture_output=True, text=True).stdout
    w = int(re.search(r'pixelWidth:\s*(\d+)', out).group(1))
    h = int(re.search(r'pixelHeight:\s*(\d+)', out).group(1))
    return w, h


def to_jpeg(raw: bytes, ctype: str, url: str, page: int | None, out: Path, cover: bool = False) -> None:
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        if 'pdf' in ctype or url.lower().split('?')[0].endswith('.pdf'):
            if not page:
                raise ValueError('PDF figure needs "page"')
            (d / 'f.pdf').write_bytes(raw)
            subprocess.run(['pdftoppm', '-r', '130', '-f', str(page), '-l', str(page), '-jpeg', '-singlefile',
                            str(d / 'f.pdf'), str(d / 'p')], check=True, capture_output=True)
            src = d / 'p.jpg'
        else:
            if not ctype.startswith('image/'):
                raise ValueError(f'not an image ({ctype})')
            src = d / 'img'
            src.write_bytes(raw)
        out.parent.mkdir(parents=True, exist_ok=True)
        mid = d / 'mid.jpg'
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '85', str(src), '--out', str(mid)],
                       check=True, capture_output=True)
        w, h = sips_dims(mid)
        if cover:
            # scale so the image covers 1200x675, then centre-crop to exactly 16:9
            if w / h > 1200 / 675:
                subprocess.run(['sips', '--resampleHeight', '675', str(mid)], check=True, capture_output=True)
            else:
                subprocess.run(['sips', '--resampleWidth', '1200', str(mid)], check=True, capture_output=True)
            subprocess.run(['sips', '-c', '675', '1200', str(mid)], check=True, capture_output=True)
            if min(w, h * 1200 / 675) < 1200:
                print(f'WARN cover source is only {w}x{h}px; upscaled to 1200x675')
        elif w > MAX_W:
            subprocess.run(['sips', '--resampleWidth', str(MAX_W), str(mid)], check=True, capture_output=True)
        subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '85', str(mid), '--out', str(out)],
                       check=True, capture_output=True)


def process_all() -> int:
    data = load(NEWS)
    changed = 0
    for a in data:
        n = 0
        for ex in a.get('exhibits', []) or []:
            fg = ex.get('figure')
            if not fg:
                continue
            n += 1
            if not fg.get('fetch') or fg.get('src'):
                continue
            out = FIG_DIR / f"{a['slug'][:60]}-{n}.jpg"
            try:
                raw, ctype = fetch(fg['fetch'])
                to_jpeg(raw, ctype, fg['fetch'], fg.get('page'), out)
            except Exception as e:  # never block a publish: report and leave the spec for a human
                print(f"FAIL {a['slug']} figure {n}: {e}")
                continue
            fg['src'] = f'/images/news/fig/{out.name}'
            fg.pop('fetch', None)
            fg.pop('page', None)
            changed += 1
            print(f"ok {a['slug']} figure {n} -> {fg['src']}")
    if changed:
        save(NEWS, data)
    print(f'{changed} figure(s) fetched')
    return changed


def add_exhibit(slug: str, ex: dict) -> None:
    data = load(NEWS)
    a = find(data, slug)
    a.setdefault('exhibits', []).append(ex)
    save(NEWS, data)


def add_cpsc(recall: str, slug: str, after: int) -> None:
    api = f'https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallNumber={recall}'
    recs = json.loads(fetch(api)[0])
    if not recs:
        sys.exit(f'no CPSC record {recall}')
    r = recs[0]
    imgs = r.get('Images') or []
    if not imgs:
        sys.exit(f'CPSC record {recall} has no images')
    img = imgs[0]
    cap = (img.get('Caption') or r.get('Title') or '').strip().rstrip('.')
    url = img['URL'].replace('https://cpsc.gov/', 'https://www.cpsc.gov/')
    page = (r.get('URL') or api).replace('https://cpsc.gov/', 'https://www.cpsc.gov/')
    add_exhibit(slug, {'after': after, 'figure': {
        'fetch': url, 'alt': cap, 'caption': f'{cap}.',
        'source': f'CPSC recall {recall[:2]}-{recall[2:]}', 'sourceUrl': page,
    }})
    process_all()


def commons_info(title: str) -> dict:
    if not title.startswith('File:'):
        title = 'File:' + title
    q = urllib.parse.urlencode({'action': 'query', 'format': 'json', 'prop': 'imageinfo', 'titles': title,
                                'iiprop': 'url|extmetadata|size', 'iiurlwidth': '2000'})
    j = json.loads(fetch(f'https://commons.wikimedia.org/w/api.php?{q}')[0])
    page = next(iter(j['query']['pages'].values()))
    if 'imageinfo' not in page:
        sys.exit(f'Commons file not found: {title}')
    ii = page['imageinfo'][0]
    md = ii.get('extmetadata', {})
    strip = lambda v: html.unescape(re.sub(r'<[^>]+>', '', (v or {}).get('value', ''))).strip()
    lic = strip(md.get('LicenseShortName'))
    if not any(lic.lower().startswith(f) for f in FREE_LICENSES):
        sys.exit(f'license not allowed for {title}: {lic!r}')
    artist = re.sub(r'\s+', ' ', strip(md.get('Artist'))) or 'Unknown author'
    return {
        'url': ii.get('thumburl') or ii['url'],
        'page': ii['descriptionurl'],
        'credit': f'Photo: {artist}, {lic}, via Wikimedia Commons',
        'desc': strip(md.get('ImageDescription'))[:200],
        'w': ii.get('width'),
    }


def add_commons(title: str, slug: str, after: int, caption: str) -> None:
    info = commons_info(title)
    add_exhibit(slug, {'after': after, 'figure': {
        'fetch': info['url'], 'alt': caption or info['desc'], 'caption': caption or info['desc'],
        'source': 'Wikimedia Commons', 'sourceUrl': info['page'], 'credit': info['credit'],
    }})
    process_all()


def cover_commons(title: str, slug: str, guide: bool) -> None:
    info = commons_info(title)
    path = GUIDES if guide else NEWS
    data = load(path)
    a = find(data, slug)
    name = ('guide-' if guide else '') + slug[:60] + '.jpg'
    out = COVER_DIR / name
    raw, ctype = fetch(info['url'])
    to_jpeg(raw, ctype, info['url'], None, out, cover=True)
    a['image'] = f'/images/{name}'
    a['imageCredit'] = {'text': info['credit'], 'url': info['page']}
    save(path, data)
    print(f'ok cover {slug} -> {a["image"]} ({info["credit"]})')


def add_kev(cves: list[str], slug: str, after: int) -> None:
    kev = json.loads(KEV.read_text(encoding='utf-8'))
    rows = {v['cveID']: v for v in kev['recent']}
    for vend in kev.get('byVendor', {}).values():
        for v in vend.get('recent', []):
            rows.setdefault(v['cveID'], v)
    missing = [c for c in cves if c not in rows]
    if missing:
        sys.exit(f'not in src/data/cisa_kev.json (refresh with scripts/fetch_data.py): {missing}')
    out = []
    for c in cves:
        v = rows[c]
        prod = f"{v.get('vendor', '')} {v['product']}".strip()
        out.append([c, prod, v['dateAdded'], v['dueDate'], v.get('ransomware', 'Unknown')])
    add_exhibit(slug, {'after': after, 'table': {
        'caption': f"CISA KEV entries (catalog {kev.get('catalogVersion', '')})",
        'headers': ['CVE', 'Product', 'Added', 'Federal due date', 'Ransomware use'],
        'rows': out,
    }})
    print(f'ok {slug}: KEV table with {len(out)} row(s)')


def opt(argv: list[str], name: str, default: str = '') -> str:
    return argv[argv.index(name) + 1] if name in argv else default


if __name__ == '__main__':
    argv = sys.argv[1:]
    after = int(opt(argv, '--after', '0'))
    if argv[:1] == ['--cpsc']:
        add_cpsc(argv[1], argv[2], after)
    elif argv[:1] == ['--commons']:
        add_commons(argv[1], argv[2], after, opt(argv, '--caption'))
    elif argv[:1] == ['--cover-commons']:
        cover_commons(argv[1], argv[2], '--guide' in argv)
    elif argv[:1] == ['--kev']:
        add_kev([c.strip() for c in argv[1].split(',') if c.strip()], argv[2], after)
    else:
        process_all()
