#!/usr/bin/env bash
# Build Typst + PDF for the Milestone 3 SOP (Indonesian and English):
# Markdown (source) -> pandoc -> .typ -> typst -> .pdf, with the local style.typ.
set -euo pipefail
cd "$(dirname "$0")"
conv() { # <basename> <title> <language>
  pandoc -f markdown-smart -t typst --wrap=none --template=pandoc-template.typ \
    -V title="$2" -V doclang="$3" "$1.md" -o "$1.typ"
  sed -i 's/align(center)\[#table(/align(left)[#table(/' "$1.typ"
  # daftar periksa: kotak centang tanpa tanda butir
  sed -i 's/^- ☐ \(.*\)$/#par(hanging-indent: 1.6em)[☐#h(0.7em)\1]\n/' "$1.typ"
  # paragraf pengantar tabel tetap satu halaman dengan tabelnya
  python3 -I -c 'import re,sys; p=sys.argv[1]; s=open(p,encoding="utf-8").read(); s=re.sub(r"(?m)^([^#=\-+\n].*)\n\n(?=#figure\()", lambda m: "#block(sticky: true)[" + m[1] + "]\n\n", s); s=re.sub(r"(?m)^(#strong\[[^\]\n]*\])\n(?=\n)", lambda m: "#block(sticky: true)[" + m[1] + "]\n", s); open(p,"w",encoding="utf-8").write(s)' "$1.typ"
  typst compile --root .. "$1.typ" "$1.pdf"
}
conv SOP-Milestone-3-PBL "SOP Pengumpulan Milestone 3 (Final) PBL" id
conv SOP-Milestone-3-PBL-EN "SOP: Milestone 3 (Final) Submission, PBL" en
