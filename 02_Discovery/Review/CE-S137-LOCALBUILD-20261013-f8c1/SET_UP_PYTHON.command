#!/bin/zsh
# One-time setup: a private Python for this form in .venv, with the PDF and picture add-ons and fonts.
set -eu
cd -- "$(dirname -- "$0")"
base_python="${CE_BASE_PYTHON:-$(command -v python3 || true)}"
if [[ -z "$base_python" ]]; then
  echo "Python 3 is not installed on this Mac. Install it, then run this again."
  exit 1
fi
"$base_python" -m venv .venv
.venv/bin/python -m pip install --quiet --disable-pip-version-check reportlab==4.4.9 pillow==12.3.0 pypdf==6.10.0 fonttools==4.68.0
# Brand fonts (PP Neue Montreal and PP Frama) are turned into PDF-ready copies inside .venv only.
mkdir -p .venv/fonts
brand_fonts="../../../01_Brand_System/Current/fonts/desktop"
if .venv/bin/python make_pdf_fonts.py "$brand_fonts" .venv/fonts; then
  echo "Brand fonts are ready for PDF reports."
else
  echo "Brand fonts were not found. Reports fall back to Liberation Sans if it is present."
  # Liberation Sans (SIL Open Font Licence) is the fallback, copied with its licence, for this Mac only.
  font_source="${CE_FONT_SOURCE:-$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/pdfjs-dist/standard_fonts}"
  for name in LiberationSans-Regular.ttf LiberationSans-Bold.ttf LICENSE_LIBERATION; do
    if [[ ! -f "$font_source/$name" ]]; then
      echo "Font file $name was not found in $font_source. PDF and picture downloads will stay unavailable."
      exit 1
    fi
    cp "$font_source/$name" .venv/fonts/
  done
fi
.venv/bin/python -c "import reportlab, PIL, pypdf" && echo "Private Python is ready in .venv."
