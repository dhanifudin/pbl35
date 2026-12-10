# Survei Pelaksanaan PBL untuk Dosen

`Buat-Form-Survei-PBL-Dosen.gs` membuat Google Form survei untuk dosen pengampu PBL, pasangan survei mahasiswa di `../survei-pbl/`. Versi ringkas dari `../../monev/Survei-Monev-PBL-Dosen.md`, sekitar 8 menit. **Tujuan:** bahan bagi manajemen jurusan untuk memeriksa pelaksanaan PBL dari sudut pandang dosen pengampu (alur, jadwal, bimbingan, penilaian, koordinasi, beban mengampu, dan dukungan jurusan), lalu memperbaikinya di semester berikutnya. Hasil dilaporkan kepada manajemen jurusan dalam bentuk gabungan. Batas akhir bawaan: **Jumat 25 Desember 2026, pukul 23.59 WIB** (`BATAS_AKHIR_SURVEI_DOSEN`).

## Isi

- **Persetujuan dan identitas:** program studi, semester, mata kuliah, kelas yang diampu, pengalaman mengampu PBL (C0, I2 sampai I6).
- **Pelaksanaan PBL:** dua belas pernyataan skala 1–5 (O1 sampai O12, sama dengan survei monev dosen), empat pernyataan tentang Milestone 3 (Penilaian 360, dokumen akhir, Demo Day, beban form), serta mata kuliah yang paling membantu dan yang paling perlu diselaraskan (M1, M2).
- **Dukungan jurusan dan pengelolaan:** lima pernyataan skala 1–5 (J1 sampai J5: informasi koordinator, pengakuan beban mengampu, jadwal dan ruang, ruang dan anggaran, tindak lanjut masukan) dan satu isian wajib J6 tentang hal yang perlu diputuskan atau disediakan jurusan. Butir J adalah butir baru, khusus untuk manajemen.
- **Manfaat, hal baik, dan perbaikan:** lima pernyataan manfaat (L1 sampai L5), hal paling baik (G1, maks. 3), hal paling bermasalah (P1, maks. 3), dampak (P2), beban mengampu (P3), saran konkret (P4), dan praktik yang dipertahankan (G2).

Kode butir O, L, G, dan P sama dengan survei monev dosen dan sebanding dengan survei mahasiswa, sehingga hasil dosen dan mahasiswa bisa dibandingkan. Empat pernyataan Milestone 3 adalah butir baru.

## Langkah

1. Buka https://script.google.com dengan akun Polinema koordinator, buat proyek baru, tempel isi `.gs`, jalankan `buatFormSurveiPBLDosen`, dan beri izin. Konstanta dan fungsi memakai akhiran `_DOSEN` / `Dosen`, jadi file ini boleh berada di proyek yang sama dengan skrip lain di folder `milestone-3`.
2. Kirim satu tanggapan uji, pastikan semua halaman tampil, lalu hapus tanggapan uji.
3. Hubungkan tanggapan ke Google Sheets.
4. Bagikan tautan peserta di grup WhatsApp dosen PBL.
5. Setelah batas akhir, matikan "Menerima tanggapan".

## Privasi

Email dikumpulkan hanya untuk satu tanggapan per dosen dan untuk mengingatkan yang belum mengisi. Pisahkan atau hapus kolom email sebelum analisis; laporkan hanya hasil gabungan.
