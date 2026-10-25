#!/bin/zsh
set -eu
cd -- "$(dirname -- "$0")"
ce_python="${CE_PYTHON:-$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3}"
if [[ ! -x "$ce_python" ]]; then ce_python="$(command -v python3)"; fi
if ! "$ce_python" launch.py --mode walkthrough; then
  echo "The form could not open. Email support at support@clarityengine.co.nz."
  echo "Press Return to close this window."
  read -r ce_close
  exit 1
fi
