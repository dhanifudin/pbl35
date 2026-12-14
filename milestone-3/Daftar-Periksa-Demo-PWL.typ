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
   #text(fill: muted, size: 8.5pt)[Pemrograman Web Lanjut, SIB Semester 5 · Hanya hal yang tidak bisa dinilai dari dokumen]],
  text(fill: muted, size: 8.5pt)[Hari Demo Day: 14–18 Desember 2026])
#v(2pt)
#table(columns: (1fr, 1fr, 1fr, 1fr), inset: 4pt, stroke: 0.5pt + border-c,
  [*Kelas:*], [*Tim:*], [*Penguji:*], [*Tanggal / sesi:*])

#bagian("A. Menjalankan langsung", catatan: "amati; tanyakan hanya bila belum jelas")
#tanya(1, [Aplikasi dijalankan di mana (laptop tim, server, alamat daring)? Buka sekarang.])
#tanya(2, [Tunjukkan alur utama dari awal sampai akhir untuk *setiap peran*. Siapa pengguna tiap peran?])
#tanya(3, [Tunjukkan satu proses dari input sampai hasilnya muncul di peran lain (misalnya diajukan lalu disetujui).])
#tanya(4, [Masuk dengan akun salah atau tanpa login, lalu buka halaman peran lain. Apa yang terjadi?])
#tanya(5, [Masukkan data kosong atau tidak valid. Apa yang ditampilkan?])
#tanya(6, [Tunjukkan API atau integrasi yang dipakai. Dari mana datanya dan ke mana dikirim?])
#tanya(7, [Bagian mana yang belum selesai atau masih bermasalah saat ini?])

#bagian("B. Keputusan teknis", catatan: "dijawab tim")
#tanya(8, [Mengapa fitur dan arsitektur dirancang seperti ini? Alternatif apa yang dipertimbangkan?])
#tanya(9, [Bagaimana keamanan data dan peran pengguna dijaga? Di mana aturannya di kode?])
#tanya(10, [Bagaimana aplikasi diuji, dan bug terakhir apa yang diperbaiki?])
#tanya(11, [Apa risiko terbesar produk ini, dan rencana pengembangan berikutnya?])

#bagian("C. Setiap anggota", catatan: "tanyakan ke semua anggota, pertanyaan berbeda untuk tiap orang")
#tanya(12, [Bagian mana yang Anda kerjakan sendiri? Tunjukkan di aplikasi dan di kodenya.])
#tanya(13, [Jelaskan alur kode bagian itu: dari permintaan masuk sampai hasil tampil.])
#tanya(14, [Mengapa ditulis seperti ini, dan apa yang terjadi jika diubah?])
#tanya(15, [Ubah satu hal kecil di bagian Anda sekarang (misalnya aturan validasi atau teks), lalu tunjukkan hasilnya.])
#tanya(16, [Bantuan alat AI apa yang dipakai untuk bagian itu, dan mana yang Anda tulis atau pahami sendiri?])
#v(3pt)
#table(columns: (1fr, 1fr, 1fr, 1fr, 1fr, 1fr, 1fr), inset: 3.5pt, stroke: 0.5pt + border-c, align: center,
  fill: (_, y) => if y == 0 { light } else { none },
  [*Nama anggota*], [*No. 12*], [*No. 13*], [*No. 14*], [*No. 15*], [*No. 16*], [*Hadir*],
  ..range(6).map(_ => ([#v(9pt)], [], [], [], [], [], [])).flatten())

#bagian("D. Tanyakan hanya bila demo menimbulkan keraguan")
#tanya(17, [Apakah semua anggota hadir? Bila ada yang tidak hadir atau tidak aktif, apa alasannya dan sudah diberi tahu ke dosen rujukan?])
#tanya(18, [Apakah ada bagian yang dikerjakan orang di luar tim?])

#v(5pt)
#block(width: 100%, stroke: 0.5pt + border-c, inset: 5pt, radius: 2pt)[
  #text(weight: "bold", fill: primary)[Catatan penguji:] #v(22pt)
]
#v(2pt)
#text(size: 7.5pt, fill: muted)[Tidak ditanyakan saat demo, dinilai kemudian dari dokumen: isi laporan, buku manual, poster, video, slide, tag dan README repositori, catatan pengujian, logbook, riwayat commit, Bab 5.2, dan Penilaian 360.]
