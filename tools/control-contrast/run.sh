#!/usr/bin/env bash
# One command: install the pinned environment, recompute everything from the public data, and compare the
# result with the published outputs. Exit status 0 means that every one of them was reproduced.
#
#   tools/control-contrast/run.sh
#
# Uses uv when it is installed (https://docs.astral.sh/uv/), otherwise python3 (3.12 or newer) and pip.
# Options are passed on, for example: run.sh -o my-results
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
published=$here/../../data-processed/control-contrast
if command -v uv > /dev/null; then
  exec uv run --project "$here" --locked --no-dev control-contrast reproduce --check "$published" "$@"
fi
python3 -c 'import sys; sys.exit(sys.version_info < (3, 12))' || {
  echo "This needs uv, or Python 3.12 or newer. Found: $(python3 --version 2>&1)" >&2; exit 2; }
venv=$here/.venv-pip
[ -x "$venv/bin/python" ] || python3 -m venv "$venv"
"$venv/bin/python" -m pip install --quiet --require-hashes -r "$here/requirements.lock"
"$venv/bin/python" -m pip install --quiet --no-deps "$here"
exec "$venv/bin/control-contrast" reproduce --check "$published" "$@"
