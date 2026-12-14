from pathlib import Path
import re
import sys
import json

root=Path(__file__).resolve().parents[1]
dist=Path(sys.argv[1]) if len(sys.argv)>1 else root/'dist'
guide=(root/'docs/flagships/DESKS.md').read_text()
groups=json.loads((root/'desks/desks.json').read_text())['groups']
desks=[name for group in groups.values() for name in group['desks']]
for desk in desks:
    lines=[line for line in guide.lower().splitlines() if line.startswith('| '+desk+' |')]
    assert len(lines)==1 and lines[0].count('](/')==1,desk
for url in re.findall(r'\]\((/[^)]+)\)',guide):
    path,_,anchor=url.partition('#')
    text=(dist/path.lstrip('/')/'index.html').read_text()
    if anchor: assert f'id="{anchor}"' in text
print(len(desks),'desk examples and all local links checked')
