"""Offline five-period ledger. Input is a staged SEC CompanyFacts and filings directory."""
from collections import defaultdict
from datetime import date
from decimal import Decimal
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
TAGS = {
    'revenue': ['RevenueFromContractWithCustomerExcludingAssessedTax','Revenues',
                'RevenueFromContractWithCustomerIncludingAssessedTax','SalesRevenueNet'],
    'income': ['NetIncomeLoss','ProfitLoss'],
    'rd': ['ResearchAndDevelopmentExpense','ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost'],
    'operating': ['OperatingIncomeLoss'],
}
FORMS={'10-K','10-K/A'}

def filing_values(path):
    root=ET.parse(path)
    periods={}
    for c in root.iterfind('.//{*}context'):
        if c.find('.//{*}segment') is not None or c.find('.//{*}scenario') is not None:
            continue
        periods[c.get('id')]=(c.findtext('.//{*}startDate'),c.findtext('.//{*}endDate'))
    dollars={u.get('id') for u in root.iterfind('.//{*}unit')
             if (u.findtext('{*}measure') or '').split(':')[-1]=='USD'}
    values=set()
    tags={tag for options in TAGS.values() for tag in options}
    for node in root.iterfind('.//{*}nonFraction'):
        name=node.get('name','').split(':')[-1]
        context=periods.get(node.get('contextRef'))
        if name not in tags or not context or node.get('unitRef') not in dollars:
            continue
        text=''.join(node.itertext()).strip().replace(',','')
        if not text or text in ('–','—','-'): continue
        number=Decimal(node.get('sign','')+text).scaleb(int(node.get('scale',0)))
        values.add((name,*context,number))
    return values

def choose(candidates,options):
    latest=max((r['filed'],r['accn']) for r in candidates)
    current=[r for r in candidates if (r['filed'],r['accn'])==latest]
    tag=min((r['tag'] for r in current),key=options.index)
    matches=[r for r in current if r['tag']==tag]
    if len({r['val'] for r in matches})>1:
        raise ValueError('Conflicting facts within one filing')
    selected=matches[0].copy()
    selected['previous']=[r for r in candidates if r['tag']==tag and r['val']!=selected['val']]
    return selected

def history(folder,cik):
    data=json.loads((folder/(cik+'.json')).read_text())
    sub=json.loads((folder/(cik+'-sub.json')).read_text())
    assert int(data['cik'])==int(cik)==int(sub['cik'])
    recent=sub['filings']['recent']
    docs=dict(zip(recent['accessionNumber'],recent['primaryDocument']))
    groups=defaultdict(lambda:defaultdict(list))
    for key,tags in TAGS.items():
        for tag in tags:
            for r in data['facts']['us-gaap'].get(tag,{}).get('units',{}).get('USD',[]):
                if r['form'] not in FORMS or not r.get('start'): continue
                a,b=map(date.fromisoformat,[r['start'],r['end']])
                if not 340<=(b-a).days<=380 or r['filed']<r['end']: continue
                groups[(r['start'],r['end'])][key].append(dict(tag=tag,unit='USD',
                    **{k:r[k] for k in ('accn','form','filed','val')}))
    years=[]
    checked={}
    for start,end in sorted(groups,key=lambda pair:pair[1],reverse=True):
        row=groups[start,end]
        if 'revenue' not in row: continue
        if years and end>=years[-1]['start']: raise ValueError('Overlapping years')
        record={'start':start,'end':end}
        for key,tags in TAGS.items():
            if not row[key]:
                record[key]=None
                continue
            fact=choose(row[key],tags)
            for entry in [fact,*fact['previous']]:
                acc=entry['accn']
                if acc not in checked:
                    checked[acc]=filing_values(folder/(acc+'.htm'))
                if (entry['tag'],start,end,entry['val']) not in checked[acc]:
                    raise ValueError((cik,key,start,end,fact))
                entry['url']=f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace('-','')}/{docs[acc]}"
            record[key]=fact
        years.append(record)
        if len(years)==5: break
    if len(years)!=5: raise ValueError('Incomplete series')
    return years

if __name__=='__main__':
    folder=Path(sys.argv[1])
    companies=json.loads((ROOT/'src/data/hardware_companies.json').read_text())['companies']
    ledger={}
    for company in companies:
        ticker=company['ticker']
        if len(sys.argv)>3 and ticker not in sys.argv[3:]: continue
        rows=history(folder,company['cik'])
        if rows[0]['end']!=company['fiscalYearEnd']: raise ValueError('Check headline period')
        ledger[ticker]=rows
        print(ticker,rows[-1]['end'],rows[0]['end'],sum(1 for r in rows for k in TAGS if r[k]),'verified facts')
    Path(sys.argv[2]).write_text(json.dumps(ledger,indent=2)+'\n')
