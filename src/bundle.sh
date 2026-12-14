#!/bin/zsh
set -e
NODE_PATH="$PWD/work/node_modules" work/node_modules/.bin/esbuild src/scene.js --target=es2020 --bundle --minify --outfile=work/site.js
.venv/bin/python src/package.py "$@"
