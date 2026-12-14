"""Offline baseline and revision checks. Pass the original stage for full replay."""
import json
import sys
import tempfile
from collections import Counter, defaultdict
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

import recall_history as ledger


def run():
    root = ledger.ROOT
    records = ledger.load_records(root)
    manifest = json.loads((root/'manifest.json').read_text())
    candidates = json.loads((root/'candidates.json').read_text())
    decisions = json.loads((root/'reviews.json').read_text())
    assert records.keys() == decisions.keys()
    assert manifest['counts'] == Counter(x['status'] for x in candidates.values())
    assert set(ledger.SOURCES) == manifest['sources'].keys()
    assert {x['id'] for x in json.loads((root.parent/'notices.json').read_text())} <= records.keys()
    product_hits = {n for n,item in candidates.items()
                    if {'bank','packs','battery','power','charger'} & item['matches'].keys()}
    assert len(product_hits) == 117 and product_hits <= records.keys()
    assert sum(x['source']['dateSource']=='notice' for x in records.values()) == 30
    codes = defaultdict(list)
    ids = set()
    for n,item in records.items():
        review, source = item['review'], item['source']
        assert review == decisions[n]
        assert review['version'] == ledger.digest(source)
        assert review['scope'] == candidates[n]['status']
        assert source['directory']['Recall Number'].replace('-','') == n
        assert source['url'].startswith('https://www.cpsc.gov/Recalls/')
        ledger.validate(review,source)
        if source['api']:
            assert source['api']['RecallNumber'] == n
            assert source['recallID'] == source['api']['RecallID'] not in ids
            ids.add(source['recallID'])
        else:
            assert n in ledger.SUPPLEMENTS and source['recallID'] is source['updated'] is None
            assert source['supplementalImages']
        if review['scope'] in ('power bank','mixed power bank notice','battery pack','bundled pack'):
            assert source['date']
        for target in review.get('relationships',{}):
            assert target in records and target != n
        for model in review['models']:
            codes[model].append(n)
    assert {k:v for k,v in codes.items() if len(v)>1} == manifest['collisions']
    assert codes['A1647'] == codes['A1652'] == ['25011','25466']
    assert [records[n]['source']['directory']['Remedy Type'] for n in codes['A1647']] == ['Replace','Refund']
    assert codes['E33A'] == ['25227','26418','26610']
    assert codes['A1263'] == ['25338'] and codes['BS-30KP365'] == ['25248']
    assert codes['2G505'] == ['26011'] and codes['2G505B'] == ['25437']
    assert codes['HAL-PBK-0060'] == ['27131'] and 'HAL-PBK-0065' not in codes
    assert records['27131']['source']['date'] == '2026-12-10'
    assert '0319' in decisions['22009']['dateCodes']['RZ24NK-A']
    assert decisions['26011']['relationships']['25437'] == 'expands'
    assert decisions['26418']['relationships']['25227'] == 'reannounces'
    assert decisions['25065']['relationships']['24190'] == 'reannounces with new remedy'
    assert decisions['19060']['scope'] == 'charger or accessory'
    assert 'bank' not in candidates['25248']['matches']
    assert manifest['sources']['control.json']['count'] == 1
    assert all(manifest['sources'][key+'.json']['count']==0 for key in ('number','second'))

    for model in ('A1061','A1078','A1079'):
        assert codes[model] == ['05179','06245']
    history = json.loads((root/'history.json').read_text())
    for versions in history.values():
        for key,prior in versions.items():
            assert ledger.digest(prior)==key
    before = {'25011': records['25011']}
    after = deepcopy(before)
    after['25011']['source']['api']['Remedies'] = [{'Name':'Test correction'}]
    after['25466'] = records['25466']
    assert ledger.changes(before,after) == {'25011':['api.Remedies'],'25466':['new notice']}
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp)
        history = ledger.version_history(before,after,path)
        assert list(history['25011'].values()) == list(before.values())
        ledger.write_json(path/'history.json',history)
        assert ledger.version_history(after,after,path) == history
        source = after['25011']['source']
        mock = ({}, {'all':{'25011':source['api']}}, {'25011':[source['directory']]})
        with patch.object(ledger,'read',return_value=mock), patch.object(ledger,'discover',return_value={'25011':{}}):
            try:
                ledger.export(path,path/'bad')
            except ValueError as exc:
                assert 'api.Remedies' in str(exc)
            else:
                raise AssertionError('Changed remedy reused an old review')
            assert not (path/'bad').exists()
        if len(sys.argv)>1:
            out = path/'replay'
            ledger.export(Path(sys.argv[1]),out)
            regenerated = json.loads((out/'manifest.json').read_text())
            assert regenerated['changesFromBaseline']=={}
            # A replay compares the new decisions with themselves.
            assert regenerated == dict(manifest,changesFromBaseline={})
            for name in ['records.jsonl','history.json','candidates.json']:
                assert (root/name).read_bytes() == (out/name).read_bytes(), name
    print(len(records),'source reviews,',len(codes),'model codes, collisions and revisions passed')


if __name__ == '__main__':
    run()
