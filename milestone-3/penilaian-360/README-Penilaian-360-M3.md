# Form Penilaian 360 Putaran Kedua (Milestone 3)

Berkas `Buat-Form-Penilaian-360-M3.gs` membuat Google Form Penilaian 360 putaran kedua dan **Rekap otomatis** untuk dosen, sesuai `../SOP-Milestone-3-PBL.md` (Bagian 5 no. 7 dan Bagian 11). Skrip ini turunan skrip Milestone 2 (`../../milestone-2/penilaian-360/`) dengan dua perbedaan:

1. **Cakupan:** peserta menilai kontribusi sepanjang proyek sampai Milestone 3, dengan perhatian khusus pada Minggu 13–17 (fitur akhir, laporan akhir, buku manual, poster, video, demo, perbaikan setelah Demo Day).
2. **Perbandingan dengan putaran 1:** Rekap Mahasiswa memuat Poin 360 putaran 1 dan perubahannya, lalu menandai perubahan besar.

Form dibuka **Senin 14 Desember 2026** dan ditutup **Jumat 25 Desember 2026, pukul 23.59 WIB** (bersamaan dengan batas akhir pengumpulan). Struktur form, aturan pengisian, pengenalan tim dan nama, serta penanda lama sama dengan Milestone 2; lihat README Milestone 2 untuk rinciannya.

## Langkah

1. Buka https://script.google.com dengan akun Polinema koordinator dan buat **proyek baru** (bukan proyek Milestone 2, karena ID form dan Rekap disimpan di Script Properties proyek). Tempel isi `Buat-Form-Penilaian-360-M3.gs`.
2. Buka spreadsheet "Rekap Penilaian 360 PBL (Milestone 2)", salin ID-nya (bagian antara `/d/` dan `/edit` pada tautan), lalu isikan ke `REKAP_PUTARAN_1_ID`. Bila dikosongkan, perbandingan dilewati dan Rekap sama seperti Milestone 2. Akun skrip harus punya akses baca ke spreadsheet itu.
3. Salin juga `ALIAS_TIM` dan `ALIAS_NAMA` dari proyek Milestone 2 bila sudah dipakai, agar nama yang sudah dikoreksi tetap cocok.
4. Pastikan `BATAS_AKHIR_360` dan daftar `KELAS_360` sudah benar, jalankan `buatFormPenilaian360`, dan beri izin. Execution log memuat tautan form peserta, tautan edit, spreadsheet data mentah (hanya koordinator), dan spreadsheet Rekap.
5. Jalankan `pasangTrigger` satu kali.
6. Kirim satu tanggapan uji (empat anggota), pastikan Rekap terisi, hapus tanggapan uji dari data mentah, lalu jalankan `hitungRekap` lagi.
7. Bagikan tautan peserta di grup WhatsApp PBL dan folder dokumen PBL pada 14 Desember 2026.
8. Setelah tanggapan masuk, periksa tab **Rekap Tim** dan kolom Penanda, koreksi lewat `ALIAS_TIM` dan `ALIAS_NAMA`, lalu jalankan `hitungRekap`.
9. Untuk dosen, jalankan `salinPerKelas` dan bagikan tautan baca-saja per kelas. Jangan bagikan data mentah atau Rekap utama.

## Tambahan pada Rekap

Tab **Rekap Mahasiswa** mendapat empat kolom setelah Poin 360:

| Kolom | Arti |
|---|---|
| Poin 360 putaran 1 | Poin 360 anggota di Rekap Milestone 2 |
| Perubahan Poin 360 | Poin 360 putaran 2 dikurangi putaran 1 |
| Poin rekan putaran 1 | Rerata poin dari rekan di putaran 1 |
| Skor 360 putaran 1 | Skor 360 (skala 1–5) di putaran 1 |

**Penilaian diri tidak dihitung.** Sesuai SOP Bagian 11, `BOBOT_DIRI` bernilai 0: Skor 360 dan Poin 360 hanya dari teman setim. Penilaian diri tetap tampil di kolom Nilai diri dan Poin diri untuk dibandingkan. Rekap Milestone 2 menghitung penilaian diri (bobot 1), jadi perbandingan dengan putaran 1 hanya petunjuk kasar.

Pencocokan dengan putaran 1: tim dicocokkan per kelas lewat nama tim (sama atau mirip). Bila nama tim berubah, tim dicocokkan lewat anggota yang sama (minimal separuh anggota). Nama anggota dicocokkan dengan aturan yang sama seperti pengenalan nama di Rekap. Ambang ada pada `AMBANG.perubahan`.

Penanda baru (juga ada di tab Penanda):

| Penanda | Arti dan tindakan |
|---|---|
| Naik tajam / Turun tajam | Poin 360 berubah lebih dari 15 poin dibanding putaran 1. Baca uraian pekerjaan, bandingkan dengan Bab 5.2 laporan, logbook, dan riwayat repositori |
| Tidak ada di putaran 1 | Tim ditemukan di putaran 1 tetapi anggota ini tidak. Periksa ejaan nama atau tambahkan ke `ALIAS_NAMA` |

Tim yang tidak ditemukan di putaran 1 tidak diberi kolom perbandingan dan tidak ditandai. Penanda hanya petunjuk untuk diperiksa, bukan kesimpulan.

## Daftar periksa sebelum membagikan

- [ ] Proyek Apps Script baru, `REKAP_PUTARAN_1_ID` terisi, dan akses baca ke Rekap putaran 1 ada.
- [ ] Tanggapan uji terkirim, Rekap terisi, kolom putaran 1 terisi, lalu tanggapan uji dihapus.
- [ ] Pembatasan akun Polinema diatur di Pengaturan form bila akun skrip bukan Workspace Polinema.
- [ ] Hanya koordinator yang punya akses edit form dan data mentah.
- [ ] Tautan peserta diumumkan di grup WhatsApp PBL dan folder dokumen PBL pada 14 Desember 2026.
