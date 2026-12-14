"""Cross-check staged CPSC pages against the static finder. No newsroom writes."""
import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

from power_bank_data import BASE, ROOT, TARGET, check, generate, load_records, plain


def compact(value):
    return re.sub('[^a-z0-9]', '', value.lower())


def audit(folder):
    data = generate()
    check(data == json.loads(TARGET.read_text()), 'Rebuild finder data first')
    records = load_records(ROOT)
    report = {}
    for row in data['notices']:
        n = row['number'].replace('-', '')
        page = (folder/(n+'.html')).read_bytes()
        html = page.decode('utf-8')
        text = plain(html)
        body = compact(text)
        when = date.fromisoformat(row['date']).strftime('%B %d, %Y')
        check(when in text and row['number'] in text, f'{n} identity or date')
        for field in ('product', 'hazard', 'units', 'incidents'):
            check(compact(row[field]) in body, f'{n} changed {field}')
        for field in ('Description','Remedy'):
            if field in row['fields']:
                check(compact(row['fields'][field]) in body, f'{n} changed {field}')
        if n == '12702':
            check('remedy is no longer available' in text, n)
        elif n == '08297':
            check('free replacement battery pack' in text, n)
        else:
            match = re.search('Remedy: (.{1,55}?) Recall Date:',text)
            check(match and compact(match[1]) == compact(row['remedy']), f'{n} remedy')
        missing = [code for code in row['models'] if code not in text]
        if missing:
            check(n=='16197' and missing==['VGP-BPS26'] and 'omits' in row['note'],f'{n} {missing}')
        source = records[n]['source']
        official = source['api']['Images'] if source['api'] else source['supplementalImages']
        for i,photo in enumerate(row['photos']):
            filename = urlparse(official[i]['URL']).path.split('/')[-1]
            check(filename in html, f'{n} photo mismatch')
            local = (BASE/'public'/photo['path'][1:]).read_bytes()
            check(hashlib.sha256(local).hexdigest()==photo['sha256'], f'{n} local photo')
        report[n] = dict(url=row['url'], pageSHA256=hashlib.sha256(page).hexdigest(),
                         missingModelText=missing, photoCount=len(row['photos']))
    return dict(asOf=data['asOf'], pages=report)


if __name__ == '__main__':
    results = audit(Path(sys.argv[1]))
    print(json.dumps(results,indent=2,ensure_ascii=False))
