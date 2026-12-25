#!/usr/bin/env bash
# Builds the data, installs packages if needed, starts the app and opens the browser.
set -e
cd "$(dirname "$0")"

PY=""
for c in python3 python; do
  if "$c" -c 'import sys; sys.exit(sys.version_info < (3, 11))' >/dev/null 2>&1; then PY="$c"; break; fi
done
[ -n "$PY" ] || { echo "Python 3.11+ is required."; exit 1; }
command -v npm >/dev/null 2>&1 || { echo "Node.js 20.19+ is required."; exit 1; }

"$PY" pipeline/build.py
cd web
[ -x node_modules/.bin/vite ] || npm install
exec npm run dev -- --open
