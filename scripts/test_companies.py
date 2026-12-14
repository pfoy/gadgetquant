"""Check period alignment, amendments and the retained company ledger."""
import json
from datetime import date
from pathlib import Path
from company_history import ROOT, choose, TAGS

ledger=json.loads((ROOT/'src/data/company_history.json').read_text())
companies=json.loads((ROOT/'src/data/hardware_companies.json').read_text())['companies']
for company in companies:
    symbol=company['ticker']
    if symbol not in ledger: continue
    rows=ledger[symbol]
    assert len(rows)==5 and rows[0]['end']==company['fiscalYearEnd']
    for i,r in enumerate(rows):
        if i: assert (date.fromisoformat(rows[i-1]['start'])-date.fromisoformat(r['end'])).days==1
        for key in TAGS:
            if r[key] is None:
                assert symbol=='BBY' and key=='rd'
                continue
            for entry in [r[key],*r[key]['previous']]:
                assert entry['unit']=='USD' and entry['form'] in ('10-K','10-K/A')
                assert entry['filed']>=r['end']
                assert entry['accn'].replace('-','') in entry['url']
                assert entry['tag'] in TAGS[key]
    assert round(rows[0]['revenue']['val']/1e9,2)==company['revenueB']

old=dict(tag='Revenues',accn='first',filed='2023-01-01',val=1)
changed=dict(old,accn='second',filed='2023-01-02',val=0)
assert choose([changed,old],TAGS['revenue'])==dict(changed,previous=[old])
try:
    choose([old,dict(old,val=2)],TAGS['revenue'])
    raise AssertionError('Conflicting figures accepted')
except ValueError: pass
assert ledger['AAPL'][0]['rd']['val']==45765000000
assert ledger['NVDA'][0]['income']['val']==120067000000
if 'GPRO' in ledger:
    loss=ledger['GPRO'][0]['income']
    assert loss['form']=='10-K/A' and loss['val']==-92645000 and loss['previous'][0]['val']==-93487000
print(len(ledger),'company histories, annual periods, missing values and revisions passed')
