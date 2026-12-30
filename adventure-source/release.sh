#!/bin/sh
# Builds, tests the built page, and only then copies it to good/, the last version that works
set -e
cd "$(dirname "$0")"; H=$(pwd); python3 build.py; node test/rules.mjs > /tmp/rules.txt; (cd "${MODS:-.}"; export MODS="$(pwd)/"; timeout 100 xvfb-run -a node "$H/test/page.mjs" > /tmp/page.txt 2>&1) || { cat /tmp/page.txt; exit 1; }
mkdir -p good; cp index.html art.js art2.js files.json good/; date -u +"%Y-%m-%d %H:%M UTC $1" >> good/versions.txt; tail -1 good/versions.txt
