"""Offline baseline and revision checks. Pass the original stage for full replay."""
import json
import sys
import tempfile
from collections import Counter, defaultdict
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

import recall_history as ledger
from power_bank_data import acer_label, sony_label, rowenta_label, vivi_label, dr_power_label, sprayer_label, speaker_label, bose_label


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
    for feed in ('api','directory'):
        for old,new in [('23 or 24','23 only'),('RH99F2U1','RH99A2U1'),('ZR0097U2','ZR0097U5')]:
            revised=deepcopy(records['26595']['source'])
            revised[feed]['Description']=revised[feed]['Description'].replace(old,new)
            try:
                rowenta_label(revised)
            except ValueError as error:
                assert 'Rowenta' in str(error)
            else:
                raise AssertionError('Changed Rowenta scope needs review')
    for feed in ('api','directory'):
        revised=deepcopy(records['25391']['source'])
        revised[feed]['Description']=revised[feed]['Description'].replace('SKD015','SKD014')
        try:
            vivi_label(revised)
        except ValueError as error:
            assert 'VIVI' in str(error)
        else:
            raise AssertionError('Changed battery pairing must be reviewed')
    for feed in ('api','directory'):
        for old,new in [('414240','41424'),('T4X3062XENR','T4X3062XEN'),('5.0 Ah','2.5 Ah')]:
            revised=deepcopy(records['25355']['source'])
            revised[feed]['Description']=revised[feed]['Description'].replace(old,new)
            try:
                dr_power_label(revised)
            except ValueError as error:
                assert 'DR Power' in str(error)
            else:
                raise AssertionError('Changed DR Power scope must be reviewed')
    for feed in ('api','directory'):
        for token in ['083723','086409','17-digit','sold separately','bottom of the battery pack']:
            revised=deepcopy(records['27065']['source'])
            revised[feed]['Description']=revised[feed]['Description'].replace(token,'changed')
            try:
                bose_label(revised)
            except ValueError as error:
                assert 'Bose' in str(error)
            else:
                raise AssertionError('Changed Bose evidence needs review')
        for token in ['A3302031', 'SN Code'] + (['a3102-recall','a3302-recall'] if feed=='directory' else []):
            revised=deepcopy(records['25056']['source'])
            revised[feed]['Description']=revised[feed]['Description'].replace(token,'changed')
            try:
                speaker_label(revised)
            except ValueError as error:
                assert 'speaker' in str(error)
            else:
                raise AssertionError('Changed Anker evidence needs review')
        for old,new in [('VP-20A','PX20A'),('no parting lines','parting lines'),('visible screw heads','hidden screws')]:
            revised=deepcopy(records['21073']['source'])
            revised[feed]['Description']=revised[feed]['Description'].replace(old,new)
            try:
                sprayer_label(revised)
            except ValueError as error:
                assert 'sprayer' in str(error)
            else:
                raise AssertionError('Changed sprayer evidence needs review')
    sony = records['07011']['source']
    assert len(sony_label(sony)['codes'])==23
    for feed in ('api','directory'):
        revised = deepcopy(sony)
        revised[feed]['Description'] = revised[feed]['Description'].replace('M400/M405','M400')
        try:
            sony_label(revised)
        except ValueError as error:
            assert 'Sony manufacturer groups' in str(error)
        else:
            raise AssertionError('Changed Sony lists must be reviewed')
    acer = records['07167']['source']
    assert len(acer_label(acer)['weeks']) == 7
    # An empty-column shift changes where a reader must look, even if the
    # part and range text survive intact in the flattened API response.
    for source, old, new in [
        ('directory','&nbsp;&nbsp;0521-0545','&nbsp;0521-0545&nbsp;'),
        ('api','611-619; 621-629','611-629'),
    ]:
        revised = deepcopy(acer)
        revised[source]['Description'] = revised[source]['Description'].replace(old,new)
        try:
            acer_label(revised)
        except ValueError as error:
            assert 'Review Acer' in str(error)
        else:
            raise AssertionError('Changed Acer table must be reviewed')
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
