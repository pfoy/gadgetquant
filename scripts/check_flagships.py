"""Run offline Phase 1 gates in an isolated site. Never fetch or publish."""
import argparse
from pathlib import Path
import tempfile
import shutil
import subprocess
from time import monotonic

root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--refresh-fixtures',action='store_true',help='Also rebuild archive, rollover and saved-model fixtures')
args=parser.parse_args()
started=monotonic()
with tempfile.TemporaryDirectory() as work:
    site=Path(work)
    for folder in ['src','public','scripts','pipeline','desks','docs/flagships']:
        shutil.copytree(root/folder,site/folder,ignore=shutil.ignore_patterns('__pycache__','.recall-backups'))
    for name in ['package.json','astro.config.mjs','tsconfig.json']:
        shutil.copy(root/name,site/name)
    (site/'node_modules').symlink_to(root/'node_modules')
    def run(*command):
        print(' '.join(command),flush=True)
        subprocess.run(command,cwd=site,check=True)
    run('npm','run','build')
    run('python3','-B','scripts/check_facts.py')
    run('python3','-B','pipeline/evergreen/check_deep.py')
    run('python3','-B','pipeline/evergreen/dupe_check.py','dist','glossary','companies','security','guides','calculators')
    run('python3','-B','scripts/power_bank_data.py','--check')
    for test in ['recall_history','recall_recovery','kev','companies','company_render','desk_links','feed_restore']:
        run('python3','-B','scripts/test_'+test+'.py')
    for test in ['power_bank_finder','devices','support_render','ownership','ownership_render','iphone','saved','flagship_markup']:
        run('node','scripts/test_'+test+'.mjs')
    run('node','scripts/test_recall_render.mjs','current')
    run('python3','-B','desks/qa_news.py','--dist')
    if args.refresh_fixtures:
        for test in ['recall_board','saved_refresh']:
            run('python3','-B','scripts/test_'+test+'.py')
print(f'Offline checks passed in {monotonic()-started:.1f} seconds.')
