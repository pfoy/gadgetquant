"""Retain the complete CISA release. Counts describe rows present in this version."""
from collections import Counter, defaultdict
from datetime import date, datetime
from hashlib import sha256
import json
from pathlib import Path
import re
from statistics import median

if __package__:
    from .recall_snapshots import replace
else:
    from recall_snapshots import replace

URL = 'https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json'


def clean(text):
    return ' '.join(text.replace('—', ' - ').split())


def preview(row):
    return dict(cveID=row['cveID'], vendor=clean(row['vendorProject']), product=clean(row['product']),
                name=clean(row['vulnerabilityName'])[:150], dateAdded=row['dateAdded'],
                dueDate=row['dueDate'], ransomware=row['knownRansomwareCampaignUse'],
                shortDescription=clean(row['shortDescription'])[:240])


def metrics(rows):
    days = [(date.fromisoformat(x['dueDate']) - date.fromisoformat(x['dateAdded'])).days for x in rows]
    known = sum(x['knownRansomwareCampaignUse']=='Known' for x in rows)
    return dict(count=len(rows), known=known, unknown=len(rows)-known,
                medianDays=median(days) if days else None)


def snapshot(raw, stamp):
    rows = raw['vulnerabilities']
    if not isinstance(rows,list) or not rows or len(rows)!=raw['count']:
        raise ValueError('Missing or incomplete CISA rows')
    released = datetime.fromisoformat(raw['dateReleased'].replace('Z','+00:00'))
    if released > datetime.fromisoformat(stamp.replace('Z','+00:00')) or not raw['catalogVersion']:
        raise ValueError('Check CISA release metadata')
    ids, vendors, months = set(), defaultdict(list), defaultdict(list)
    for row in rows:
        key = row['cveID']
        if key in ids or not re.fullmatch(r'CVE-\d{4}-\d{4,}',key):
            raise ValueError(f'Check CISA identifier {key}')
        ids.add(key)
        added, due = (date.fromisoformat(row[k]) for k in ('dateAdded','dueDate'))
        if added > released.date() or due < added or row['knownRansomwareCampaignUse'] not in ('Known','Unknown'):
            raise ValueError(f'Check CISA dates or flag for {key}')
        if not all(isinstance(row[k],str) and row[k].strip() for k in
                   ('vendorProject','product','vulnerabilityName','shortDescription','requiredAction')):
            raise ValueError(f'Incomplete CISA record {key}')
        months[row['dateAdded'][:7]].append(row)
    recent = sorted(rows,key=lambda x:(x['dateAdded'],x['cveID']),reverse=True)
    for row in recent:
        vendors[clean(row['vendorProject'])].append(row)
    year = str(released.year)
    def additions(items):
        return sum(x['dateAdded'].startswith(year+'-') for x in items)
    def products(items,limit):
        counts = Counter(clean(x['product']) for x in items)
        return [dict(product=k,count=v) for k,v in counts.most_common(limit)]
    by_vendor = {}
    for vendor,items in vendors.items():
        by_vendor[vendor] = dict(totalCount=len(items),addedThisYear=additions(items),
                                 ransomwareCount=metrics(items)['known'],topProducts=products(items,8),
                                 recent=[preview(x) for x in items[:25]])
    top = sorted(vendors,key=lambda v:-len(vendors[v]))[:10]
    y,m = map(int,min(months).split('-'))
    monthly = []
    while (y,m) <= (released.year,released.month):
        month = f'{y:04d}-{m:02d}'
        monthly.append(dict(month=month,**metrics(months[month])))
        y,m = (y+1,1) if m==12 else (y,m+1)
    summary = metrics(rows)
    return dict(fetchedAt=stamp,source=URL,catalogVersion=raw['catalogVersion'],
                dateReleased=raw['dateReleased'],year=year,totalCount=len(rows),
                addedThisYear=additions(rows),ransomwareCount=summary['known'],medianDays=summary['medianDays'],
                topVendors=[dict(vendor=v,count=len(vendors[v])) for v in top],byVendor=by_vendor,
                recent=[preview(x) for x in recent[:100]],monthly=monthly,
                catalogSHA256=sha256(json.dumps(raw,sort_keys=True).encode()).hexdigest(),catalog=raw)


def validate_refresh(old, new):
    if old['fetchedAt'] > new['fetchedAt'] or old.get('dateReleased','') > new['dateReleased']:
        raise ValueError('Older CISA snapshot')
    prior = old.get('catalog',{}).get('vulnerabilities',old['recent'])
    ids = {x['cveID'] for x in new['catalog']['vulnerabilities']}
    if old['totalCount'] > len(ids) or any(row['cveID'] not in ids for row in prior):
        raise ValueError('CISA record removed, review before replacing')


def install(path, data):
    replace(Path(path),json.dumps(data,ensure_ascii=False,indent=2).replace('—',r'\u2014').encode(),validate=validate_refresh)
