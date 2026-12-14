#!/bin/zsh
set -e
py=.venv/bin/python
mkdir -p work/r4 work/r3 work/tex 慈中漫游/建模资料
$py - <<'PYCODE'
import json
from pathlib import Path
p=Path('work/r2/poses.json')
v=json.loads(p.read_text())
v['145_042']=json.loads(Path('work/r4/mottoCam.json').read_text())
p.write_text(json.dumps(v,indent=1))
PYCODE
$py src/room_maps.py
$py src/site_study.py
$py src/landscape.py
cp 慈中漫游/慈溪中学.glb work/r4/exterior.glb
cp work/r2/geometry.json work/r4/exterior.json
$py src/indoor.py
$py src/r4_merge.py
NODE_PATH="$PWD/work/node_modules" node src/verify.cjs
zsh src/dev.sh
