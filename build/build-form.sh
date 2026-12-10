#!/usr/bin/env bash
# Build the Nonconformity Setback Worksheet, a Town form outside the Code
# (Article 8 Section 25.h.3 names it; the Code governs). Two copies:
#   Nonconformity Setback Worksheet.pdf            blank, for filing
#   Nonconformity Setback Worksheet (Example).pdf  filled in, for reference
# Usage: bash build/build-form.sh [OUT_DIR]   (default: forms/)
# Not a release deliverable; the PDFs are gitignored and built on demand.
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${1:-$REPO_ROOT/forms}"
SRC="$REPO_ROOT/forms/nonconformity-setback-worksheet.typ"
FONTS="$REPO_ROOT/style/fonts"
mkdir -p "$OUT"
typst compile --root "$REPO_ROOT" --font-path "$FONTS" "$SRC" "$OUT/Nonconformity Setback Worksheet.pdf"
typst compile --root "$REPO_ROOT" --font-path "$FONTS" --input example=true "$SRC" "$OUT/Nonconformity Setback Worksheet (Example).pdf"
echo "Built: $OUT/Nonconformity Setback Worksheet.pdf"
echo "Built: $OUT/Nonconformity Setback Worksheet (Example).pdf"
