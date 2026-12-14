// Daftar periksa pertanyaan saat demo Milestone 3 (satu halaman). Hanya hal yang tidak bisa dinilai dari dokumen.
#import "style.typ": primary, accent, light, border-c, ink, muted, fonts

#set page(paper: "a4", margin: (x: 1.5cm, top: 1.2cm, bottom: 1cm))
#set text(font: fonts, size: 9pt, lang: "id", fill: ink, hyphenate: false)
#set par(leading: 0.5em, spacing: 0.6em)

#let kotak = box(width: 8pt, height: 8pt, stroke: 0.6pt + muted, radius: 1pt, baseline: 1pt)
#let bagian(judul, catatan: none) = {
  v(5pt)
  block(width: 100%, fill: light, inset: (x: 6pt, y: 3.5pt), radius: 2pt)[
    #text(weight: "bold", fill: primary, size: 9.5pt)[#judul]
    #if catatan != none { h(6pt); text(fill: muted, size: 8pt)[#catatan] }
  ]
  v(1pt)
}
#let tanya(no, teks) = grid(columns: (12pt, 14pt, 1fr), column-gutter: 2pt, kotak, text(fill: muted)[#no.], teks)

#grid(columns: (1fr, auto), align: (left + horizon, right + horizon),
  [#text(size: 14pt, weight: "bold", fill: primary)[Daftar Periksa Demo Milestone 3] \
   #text(fill: muted, size: 8.5pt)[Pemrograman Web Lanjut, SIB Semester 5 · Tanya jawab 5 menit, hanya hal yang tidak bisa dinilai dari dokumen]],
  text(fill: muted, size: 8.5pt)[Hari Demo Day: 14–18 Desember 2026])
#v(2pt)
#table(columns: (1fr, 1fr, 1fr, 1fr), inset: 4pt, stroke: 0.5pt + border-c,
  [*Kelas:*], [*Tim:*], [*Penguji:*], [*Tanggal / sesi:*])

#bagian("A. Tim", catatan: "sekitar 2 menit; jawaban singkat cukup, sisanya dinilai dari demo dan dokumen")
#tanya(1, [Apa yang terjadi bila halaman peran lain dibuka, atau data dikosongkan? Tunjukkan.])
#tanya(2, [Apa risiko terbesar produk ini?])
#tanya(3, [Bagian mana yang belum selesai?])

#bagian("B. Setiap anggota", catatan: "sekitar 3 menit; tanya 4 dan 5 ke tiap anggota; jawaban singkat cukup")
#tanya(4, [Bagian mana yang Anda kerjakan? Tunjukkan di kodenya.])
#tanya(5, [Mengapa ditulis seperti itu, dan bantuan AI apa yang dipakai?])
#tanya(6, [(Opsional, bila waktu masih ada) Ubah satu hal kecil di bagian Anda, misalnya teks atau aturan validasi.])
#v(3pt)
#table(columns: (2.2fr, 1fr, 1fr, 1fr, 1fr, 2fr), inset: 3.5pt, stroke: 0.5pt + border-c, align: center,
  fill: (_, y) => if y == 0 { light } else { none },
  [*Nama anggota*], [*Hadir*], [*No. 4*], [*No. 5*], [*No. 6*], [*Catatan*],
  ..range(6).map(_ => ([#v(9pt)], [], [], [], [], [])).flatten())

#bagian("C. Hanya bila demo menimbulkan keraguan")
#tanya(7, [Apakah semua anggota hadir, dan apakah ada bagian yang dikerjakan orang di luar tim? Bila ada anggota tidak aktif, apakah dosen rujukan sudah diberi tahu?])

#v(5pt)
#block(width: 100%, stroke: 0.5pt + border-c, inset: 5pt, radius: 2pt)[
  #text(weight: "bold", fill: primary)[Catatan penguji:] #v(40pt)
]
#v(2pt)
#text(size: 7.5pt, fill: muted)[Tidak ditanyakan saat demo, dinilai kemudian dari dokumen: isi laporan, buku manual, poster, video, slide, tag dan README repositori, catatan pengujian, logbook, riwayat commit, Bab 5.2, dan Penilaian 360.]
