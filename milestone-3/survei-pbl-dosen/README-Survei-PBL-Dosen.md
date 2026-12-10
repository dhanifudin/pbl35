# Survei Pelaksanaan PBL untuk Dosen

`Buat-Form-Survei-PBL-Dosen.gs` membuat Google Form survei untuk dosen pengampu PBL, pasangan survei mahasiswa di `../survei-pbl/`.

**Tujuan:** bahan bagi manajemen jurusan untuk memeriksa pelaksanaan PBL dari sudut pandang dosen pengampu. Hasil dilaporkan kepada manajemen jurusan hanya dalam bentuk gabungan (agregat).

**Isi diadopsi dari survei monev dosen sebelumnya** (`../../monev/Survei-Monev-PBL-Dosen.md` dan `../../monev/Prompt-Claude-Chrome-Form-Dosen.md`). Kode butir, teks pertanyaan, dan pilihan jawaban sama, sehingga hasilnya sebanding. Penyesuaian hanya judul, batas akhir (**Jumat 25 Desember 2026, pukul 23.59 WIB**, `BATAS_AKHIR_SURVEI_DOSEN`), dan rujukan "menuju Milestone 2" yang diganti "untuk semester berikutnya". Sekitar 8 menit.

## Isi

1. **Persetujuan dan identitas:** persetujuan privasi, program studi, semester, mata kuliah (13 pilihan), kelas, pengalaman mengampu PBL. Email dikumpulkan otomatis.
2. **Opini tentang pelaksanaan PBL:** kisi skala 1–5 dengan 12 pernyataan (O1 sampai O12), serta mata kuliah yang paling membantu dan paling perlu diselaraskan (M1, M2; maks. 2).
3. **Opini tentang manfaat PBL:** kisi 5 pernyataan (L1 sampai L5).
4. **Hal yang baik dan yang perlu diperbaiki:** hal paling baik (G1, maks. 3), hal paling bermasalah (P1, maks. 3), dampak (P2), beban mengampu (P3), saran perbaikan konkret (P4), dan praktik yang dipertahankan (G2, opsional).

## Langkah

1. Buka https://script.google.com dengan akun Polinema koordinator, buat proyek baru, tempel isi `.gs`, jalankan `buatFormSurveiPBLDosen`, dan beri izin. Konstanta dan fungsi memakai akhiran `_DOSEN` / `Dosen`, jadi berkas ini boleh berada di proyek yang sama dengan skrip lain di folder `milestone-3`.
2. Kirim satu tanggapan uji, pastikan semua bagian tampil, lalu hapus tanggapan uji.
3. Hubungkan tanggapan ke Google Sheets.
4. Bagikan tautan peserta di grup WhatsApp dosen PBL.
5. Setelah batas akhir, matikan "Menerima tanggapan".

## Privasi

Email dikumpulkan hanya untuk satu tanggapan per dosen dan untuk mengingatkan yang belum mengisi. Pisahkan atau hapus kolom email sebelum analisis; laporkan hanya hasil gabungan.
