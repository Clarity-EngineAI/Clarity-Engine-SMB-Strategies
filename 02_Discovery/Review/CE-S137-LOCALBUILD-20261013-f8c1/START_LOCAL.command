#!/bin/zsh
set -eu
cd -- "$(dirname -- "$0")"
ce_python="${CE_PYTHON:-$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3}"
if [[ ! -x "$ce_python" ]]; then ce_python="$(command -v python3)"; fi
exec "$ce_python" server.py --open
