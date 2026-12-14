"""Offline catalog, refresh and rendered checks. Run after the isolated build."""
from collections import Counter
from datetime import date
import json
from pathlib import Path
import re
from statistics import median
import tempfile
from unittest.mock import patch

import fetch_data
import kev_catalog as kev

root = Path(__file__).resolve().parents[1]
source = root/'src/data/cisa_kev.json'
data = json.loads(source.read_text())
stamp = data['fetchedAt']
raw = data['catalog']
assert kev.snapshot(raw,stamp)==data
rows = raw['vulnerabilities']
assert sum(m['count'] for m in data['monthly']) == len(rows) == data['totalCount']
assert sum(m['known'] for m in data['monthly']) == data['ransomwareCount']
assert sum(x['totalCount'] for x in data['byVendor'].values()) == len(rows)
for m in data['monthly']:
    sample = [r for r in rows if r['dateAdded'][:7]==m['month']]
    counts = Counter(r['knownRansomwareCampaignUse'] for r in sample)
    days = [(date.fromisoformat(r['dueDate'])-date.fromisoformat(r['dateAdded'])).days for r in sample]
    assert (len(sample),counts['Known'],counts['Unknown'],median(days) if days else None)==(
        m['count'],m['known'],m['unknown'],m['medianDays'])
    if data['catalogVersion']=='2026.12.11' and m['month']=='2025-11':
        assert sorted(days)==[7]*2+[21]*9 and counts['Known']==0

def reject(func,*args):
    try:
        func(*args)
    except ValueError:
        return
    raise AssertionError('Invalid data accepted')

def fixture(items):
    return dict(raw,count=len(items),vulnerabilities=items,catalogVersion='2027.01.01',
                dateReleased='2027-01-01T10:00:00Z')

now='2027-01-02T00:00:00Z'
items=[dict(rows[i],vendorProject=f'Vendor {i}',dateAdded='2026-11-30',dueDate='2026-12-03') for i in range(11)]
items[-1].update(vendorProject='Apple',dateAdded='2027-01-01',dueDate='2027-01-04')
items.extend(dict(rows[i+11],vendorProject=f'Vendor {i}',dateAdded='2026-11-30',dueDate='2026-12-03') for i in range(10))
mock=kev.snapshot(fixture(items),now)
assert 'Apple' not in {v['vendor'] for v in mock['topVendors']}
assert mock['byVendor']['Apple']['addedThisYear']==mock['addedThisYear']==1
assert mock['monthly'][1]['count']==0 and mock['monthly'][1]['medianDays'] is None
reject(kev.snapshot,fixture(items*2),now)
reject(kev.snapshot,dict(raw,count=0),stamp)
for override in [dict(dueDate='2021-01-01'),dict(knownRansomwareCampaignUse='No'),dict(dateAdded='2027-01-03')]:
    reject(kev.snapshot,fixture([dict(items[0],**override)]),now)
with tempfile.TemporaryDirectory() as work:
    path=Path(work)/source.name
    kev.install(path,data)
    before=path.read_bytes()
    reject(kev.install,path,mock)
    with patch.object(fetch_data,'DATA_DIR',work), patch.object(fetch_data,'fetch_json',side_effect=TimeoutError('fixture')):
        assert fetch_data.pull_cisa_kev()==data
    assert path.read_bytes()==before

route='/security/kev-stats/'
html=(root/('dist'+route+'index.html')).read_text()
assert data['catalogVersion'] in html
rendered = re.findall(r'<tr data-month="([^"]+)"[^>]*>(.*?)</tr>',html,re.S)
assert len(rendered)==len(data['monthly'])
for month,body in rendered:
    m=next(x for x in data['monthly'] if x['month']==month)
    values=[re.sub('<[^>]*>','',s).strip() for s in re.findall(r'<td[^>]*>(.*?)</td>',body,re.S)]
    assert [None if v=='N/A' else float(v) for v in values]==[m['count'],m['medianDays'],m['known'],m['unknown']],month
for name in ['security/index.html','sitemap-index.xml','search-index.json','guides/cisa-kev-vs-cvss-how-to-prioritize-device-security-patches/index.html']:
    assert route in (root/'dist'/name).read_text(), name
print(len(rows),'rows,',len(rendered),'months,',len(data['byVendor']),'vendor labels, rollover and failure checks passed')

from datetime import timedelta
from html import unescape
route='/security/kev-due-dates/'
calendar=(root/('dist'+route+'index.html')).read_text()
start=date.fromisoformat(stamp[:10])
expected={r['cveID']:r for r in rows if 0 <= (date.fromisoformat(r['dueDate'])-start).days < 30}
assert start.isoformat() in calendar and (start+timedelta(days=29)).isoformat() in calendar
cards=re.findall(r'<article data-cve="([^"]+)" data-due="([^"]+)"[^>]*>(.*?)</article>',calendar,re.S)
assert sorted(cid for cid,_,_ in cards)==sorted(expected)
assert [due for _,due,_ in cards]==sorted(r['dueDate'] for r in expected.values())
for cid,due,body in cards:
    row=expected[cid]
    assert due==row['dueDate'] and row['dateAdded'] in body and row['product'] in unescape(body)
    link=unescape(re.search(r'href="([^"]+)"',body)[1])
    assert link==data['source'] or link in row['notes']
    if data['catalogVersion']=='2026.12.11' and stamp.startswith('2026-12-14'):
        assert link!=data['source'] and '2026-12-14' in body
        assert ('text unavailable' in body)==(cid in {'CVE-2026-87887','CVE-2026-144435'})
for name in ['security/index.html','security/kev-stats/index.html','sitemap-index.xml','search-index.json']:
    assert route in (root/'dist'/name).read_text(), name
print(len(cards),'federal due dates reconciled to source rows and links')
