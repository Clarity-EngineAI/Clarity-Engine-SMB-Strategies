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
# This form keeps three things out of git: the brand fonts, the logo and .local/design-blank.sqlite3.
# A new Mac or a new worktree gets them from the main folder. Anything still missing is listed at the end.
missing=()
main_form=""
if common="$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null)" && here="$(git rev-parse --show-toplevel)"; then
  main_folder="${common%/.git}"
  [[ "$main_folder" != "$here" ]] && main_form="$main_folder/${PWD#$here/}"
fi
mkdir -p .venv/fonts web/assets .local
# 1. Brand fonts (PP Neue Montreal and PP Frama) are turned into PDF-ready copies inside .venv only.
brand_fonts="../../../01_Brand_System/Current/fonts/desktop"
if [[ ! -d "$brand_fonts" && -n "$main_form" && -d "$main_form/$brand_fonts" ]]; then
  brand_fonts="$main_form/$brand_fonts"
fi
if .venv/bin/python make_pdf_fonts.py "$brand_fonts" .venv/fonts; then
  echo "Brand fonts are ready for PDF reports."
else
  echo "Brand fonts were not found. Trying Liberation Sans (SIL Open Font Licence) instead."
  font_source="${CE_FONT_SOURCE:-$HOME/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/pdfjs-dist/standard_fonts}"
  font_ok=1
  for name in LiberationSans-Regular.ttf LiberationSans-Bold.ttf LICENSE_LIBERATION; do
    if [[ -f "$font_source/$name" ]]; then cp "$font_source/$name" .venv/fonts/; else font_ok=0; fi
  done
  if [[ $font_ok -eq 1 ]]; then
    echo "Liberation Sans copied from $font_source."
  else
    missing+=("FONTS: copy the folder 01_Brand_System/Current/fonts/ from the main Clarity Engine folder into this one (it is not saved to git), then run this file again. PDF and picture downloads and 5 tests need it.")
  fi
fi
# 2. The logo and the blank design database, copied from the main folder when it holds them.
for item in web/assets/clarity-engine-logo.png .local/design-blank.sqlite3; do
  if [[ ! -f "$item" && -n "$main_form" && -f "$main_form/$item" ]]; then
    cp "$main_form/$item" "$item" && echo "Copied $item from the main folder."
  fi
  if [[ ! -f "$item" ]]; then
    missing+=("FILE: $item is missing. Copy it from the same place in the main Clarity Engine folder, then run this file again.")
  fi
done
.venv/bin/python -c "import reportlab, PIL, pypdf" && echo "Private Python is ready in .venv."
if (( ${#missing[@]} )); then
  echo ""
  echo "Setup is NOT finished. Still to do:"
  printf '  - %s\n' "${missing[@]}"
  exit 1
fi
echo "Everything this form needs is in place."
