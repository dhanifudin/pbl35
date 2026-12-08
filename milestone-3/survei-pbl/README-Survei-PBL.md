# Survei Pelaksanaan PBL (Mahasiswa)

`Buat-Form-Survei-PBL.gs` membuat Google Form survei yang wajib diisi setiap mahasiswa menurut `../SOP-Milestone-3-PBL.md` (Bagian 5). Survei dibuka **Senin 14 Desember 2026** dan ditutup bersama batas akhir, **Jumat 25 Desember 2026, pukul 23.59 WIB**.

## Isi

Versi singkat dari survei monev mahasiswa (`monev/Survei-Monev-PBL-Mahasiswa.md` dan form yang dipakai), sekitar 5 menit:

- persetujuan, program studi dan semester, lalu bagian khusus kelompoknya: kelas, dan empat kisi per mata kuliah PBL (tugas bagian dari proyek, materi tepat waktu, bentuk tugas utama, porsi nilai PBL);
- pengalaman PBL, delapan butir pelaksanaan, tiga butir koordinasi dosen, tenggat bertabrakan dan kendala yang baru diketahui saat review, frekuensi konsultasi, beban, kendala materi;
- lima butir manfaat, hal baik, hal yang perlu diperbaiki, dan saran.

Butir kegiatan dosen per mata kuliah, pertanyaan pemahaman, waktu respons dosen, dan inisiatif konsultasi **tidak ditanyakan**, supaya form singkat. Akibatnya, angka-angka itu tidak bisa dibandingkan dengan survei sebelumnya. Teks butir yang dipertahankan sama dengan survei sebelumnya.

## Langkah

1. Buka https://script.google.com dengan akun Polinema koordinator, buat proyek baru, tempel isi berkas `.gs`, jalankan `buatFormSurveiPBL`, dan beri izin.
2. Coba form untuk **keempat** kelompok (TI dan SIB, Semester 3 dan 5): setelah memilih kelompok, harus muncul bagian kelompok itu lalu bagian umum, tanpa melewati bagian kelompok lain. Hapus tanggapan uji.
3. Hubungkan tanggapan ke Google Sheets.
4. Umumkan tautan peserta di grup WhatsApp PBL dan taruh di folder dokumen PBL.
5. Setelah batas akhir, matikan "Menerima tanggapan".

## Privasi dan pengingat

- Email dikumpulkan hanya untuk satu tanggapan per orang dan untuk mengingatkan yang belum mengisi.
- Buat daftar yang belum mengisi dari kolom email saja, lalu **hapus atau pisahkan kolom email** sebelum menganalisis jawaban.
- Sasaran respons: minimal 70% di setiap kelas. Isi bersama di kelas sekitar 10 menit lewat kode QR bila memungkinkan.
- Skrip `monev/laporan/analyze_monev.py` dibuat untuk bentuk survei lama, jadi tidak bisa langsung membaca hasil survei ini.
