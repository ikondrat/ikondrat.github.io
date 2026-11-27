#!/usr/bin/env bash
# Prints cv/index.html to a PDF with headless Chrome.
#
#   ./build.sh                          -> cv/cv.pdf       (public, no phone number)
#   PHONE="+41 00 000 00 00" ./build.sh -> cv-private.pdf  (adds the phone number)
#   ./build.sh name.pdf                 -> name.pdf
#
# Each run also rewrites cv/cv.md, the plain-text copy of the CV.
#
# The phone number is never stored in this folder's source files, because the
# folder is published. cv-private.pdf is listed in .gitignore.
set -euo pipefail
cd "$(dirname "$0")"

CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
SOURCE="cv/index.html"
OUTPUT="${1:-cv/cv.pdf}"
PROFILE="$(mktemp -d)"
trap 'rm -rf "$PROFILE" cv/.private.html' EXIT

if [[ -n "${PHONE:-}" ]]; then
  SOURCE="cv/.private.html"
  OUTPUT="${1:-cv-private.pdf}"
  sed "s|<!-- PHONE -->.*|<li>$PHONE</li>|" cv/index.html > "$SOURCE"
fi

"$CHROME" \
  --headless \
  --user-data-dir="$PROFILE" \
  --no-pdf-header-footer \
  --virtual-time-budget=10000 \
  --print-to-pdf="$OUTPUT" \
  "file://$PWD/$SOURCE" 2>/dev/null

echo "Wrote $PWD/$OUTPUT"

# Keep the plain-text CV (cv/cv.md, read by AI agents) in step with the page.
if command -v python3 >/dev/null; then
  python3 cv/make-text.py
else
  echo "python3 not found: cv/cv.md was not updated"
fi
