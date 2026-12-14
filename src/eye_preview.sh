#!/bin/zsh
set -e
zsh src/dev.sh
.venv/bin/python src/check.py r3/"$1" green grove seat bridge campus gate landing deck walkbridge pav inside canalWalk trees sun
PYTHONPATH=src .venv/bin/python - "$1" <<'PY'
import sys,glob
from PIL import Image,ImageDraw
l=sorted(glob.glob("work/r3/"+sys.argv[1]+"-*.jpg"))
t=Image.new("RGB",(1500,282*((len(l)+2)//3)))
for i,p in enumerate(l):
 a=Image.open(p).resize((500,282));ImageDraw.Draw(a).text((6,6),p.split("-")[-1],font_size=13,stroke_width=2,stroke_fill='black')
 t.paste(a,(500*(i%3),282*(i//3)))
t.save("work/r3/"+sys.argv[1]+"_eyes.jpg",quality=92)
PY
