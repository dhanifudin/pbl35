"""
Rubrik penilaian Final (Milestone 3) mata kuliah Pemrograman Web Lanjut (PWL), SIB Semester 5, kelas A-D.

Satu berkas Excel yang menilai seluruh proses PBL pada tahap akhir, dari dokumentasi sampai implementasi,
untuk tim dan untuk tiap mahasiswa:
  - Petunjuk, Rubrik Tim (13 kriteria dalam tiga kelompok), Rubrik Individu (4 kriteria)
  - SIB-3A .. SIB-3D: lembar penilaian per kelas (tim, mahasiswa, pemeriksaan kontribusi)
  - Rekap: ringkasan per kelas

Nilai Akhir mahasiswa = porsi tim x Nilai Tim + porsi individu x Nilai Individu (bawaan 30:70, dapat diubah
di sheet Petunjuk). Pemeriksaan kontribusi mengikuti SOP Milestone 3, Bagian 11.

Jalankan dari akar repositori:
    uv run --with openpyxl python xlsx/gen_rubrik_pwl_final.py [berkas_keluaran.xlsx]
        [--daftar-kelas FOLDER] [--kelompok-3a "Kelompok PBL SIB 3A.xlsx"]

Nama tim dan judul produk dibaca dari docs/Pengumpulan Proposal PBL (Jawaban).xlsx (semester 5, kelas A-D).
Tanpa opsi, nama mahasiswa dan NIM dikosongkan (sel kuning). Daftar mahasiswa tidak disimpan di repositori
(repositori ini publik). Untuk mengisinya, arahkan --daftar-kelas ke folder berisi "PWL SIB-3A.pdf" sampai
"PWL SIB-3D.pdf" (daftar kelas dari SIAKAD); hanya NIM dan nama yang dibaca, nilai diabaikan. Opsi
--kelompok-3a mengisi kolom Tim untuk kelas 3A dari berkas pembagian kelompok. Simpan hasilnya di luar Git.
"""
import re
import subprocess
import sys
from pathlib import Path

import openpyxl
from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rubrik_common import (  # noqa: E402
    COLOR_BAD, COLOR_BAD_TEXT, COLOR_BORDER, FILL_COMPUTED, FILL_HEADER, FILL_SECTION, FONT_BODY,
    FONT_COMPUTED, FONT_HEADER, FONT_LABEL, FONT_SECTION, FONT_TITLE, FONT_SUBTITLE, ROOT,
)

SUMBER_TIM = ROOT / "docs" / "Pengumpulan Proposal PBL (Jawaban).xlsx"
KELAS = ["A", "B", "C", "D"]
MAKS_TIM = 8
MAKS_MHS = 40
LEVEL = ["Level 1 (Sangat Kurang)", "Level 2 (Kurang)", "Level 3 (Cukup)", "Level 4 (Baik)", "Level 5 (Sangat Baik)"]

# (kelompok, kriteria, bobot %, bukti yang diperiksa, [level 1..5])
TIM = [
    ("Dokumentasi", "Laporan akhir", 10,
     "PDF laporan: sampul, Bab 1-5 (termasuk 4.6, 5.4, 5.5), logbook Minggu 13-17, Lampiran A-H",
     ["Laporan tidak ada, atau sebagian besar bab kosong.",
      "Banyak bab atau lampiran wajib belum ada. Bab 4.6 dan 5.4-5.5 belum ditulis.",
      "Bab 1-5 ada, tetapi ada bagian wajib yang kurang (misalnya logbook, Bab 4.6, atau lampiran). Hasil belum dibandingkan dengan kriteria di Bab 1.5.",
      "Semua bab dan lampiran wajib ada. Hasil dibandingkan dengan Bab 1.5. Ada kekurangan kecil pada penjelasan atau penomoran tabel dan gambar.",
      "Semua bab dan lampiran wajib lengkap dan sesuai dengan produk akhir. Hasil dibandingkan dengan Bab 1.5 secara jujur, termasuk kekurangannya. Masukan Demo Day dan tindak lanjutnya tertulis."]),
    ("Dokumentasi", "Buku manual", 10,
     "PDF buku manual. Coba ikuti langkahnya dari awal, memakai akun uji yang tertulis",
     ["Buku manual tidak ada, atau tidak bisa dipakai untuk menjalankan produk.",
      "Hanya sebagian kecil fitur dibahas, tanpa tangkapan layar atau akun uji. Sulit diikuti.",
      "Bagian utama ada, tetapi beberapa fitur utama atau masalah umum belum dibahas. Sebagian tangkapan layar bukan dari versi akhir.",
      "Semua bagian wajib dan semua fitur utama ada, dengan tangkapan layar. Pengguna baru bisa mengikuti dengan sedikit kebingungan.",
      "Lengkap dan ditulis untuk pengguna, bukan untuk dosen. Alur dari awal sampai selesai bisa diikuti tanpa bantuan. Alamat dan akun uji masih berfungsi. Masalah umum dan kontak tim ada."]),
    ("Dokumentasi", "Poster", 5,
     "PDF poster: ukuran, resolusi, isi wajib (SOP Milestone 3 Bagian 8)",
     ["Poster tidak ada, atau bukan PDF.",
      "Ukuran atau resolusi tidak sesuai, dan banyak isi wajib tidak ada.",
      "Berukuran A2 tegak, tetapi isi wajib baru sebagian atau tata letaknya kurang jelas.",
      "Isi wajib hampir lengkap, tata letak jelas, resolusi memadai untuk dicetak.",
      "A2 tegak, resolusi minimal 150 dpi, semua isi wajib ada (masalah, solusi, fitur dengan tangkapan layar, teknologi, hasil, kode QR, logo). Pesan dipahami dalam sekali lihat."]),
    ("Dokumentasi", "Video promosi", 5,
     "Tautan YouTube: buka tanpa login (mode incognito), tonton sampai selesai",
     ["Video tidak ada, atau tautan tidak bisa dibuka.",
      "Video bisa dibuka, tetapi hanya gambar diam dan tidak menunjukkan produk.",
      "Menunjukkan produk, tetapi masalah atau manfaat tidak jelas. Suara atau tulisan di layar sulit dipahami.",
      "Memuat masalah, produk yang sedang dipakai, manfaat, serta nama produk dan tim. Suara dan tulisan cukup jelas.",
      "Menarik dan ringkas, semua isi wajib ada, bisa dibuka tanpa login. Musik dan gambar sah dipakai, dan tidak menampilkan data pribadi."]),
    ("Dokumentasi", "Slide presentasi", 5,
     "PDF slide dan penyajiannya saat demo",
     ["Slide tidak ada.",
      "Slide tidak sesuai dengan demo, atau hanya berisi teks panjang.",
      "Slide ada, tetapi urutannya kurang jelas dan sebagian isi penting hilang.",
      "Slide berurutan dan memuat masalah, solusi, fitur, serta hasil.",
      "Slide ringkas dan visual, mengikuti alur demo, memuat arsitektur, hasil uji, dan pelajaran. Dikumpulkan dalam satu PDF."]),
    ("Implementasi", "Kelengkapan fitur dan alur utama", 15,
     "Demo langsung, Bab 3 laporan, buku manual. Bandingkan dengan cakupan di proposal",
     ["Aplikasi tidak bisa dijalankan, atau alur utama gagal.",
      "Hanya sebagian kecil fitur sesuai cakupan proposal. Banyak alur gagal.",
      "Fitur utama berjalan, tetapi beberapa peran atau alur belum lengkap.",
      "Fitur sesuai cakupan dan peran. Sebagian besar alur tuntas dengan validasi yang berjalan.",
      "Semua fitur dan peran sesuai cakupan. Alur dari awal sampai akhir tuntas, data konsisten, dan kasus tepi ditangani."]),
    ("Implementasi", "Kode dan arsitektur Laravel", 10,
     "Repositori: struktur folder, routes, controller, model, migration, seeder",
     ["Kode tidak bisa dijalankan, atau tidak memakai kerangka kerja dengan benar.",
      "Kode berjalan, tetapi logika bercampur di view atau route dan banyak duplikasi.",
      "Pola MVC dipakai sebagian. Relasi Eloquent sebagian. Masih ada duplikasi atau query kurang efisien.",
      "Konvensi Laravel diikuti. Relasi dan migration rapi, query cukup efisien.",
      "Struktur rapi dan konsisten (controller ramping, form request, relasi Eloquent, migration dan seeder lengkap). Query efisien tanpa N+1. Mudah dipelihara."]),
    ("Implementasi", "Autentikasi, peran pengguna, dan keamanan", 10,
     "Demo tiap peran, middleware atau policy, validasi, berkas .env dan riwayat repositori",
     ["Tidak ada login, atau semua halaman terbuka tanpa pembatasan.",
      "Login ada, tetapi peran tidak dipisahkan dan data sensitif tidak terlindungi.",
      "Login dan peran ada, tetapi otorisasi tidak konsisten di sebagian halaman. Validasi input baru sebagian.",
      "Login dan peran dibatasi dengan middleware atau policy. Validasi dan perlindungan CSRF berjalan. Kata sandi di-hash.",
      "Semua halaman terlindungi sesuai peran. Validasi di sisi server, perlindungan CSRF dan injeksi, sesi aman, dan tidak ada rahasia di repositori."]),
    ("Implementasi", "API dan integrasi", 5,
     "Daftar endpoint, uji dengan alat seperti Postman, Bab 3. Bila proposal tidak memuat API, nilai integrasi yang dijanjikan",
     ["Tidak ada API atau integrasi, atau tidak berfungsi.",
      "Hanya sedikit endpoint, tanpa format respons atau penanganan galat.",
      "Endpoint utama berfungsi, tetapi format respons dan kode status kurang konsisten.",
      "Endpoint berfungsi dengan format respons konsisten, autentikasi API, dan penanganan galat dasar.",
      "API terdokumentasi dan diuji. Respons konsisten, kode status tepat, ada autentikasi dan validasi, dan benar-benar dipakai oleh aplikasi."]),
    ("Implementasi", "Pengujian dan penanganan bug", 5,
     "Bab 4 laporan, folder pengujian di repositori, hasil saat demo",
     ["Tidak ada pengujian pada fitur akhir, atau bug kritis tidak ditangani.",
      "Pengujian sangat terbatas. Banyak bug belum ditangani.",
      "Pengujian dilakukan pada sebagian besar fitur. Sebagian bug ditangani.",
      "Pengujian menyeluruh pada fitur utama. Hampir semua bug ditangani.",
      "Pengujian menyeluruh pada semua fitur akhir (termasuk pengujian otomatis atau kasus uji tercatat). Semua bug ditangani dan diuji ulang."]),
    ("Implementasi", "Kesiapan dijalankan ulang", 5,
     "Repositori: tag milestone-3, README, .env.example, seeder, akun uji, tidak ada rahasia",
     ["Repositori tidak bisa dibuka, atau tag milestone-3 tidak ada.",
      "Repositori ada, tetapi tanpa README dan produk sulit dijalankan.",
      "Tag dan README ada, tetapi langkah menjalankan tidak lengkap, atau data awal dan akun uji tidak tersedia.",
      "Tag, README, dan seeder tersedia. Produk bisa dijalankan dengan sedikit bantuan tim.",
      "Tag milestone-3, README jelas (pasang, migrasi, seeder, akun uji), dan .env.example tersedia. Tidak ada rahasia di repositori. Dosen bisa menjalankannya tanpa bantuan tim."]),
    ("Proses dan demo", "Demo langsung dan penjelasan keputusan teknis", 10,
     "Sesi demo pada hari dan sesi kelas, termasuk tanya jawab",
     ["Tidak melakukan demo langsung, atau tidak bisa menunjukkan produk.",
      "Demo terbata-bata dengan banyak langkah gagal. Tim tidak bisa menjelaskan.",
      "Demo berjalan dengan beberapa kegagalan. Keputusan teknis dijelaskan sebagian.",
      "Demo lancar pada alur utama. Sebagian besar pertanyaan dijawab dengan jelas.",
      "Demo langsung lancar dan tepat waktu, menunjukkan semua peran dan alur utama. Arsitektur, pilihan teknis, risiko, dan rencana pengembangan dijelaskan dengan meyakinkan."]),
    ("Proses dan demo", "Proses kerja tim", 5,
     "Bab 5.1-5.3, logbook Minggu 13-17, riwayat commit repositori",
     ["Tidak ada bukti proses kerja.",
      "Logbook tidak lengkap. Riwayat repositori hanya sedikit commit besar.",
      "Logbook ada, tetapi tidak sesuai dengan riwayat repositori. Rencana dan hasil dibahas sekilas.",
      "Logbook lengkap dan sesuai dengan riwayat repositori. Rencana dan hasil, perubahan, serta risiko dibahas.",
      "Logbook rinci dan konsisten. Commit bertahap dari semua anggota. Perubahan dan risiko dikelola. Pelajaran dan saran konkret."]),
]

INDIVIDU = [
    ("Kontribusi terhadap pekerjaan tim",
     "Riwayat commit, logbook, tabel kontribusi Bab 5.2, hasil Penilaian 360",
     ["Tidak ada bukti kontribusi.",
      "Kontribusi sangat kecil dibanding anggota lain.",
      "Berkontribusi pada bagian tanggung jawabnya, tetapi bukti terbatas atau tidak merata.",
      "Kontribusi jelas dan terbukti di logbook dan riwayat repositori.",
      "Kontribusi signifikan dan konsisten sepanjang semester. Terbukti dan sesuai dengan Bab 5.2 dan Penilaian 360."]),
    ("Kualitas hasil kerja pada bagiannya",
     "Kode atau dokumen bagian mahasiswa itu, dilihat di repositori dan laporan",
     ["Hasil kerjanya tidak berfungsi atau tidak bisa dipakai.",
      "Berfungsi sebagian, banyak kekurangan pada bagiannya.",
      "Berfungsi cukup baik, tetapi ada kekurangan pada sebagian aspek.",
      "Berfungsi dengan baik. Kekurangan kecil mudah diperbaiki.",
      "Berfungsi dengan baik dan rapi, sesuai standar kualitas produk akhir."]),
    ("Pemahaman teknis atas bagiannya",
     "Tanya jawab saat demo tentang bagian yang ia kerjakan",
     ["Tidak memahami bagian yang seharusnya ia kerjakan.",
      "Memahami sebagian kecil.",
      "Memahami sebagian besar, tetapi tidak konsisten.",
      "Memahami bagiannya dengan baik.",
      "Memahami menyeluruh, termasuk kaitannya dengan bagian anggota lain."]),
    ("Kesiapan menjelaskan atau mengubah bagiannya",
     "Minta mahasiswa menjelaskan satu bagian kodenya dan mengubahnya sedikit secara langsung",
     ["Tidak mampu menjelaskan maupun mengubah.",
      "Penjelasan sangat terbatas dan perubahan gagal.",
      "Mampu menjelaskan sebagian. Perubahan berhasil dengan bantuan.",
      "Menjelaskan dengan cukup jelas dan berhasil mengubah dengan sedikit petunjuk.",
      "Menjelaskan dengan jelas dan meyakinkan, lalu mengubah kode dengan benar tanpa bantuan."]),
]
KELOMPOK = [("Dokumentasi", 5), ("Implementasi", 6), ("Proses dan demo", 2)]
assert sum(t[2] for t in TIM) == 100 and len(TIM) == 13 and len(INDIVIDU) == 4

IDX_DEMO = next(i for i, t in enumerate(TIM) if t[1].startswith("Demo langsung"))
R_TIM, R_MEM = 15, 23  # baris nilai tim dan baris anggota pertama pada lembar Demo tiap tim

THIN = Side(style="thin", color=COLOR_BORDER)
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
FILL_KUNING = PatternFill("solid", fgColor="FFF8E6")
FILL_BAD = PatternFill("solid", bgColor=COLOR_BAD, fgColor=COLOR_BAD)


def sel(ws, ref, value=None, font=FONT_BODY, fill=None, align=WRAP, border=True):
    c = ws[ref]
    if value is not None:
        c.value = value
    c.font = font
    if fill:
        c.fill = fill
    c.alignment = align
    if border:
        c.border = BOX
    return c


def judul(ws, teks, sub, lebar):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=lebar)
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=lebar)
    sel(ws, "A1", teks, FONT_TITLE, FILL_SECTION, Alignment(vertical="center"), border=False)
    sel(ws, "A2", sub, FONT_SUBTITLE, FILL_SECTION, Alignment(vertical="center", wrap_text=True), border=False)
    ws.row_dimensions[1].height = 26
    ws.row_dimensions[2].height = 32


def header(ws, row, kolom_awal, teks):
    for i, t in enumerate(teks):
        c = ws.cell(row, kolom_awal + i, t)
        c.font, c.fill, c.alignment, c.border = FONT_HEADER, FILL_HEADER, CENTER, BOX


def baca_tim():
    """{'A': [(nama_tim, judul)], ...} untuk SIB semester 5 kelas A-D."""
    hasil = {k: [] for k in KELAS}
    if not SUMBER_TIM.exists():
        return hasil
    ws = openpyxl.load_workbook(SUMBER_TIM, read_only=True, data_only=True).worksheets[0]
    for r in list(ws.iter_rows(values_only=True))[1:]:
        if r[1] and str(r[1]).strip() == "Semester 5" and r[2] and str(r[2]).strip() in KELAS and r[3]:
            nama = " ".join(str(r[3]).split())
            if nama not in [n for n, _ in hasil[str(r[2]).strip()]]:
                hasil[str(r[2]).strip()].append((nama, " ".join(str(r[4] or "").split())))
    return hasil


def title(nama):
    t = " ".join(nama.split()).title()
    return re.sub(r"'(\w)", lambda m: "'" + m.group(1).lower(), t)


def baca_daftar_kelas(folder):
    """{'A': [(nim, nama)], ...} dari PDF daftar kelas; hanya NIM dan nama."""
    hasil = {}
    for k in KELAS:
        pdf = Path(folder) / f"PWL SIB-3{k}.pdf"
        teks = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
        hasil[k] = [(m[1], title(m[2])) for m in
                    (re.match(r"^(\d{12})\s+(.+?)\s{2,}\S", ln) for ln in teks.splitlines()) if m]
    return hasil


def baca_kelompok(xlsx):
    """{nomor kelompok: [nama anggota]}; tanda (PM) dihapus. Kolom 'Kelompok N' pada baris pertama."""
    ws = openpyxl.load_workbook(xlsx, data_only=True).worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    hasil = {}
    for c, h in enumerate(rows[0]):
        m = re.search(r"(\d+)", str(h or ""))
        if m and "elompok" in str(h):
            hasil[int(m[1])] = [title(re.sub(r"\(PM\)", "", str(r[c]))) for r in rows[1:] if r[c]]
    return hasil


def sheet_petunjuk(wb):
    ws = wb.active
    ws.title = "Petunjuk"
    judul(ws, "Rubrik Penilaian Final (Milestone 3) - Pemrograman Web Lanjut, SIB Semester 5",
          "Kelas A-D, Semester Gasal 2026/2027. Menilai proses PBL dari dokumentasi sampai implementasi, untuk tim dan untuk setiap mahasiswa.", 4)
    ws.column_dimensions["A"].width = 4
    ws.column_dimensions["B"].width = 34
    ws.column_dimensions["C"].width = 16
    ws.column_dimensions["D"].width = 90
    sel(ws, "A4", "Pengaturan", FONT_SECTION, FILL_SECTION, border=False)
    ws.merge_cells("A4:D4")
    for r, (label, val, ket) in enumerate([
            ("Porsi Nilai Tim", 0.3, "Bagian nilai akhir mahasiswa yang berasal dari nilai tim. Dapat diubah."),
            ("Porsi Nilai Individu", "=1-C5", "Otomatis, sisanya dari porsi tim."),
            ("Batas selisih kontribusi (poin)", 15, "Jika selisih rata-rata poin Penilaian 360 dengan Bab 5.2 lebih dari batas ini, tim diminta menjelaskan (SOP Milestone 3, Bagian 11).")], start=5):
        sel(ws, f"B{r}", label, FONT_LABEL, FILL_COMPUTED)
        sel(ws, f"C{r}", val, FONT_BODY, FILL_KUNING if r != 6 else FILL_COMPUTED, CENTER)
        sel(ws, f"D{r}", ket)
    ws["C5"].number_format = "0%"
    ws["C6"].number_format = "0%"
    baris = [
        ("Cara memakai", [
            "1. Buka sheet kelas (SIB-3A sampai SIB-3D). Nama tim dan judul produk terisi dari formulir proposal; lengkapi atau ubah bila perlu. Tambahkan nama dan NIM mahasiswa pada tabel mahasiswa.",
            "2. Nilai setiap tim pada 13 kriteria (skor 1-5). Deskripsi tiap level ada di sheet Rubrik Tim, lengkap dengan bukti yang diperiksa. Nilai tim dihitung otomatis dengan bobot di sheet Rubrik Tim. Kriteria Demo langsung dan penjelasan keputusan teknis terisi otomatis dari sheet Demo tiap tim (Demo 3A-1 dst.), isi skor demo di sana saat sesi tanya jawab.",
            "3. Nilai setiap mahasiswa pada 4 kriteria (skor 1-5, lihat Rubrik Individu). Pilih nama tim mahasiswa itu agar Nilai Tim ikut terhitung. Kolom pemahaman teknis dan kesiapan menjelaskan terisi otomatis dari sheet Demo tim itu, sehingga setelah demo tinggal menilai kontribusi dan kualitas hasil kerja dari dokumentasi dan repositori.",
            "4. Isi rata-rata poin Penilaian 360 yang diterima mahasiswa dari teman setim (tanpa penilaian diri sendiri) dan perkiraan kontribusi di Bab 5.2. Selisih lebih dari batas akan diberi tanda merah.",
            "5. Nilai Akhir = porsi tim x Nilai Tim + porsi individu x Nilai Individu. Sheet Rekap menampilkan ringkasan per kelas.",
        ]),
        ("Skala skor", [
            "1 Sangat Kurang: tidak ada bukti, atau hasil tidak berfungsi.   2 Kurang: ada bukti, tetapi sebagian besar aspek penting belum terpenuhi.   3 Cukup: aspek utama terpenuhi, dengan kekurangan yang jelas.",
            "4 Baik: hampir semua aspek terpenuhi, kekurangan kecil.   5 Sangat Baik: semua aspek terpenuhi dengan kualitas tinggi.",
        ]),
        ("Cakupan penilaian", [
            "Dokumentasi (35%): laporan akhir, buku manual, poster, video promosi, slide. Implementasi (50%): fitur, kode, keamanan, API, pengujian, kesiapan dijalankan ulang. Proses dan demo (15%): demo langsung dan proses kerja tim.",
            "Dokumen yang dinilai adalah yang dikumpulkan tim melalui Google Form Milestone 3 (SOP Milestone 3, Bagian 5). Berkas yang tidak dikumpulkan dinilai skor 1.",
        ]),
        ("Pemeriksaan kontribusi", [
            "Bandingkan rata-rata poin dari teman setim (tanpa penilaian diri sendiri) dengan perkiraan kontribusi di Bab 5.2, logbook, dan riwayat repositori. Jika selisih lebih dari batas, minta tim menjelaskan. Dosen yang memutuskan apakah nilai perlu disesuaikan.",
            "Jawaban Penilaian 360 bersifat rahasia dan tidak ditulis di laporan.",
        ]),
    ]
    r = 9
    for judul_b, isi in baris:
        sel(ws, f"A{r}", judul_b, FONT_SECTION, FILL_SECTION, border=False)
        ws.merge_cells(f"A{r}:D{r}")
        r += 1
        for t in isi:
            ws.merge_cells(f"B{r}:D{r}")
            sel(ws, f"B{r}", t)
            ws.row_dimensions[r].height = 15 * (1 + len(t) // 120)
            r += 1
        r += 1
    return ws


def sheet_rubrik_tim(wb):
    ws = wb.create_sheet("Rubrik Tim")
    judul(ws, "Rubrik Tim - Final (Milestone 3)", "Skor 1-5 per kriteria. Bobot dapat diubah (sel kuning); total harus 100.", 10)
    header(ws, 4, 1, ["No", "Kelompok", "Kriteria", "Bobot (%)", "Bukti yang diperiksa"] + LEVEL)
    for i, w in enumerate([5, 16, 28, 9, 38, 34, 34, 34, 34, 34], start=1):
        ws.column_dimensions[chr(64 + i)].width = w
    for n, (kel, krit, bobot, bukti, lv) in enumerate(TIM):
        r = 5 + n
        sel(ws, f"A{r}", n + 1, align=CENTER)
        sel(ws, f"B{r}", kel, FONT_LABEL, FILL_COMPUTED)
        sel(ws, f"C{r}", krit, FONT_LABEL, FILL_COMPUTED)
        sel(ws, f"D{r}", bobot, fill=FILL_KUNING, align=CENTER)
        sel(ws, f"E{r}", bukti)
        for j, t in enumerate(lv):
            sel(ws, f"{chr(70 + j)}{r}", t)
        ws.row_dimensions[r].height = 92
    r = 5 + len(TIM)
    sel(ws, f"C{r}", "Total bobot", FONT_LABEL, FILL_COMPUTED)
    sel(ws, f"D{r}", f"=SUM(D5:D{r - 1})", FONT_COMPUTED, FILL_COMPUTED, CENTER)
    sel(ws, f"E{r}", f'=IF(D{r}=100,"","Total bobot harus 100")', Font_bad(), border=False)
    ws.freeze_panes = "D5"
    return ws


def Font_bad():
    return Font(name="Calibri", size=10, bold=True, color=COLOR_BAD_TEXT)


def sheet_rubrik_individu(wb):
    ws = wb.create_sheet("Rubrik Individu")
    judul(ws, "Rubrik Individu - Final (Milestone 3)", "Skor 1-5 per kriteria. Keempat kriteria berbobot sama.", 8)
    header(ws, 4, 1, ["No", "Kriteria", "Bukti yang diperiksa"] + LEVEL)
    for i, w in enumerate([5, 30, 38, 32, 32, 32, 32, 32], start=1):
        ws.column_dimensions[chr(64 + i)].width = w
    for n, (krit, bukti, lv) in enumerate(INDIVIDU):
        r = 5 + n
        sel(ws, f"A{r}", n + 1, align=CENTER)
        sel(ws, f"B{r}", krit, FONT_LABEL, FILL_COMPUTED)
        sel(ws, f"C{r}", bukti)
        for j, t in enumerate(lv):
            sel(ws, f"{chr(68 + j)}{r}", t)
        ws.row_dimensions[r].height = 80
    ws.freeze_panes = "C5"
    return ws


def sheet_kelas(wb, kode, tim, mahasiswa=(), nslot=5):
    ws = wb.create_sheet(f"SIB-3{kode}")
    nt = len(TIM)
    judul(ws, f"SIB-3{kode} - Penilaian Final Pemrograman Web Lanjut",
          "Isi skor 1-5 pada sel kuning. Kolom abu-abu terisi otomatis. Rubrik ada di sheet Rubrik Tim dan Rubrik Individu.", 22)
    # ---- Tim
    ws.merge_cells("A4:V4")
    sel(ws, "A4", "Penilaian Tim", FONT_SECTION, FILL_SECTION, border=False)
    kolom_krit = list(range(4, 4 + nt))                      # D..P
    kol = lambda i: get_column_letter(i)
    awal, akhir = kol(kolom_krit[0]), kol(kolom_krit[-1])
    header(ws, 5, 1, ["No", "Nama Tim", "Judul Produk"] + [t[1] + (" (dari sheet Demo)" if i == IDX_DEMO else "") for i, t in enumerate(TIM)] +
           ["Nilai Dokumentasi", "Nilai Implementasi", "Nilai Proses dan Demo", "Nilai Tim (0-100)", "Catatan"])
    sel(ws, "A6", None, FONT_LABEL, FILL_COMPUTED)
    sel(ws, "B6", "Bobot (%)", FONT_LABEL, FILL_COMPUTED)
    sel(ws, "C6", None, FONT_BODY, FILL_COMPUTED)
    for i in range(nt):
        sel(ws, f"{kol(4 + i)}6", f"='Rubrik Tim'!$D${5 + i}", FONT_COMPUTED, FILL_COMPUTED, CENTER)
    ws.row_dimensions[5].height = 62
    awal_tim, akhir_tim = 7, 6 + MAKS_TIM
    # kolom kelompok
    pos = 0
    batas = []
    for _, n in KELOMPOK:
        batas.append((kol(4 + pos), kol(4 + pos + n - 1)))
        pos += n
    kv = [kol(4 + nt + i) for i in range(4)]                  # Q R S T
    for n in range(MAKS_TIM):
        r = awal_tim + n
        sel(ws, f"A{r}", n + 1, align=CENTER)
        nama, jdl = tim[n] if n < len(tim) else ("", "")
        sel(ws, f"B{r}", nama or None, fill=FILL_KUNING)
        sel(ws, f"C{r}", jdl or None, fill=FILL_KUNING)
        for i in range(nt):
            if i == IDX_DEMO and n < nslot:
                d = f"'Demo 3{kode}-{n + 1}'!$H${R_TIM}"
                sel(ws, f"{kol(4 + i)}{r}", f'=IF({d}="","",{d})', FONT_COMPUTED, FILL_COMPUTED, CENTER)
            else:
                sel(ws, f"{kol(4 + i)}{r}", None, fill=FILL_KUNING, align=CENTER)
        for (a, b), k in zip(batas, kv[:3]):
            sel(ws, f"{k}{r}",
                f'=IF(COUNT({a}{r}:{b}{r})<COLUMNS({a}{r}:{b}{r}),"",ROUND(SUMPRODUCT({a}{r}:{b}{r},{a}$6:{b}$6)/SUM({a}$6:{b}$6)/5*100,1))',
                FONT_COMPUTED, FILL_COMPUTED, CENTER)
        sel(ws, f"{kv[3]}{r}",
            f'=IF(COUNT({awal}{r}:{akhir}{r})<{nt},"",ROUND(SUMPRODUCT({awal}{r}:{akhir}{r},{awal}$6:{akhir}$6)/SUM({awal}$6:{akhir}$6)/5*100,1))',
            FONT_COMPUTED, FILL_COMPUTED, CENTER)
        sel(ws, f"{kol(4 + nt + 4)}{r}", None, fill=FILL_KUNING)
    r = akhir_tim + 1
    sel(ws, f"B{r}", "Rata-rata kelas", FONT_LABEL, FILL_COMPUTED)
    for k in kv:
        sel(ws, f"{k}{r}", f'=IFERROR(ROUND(AVERAGE({k}{awal_tim}:{k}{akhir_tim}),1),"")', FONT_COMPUTED, FILL_COMPUTED, CENTER)
    dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True,
                        errorTitle="Skor tidak valid", error="Isi bilangan bulat 1 sampai 5.")
    ws.add_data_validation(dv)
    dv.add(f"{awal}{awal_tim}:{akhir}{akhir_tim}")
    # ---- Mahasiswa
    m0 = akhir_tim + 4                                        # baris judul bagian
    ws.merge_cells(f"A{m0}:V{m0}")
    sel(ws, f"A{m0}", "Penilaian Individu dan Pemeriksaan Kontribusi", FONT_SECTION, FILL_SECTION, border=False)
    mh = m0 + 1
    header(ws, mh, 1, ["No", "Nama Mahasiswa", "NIM", "Tim"] + [t[0] + (" (dari sheet Demo)" if i >= 2 else "") for i, t in enumerate(INDIVIDU)] +
           ["Nilai Individu (0-100)", "Nilai Tim", "Nilai Akhir", "Rata-rata poin 360 dari teman",
            "Kontribusi di Bab 5.2 (poin)", "Selisih (poin)", "Pemeriksaan", "Catatan"])
    ws.row_dimensions[mh].height = 62
    ma, mz = mh + 1, mh + MAKS_MHS
    dv2 = DataValidation(type="list", formula1=f"=$B${awal_tim}:$B${akhir_tim}", allow_blank=True)
    ws.add_data_validation(dv2)
    dv.add(f"E{ma}:H{mz}")
    for n in range(MAKS_MHS):
        r = ma + n
        sel(ws, f"A{r}", n + 1, align=CENTER)
        nm, nim, tm = mahasiswa[n] if n < len(mahasiswa) else (None, None, None)
        sel(ws, f"B{r}", nm, fill=FILL_KUNING)
        sel(ws, f"C{r}", nim, fill=FILL_KUNING)
        sel(ws, f"D{r}", tm, fill=FILL_KUNING)
        dv2.add(f"D{r}")
        for c in "EFGH":
            if c in "GH":
                kolom_demo = "H" if c == "G" else "I"
                s_ = f"MATCH($D{r},$B${awal_tim}:$B${akhir_tim},0)"
                k_ = f"COUNTIF($D${ma}:$D{r},$D{r})"
                pil = ",".join(f"INDEX('Demo 3{kode}-{i}'!${kolom_demo}${R_MEM}:${kolom_demo}${R_MEM + 5},{k_})" for i in range(1, nslot + 1))
                sel(ws, f"{c}{r}", f'=IF($D{r}="","",IFERROR(CHOOSE({s_},{pil}),""))', FONT_COMPUTED, FILL_COMPUTED, CENTER)
            else:
                sel(ws, f"{c}{r}", None, fill=FILL_KUNING, align=CENTER)
        sel(ws, f"I{r}", f'=IF(COUNT(E{r}:H{r})<4,"",ROUND(AVERAGE(E{r}:H{r})/5*100,1))', FONT_COMPUTED, FILL_COMPUTED, CENTER)
        sel(ws, f"J{r}", f'=IFERROR(IF(INDEX(${kv[3]}${awal_tim}:${kv[3]}${akhir_tim},MATCH(D{r},$B${awal_tim}:$B${akhir_tim},0))="","",INDEX(${kv[3]}${awal_tim}:${kv[3]}${akhir_tim},MATCH(D{r},$B${awal_tim}:$B${akhir_tim},0))),"")',
            FONT_COMPUTED, FILL_COMPUTED, CENTER)
        sel(ws, f"K{r}", f'=IF(OR(I{r}="",J{r}=""),"",ROUND(J{r}*Petunjuk!$C$5+I{r}*Petunjuk!$C$6,1))', FONT_COMPUTED, FILL_COMPUTED, CENTER)
        sel(ws, f"L{r}", None, fill=FILL_KUNING, align=CENTER)
        sel(ws, f"M{r}", None, fill=FILL_KUNING, align=CENTER)
        sel(ws, f"N{r}", f'=IF(OR(L{r}="",M{r}=""),"",ABS(L{r}-M{r}))', FONT_COMPUTED, FILL_COMPUTED, CENTER)
        sel(ws, f"O{r}", f'=IF(N{r}="","",IF(N{r}>Petunjuk!$C$7,"Minta penjelasan tim","Wajar"))', FONT_COMPUTED, FILL_COMPUTED, CENTER)
        sel(ws, f"P{r}", None, fill=FILL_KUNING)
        ws[f"Q{r}"] = f'=IF(D{r}="","",D{r}&"|"&COUNTIF($D${ma}:D{r},D{r}))'  # kunci bantu untuk lembar Demo
    ws[f"Q{mh}"] = "Kunci (otomatis)"
    ws.column_dimensions["Q"].hidden = True
    ws.conditional_formatting.add(f"N{ma}:O{mz}", FormulaRule(formula=[f'AND($N{ma}<>"",$N{ma}>Petunjuk!$C$7)'], fill=FILL_BAD,
                                                            font=Font_bad()))
    rr = mz + 1
    sel(ws, f"B{rr}", "Rata-rata kelas", FONT_LABEL, FILL_COMPUTED)
    for c in "IJK":
        sel(ws, f"{c}{rr}", f'=IFERROR(ROUND(AVERAGE({c}{ma}:{c}{mz}),1),"")', FONT_COMPUTED, FILL_COMPUTED, CENTER)
    # lebar kolom dan tampilan
    lebar = {"A": 5, "B": 28, "C": 30}
    for i in range(4, 4 + nt):
        lebar[kol(i)] = 14
    for i in range(4 + nt, 4 + nt + 4):
        lebar[kol(i)] = 14
    lebar[kol(4 + nt + 4)] = 36
    for k, v in lebar.items():
        ws.column_dimensions[k].width = v
    for c, v in {"D": 18, "E": 16, "F": 16, "G": 16, "H": 16, "I": 13, "J": 12, "K": 12, "L": 16, "M": 16, "N": 12, "O": 20, "P": 36}.items():
        ws.column_dimensions[c].width = max(ws.column_dimensions[c].width or 0, v)
    ws.freeze_panes = "C6"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return ws, dict(tim=(awal_tim, akhir_tim), nilai_tim=kv, mhs=(ma, mz), kv=kv)


DEMO = [
    ("A. Tim (sekitar 2 menit; jawaban singkat cukup, sisanya dinilai dari demo dan dokumen)", [
        "Apa yang terjadi bila halaman peran lain dibuka, atau data dikosongkan? Tunjukkan.",
        "Apa risiko terbesar produk ini?",
        "Bagian mana yang belum selesai?"]),
    ("B. Setiap anggota (sekitar 3 menit; tanya 4 dan 5 ke tiap anggota; jawaban singkat cukup)", [
        "Bagian mana yang Anda kerjakan? Tunjukkan di kodenya.",
        "Mengapa ditulis seperti itu, dan bantuan AI apa yang dipakai?",
        "(Opsional, bila waktu masih ada) Ubah satu hal kecil di bagian Anda, misalnya teks atau aturan validasi."]),
    ("C. Hanya bila demo menimbulkan keraguan", [
        "Apakah semua anggota hadir, dan apakah ada bagian yang dikerjakan orang di luar tim? Bila ada anggota tidak aktif, apakah dosen rujukan sudah diberi tahu?"]),
]


def sheet_demo(wb):
    ws = wb.create_sheet("Daftar Periksa Demo")
    judul(ws, "Daftar Periksa Pertanyaan Saat Demo", "Tanya jawab 5 menit, hanya hal yang tidak bisa dinilai dari dokumen. Cetak satu lembar per tim.", 4)
    for c, w in zip("ABCD", [11, 100, 12, 40]):
        ws.column_dimensions[c].width = w
    for i, t in enumerate(["Kelas:", "Tim:", "Penguji:", "Tanggal / sesi:"]):
        pass
    sel(ws, "A4", "Kelas / tim", FONT_LABEL, FILL_COMPUTED)
    ws.merge_cells("B4:D4")
    sel(ws, "B4", None, fill=FILL_KUNING)
    sel(ws, "A5", "Penguji", FONT_LABEL, FILL_COMPUTED)
    ws.merge_cells("B5:D5")
    sel(ws, "B5", None, fill=FILL_KUNING)
    r, no = 7, 1
    for kel, qs in DEMO:
        ws.merge_cells(f"A{r}:D{r}")
        sel(ws, f"A{r}", kel, FONT_SECTION, FILL_SECTION, border=False)
        r += 1
        header(ws, r, 1, ["No", "Pertanyaan", "Sudah ditanya", "Catatan"])
        r += 1
        for q in qs:
            sel(ws, f"A{r}", no, align=CENTER)
            sel(ws, f"B{r}", q)
            sel(ws, f"C{r}", None, fill=FILL_KUNING, align=CENTER)
            sel(ws, f"D{r}", None, fill=FILL_KUNING)
            ws.row_dimensions[r].height = 30 if len(q) > 95 else 18
            no += 1
            r += 1
        if kel.startswith("B."):
            header(ws, r, 1, ["", "Nama anggota", "Hadir", "Nomor pertanyaan yang diajukan (4-6)"])
            r += 1
            for _ in range(6):
                sel(ws, f"A{r}")
                sel(ws, f"B{r}", None, fill=FILL_KUNING)
                sel(ws, f"C{r}", None, fill=FILL_KUNING, align=CENTER)
                sel(ws, f"D{r}", None, fill=FILL_KUNING)
                r += 1
        r += 1
    ws.merge_cells(f"A{r}:D{r}")
    sel(ws, f"A{r}", "Tidak ditanyakan saat demo, dinilai kemudian dari dokumen: isi laporan, buku manual, poster, video, slide, tag dan README repositori, catatan pengujian, logbook, riwayat commit, Bab 5.2, dan Penilaian 360.", border=False)
    ws.row_dimensions[r].height = 30
    return ws


def sheet_demo_tim(wb, kode, slot, info):
    """Lembar demo satu tim: skor 1-5 diisi dosen, lalu mengalir otomatis ke sheet kelas."""
    kls = f"'SIB-3{kode}'"
    a, _ = info["tim"]
    ma, mz = info["mhs"]
    baris_tim = a + slot - 1
    ws = wb.create_sheet(f"Demo 3{kode}-{slot}")
    judul(ws, f"Daftar Periksa Demo - SIB-3{kode}, Tim {slot}",
          "Tanya jawab 5 menit, jawaban singkat cukup. Isi skor 1-5 pada sel kuning; nilai demo masuk otomatis ke sheet kelas.", 10)
    for c, w in zip("ABCDEFGHIJ", [14, 34, 16, 9, 9, 9, 9, 12, 12, 26]):
        ws.column_dimensions[c].width = w
    nama = f"{kls}!$B${ma}:$B${mz}"
    nim = f"{kls}!$C${ma}:$C${mz}"
    tims = f"{kls}!$D${ma}:$D${mz}"
    kepala = [("Kelas", f"SIB-3{kode}"),
              ("Tim", f'=IF({kls}!B{baris_tim}="","",{kls}!B{baris_tim})'),
              ("Produk", f'=IF({kls}!C{baris_tim}="","",{kls}!C{baris_tim})'),
              ("Penguji", None), ("Tanggal / sesi", None)]
    for i, (lab, val) in enumerate(kepala):
        rr = 4 + i
        sel(ws, f"A{rr}", lab, FONT_LABEL, FILL_COMPUTED)
        ws.merge_cells(f"B{rr}:J{rr}")
        sel(ws, f"B{rr}", val, FONT_COMPUTED if val else FONT_BODY, FILL_COMPUTED if val else FILL_KUNING)
        for c in "CDEFGHIJ":
            ws[f"{c}{rr}"].border = BOX
    ws.merge_cells("A9:J9")
    sel(ws, "A9", "Skor: 1 tidak bisa menjawab, 2 menjawab sedikit, 3 menjawab sebagian, 4 menjawab dengan baik, 5 menjawab jelas dan meyakinkan. "
                  "Bila No. 6 dilewati, nilai Kesiapan menjelaskan memakai skor No. 4.", border=False)
    ws.row_dimensions[9].height = 28
    dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True,
                        errorTitle="Skor tidak valid", error="Isi bilangan bulat 1 sampai 5.")
    dv_hadir = DataValidation(type="list", formula1='"Hadir,Tidak"', allow_blank=True)
    dv_ya = DataValidation(type="list", formula1='"Ya,Tidak"', allow_blank=True)
    for d in (dv, dv_hadir, dv_ya):
        ws.add_data_validation(d)
    r_ = 10
    no = 1
    for kel, qs in DEMO:
        ws.merge_cells(f"A{r_}:J{r_}")
        sel(ws, f"A{r_}", kel, FONT_SECTION, FILL_SECTION, border=False)
        r_ += 1
        tipe = kel[0]
        if tipe == "B":
            header(ws, r_, 1, ["No", "Pertanyaan"] + [""] * 8)
            ws.merge_cells(f"B{r_}:J{r_}")
        else:
            header(ws, r_, 1, ["No", "Pertanyaan", "", "", "", "", "", "Skor (1-5)" if tipe == "A" else "Ya / Tidak", "Catatan", ""])
            ws.merge_cells(f"B{r_}:G{r_}")
            ws.merge_cells(f"I{r_}:J{r_}")
        r_ += 1
        awal_q = r_
        for q in qs:
            sel(ws, f"A{r_}", no, align=CENTER)
            akhir_kol = "J" if tipe == "B" else "G"
            ws.merge_cells(f"B{r_}:{akhir_kol}{r_}")
            sel(ws, f"B{r_}", q)
            for c in "CDEFGHIJ"[: "CDEFGHIJ".index(akhir_kol) + 1]:
                ws[f"{c}{r_}"].border = BOX
            if tipe != "B":
                sel(ws, f"H{r_}", None, fill=FILL_KUNING, align=CENTER)
                ws.merge_cells(f"I{r_}:J{r_}")
                sel(ws, f"I{r_}", None, fill=FILL_KUNING)
                ws[f"J{r_}"].border = BOX
                (dv if tipe == "A" else dv_ya).add(f"H{r_}")
            ws.row_dimensions[r_].height = 30 if len(q) > 70 else 18
            no += 1
            r_ += 1
        if tipe == "A":
            assert r_ == R_TIM, r_
            ws.merge_cells(f"A{r_}:G{r_}")
            sel(ws, f"A{r_}", "Nilai demo tim (rata-rata skor 1-3, otomatis)", FONT_LABEL, FILL_COMPUTED)
            sel(ws, f"H{r_}", f'=IF(COUNT(H{awal_q}:H{r_ - 1})<{len(qs)},"",ROUND(AVERAGE(H{awal_q}:H{r_ - 1}),1))', FONT_COMPUTED, FILL_COMPUTED, CENTER)
            r_ += 1
        if tipe == "B":
            header(ws, r_, 1, ["No", "Nama anggota", "NIM", "Hadir", "No. 4", "No. 5", "No. 6", "Pemahaman teknis", "Kesiapan menjelaskan", "Catatan"])
            ws.row_dimensions[r_].height = 30
            r_ += 1
            assert r_ == R_MEM, r_
            for k in range(1, 7):
                sel(ws, f"A{r_}", k, align=CENTER)
                for col, rng in (("B", nama), ("C", nim)):
                    f = f'=IF($B$5="","",IFERROR(INDEX({rng},MATCH($B$5&"|{k}",{kls}!$Q${ma}:$Q${mz},0)),""))'
                    sel(ws, f"{col}{r_}", f, FONT_COMPUTED, FILL_COMPUTED)
                for c in "DEFG":
                    sel(ws, f"{c}{r_}", None, fill=FILL_KUNING, align=CENTER)
                dv_hadir.add(f"D{r_}")
                dv.add(f"E{r_}:G{r_}")
                sel(ws, f"H{r_}", f'=IF(COUNT(E{r_}:F{r_})<2,"",ROUND(AVERAGE(E{r_}:F{r_}),1))', FONT_COMPUTED, FILL_COMPUTED, CENTER)
                sel(ws, f"I{r_}", f'=IF(ISNUMBER(G{r_}),G{r_},IF(ISNUMBER(E{r_}),E{r_},""))', FONT_COMPUTED, FILL_COMPUTED, CENTER)
                sel(ws, f"J{r_}", None, fill=FILL_KUNING)
                r_ += 1
        r_ += 1
    ws.merge_cells(f"A{r_}:J{r_}")
    sel(ws, f"A{r_}", "Catatan penguji", FONT_LABEL, FILL_COMPUTED)
    r_ += 1
    ws.merge_cells(f"A{r_}:J{r_ + 2}")
    sel(ws, f"A{r_}", None, fill=FILL_KUNING)
    r_ += 4
    ws.merge_cells(f"A{r_}:J{r_}")
    sel(ws, f"A{r_}", "Tidak ditanyakan saat demo, dinilai kemudian dari dokumen: isi laporan, buku manual, poster, video, slide, tag dan README repositori, catatan pengujian, logbook, riwayat commit, Bab 5.2, dan Penilaian 360.", border=False)
    ws.row_dimensions[r_].height = 30
    ws.page_setup.orientation = "portrait"
    return ws


def sheet_rekap(wb, info):
    ws = wb.create_sheet("Rekap")
    judul(ws, "Rekap Nilai Final - Pemrograman Web Lanjut SIB Semester 5", "Terisi otomatis dari sheet kelas. Sel kosong berarti belum ada nilai lengkap.", 9)
    header(ws, 4, 1, ["Kelas", "Jumlah tim dinilai", "Rata-rata Dokumentasi", "Rata-rata Implementasi", "Rata-rata Proses dan Demo",
                      "Rata-rata Nilai Tim", "Mahasiswa dinilai", "Rata-rata Nilai Akhir", "Selisih kontribusi di atas batas"])
    ws.row_dimensions[4].height = 46
    for i, kode in enumerate(KELAS):
        r = 5 + i
        n = f"'SIB-3{kode}'"
        a, z = info["tim"]
        ma, mz = info["mhs"]
        kv = info["kv"]
        sel(ws, f"A{r}", f"SIB-3{kode}", FONT_LABEL, FILL_COMPUTED)
        sel(ws, f"B{r}", f"=COUNT({n}!{kv[3]}{a}:{kv[3]}{z})", FONT_COMPUTED, FILL_COMPUTED, CENTER)
        for c, k in zip("CDEF", kv):
            sel(ws, f"{c}{r}", f'=IFERROR(ROUND(AVERAGE({n}!{k}{a}:{k}{z}),1),"")', FONT_COMPUTED, FILL_COMPUTED, CENTER)
        sel(ws, f"G{r}", f"=COUNT({n}!K{ma}:K{mz})", FONT_COMPUTED, FILL_COMPUTED, CENTER)
        sel(ws, f"H{r}", f'=IFERROR(ROUND(AVERAGE({n}!K{ma}:K{mz}),1),"")', FONT_COMPUTED, FILL_COMPUTED, CENTER)
        sel(ws, f"I{r}", f'=COUNTIF({n}!O{ma}:O{mz},"Minta penjelasan tim")', FONT_COMPUTED, FILL_COMPUTED, CENTER)
    for c, w in zip("ABCDEFGHI", [12, 14, 18, 18, 18, 16, 14, 16, 20]):
        ws.column_dimensions[c].width = w
    return ws


def opsi(nama):
    return sys.argv[sys.argv.index(nama) + 1] if nama in sys.argv else None


def susun_mahasiswa(tim, daftar, kelompok_3a):
    """{'A': [(nama, nim, nama_tim)]}. Kolom Tim hanya terisi untuk kelas 3A bila ada berkas kelompok."""
    hasil = {k: [] for k in KELAS}
    for k in KELAS:
        for nim, nama in daftar.get(k, []):
            hasil[k].append((nama, nim, None))
    if kelompok_3a and daftar.get("A"):
        nama_tim = {int(re.search(r"(\d+)", n)[1]): n for n, _ in tim["A"] if re.search(r"(\d+)", n)}
        urut = {}
        for no, anggota in kelompok_3a.items():
            for a in anggota:
                urut[a.lower()] = nama_tim.get(no)
        hasil["A"] = sorted(((n, nim, urut.get(n.lower())) for n, nim, _ in hasil["A"]),
                            key=lambda x: (x[2] is None, x[2] or "", x[0]))
    return hasil


def main():
    pos = [a for i, a in enumerate(sys.argv[1:], start=1) if not a.startswith("--") and sys.argv[i - 1] not in ("--daftar-kelas", "--kelompok-3a")]
    keluaran = Path(pos[0]) if pos else ROOT / "rpp" / "Rubrik-PWL-Final-SIB-Sem5-A-D.xlsx"
    tim = baca_tim()
    for k in tim:
        tim[k].sort(key=lambda t: int((re.search(r"\d+", t[0]) or [99])[0]))
    daftar = baca_daftar_kelas(opsi("--daftar-kelas")) if opsi("--daftar-kelas") else {}
    kelompok = baca_kelompok(opsi("--kelompok-3a")) if opsi("--kelompok-3a") else None
    mhs = susun_mahasiswa(tim, daftar, kelompok)
    wb = Workbook()
    sheet_petunjuk(wb)
    sheet_rubrik_tim(wb)
    sheet_rubrik_individu(wb)
    sheet_demo(wb)
    info = None
    for k in KELAS:
        _, info = sheet_kelas(wb, k, tim[k], mhs[k], max(5, len(tim[k])))
    for k in KELAS:
        for slot in range(1, max(5, len(tim[k])) + 1):
            sheet_demo_tim(wb, k, slot, info)
    sheet_rekap(wb, info)
    for ws in wb:  # cetak: lanskap, selebar satu halaman
        ws.page_setup.orientation = "portrait" if ws.title.startswith("Demo 3") else "landscape"
        ws.page_setup.paperSize = ws.PAPERSIZE_A4
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 1 if ws.title.startswith(("Daftar Periksa Demo", "Demo 3")) else 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(keluaran)
    print("disimpan:", keluaran, "| tim terisi:", {k: len(v) for k, v in tim.items()},
          "| mahasiswa terisi:", {k: len(v) for k, v in mhs.items()})


if __name__ == "__main__":
    main()
