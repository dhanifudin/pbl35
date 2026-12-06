#!/usr/bin/env bash
# Build Typst + PDF for the Milestone 3 SOP: Markdown (source) -> pandoc -> .typ -> typst -> .pdf
# Reuses the pandoc template and style of the Milestone 2 documents.
set -euo pipefail
cd "$(dirname "$0")"
conv() { # <basename> <title>
  sed 's#<div style="page-break-before:always"></div>#```{=typst}\n\#pagebreak()\n```#' "$1.md" \
  | pandoc -f markdown-smart -t typst --wrap=none --template=../milestone-2/pandoc-template.typ -V title="$2" -o "$1.typ"
  sed -i 's/align(center)\[#table(/align(left)[#table(/; s#"style.typ"#"../milestone-2/style.typ"#' "$1.typ"
  typst compile --root .. "$1.typ" "$1.pdf"
}
conv SOP-Milestone-3-PBL "SOP Pengumpulan Milestone 3 (Final) PBL"
