#!/bin/zsh
set -e
NODE_PATH="$PWD/work/node_modules" work/node_modules/.bin/esbuild src/testscene.js --minify --bundle --outfile=work/run.js
ln -sf ../慈中漫游/慈溪中学.glb work/model.glb
.venv/bin/python - <<'PY'
open('work/look.html','w').write('<meta charset="UTF-8"><style>*{margin:0}</style><script>window.cams='+open("work/r2/poses.json").read()+'</script><script defer src="run.js"></script>')
PY
