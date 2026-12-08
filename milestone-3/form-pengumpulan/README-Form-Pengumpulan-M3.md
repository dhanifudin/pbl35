# Form Pengumpulan Milestone 3 (Final)

Berkas `Buat-Form-Pengumpulan-M3.gs` membuat Google Form pengumpulan dokumen akhir PBL secara otomatis, sesuai `../SOP-Milestone-3-PBL.md` (Bagian 5, 13, dan 14). Batas akhir pengumpulan: **Jumat 25 Desember 2026, pukul 23.59 WIB**. Penilaian 360 putaran kedua memakai form terpisah (lihat `../../milestone-2/penilaian-360/`).

## Langkah

1. Buka https://script.google.com dengan akun Polinema koordinator, lalu buat proyek baru.
2. Tempel isi `Buat-Form-Pengumpulan-M3.gs`, jalankan `buatFormPengumpulanM3`, dan beri izin.
3. Tautan form untuk peserta dan tautan edit muncul di Execution log.
4. **Tambahkan empat pertanyaan unggah berkas secara manual**, karena Apps Script tidak bisa membuatnya. Di tautan edit form, buka bagian "Berkas", lalu untuk tiap berkas klik "Tambahkan pertanyaan" dan ubah jenisnya menjadi "Upload file":

   | Judul pertanyaan | Keterangan |
   |---|---|
   | Berkas Laporan Akhir (PDF) | Wajib diisi |
   | Berkas Buku Manual (PDF) | Wajib diisi |
   | Berkas Poster A2 (PDF) | Wajib diisi |
   | Berkas Slide Presentasi (PDF) | Wajib diisi |

   Untuk keempatnya: jenis berkas yang diizinkan hanya PDF, jumlah maksimum 1 berkas, ukuran maksimum **100 MB** (pilihan ukuran di Google Forms: 1 MB, 10 MB, 100 MB, 1 GB, 10 GB). Seret keempatnya ke posisi tepat di bawah judul bagian "Berkas", sebelum "Pernyataan kelengkapan".
5. Buka tab Tanggapan, hubungkan ke Google Sheets, dan simpan lembar tanggapan.
6. Kirim satu tanggapan uji, pastikan keempat PDF dan kedua tautan bisa dibuka, lalu hapus tanggapan uji.
7. Bagikan hanya tautan peserta. Hanya koordinator PBL yang punya akses edit. Umumkan tautan peserta di grup WhatsApp PBL (isi tautan pada `sosialisasi/Pengumuman-Form-Milestone-3.md`) dan taruh di folder dokumen PBL. SOP tidak perlu diubah.

## Isi form

- **Identitas tim:** Program Studi, Tingkat dan Semester, Kelas (32 kelas), Nama Tim, Judul Produk, Nama dan NIM Ketua Tim (NIM 12 digit).
- **Tautan:** repositori kode (Git, dengan tag `milestone-3`) dan video promosi (hanya tautan YouTube).
- **Berkas:** empat PDF (ditambahkan manual), lalu pernyataan kelengkapan (sembilan butir, semuanya wajib dicentang) dan catatan tambahan.

## Pengaturan yang dipakai

- Email dikumpulkan, jawaban boleh diubah sampai form ditutup, dan tidak ada batas satu tanggapan per akun (satu tim satu jawaban; entri ganda diperiksa dengan kombinasi Kelas dan Nama Tim, pakai entri terbaru).
- Pertanyaan unggah berkas mewajibkan peserta masuk dengan akun Google. Atur juga pembatasan ke akun Polinema di Pengaturan form.
- Form tidak ditutup otomatis. Setelah batas akhir, matikan "Menerima tanggapan" di tab Tanggapan. Tanggal 25 Desember adalah hari libur nasional, jadi form tetap terbuka sampai pukul 23.59. Untuk tim yang menghubungi koordinator sebelum batas akhir, aktifkan kembali sementara atau terima berkasnya lewat jalur lain, sesuai aturan mata kuliah.

## Pemeriksaan kelengkapan oleh koordinator

Setelah batas akhir, periksa tiap tanggapan (SOP Bagian 15): ketujuh hal di SOP Bagian 5 ada, berformat benar, dan bisa dibuka. Beri hasil **Lengkap** atau **Perlu dilengkapi** secara tertulis. Penilaian 360 putaran kedua diperiksa di lembar tanggapan form terpisah.

## Daftar periksa sebelum membagikan

- [ ] Empat pertanyaan unggah berkas sudah ditambahkan: wajib, hanya PDF, 1 berkas, 100 MB.
- [ ] Tanggapan uji terkirim, berkasnya terbaca, lalu tanggapan uji dihapus.
- [ ] Lembar tanggapan terhubung dan hanya koordinator yang punya akses.
- [ ] Tautan peserta ada di pengumuman grup WhatsApp dan di folder dokumen PBL.
