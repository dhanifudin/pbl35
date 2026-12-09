#import "style.typ": *
#show: doc => conf(title: "SOP Pengumpulan Milestone 3 (Final) PBL", lang: "id", doc)
= SOP Pengumpulan Milestone 3 (Final) PBL
<sop-pengumpulan-milestone-3-final-pbl>
SOP ini untuk Mahasiswa PBL Program Studi Teknik Informatika dan Sistem Informasi Bisnis, Semester 3 dan 5, Jurusan Teknologi Informasi, Politeknik Negeri Malang, Semester Gasal 2026/2027.

#horizontalrule

== 1. Tujuan
<tujuan>
Milestone 3 adalah tahap terakhir PBL. SOP ini menjelaskan apa yang harus tim Anda kumpulkan, kapan, dan bagaimana caranya.

- #strong[Demo Day:] Minggu 17, Senin 14 sampai Jumat 18 Desember 2026.
- #strong[Batas akhir pengumpulan:] Jumat 25 Desember 2026, pukul 23.59 WIB.

== 2. Prinsip Pelaksanaan
<prinsip-pelaksanaan>
#block(sticky: true)[Ingat enam hal ini.]

#figure(
  align(left)[#table(
    columns: (30%, 70%),
    align: (auto,auto,),
    table.header([Prinsip], [Artinya untuk tim Anda],),
    table.hline(),
    [Satu kali pengumpulan], [Semua dokumen tim dikirim bersamaan melalui satu Google Form (Bagian 5 dan 13)],
    [Melanjutkan laporan sebelumnya], [Anda melengkapi Laporan Milestone 2, tidak menulis dari awal (Bagian 6)],
    [Desain bebas], [Tim bebas menentukan desain laporan, buku manual, poster, dan video. Yang penting lengkap dan memuat isi wajib (Bagian 6 sampai 9)],
    [Setiap anggota punya peran], [Kerjakan bagian Anda dan catat di logbook. Dosen menilai hasil kerja dan memeriksa kontribusi Anda (Bagian 11)],
    [Kontribusi Anda terlihat], [Tunjukkan lewat logbook, riwayat repositori, tabel kontribusi di laporan, dan Penilaian 360 (Bagian 11)],
    [Mengutamakan pengguna], [Buat buku manual, poster, dan video agar mudah dipahami pengguna atau mitra, bukan untuk dosen (Bagian 7 sampai 9)],
  )]
  , kind: table
  )

== 3. Siapa yang Mengikuti SOP Ini
<siapa-yang-mengikuti-sop-ini>
- Semua tim PBL TI dan SIB, Semester 3 dan 5, di semua kelas.
- #strong[Aturannya sama untuk semua kelas];, yaitu dokumen yang dikumpulkan, batas akhir, cara mengumpulkan, demo langsung, dan Penilaian 360.
- Yang berbeda hanya isi yang bergantung pada mata kuliah: QA akhir (Semester 5), evaluasi model ML (TI Semester 5), dan catatan kueri (Semester 3).
- Satu tim mengumpulkan #strong[satu set dokumen];. Ketua Tim yang mengisi form.
- Aturan isi laporan di SOP Milestone 2 dan Template Laporan Milestone 2 tetap berlaku. SOP ini hanya menambah hal baru di tahap akhir.

=== Peta dokumen
<peta-dokumen>
#figure(
  align(left)[#table(
    columns: (30%, 70%),
    align: (auto,auto,),
    table.header([Pertanyaan], [Yang Anda siapkan],),
    table.hline(),
    [Apa yang tim kerjakan dan apa hasilnya?], [Laporan akhir (Bagian 6)],
    [Bagaimana orang memakai produk tim?], [Buku manual (Bagian 7)],
    [Bagaimana mengenalkan produk ke orang lain?], [Poster (Bagian 8) dan video promosi (Bagian 9)],
    [Apa yang dibawa saat demo?], [Slide presentasi dan repositori (Bagian 10)],
    [Siapa mengerjakan apa?], [Tabel kontribusi di laporan dan Penilaian 360 putaran kedua (Bagian 11)],
  )]
  , kind: table
  )

== 4. Waktu
<waktu>
#figure(
  align(left)[#table(
    columns: (30%, 70%),
    align: (auto,auto,),
    table.header([Kegiatan], [Waktu],),
    table.hline(),
    [Demo Day (Minggu 17)], [#strong[Senin 14 sampai Jumat 18 Desember 2026];. Cek hari dan sesi kelas Anda di Jadwal Demo Day PBL (folder dokumen PBL). Semua kelas demo secara langsung (#emph[live];)],
    [Form Penilaian 360 putaran kedua dibuka], [Senin 14 Desember 2026. Ditutup bersamaan dengan batas akhir pengumpulan],
    [Survei pelaksanaan PBL dibuka], [Senin 14 Desember 2026. Ditutup bersamaan dengan batas akhir pengumpulan],
    [Batas akhir semua dokumen], [#strong[Jumat 25 Desember 2026, pukul 23.59 WIB];],
  )]
  , kind: table
  )

== 5. Dokumen yang Wajib Dikumpulkan
<dokumen-yang-wajib-dikumpulkan>
#block(sticky: true)[Tim Anda mengumpulkan tujuh hal berikut. Nama berkas PDF mengikuti pola `M3_<Kelas>_<NamaTim>_<Jenis>.pdf`. Dalam tabel, `M3_…` adalah singkatan dari `M3_<Kelas>_<NamaTim>`.]

#figure(
  align(left)[#table(
    columns: (6.02%, 26.51%, 33.73%, 33.73%),
    align: (auto,auto,auto,auto,),
    table.header([No], [Dokumen], [Bentuk], [Nama berkas atau tautan],),
    table.hline(),
    [1], [Laporan akhir], [Satu berkas PDF], [`M3_…_Laporan.pdf`],
    [2], [Buku manual], [Satu berkas PDF], [`M3_…_Manual.pdf`],
    [3], [Poster], [PDF ukuran A2 tegak, siap cetak], [`M3_…_Poster.pdf`],
    [4], [Slide presentasi], [Satu berkas PDF], [`M3_…_Slide.pdf`],
    [5], [Repositori kode (tempat menyimpan kode)], [Tautan Git dengan #emph[tag] `milestone-3`], [Ditulis di form],
    [6], [Video promosi], [Tautan YouTube #emph[unlisted];], [Ditulis di form],
    [7], [Penilaian 360 putaran kedua], [Form terpisah, diisi tiap anggota], [Tautan diumumkan di grup WhatsApp PBL dan folder dokumen PBL],
  )]
  , kind: table
  )

Contoh nama berkas: `M3_TI-2A_SIMPAN_Laporan.pdf`. Nomor 1 sampai 4 diunggah ke form. Nomor 5 dan 6 ditulis sebagai tautan. Nomor 7 diisi sendiri oleh setiap anggota.

#strong[Anda juga wajib mengisi survei pelaksanaan PBL];, satu kali, secara pribadi. Survei ini untuk memperbaiki cara PBL dijalankan, bukan untuk menilai Anda. Survei ini tidak termasuk tujuh dokumen di atas dan tidak memengaruhi nilai. Tautannya diumumkan di grup WhatsApp PBL dan folder dokumen PBL.

Laporan QA akhir (Semester 5) dan evaluasi model ML (TI Semester 5) #strong[tidak] dibuat sebagai berkas terpisah. Masukkan ke laporan akhir: QA di Bab 4, evaluasi model di Lampiran F.

== 6. Laporan Akhir
<laporan-akhir>
#block(sticky: true)[Laporan akhir adalah #strong[Laporan Milestone 2 yang Anda lengkapi];. Tidak perlu menulis ulang.]

#figure(
  align(left)[#table(
    columns: (30%, 70%),
    align: (auto,auto,),
    table.header([Yang Anda lakukan], [Keterangan],),
    table.hline(),
    [Ganti judul sampul], [\"Laporan Milestone 2\" menjadi \"Laporan Akhir\", dengan bulan dan tahun yang baru],
    [Hapus Lembar Status], [Lembar Status hanya dipakai di Milestone 2],
    [Lengkapi Bab 3 dan Bab 4], [Tambahkan fitur yang selesai di Minggu 13--16 dan hasil ujinya],
    [Tulis Bab 4.6], [Bandingkan hasil akhir dengan kriteria keberhasilan di Bab 1.5],
    [Tulis Bab 5.4 dan Bab 5.5], [Kesimpulan, lalu pelajaran dan saran. Tulis juga masukan dari Demo Day dan apa yang tim lakukan setelahnya],
    [Lengkapi Bab 5.1--5.3], [Rencana dan hasilnya, kontribusi anggota, perubahan dan risiko sampai akhir],
    [Tambah logbook Minggu 13--17], [Di Lampiran B],
    [Perbarui lampiran], [Tangkapan layar (A), dokumen rujukan (C), dokumen tambahan dosen (D), daftar tautan (E), catatan model ML (F, TI Semester 5), catatan kueri (G, Semester 3), dan pernyataan pemakaian AI (H)],
  )]
  , kind: table
  )

Beri nomor setiap tabel, gambar, dan potongan kode, lalu sebut di teks. Tautan ke situs atau berkas lain mengikuti aturan di SOP Milestone 2 Bagian 13.

#strong[Demo.] Hadir pada hari dan sesi kelas Anda di Jadwal Demo Day PBL. #strong[Demo wajib langsung] (#emph[live];): jalankan dan tunjukkan aplikasinya saat sesi demo. Video tidak menggantikan demo.

== 7. Buku Manual
<buku-manual>
Buku manual adalah petunjuk memakai produk tim Anda. Tulis untuk #strong[pengguna atau mitra];, bukan untuk dosen. Orang yang baru pertama kali melihat produk harus bisa memakainya hanya dengan membaca buku ini.

#strong[Bentuk.] Satu berkas PDF. Desain bebas dan jumlah halaman tidak dibatasi. Biasanya 10 sampai 25 halaman sudah cukup.

#block(sticky: true)[#strong[Isi wajib.]]

#figure(
  align(left)[#table(
    columns: (30%, 70%),
    align: (auto,auto,),
    table.header([Bagian], [Isi],),
    table.hline(),
    [Sampul], [Nama produk, nama tim, kelas, bulan dan tahun],
    [Pengantar], [Gunanya produk dan siapa yang memakainya],
    [Cara membuka produk], [Perangkat atau peramban yang dibutuhkan, alamat aplikasi atau cara memasang APK, dan cara masuk],
    [Peran dan akun uji], [Jenis pengguna dan akun contoh untuk tiap jenis. Jangan tulis kata sandi akun sungguhan],
    [Alur utama], [Langkah dari awal sampai selesai, dengan tangkapan layar],
    [Petunjuk tiap fitur utama], [Untuk tiap fitur: gunanya, langkahnya, dan tangkapan layar],
    [Kalau ada masalah], [Pesan galat atau kendala yang sering muncul, dan cara mengatasinya],
    [Kontak], [Cara menghubungi tim],
  )]
  , kind: table
  )

#strong[Buku sudah lengkap bila:] semua fitur utama dibahas, tangkapan layar diambil dari versi akhir, dan alamat serta akun uji masih bisa dipakai.

== 8. Poster
<poster>
Poster Anda harus membuat orang mengerti produk tim dalam sekali lihat.

#strong[Bentuk.] PDF #strong[ukuran A2 tegak] (42 × 59,4 cm), siap cetak, resolusi minimal 150 dpi pada ukuran cetak. Desain bebas. Anda boleh menambahkan salinan poster berformat PNG agar mudah dilihat. Poster tidak wajib dicetak.

#block(sticky: true)[#strong[Isi wajib.]]

- Judul produk dan satu kalimat penjelasannya.
- Nama tim, kelas, dan program studi.
- Masalahnya, lalu solusi dari produk tim.
- Fitur utama dengan tangkapan layar.
- Teknologi yang dipakai.
- Ringkasan hasil, misalnya hasil uji atau pendapat pengguna.
- Mitra atau pengguna, bila ada.
- Kode QR ke video promosi atau alamat aplikasi.
- Logo dan nama institusi.

== 9. Video Promosi
<video-promosi>
Video promosi mengenalkan produk tim kepada calon pengguna dengan cara yang menarik.

#strong[Bentuk.] Tautan #strong[YouTube #emph[unlisted];];. Video seperti ini tidak muncul di pencarian, tetapi bisa dibuka siapa saja yang punya tautannya. Lamanya bebas. Saran saja: buat singkat supaya orang menontonnya sampai selesai.

#block(sticky: true)[#strong[Isi wajib.]]

- Masalah yang dialami pengguna.
- Produk yang sedang dipakai, bukan hanya gambar diam.
- Manfaatnya bagi pengguna.
- Nama produk dan nama tim.

#block(sticky: true)[#strong[Aturan.]]

+ Pastikan tautan bisa dibuka #strong[tanpa login] dan video tidak Anda ubah menjadi privat.
+ Suara jelas dan tulisan di layar bisa dibaca.
+ Pakai hanya musik, gambar, dan potongan video yang boleh dipakai. Sebut sumbernya bila perlu.
+ Minta izin orang yang muncul di video. Jangan tampilkan data pribadi pengguna.
+ Jangan hapus video atau jadikan privat sebelum nilai akhir keluar.

== 10. Repositori dan Slide
<repositori-dan-slide>
#strong[Repositori kode.] Kirim tautan repositori Git dengan #emph[tag] `milestone-3`. #emph[Tag] adalah penanda pada versi akhir kode. Repositori tim berisi:

+ Berkas `README`: cara menjalankan produk dan akun uji.
+ Semua kode sumber, #strong[tanpa] rahasia seperti kata sandi, kunci API, atau berkas `.env`.
+ Akses yang bisa dibuka oleh dosen kelas Anda.

#strong[Slide presentasi.] Kumpulkan slide yang tim pakai saat demo dalam satu PDF.

== 11. Penilaian 360 Putaran Kedua
<penilaian-360-putaran-kedua>
Kontribusi Anda diperiksa sekali lagi lewat form Penilaian 360.

=== Cara mengisi
<cara-mengisi>
Caranya sama dengan SOP Milestone 2 Bagian 9.3.

- Isi sendiri, satu kali, dengan akun Polinema.
- Beri nilai untuk diri sendiri dan tiap teman setim pada empat hal: kontribusi pekerjaan; tanggung jawab dan ketepatan waktu; kerja sama dan komunikasi; serta kehadiran dan keterlibatan dalam rapat.
- Bagikan 100 poin kontribusi kepada semua anggota, termasuk diri sendiri.

Form dibuka Senin 14 Desember 2026 dan ditutup bersamaan dengan batas akhir. Tautannya diumumkan di grup WhatsApp PBL dan folder dokumen PBL.

=== Bagaimana kontribusi Anda diperiksa
<bagaimana-kontribusi-anda-diperiksa>
- Jawaban Anda rahasia. Hanya dosen PBL kelas Anda yang memakainya, dan tidak ditulis di laporan.
- Setiap dosen mata kuliah menghitung rata-rata poin yang Anda terima dari teman setim (penilaian diri sendiri tidak dihitung).
- Dosen membandingkan angka itu dengan perkiraan kontribusi di Bab 5.2, logbook, dan riwayat repositori.
- Jika selisihnya dengan angka di Bab 5.2 lebih dari 15 poin, tim diminta menjelaskan sebabnya.
- Dosen memutuskan apakah nilai kontribusi perlu disesuaikan.

Isi tabel kontribusi di Bab 5.2 bersama tim, dengan bukti yang bisa diperiksa.

== 12. Pilihan dan Kondisi Tim
<pilihan-dan-kondisi-tim>
#figure(
  align(left)[#table(
    columns: (30%, 70%),
    align: (auto,auto,),
    table.header([Jika], [Yang Anda lakukan],),
    table.hline(),
    [Ingin mengganti demo dengan video], [Tidak bisa. Semua kelas wajib demo langsung (#emph[live];) pada hari dan sesi sesuai Jadwal Demo Day PBL],
    [Aplikasi tidak bisa jalan di kelas], [Bicarakan dengan dosen kelas #strong[sebelum] jadwal demo, supaya ada jalan keluar, misalnya menjalankannya dari laptop tim. Demo tetap dilakukan secara langsung],
    [Ada anggota tidak aktif atau keluar], [Catat di tabel kontribusi beserta buktinya, dan beri tahu dosen rujukan kelas sebelum batas akhir],
    [Berkas lebih dari 100 MB], [Perkecil ukurannya, atau kirim tautannya sesuai SOP Milestone 2 Bagian 13 dan tulis tautan itu di kolom catatan form],
    [Akan terlambat mengumpulkan], [Hubungi dosen rujukan kelas #strong[sebelum] batas akhir. Terlambat tanpa kabar diproses sesuai aturan mata kuliah],
  )]
  , kind: table
  )

== 13. Langkah Pengumpulan
<langkah-pengumpulan>
+ #strong[Lengkapi laporan.] Ubah Laporan Milestone 2 menjadi laporan akhir (Bagian 6).
+ #strong[Buat buku manual, poster, dan video] sesuai Bagian 7 sampai 9.
+ #strong[Siapkan repositori dan slide] (Bagian 10). Pastikan #emph[tag] `milestone-3` sudah dibuat.
+ #strong[Ikuti demo] pada hari dan sesi kelas Anda di Jadwal Demo Day PBL (14--18 Desember 2026). Catat masukannya, tulis di Bab 5.5, lalu perbaiki laporan, kode, atau dokumen lain bila perlu.
+ #strong[Isi Penilaian 360 putaran kedua dan survei pelaksanaan PBL.] Setiap anggota mengisi keduanya sendiri (Bagian 5 dan 11).
+ #strong[Coba semua tautan] di mode #emph[incognito] (jendela penyamaran, tanpa login): video, repositori, dan alamat aplikasi.
+ #strong[Periksa kelengkapan] memakai daftar di Bagian 14.
+ #strong[Simpan dokumen sebagai PDF] dengan nama sesuai Bagian 5. Tiap berkas paling besar 100 MB.
+ #strong[Unggah lewat Google Form Milestone 3] paling lambat Jumat 25 Desember 2026, pukul 23.59 WIB. Tautannya diumumkan di grup WhatsApp PBL dan folder dokumen PBL. Ketua Tim mengunggah empat PDF dan menulis tautan repositori dan video.

== 14. Daftar Periksa Kelengkapan
<daftar-periksa-kelengkapan>
#par(hanging-indent: 1.6em)[☐#h(0.7em)Laporan akhir: sampul berjudul \"Laporan Akhir\", Lembar Status sudah dihapus, Bab 1--5 lengkap (termasuk 4.6, 5.4, dan 5.5), logbook Minggu 13--17 ada, dan lampiran sudah diperbarui.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Semester 5: QA akhir ada di Bab 4. TI Semester 5: evaluasi akhir model ML ada di Lampiran F.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Buku manual berisi semua bagian di Bagian 7 dan membahas semua fitur utama.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Poster ukuran A2 tegak, PDF siap cetak, dan berisi semua isi wajib di Bagian 8.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Video promosi sudah ada di YouTube (#emph[unlisted];), bisa dibuka tanpa login, dan berisi isi wajib di Bagian 9.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Slide presentasi dalam satu PDF.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Repositori punya #emph[tag] `milestone-3` dan `README`, dan tidak berisi rahasia.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Semua anggota sudah mengisi Penilaian 360 putaran kedua.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Semua anggota sudah mengisi survei pelaksanaan PBL (wajib, di luar tujuh dokumen).]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Semua tautan sudah dicoba di mode #emph[incognito];.]

#par(hanging-indent: 1.6em)[☐#h(0.7em)Nama berkas sesuai Bagian 5 dan tiap berkas paling besar 100 MB.]


== 15. Etika Akademik, Hak Cipta, dan Privasi
<etika-akademik-hak-cipta-dan-privasi>
- Aturan keaslian karya dan pemakaian AI mengikuti RPP PBL. Anda boleh memakai AI sebagai alat bantu, tetapi Anda harus paham dan bisa menjelaskan hasilnya. Tulis pemakaian AI di Lampiran H laporan.
- Pakai hanya musik, gambar, huruf, dan potongan video yang boleh dipakai di poster, video, dan buku manual. Sebut sumbernya bila perlu.
- Jangan tampilkan data pribadi pengguna atau mitra (nama, nomor telepon, email, foto) tanpa izin mereka. Pakai data contoh, atau ganti data aslinya dengan data palsu.
- Jangan menaruh kata sandi, kunci API, atau rahasia lain di buku manual, poster, video, laporan, atau repositori.

== 16. Kontak
<kontak>
Dosen rujukan kelas: lihat daftar di folder dokumen PBL.

Koordinator PBL: Dian Hanifudin Subhi, S.Kom., M.Kom. (dhanifudin\@polinema.ac.id)

Folder dokumen PBL: https:\/\/drive.google.com/drive/folders/1ihojXCwWLVCHyIHmGIm5OHN0xkZ8PXPU?usp=sharing
