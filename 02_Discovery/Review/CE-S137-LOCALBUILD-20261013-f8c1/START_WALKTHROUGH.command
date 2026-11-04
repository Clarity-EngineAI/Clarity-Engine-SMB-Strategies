#!/bin/zsh
set -eu
cd -- "$(dirname -- "$0")"
# Use this form's private Python first (set up by SET_UP_PYTHON.command).
ce_python="${CE_PYTHON:-$PWD/.venv/bin/python}"
if [[ ! -x "$ce_python" ]]; then ce_python="$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3"; fi
if [[ ! -x "$ce_python" ]]; then ce_python="$(command -v python3)"; fi
if ! "$ce_python" -c "import reportlab, PIL, pypdf" 2>/dev/null; then
  echo "PDF and picture downloads will not work yet. Double-click SET_UP_PYTHON.command once to fix this."
fi
if ! "$ce_python" launch.py --mode walkthrough; then
  echo "The form could not open. Email support at support@clarityengine.co.nz."
  echo "Press Return to close this window."
  read -r ce_close
  exit 1
fi
