"""Offline drills, optionally with a second staged board response. No production writes."""
from copy import deepcopy
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from unittest.mock import patch

import fetch_data
import power_bank_data as finder
import recall_board as board
import recall_history as ledger
import recall_snapshots as snapshots


def expect_error(error, func, *args, **kwargs):
    try:
        func(*args, **kwargs)
    except error:
        return
    raise AssertionError(f'Expected {error.__name__} from {func}')


def board_drill(folder, staged):
    path = folder / 'cpsc_recalls.json'
    original = (snapshots.DATA/path.name).read_bytes()
    path.write_bytes(original)
    old = json.loads(original)
    if staged:
        stamp = datetime.fromtimestamp(staged.stat().st_mtime, timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        fresh = board.snapshot(json.loads(staged.read_bytes()),stamp)
        board.install(path,fresh)
        assert json.loads(path.read_bytes())==fresh
        if original != path.read_bytes():
            snapshots.replace(path,restore=True)
            assert path.read_bytes()==original
    changed = deepcopy(old)
    changed['recalls'][0]['official']['Remedies'] = [{'Name':'Simulated correction'}]
    board.install(path,changed)
    committed = path.read_bytes()
    assert committed != original
    with patch.object(fetch_data,'DATA_DIR',str(folder)), patch.object(fetch_data,'fetch_json',side_effect=PermissionError('blocked fixture')):
        assert fetch_data.pull_cpsc_electronics()==changed
    assert path.read_bytes()==committed
    expect_error(ValueError,board.install,path,dict(old,recalls=old['recalls'][1:]))
    real_replace = snapshots.os.replace
    def interrupt(src,dst):
        if dst==path:
            raise OSError('Simulated interruption before commit')
        real_replace(src,dst)
    with patch.object(snapshots.os,'replace',side_effect=interrupt):
        expect_error(OSError,board.install,path,dict(old,source='interrupted'))
    assert path.read_bytes()==committed
    snapshots.replace(path,restore=True)
    assert path.read_bytes()==original
    print('Board refresh, blocked feed, truncation, interrupted write and exact restore passed')


def finder_drill(folder):
    stage = folder/'ledger'
    shutil.copytree(ledger.ROOT,stage)
    path = folder/'power_bank_notices.json'
    finder.install(path,stage)
    original = path.read_bytes()
    assert original == finder.TARGET.read_bytes()
    with patch('subprocess.run',side_effect=subprocess.CalledProcessError(22,'curl')):
        expect_error(subprocess.CalledProcessError,ledger.stage_sources,folder/'blocked')
    assert path.read_bytes()==original
    records = ledger.load_records(stage)
    decisions = json.loads((stage/'reviews.json').read_text())
    def save():
        (stage/'records.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in records.values()))
        ledger.write_json(stage/'reviews.json',decisions)

    # Reconstruct the state before the separately numbered ESR expansion.
    expansion = records.pop('26011')
    decision = decisions.pop('26011')
    save()
    with patch.object(finder,'PHOTO_NOTICES',finder.PHOTO_NOTICES-{'26011'}):
        before = finder.generate(stage)
        assert not any('2G505' in row['models'] for row in before['notices'])
        expect_error(ValueError,finder.install,path,stage)
    records['26011'],decisions['26011'] = expansion,decision
    save()
    replay = folder/'expansion.json'
    replay.write_text(json.dumps(before))
    finder.install(replay,stage)
    assert replay.read_bytes()==original
    prior = deepcopy(records)
    record = records['25011']
    record['source']['directory']['Remedy Type'] = 'Synthetic test remedy'
    save()
    expect_error(ValueError,finder.install,path,stage)
    assert path.read_bytes()==original
    # Simulate review of a changed remedy under the same ID.
    decision = record['review']
    decision['version'] = ledger.digest(record['source'])
    decisions['25011'] = decision
    save()
    history = ledger.version_history(prior,records,stage)
    assert prior['25011'] in history['25011'].values()
    finder.install(path,stage)
    after = json.loads(path.read_bytes())
    rows = {r['number']:r for r in after['notices']}
    assert len(rows)==len(json.loads(original)['notices'])
    assert rows['25-011']['remedy']=='Synthetic test remedy'
    assert rows['26-011']['action']=='Expansion'
    assert rows['26-011']['models']==['2G505']
    assert rows['26-011']['related'][0]['number']=='25-437'
    assert '2G505B' in rows['25-437']['models']
    snapshots.replace(path,restore=True)
    assert path.read_bytes()==original
    backup = folder/'.recall-backups'/(path.name+'.'+snapshots.sha(original))
    backup.write_bytes(backup.read_bytes()+b' ')
    expect_error(ValueError,snapshots.replace,path,restore=True)
    assert path.read_bytes()==original
    print('Finder blocked download, missing expansion, reviewed correction, rollback and corruption checks passed')


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as work:
        board_drill(Path(work),Path(sys.argv[1]) if len(sys.argv)>1 else None)
        finder_drill(Path(work))
