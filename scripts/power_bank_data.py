"""Generate the static finder from reviewed CPSC evidence, independently of newsroom refreshes."""
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urlparse

from recall_history import ROOT, check, digest, load_records, plain, validate

BASE = Path(__file__).resolve().parents[1]
TARGET = BASE/'src/data/power_bank_notices.json'
SCOPES = {'power bank', 'mixed power bank notice', 'battery pack', 'bundled pack'}
PHOTO_NOTICES = {'27131','25011','25466','26418','26011','25437','26610','25227','25338','25248'}
REVERSE = {'expands':'expanded by','reannounces':'reannounced by','shares codes':'shares codes'}
NOTES = {
    '12702':'CPSC reports that the firm is out of business and a remedy is no longer available. Check the notice for disposal instructions.',
    '16197':'The CPSC data feed lists VGP-BPS26. The original webpage omits the code. Check the Sony expansion for the part numbers.',
    '09221':'CPSC added models to the table. Check both later HP notices as well.',
    '25355':'The notice lists both 414240 and 41424. Check the label and equipment details with DR Power.',
    '26418':'Casely reannounced its April 2025 recall. The earlier units overlap.',
    '25011':'The later Anker notice lists different output ratings for A1647 and A1652. Check both notices.',
}


def clean(value):
    return plain(value).replace('—','–').replace('consumers.Casely', 'consumers. Casely')


def images(number, source):
    if number not in PHOTO_NOTICES:
        return []
    photos = source['api']['Images'] if source['api'] else source['supplementalImages']
    check(photos, f'No photos for {number}')
    result = []
    for i,photo in enumerate(photos):
        url = urlparse(photo['URL'])
        suffix = Path(url.path).suffix.lower()
        check(url.hostname in {'www.cpsc.gov','cpsc.gov'} and suffix in {'.png','.jpg','.gif'}, 'Image origin')
        path = f'/images/recalls/{number}-{i}{suffix}'
        content = (BASE/'public'/path[1:]).read_bytes()
        result.append(dict(path=path,caption=clean(photo['Caption']),sha256=hashlib.sha256(content).hexdigest()))
    return result


def make_row(number, item):
    s, v = item['source'], item['review']
    check(v['version']==digest(s) and s['date'], f'Review required for {number}')
    check(re.fullmatch(r'https://www.cpsc.gov/Recalls/\S+',s['url']), 'Invalid notice URL')
    validate(v,s)
    api, record = s['api'] or {}, s['directory']
    def names(group, key='Name'):
        return ' '.join(clean(x.get(key)) for x in api.get(group,[]))
    title = clean(record['Recall Heading'])
    product = clean(record['Name of product']) or names('Products') or title
    photos = images(number,s)
    # Distribute photos only with the corresponding CPSC notice, never as standalone artwork.
    fields = {}
    if photos:
        for field in ('Description','Remedy','Sold At','Manufacturers','Distributors','Importers','Manufactured In'):
            if record[field]:
                fields[field] = clean(record[field])
        if api.get('ConsumerContact'):
            fields['Consumer contact'] = clean(api['ConsumerContact'])
    company = ' '.join(names(g) for g in ('Manufacturers','Importers','Distributors'))
    if not company:
        company = ' '.join(clean(record[k]) for k in ('Manufacturers','Importers','Distributors'))
    # Legacy pages can describe an action in prose without a structured remedy.
    remedy = clean(record['Remedy Type']) or names('RemedyOptions','Option')
    if number == '08297' and 'free replacement battery pack' in names('Remedies'):
        remedy = 'Replace'
    if number == '12702':
        remedy = 'No longer available'
    return dict(number=s['number'],date=s['date'],title=title,product=product,company=company.strip(),
                url=s['url'],scope=v['scope'],brand=v.get('brand',''),models=v['models'],
                note=NOTES.get(number,v.get('scopeNote','')),dateCodes=v.get('dateCodes',{}),
                units=clean(record['Units']) or names('Products','NumberOfUnits'),
                hazard=clean(record['Hazard Description']) or names('Hazards'),
                incidents=clean(record['Incidents']) or names('Injuries'),
                remedy=remedy,
                fields=fields,photos=photos,related=[],action='Recall')


def generate(root=ROOT):
    ledger = load_records(root)
    decisions = json.loads((root/'reviews.json').read_text())
    check({n:r['review'] for n,r in ledger.items()}==decisions,'Regenerate the reviewed ledger first')
    rows = {n:make_row(n,r) for n,r in ledger.items() if r['review']['scope'] in SCOPES}
    check(PHOTO_NOTICES <= rows.keys(), 'Missing photo notice')
    def connect(n,target,relation):
        other = rows[target]
        rows[n]['related'].append(dict(number=other['number'],date=other['date'],
                                       url=other['url'],relation=relation))
    for n,row in rows.items():
        for target,relation in decisions[n].get('relationships',{}).items():
            check(target in rows and relation in REVERSE, f'Review relationship {n}')
            connect(n,target,relation)
            connect(target,n,REVERSE[relation])
            if relation=='expands':
                row['action']='Expansion'
            if relation=='reannounces':
                row['action']='Reannouncement'
    sources = json.loads((root/'manifest.json').read_text())['sources']
    as_of = min(sources[k]['fileTimeUTC'][:10] for k in ('all.json','recalls.csv'))
    notices = sorted(rows.values(),key=lambda r:(r['date'],r['number']),reverse=True)
    check(notices[0]['date'] <= as_of,'Future notice')
    return dict(asOf=as_of,notices=notices)


def validate_refresh(old, new):
    check(new['asOf'] >= old['asOf'], 'Older finder snapshot')
    missing = {r['number'] for r in old['notices']} - {r['number'] for r in new['notices']}
    check(not missing, f'Review removed notices {missing}')


def install(target=TARGET, root=ROOT):
    from recall_snapshots import replace
    content = (json.dumps(generate(root),ensure_ascii=False,indent=2)+'\n').encode()
    replace(target, content, validate=validate_refresh)


if __name__ == '__main__':
    import sys
    output = json.dumps(generate(),ensure_ascii=False,indent=2)+'\n'
    if '--check' in sys.argv:
        check(TARGET.read_text()==output, 'Public data differs from ledger')
    else:
        install()
