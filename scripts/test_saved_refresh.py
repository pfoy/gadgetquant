"""Prove the generated fingerprints change at source level, in disposable builds."""
from pathlib import Path
import tempfile
import shutil
import json
import subprocess
import re

root=Path(__file__).resolve().parents[1]
def catalog(site):
    html=(site/'dist/my-devices/index.html').read_text()
    raw=re.search(r'<script[^>]*id="saved-catalog"[^>]*>(.*?)</script>',html,re.S)[1]
    return {item['id']:{e['id']:e['hash'] for e in item['events']} for item in json.loads(raw)}

with tempfile.TemporaryDirectory() as work:
    site=Path(work)
    for folder in ['src','public']:
        shutil.copytree(root/folder,site/folder)
    for name in ['package.json','astro.config.mjs','tsconfig.json']:
        shutil.copy(root/name,site/name)
    (site/'node_modules').symlink_to(root/'node_modules')
    def build():
        subprocess.run(['npm','run','build'],cwd=site,check=True,stdout=subprocess.DEVNULL)
        return catalog(site)
    before=build()
    source=site/'src/data/power_bank_notices.json'
    data=json.loads(source.read_text())
    record=next(n for n in data['notices'] if n['number']=='25-466')
    record['models'].append('E33A')
    source.write_text(json.dumps(data))
    support=site/'src/lib/support.mjs'
    support.write_text(support.read_text().replace("through:'2027-10'","through:'2028-10'"))
    changed=build()
    assert set(changed['pb-E33A'])-set(before['pb-E33A'])=={'notice-25-466','notice-25-011'}
    # A linked case stays separate when its own scope does not include this model.
    assert changed['pb-E33A']['notice-25-011']!=changed['pb-A1647']['notice-25-011']
    assert changed['pb-E33A']['notice-25-466']==changed['pb-A1647']['notice-25-466']
    assert changed['pb-A1647']['notice-25-466']!=before['pb-A1647']['notice-25-466']
    assert changed['pb-A1647']['notice-25-011']==before['pb-A1647']['notice-25-011']
    assert changed['gq-0004']['policy']!=before['gq-0004']['policy']
    assert changed['gq-0004']['release']==before['gq-0004']['release']
    record['models'].reverse()
    source.write_text(json.dumps(data))
    assert build()==changed
    print('Three disposable builds verified scope, policy and order-only refresh fingerprints')
