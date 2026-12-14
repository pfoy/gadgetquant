"""Reconcile staged primary sources. Optional download, no newsroom writes."""
import csv
import hashlib
import html
import json
import re
from collections import Counter, defaultdict
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1] / "docs/flagships/ledger"
API = "https://www.saferproducts.gov/RestWebServices/Recall?format=json"
QUERIES = {
    "all": "",
    "recent": "&RecallDateStart=2025-01-01",
    "month": "&RecallDateStart=2025-09-01&RecallDateEnd=2025-09-30",
    "control": "&RecallNumber=25338",
    "second": "&RecallNumber=26418",
    "number": "&RecallNumber=25466",
    "bank": "&ProductName=power%20bank",
    "packs": "&ProductName=battery%20pack",
    "charger": "&ProductName=portable%20charger",
    "power": "&ProductName=power%20pack",
    "battery": "&ProductName=battery%20charger"
}
SOURCES = {k+".json": API+q for k,q in QUERIES.items()}
SOURCES.update({
    "recalls.csv": "https://www.cpsc.gov/s3fs-public/recall-data/recalls_recall_listing.csv",
    "anker.html": "https://www.cpsc.gov/Recalls/2025/Anker-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Manufactured-by-Anker-Innovations-1",
    "casely.html": "https://www.cpsc.gov/Recalls/2026/Casely-Reannounces-Recall-of-Wireless-Portable-Power-Banks-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-and-Burn-Hazards-One-Fatality-Reported-After-2025-Recall",
})
DATE_PAGES = {
    "10240": "https://www.cpsc.gov/Recalls/2010/HP-Expands-Recall-of-Notebook-Computer-Batteries-Due-to-Fire-Hazard",
    "10744": "https://www.cpsc.gov/Recalls/2010/Tekkeon-Inc-Recalls-MyPower-ALL-Plus-External-Laptop-Batteries-Due-to-Fire-Hazard",
    "11234": "https://www.cpsc.gov/Recalls/2011/HP-Expands-Recall-of-Notebook-Computer-Batteries-Due-to-Fire-Hazard",
    "11734": "https://www.cpsc.gov/Recalls/2011/Lithium-Ion-Batteries-Used-with-Bicycle-Lights-Recalled-by-GeoManGear-Due-to-Fire-Hazard",
    "12702": "https://www.cpsc.gov/Recalls/2012/Electric-Motion-Systems-LLC-Recalls-Lithium-Poly-Battery-Pack-Due-to-Fire-Hazard",
    "12705": "https://www.cpsc.gov/Recalls/2012/Columbia-Sportswear-Recalls-Batteries-Sold-With-Jackets-Due-To-Fire-Hazard",
    "13089": "https://www.cpsc.gov/Recalls/2013/Columbia-Sportswear-Reannounces-Its-Recall-of-Batteries-Sold-With-Jackets-Due-To-Fire-Hazard",
    "09221": "https://www.cpsc.gov/Recalls/2009/HP-Recalls-Notebook-Computer-Batteries-Due-to-Fire-Hazard",
    "09045": "https://www.cpsc.gov/Recalls/2009/Lithium-Ion-Batteries-Used-with-Bicycle-Lights-Recalled-By-DiNotte-Lighting-Due-to-Burn-Hazard",
    "09035": "https://www.cpsc.gov/Recalls/2009/PC-Notebook-Computer-Batteries-Recalled-Due-to-Fire-and-Burn-Hazard",
    "08297": "https://www.cpsc.gov/Recalls/2008/Simmons-Kids-Recalls-Crib-Mattresses-Due-to-Entrapment-Hazard1",
    "07267": "https://www.cpsc.gov/Recalls/2007/Toshiba-Recalls-Notebook-Computer-Batteries-Due-to-Fire-Hazard",
    "07167": "https://www.cpsc.gov/Recalls/2007/Acer-America-Corporation-Recalls-Notebook-Computer-Batteries-Due-to-Previous-Fires",
    "07118": "https://www.cpsc.gov/Recalls/2007/Lenovo-Recalls-ThinkPad-Notebook-PC-Extended-Life-Batteries-Due-to-Fire-Hazard",
    "07011": "https://www.cpsc.gov/Recalls/2007/Sony-Recalls-Notebook-Computer-Batteries-Due-to-Previous-Fires",
    "06270": "https://www.cpsc.gov/Recalls/2006/Lenovo-and-IBM-Announce-Recall-of-ThinkPad-Notebook-Computer-Batteries-Due-to-Fire-Hazard",
    "06245": "https://www.cpsc.gov/Recalls/2006/Apple-Announces-Recall-of-Batteries-Used-in-Previous-iBook-and-PowerBook-Computers-Due-To-Fire-Hazard",
    "06231": "https://www.cpsc.gov/Recalls/2006/Dell-Announces-Recall-of-Notebook-Computer-Batteries-Due-To-Fire-Hazard",
    "06145": "https://www.cpsc.gov/Recalls/2006/HP-Recalls-Notebook-Computer-Batteries-Due-to-Fire-Hazard",
    "06092": "https://www.cpsc.gov/Recalls/2006/Polycom-Inc-Recalls-Conference-Phone-Batteries-for-Fire-Hazard",
    "05204": "https://www.cpsc.gov/Recalls/2005/CPSC-Battery-Biz-Announce-Recall-of-Notebook-Computer-Batteries",
    "05179": "https://www.cpsc.gov/Recalls/2005/CPSC-Apple-Announce-Recall-of-iBook-and-PowerBook-Computer-Batteries",
    "10169": "https://www.cpsc.gov/Recalls/2010/Mobile-Power-Packs-Recalled-By-Tumi-Due-to-Fire-Hazard",
    "12219": "https://www.cpsc.gov/Recalls/2012/Nikon-Recalls-Rechargeable-Battery-Packs-Sold-with-Digital-SLR-Cameras-Due-to-Burn-Hazard",
    "16148": "https://www.cpsc.gov/Recalls/2016/Brunton-Outdoors-Recalls-Battery-Packs",
    "07219": "https://www.cpsc.gov/Recalls/2007/Gateway-Inc-Recalls-Notebook-Computer-Batteries-Due-to-Fire-Hazard",
    "07101": "https://www.cpsc.gov/Recalls/2007/Battery-Packs-for-Toy-Vehicles-Recalled-by-JAKKS-Pacific-Due-to-Fire-Hazard",
    "06023": "https://www.cpsc.gov/Recalls/2006/CPSC-Nikon-Inc-Announce-Recall-to-Replace-Rechargeable-Battery-Packs-Sold-with-Digital-SLR-Cameras",
    "06007": "https://www.cpsc.gov/Recalls/2006/CPSC-Hewlett-Packard-Company-Announce-Recall-of-Notebook-Computer-Batteries",
    "05582": "https://www.cpsc.gov/Recalls/2005/CPSC-Belkin-Announce-Recall-of-Batteries-Sold-with-Bluetooth-GPS-Navigation-System"
}
SOURCES.update({key+'.html':url for key,url in DATE_PAGES.items()})
SUPPLEMENTS = {"25466": "anker.html", "26418": "casely.html"}
SEARCH = re.compile(
    r"power[ -]?bank|portable (?:battery )?charger|battery[ -]?pack|power[ -]?pack|"
    r"battery charger|mobile power bar|portable (?:phone |usb )?charg(?:ing device|ing unit)|"
    r"external (?:laptop )?batter|portable batter|(?:notebook|laptop|computer)[ -](?:computer )?batter|lithium[ -]ion rechargeable batter|(?:lithium.{0,12}|li-ion )batter", re.I)
FIELDS = ("Title", "Description", "Products", "Hazards", "Remedies", "Images",
          "Manufacturers", "Importers", "Distributors", "Injuries", "RemedyOptions")
COLUMNS = ("Recall Heading", "Name of product", "Description", "Hazard Description",
           "Units", "Incidents", "Remedy", "Remedy Type", "Manufacturers", "Importers", "Distributors")


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def plain(value):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', value or '')).split())


def api_text(x):
    return ' '.join([x['Title'] or '', x['Description'] or ''] +
                    [p['Name'] or '' for p in x['Products']])


def iso(row):
    return datetime.strptime(row['Date'], '%B %d, %Y').date().isoformat()


def read(stage):
    manifest, responses = {}, {}
    for filename, url in SOURCES.items():
        path = stage / filename
        source = path.read_bytes()
        stamp = datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).isoformat(timespec='seconds')
        meta = manifest[filename] = dict(url=url, sha256=hashlib.sha256(source).hexdigest(),
                                        fileTimeUTC=stamp, bytes=len(source))
        if not filename.endswith('.json'):
            continue
        key = path.stem
        rows = json.loads(source)
        check(isinstance(rows, list) and (rows or key in ('number','second')), filename)
        ids, numbers = set(), {}
        for x in rows:
            n, rid = x['RecallNumber'], x['RecallID']
            check(n and rid and n not in numbers and rid not in ids, f'duplicate or missing ID {n}')
            ids.add(rid)
            numbers[n] = x
            day = date.fromisoformat(x['RecallDate'][:10]).isoformat()
            check(day <= stamp[:10] and x['LastPublishDate'], f'invalid dates {n}')
            for field in FIELDS:
                check((field == 'Description' and x[field] is None) or isinstance(x[field], str if field in FIELDS[:2] else list), f'{n} {field}')
            if 'RecallNumber=' in url:
                check(url.endswith('='+n), 'number filter ignored')
        days = [x['RecallDate'][:10] for x in rows]
        meta.update(count=len(rows), first=min(days, default=None), last=max(days, default=None),
                    missing={f: sum(not x[f] for x in rows) for f in FIELDS},
                    byYear=dict(sorted(Counter(d[:4] for d in days).items())))
        responses[key] = numbers
    check(set(responses['control']) == {'25338'}, 'number control')
    all_rows = responses['all']
    years = list(manifest['all.json']['byYear'])
    check(years == list(map(str, range(1973, int(manifest['all.json']['fileTimeUTC'][:4])+1))), 'year gap')
    for key, subset in responses.items():
        if key == 'all':
            continue
        check(all(all_rows.get(n) == row for n,row in subset.items()), f'divergent {key}')
    for key,start,end,known in [('recent','2025-01-01','9999-12-31','25248'),
                                ('month','2025-09-01','2025-09-30','25467')]:
        expected = {n for n,x in all_rows.items() if start <= x['RecallDate'][:10] <= end}
        check(expected == responses[key].keys() and known in expected, f'incomplete {key}')
    check({'27131','25011','25338','25437','26011','15248'} <= responses['bank'].keys(), 'bank controls')
    with (stage/'recalls.csv').open(encoding='utf-8-sig', newline='') as stream:
        rows = list(csv.DictReader(stream))
    directory = defaultdict(list)
    for row in rows:
        check(None not in row and all(isinstance(row[k],str) for k in COLUMNS), 'CSV schema')
        directory[row['Recall Number'].replace('-','').strip()].append(row)
    overlaps = {k: len(v) for k,v in directory.items() if len(v)>1 or not k}
    manifest['recalls.csv'].update(count=len(rows), ambiguousNumbers=overlaps,
        directoryOnly=sorted(directory.keys()-all_rows.keys()), apiOnly=sorted(all_rows.keys()-directory.keys()))
    return manifest, responses, directory


def discover(responses, directory):
    hits = defaultdict(dict)
    for key, rows in responses.items():
        for n,x in rows.items():
            terms = sorted(set(SEARCH.findall(api_text(x).lower())))
            if terms or key not in ('all','recent','month'):
                hits[n][key] = terms if key=='all' else True
    for n, rows in directory.items():
        terms = sorted({term for row in rows for field in COLUMNS[:3]
                        for term in SEARCH.findall(plain(row[field]).lower())})
        if terms:
            hits[n]['directory'] = terms
    # The reannouncement mentions the earlier notice, which misses the term screen.
    hits['24190']['relatedFrom'] = '25065'
    return hits


def evidence(n, api, cells, stage):
    check(len(cells)==1, f'check CSV identity {n}')
    row = cells[0]
    directory_day = iso(row)
    day = directory_day
    date_source = 'directory'
    if api:
        day = api['RecallDate'][:10]
        date_source = 'agreement' if day == directory_day else 'unresolved'
        if n in DATE_PAGES:
            page = plain((stage/(n+'.html')).read_text())
            label = date.fromisoformat(day).strftime('%B %d, %Y')
            check(DATE_PAGES[n] == api['URL'] and f'Recall Date: {label}' in page
                  and n[:2]+'-'+n[2:] in page, f'page date or identity conflict {n}')
            date_source = 'notice'
        url = api['URL'].replace('https://cpsc.gov/', 'https://www.cpsc.gov/')
        check(re.fullmatch(r'https://www.cpsc.gov/Recalls/\S+', url), f'URL {n}')
        photos = api['Images']
    else:
        filename = SUPPLEMENTS[n]
        url = SOURCES[filename]
        page = (stage/filename).read_text()
        check(f'rel="canonical" href="{url}"' in page and row['Recall Number'] in page
              and row['Date'] in plain(page), f'page mismatch {n}')
        photos = [{'URL':urljoin(url,html.unescape(src)), 'Caption':html.unescape(alt)}
                  for src,alt in re.findall(r'<img [^>]*src="([^"]*/recall_product/[^"]+)"[^>]*alt="([^"]*)"',page)]
        check(photos, f'check photos {n}')
    return dict(number=n[:2]+'-'+n[2:], directoryDate=directory_day, dateSource=date_source, recallID=api['RecallID'] if api else None,
                date=None if date_source=='unresolved' else day, updated=api['LastPublishDate'] if api else None, url=url,
                api=api, directory=row, supplementalImages=photos if not api else [],
                imageRights='unreviewed', region='US')


def validate(review, source):
    text = (source["api"] or source["directory"])["Description"]
    if review['models']:
        field = 'api.Description' if source['api'] else 'directory.Description'
        check(review['modelSource'] == field and review['brand'], 'missing model provenance')
        check(len(set(review['models'])) == len(review['models']), 'duplicate model')
    for code in review['models']:
        regex = r'(?<![A-Za-z0-9])'+re.escape(code)+r'(?![A-Za-z0-9])'
        check(re.search(regex,text), f"{source['number']} missing {code} in description")
    check(set(review.get('dateCodes',{})) <= set(review['models']), 'unmapped dates')
    for codes in review.get('dateCodes',{}).values():
        check(all(code in text for code in codes), 'date code missing')


def compile_ledger(stage, decisions):
    manifest, responses, directory = read(stage)
    hits = discover(responses,directory)
    api = responses['all']
    queue, records, models = {}, {}, defaultdict(list)
    drift = {}
    for n,reasons in sorted(hits.items()):
        x = api.get(n)
        cells = directory.get(n,[])
        entry = queue[n] = dict(matches=reasons, status='pending',
            title=x['Title'] if x else cells[0]['Recall Heading'],
            url=x['URL'] if x else None, recallID=x['RecallID'] if x else None)
        entry['apiDate'] = x['RecallDate'][:10] if x else None
        entry['directoryDates'] = [iso(row) for row in cells]
        if n not in decisions:
            continue
        source = evidence(n,x,cells,stage)
        review = decisions[n]
        if review['version'] != digest(source):
            drift[n] = dict(source=source)
            continue
        validate(review,source)
        if not x:
            page = plain((stage/SUPPLEMENTS[n]).read_text())
            check(all(code in page for code in review['models']), 'page models')
        entry.update(status=review['scope'], url=source['url'])
        records[n] = dict(source=source,review=review)
        for code in review['models']:
            models[code].append(n)
    if drift:
        previous = load_records(ROOT)
        changed = changes({n:previous[n] for n in drift if n in previous},drift)
        raise ValueError(f'Source review required before promotion {changed}')
    check(records.keys()==decisions.keys(), 'reviewed record lost')
    for n,r in records.items():
        for target in r['review'].get('relationships',{}):
            check(target in records and target != n, f'broken relationship {n}')
    return dict(sources=manifest, counts=dict(Counter(x['status'] for x in queue.values())),
                collisions={k:v for k,v in models.items() if len(v)>1}), queue, records


def changes(previous, current):
    """Report changed fields without treating a new number as an edit."""
    result = {}
    for number in sorted(previous.keys() | current.keys()):
        if number not in previous:
            result[number] = ['new notice']
        elif number not in current:
            result[number] = ['missing notice']
        else:
            before, after = previous[number], current[number]
            fields = []
            for group in ('api', 'directory'):
                old, new = before['source'][group] or {}, after['source'][group] or {}
                fields.extend(group+'.'+key for key in sorted(old.keys() | new.keys())
                              if old.get(key) != new.get(key))
            if before != after:
                result[number] = fields or ['review or metadata']
    return result


def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2)+'\n')


def export(stage, out):
    decisions = json.loads((ROOT/'reviews.json').read_text())
    manifest, queue, records = compile_ledger(stage, decisions)
    previous = load_records(ROOT) if (ROOT/'records.jsonl').exists() else {}
    manifest['changesFromBaseline'] = changes(previous, records) if previous else {}
    history = version_history(previous, records, ROOT)
    check(not out.exists(), 'Choose a new directory. Preserve the previous version.')
    out.mkdir(parents=True)
    write_json(out/'history.json',history)
    write_json(out/'manifest.json',manifest)
    write_json(out/'candidates.json',queue)
    with (out/'records.jsonl').open('w') as stream:
        for record in records.values():
            stream.write(json.dumps(record,ensure_ascii=False,sort_keys=True)+'\n')
    print(manifest['counts'], manifest['collisions'])


def version_history(previous, current, folder):
    archive = folder/'history.json'
    history = json.loads(archive.read_text()) if archive.exists() else {}
    for number in changes(previous, current):
        if number in previous:
            prior = previous[number]
            history.setdefault(number, {})[digest(prior)] = prior
    return history


def load_records(folder):
    result = {}
    for line in (folder/'records.jsonl').read_text().splitlines():
        item = json.loads(line)
        number = item['source']['number'].replace('-','')
        check(number not in result, 'duplicate ledger record')
        result[number] = item
    return result


def stage_sources(folder):
    import subprocess
    folder.mkdir(parents=True)
    for name,url in SOURCES.items():
        response = subprocess.run(['curl','-fsSL','--max-time','120','-w','%{http_code}',
                                    '-o',str(folder/name),url],capture_output=True,text=True,check=True)
        check(response.stdout=='200', f'{name} HTTP {response.stdout}')


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--fetch',action='store_true',help='Stage official responses into a new directory')
    args=parser.parse_args()
    if args.fetch:
        stage_sources(args.stage)
    export(args.stage,args.output)
