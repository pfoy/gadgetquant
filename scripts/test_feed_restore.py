"""Reject partial SEC updates and replay a rollback, entirely in temporary files."""
from pathlib import Path
from unittest.mock import patch
import tempfile
import json
import sys
import shutil
import contextlib
import io
import fetch_data
import recall_snapshots as snapshots

with tempfile.TemporaryDirectory() as work:
    folder=Path(work)
    for feed in ('companies','kev'):
        path=folder/snapshots.FEEDS[feed]
        shutil.copy(snapshots.DATA/path.name,path)
        before=path.read_bytes()
        data=json.loads(before)
        snapshots.replace(path,json.dumps(dict(data,fetchedAt='2026-12-15T00:00:00Z')).encode())
        snapshots.replace(path,restore=True)
        assert before==path.read_bytes()
    path=folder/snapshots.FEEDS['companies']
    before=path.read_bytes()
    with patch.object(fetch_data,'DATA_DIR',work),patch.object(fetch_data.time,'sleep'),contextlib.redirect_stdout(io.StringIO()):
        with patch.object(fetch_data,'fetch_json',side_effect=TimeoutError()):
            fetch_data.pull_sec_hardware()
            assert path.read_bytes()==before
        if len(sys.argv)>1:
            def fixture(url,**kwargs):
                return json.loads((Path(sys.argv[1])/url.split('CIK')[-1]).read_text())
            with patch.object(fetch_data,'fetch_json',side_effect=fixture):
                refreshed=fetch_data.pull_sec_hardware()
                assert refreshed['companies']==json.loads(before)['companies']
                assert path.read_bytes()!=before
                snapshots.replace(path,restore=True)
                assert path.read_bytes()==before
print('SEC failure retention and reversible KEV and SEC snapshots passed')
