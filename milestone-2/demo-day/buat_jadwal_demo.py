"""Susun jadwal Demo Day PBL (sesi per kelas) tanpa bentrok dosen.

Jalankan dari akar repo:
    uv run --with openpyxl --with ortools python -I milestone-2/demo-day/buat_jadwal_demo.py [--ruang N]

Jumlah ruang tidak dibatasi secara bawaan: skrip mencari jumlah slot paling sedikit, lalu jumlah ruang
paralel paling sedikit untuk jumlah slot itu. Opsi --ruang N memasang batas ruang bila diperlukan.

Masukan:
- docs/Plotting Dosen Gasal 2026-2027.xlsx (kelas, mata kuliah, dosen).
- HARI_HADIR di bawah: hari kehadiran dosen tertentu yang dibaca dari docs/jadwal-per-dosen.pdf
  (4 Dosen LB, Usman Nurhasan, Luqman Affandi, Rudy Ariyanto, dan Ahmadi Yuli Ananta).
  Dosen lain dianggap dapat hadir pada semua hari demo.

Keluaran (di folder skrip ini):
- Jadwal-Demo-Day-PBL.md  : jadwal per hari dan sesi, tabel per dosen, dan pemeriksaan batasan.
- jadwal-demo-day.csv     : satu baris per kelas.

Aturan keras: satu sesi per kelas; seluruh dosen PBL kelas itu wajib hadir; satu dosen paling banyak
satu kelas per slot (tidak ada sesi ganda); sesi dibagi Pagi dan Siang; Rabu dimulai setelah makan siang.
"""
import collections
import csv
import math
import os
import re
import sys
import unicodedata

import openpyxl
from ortools.sat.python import cp_model

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PLOT = os.path.join(ROOT, "docs", "Plotting Dosen Gasal 2026-2027.xlsx")
OUT = os.path.dirname(os.path.abspath(__file__))

RUANG_MAKS = None  # tidak dibatasi
for i, a in enumerate(sys.argv):
    if a == "--ruang":
        RUANG_MAKS = int(sys.argv[i + 1])

# Hari dan sesi demo. Rabu dimulai setelah makan siang. Jumat selesai sebelum salat Jumat.
SESI_JAM = {"Pagi 1": "08:00–09:45", "Pagi 2": "10:00–11:45", "Siang 1": "13:00–14:45", "Siang 2": "15:00–16:45"}
SESI_JAM_JUMAT = dict(SESI_JAM, **{"Pagi 1": "07:30–09:15", "Pagi 2": "09:30–11:15"})
HARI = [
    ("Rabu", "16 Desember 2026", ["Siang 1", "Siang 2"]),
    ("Kamis", "17 Desember 2026", ["Pagi 1", "Pagi 2", "Siang 1", "Siang 2"]),
    ("Jumat", "18 Desember 2026", ["Pagi 1", "Pagi 2", "Siang 1", "Siang 2"]),
    ("Senin", "21 Desember 2026", ["Pagi 1", "Pagi 2", "Siang 1", "Siang 2"]),
    ("Selasa", "22 Desember 2026", ["Pagi 1", "Pagi 2", "Siang 1", "Siang 2"]),
]

# Hari dosen berada di kampus menurut docs/jadwal-per-dosen.pdf (Semester Ganjil TA 2026/2027).
# Kunci: nama dosen yang sudah dinormalkan (lihat norm()). Halaman PDF dicantumkan untuk pemeriksaan.
HARI_HADIR = {
    "dinny wahyu widarti": ({"Rabu", "Kamis", "Jumat"}, "Dosen LB", 20),
    "mahmud yunus": ({"Selasa", "Rabu", "Kamis"}, "Dosen LB", 33),
    "priska choirina": ({"Senin", "Kamis"}, "Dosen LB", 41),
    "rachmad imam tarecha": ({"Senin", "Kamis"}, "Dosen LB", 68),
    "usman nurhasan": ({"Rabu", "Kamis", "Jumat"}, "Dosen tetap", 51),
    "luqman affandi": ({"Senin", "Rabu", "Kamis"}, "Dosen tetap", 61),
    "rudy ariyanto": ({"Senin", "Selasa", "Kamis", "Jumat"}, "Dosen tetap (senior)", 46),
    "ahmadi yuli ananta": ({"Senin", "Kamis", "Jumat"}, "Dosen tetap (senior)", 4),
}

PBL = {
    ("TI", 3): ["Manajemen Proyek", "Desain & Pemrograman Web", "Basis Data Lanjut", "Sistem Informasi Manajemen"],
    ("TI", 5): ["Pemrograman Mobile", "Pembelajaran Mesin", "Penjaminan Mutu Perangkat Lunak"],
    ("SIB", 3): ["Pemrograman Web", "Basis Data Lanjut", "Desain UI/UX"],
    ("SIB", 5): ["Pemrograman Web Lanjut", "Manajemen Proyek Sistem Informasi", "Penjaminan Mutu"],
}


def spasi(s):
    return re.sub(r"\s+", " ", str(s)).strip()


def norm(nama):
    s = unicodedata.normalize("NFKD", str(nama).split(",")[0])
    s = re.sub(r"[^a-zA-Z\s]", " ", s).lower()
    s = re.sub(r"\b(dr|prof|ir|st|ssi|skom|sst|mt|mkom|mmt|msc|me|spd|phd|eng)\b", " ", s)
    return spasi(s)


def baca_kelas():
    wb = openpyxl.load_workbook(PLOT, read_only=True, data_only=True)
    rows = list(wb["Ploting"].iter_rows(values_only=True))[1:]
    kelas = collections.defaultdict(lambda: collections.defaultdict(set))
    tampil = {}
    for r in rows:
        if r[0] in ("TI", "SIB") and r[1] in (3.0, 5.0) and r[3] and r[7]:
            if spasi(r[2]) in PBL.get((r[0], int(r[1])), []):
                k = str(r[3]).replace("_", "-")
                n = norm(r[7])
                kelas[k][spasi(r[2])].add(n)
                tampil.setdefault(n, spasi(r[7]).rstrip("."))
    return kelas, tampil


def urut_kelas(k):
    prodi, kode = k.split("-")
    return (prodi, kode)


def slot_list():
    slots = []
    for hari, tgl, sesi in HARI:
        jam = SESI_JAM_JUMAT if hari == "Jumat" else SESI_JAM
        for s in sesi:
            slots.append({"hari": hari, "tanggal": tgl, "sesi": s, "jam": jam[s],
                          "grup": "Pagi" if s.startswith("Pagi") else "Siang"})
    return slots


def selesaikan(kelas, slots, ruang_maks):
    """CP-SAT: (1) jumlah slot paling sedikit K; (2) jumlah ruang paralel paling sedikit untuk K itu.

    Aturan keras: tiap kelas tepat satu slot; seorang dosen paling banyak satu kelas per slot (tidak ada
    sesi ganda); kelas hanya pada hari yang cocok dengan hari hadir dosen yang dibatasi."""
    nama = sorted(kelas, key=urut_kelas)
    dosen = {k: set().union(*kelas[k].values()) for k in nama}
    semua_dosen = sorted(set().union(*dosen.values()))
    boleh = {k: [i for i, sl in enumerate(slots)
                 if all(sl["hari"] in HARI_HADIR[d][0] for d in dosen[k] if d in HARI_HADIR)] for k in nama}

    def coba(K, ruang):
        m = cp_model.CpModel()
        x = {(k, i): m.NewBoolVar("x_%s_%d" % (k, i)) for k in nama for i in boleh[k] if i < K}
        for k in nama:
            pil = [x[k, i] for i in boleh[k] if i < K]
            if not pil:
                return None
            m.AddExactlyOne(pil)
        for i in range(K):
            for d in semua_dosen:
                m.AddAtMostOne([x[k, i] for k in nama if d in dosen[k] and (k, i) in x])
            if ruang:
                m.Add(sum(x[k, i] for k in nama if (k, i) in x) <= ruang)
        m.Minimize(sum(i * v for (k, i), v in x.items()))  # utamakan slot lebih awal
        sv = cp_model.CpSolver()
        sv.parameters.max_time_in_seconds = 30
        sv.parameters.num_workers = 8
        st = sv.Solve(m)
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            return None
        return {k: i for (k, i), v in x.items() if sv.Value(v)}

    batas_ruang = ruang_maks or len(nama)
    for K in range(1, len(slots) + 1):
        if coba(K, batas_ruang) is None:
            continue
        for ruang in range(math.ceil(len(nama) / K), batas_ruang + 1):
            hasil = coba(K, ruang)
            if hasil is not None:
                return hasil, K, ruang
        return None, None, None
    return None, None, None


def main():
    kelas, tampil = baca_kelas()
    slots = slot_list()
    hasil, K, ruang_min = selesaikan(kelas, slots, RUANG_MAKS)
    if hasil is None:
        sys.exit("Tidak ada jadwal yang memenuhi batasan.")

    jadwal = []
    per_slot = collections.defaultdict(list)
    for k, i in hasil.items():
        per_slot[i].append(k)
    for i in sorted(per_slot):
        for ruang_no, k in enumerate(sorted(per_slot[i], key=urut_kelas), start=1):
            ds = sorted(set().union(*kelas[k].values()))
            jadwal.append({"slot": i, **slots[i], "ruang": ruang_no, "kelas": k, "dosen": ds})

    # Pemeriksaan keras
    assert sorted(j["kelas"] for j in jadwal) == sorted(kelas), "Setiap kelas harus muncul tepat sekali"
    peta = collections.defaultdict(list)
    for j in jadwal:
        for d in j["dosen"]:
            peta[d].append(j)
    for d, js in peta.items():
        s = [x["slot"] for x in js]
        assert len(s) == len(set(s)), "Sesi ganda dosen: " + d
        if d in HARI_HADIR:
            assert all(x["hari"] in HARI_HADIR[d][0] for x in js), "Hari tidak cocok: " + d
    assert all(j["grup"] == "Siang" for j in jadwal if j["hari"] == "Rabu"), "Rabu hanya sesi siang"
    paralel = max(len(v) for v in per_slot.values())

    with open(os.path.join(OUT, "jadwal-demo-day.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Hari", "Tanggal", "Kelompok", "Sesi", "Jam", "Ruang", "Kelas", "Dosen"])
        for j in jadwal:
            w.writerow([j["hari"], j["tanggal"], j["grup"], j["sesi"], j["jam"], "Ruang %d" % j["ruang"], j["kelas"],
                        "; ".join(tampil[d] for d in j["dosen"])])

    L = []
    L.append("# Jadwal Demo Day PBL (Final, Minggu 16)\n")
    L.append("Jadwal ini disusun per kelas: satu sesi per kelas, dihadiri seluruh dosen pengampu PBL kelas itu. "
             "**Tidak ada dosen yang berada di dua sesi pada waktu yang sama**, dan hari sesi sudah dicocokkan dengan "
             "jadwal kehadiran 4 Dosen LB, Usman Nurhasan, Luqman Affandi, Rudy Ariyanto, dan Ahmadi Yuli Ananta pada "
             "`jadwal-per-dosen.pdf`.\n")
    L.append("## Ketentuan dan Asumsi\n")
    L.append("- Demo dimulai **Rabu 16 Desember 2026 setelah makan siang (pukul 13.00)**. Hari tersedia: Rabu (siang saja), Kamis, Jumat, Senin 21 dan Selasa 22 Desember.")
    L.append("- Satu sesi berdurasi 105 menit, cukup untuk 6 tim (sekitar 15 menit per tim). Urutan tim di dalam sesi diatur dosen rujukan kelas.")
    L.append("- Sesi dikelompokkan **Pagi** (dua sesi) dan **Siang** (dua sesi). Pada hari Jumat sesi pagi dimajukan agar selesai sebelum salat Jumat.")
    L.append("- **Jumlah ruang tidak dibatasi.** Skrip mencari jumlah slot paling sedikit yang tidak membuat dosen bentrok (%d slot), lalu jumlah ruang paralel paling sedikit untuk jumlah slot itu (**%d ruang paralel**). Nama ruang masih generik." % (K, ruang_min))
    L.append("- Dosen yang hadir pada sesi kelas = seluruh dosen pengampu mata kuliah PBL kelas itu menurut file plotting dosen (teori dan praktikum).")
    L.append("- Kehadiran 4 Dosen LB, Usman Nurhasan, Luqman Affandi, Rudy Ariyanto, dan Ahmadi Yuli Ananta dibatasi pada hari mereka berada di kampus menurut jadwal dosen; dosen lain dianggap dapat hadir pada semua hari demo.")
    L.append("- Yang dicocokkan dengan jadwal dosen hanya **hari** kehadiran. Jam kuliah reguler pada pekan Demo Day diasumsikan digantikan oleh Demo Day.\n")

    for hari, tgl, _ in HARI:
        js = [j for j in jadwal if j["hari"] == hari]
        if not js:
            continue
        L.append("## %s, %s\n" % (hari, tgl))
        for grup in ("Pagi", "Siang"):
            gs = [j for j in js if j["grup"] == grup]
            if not gs:
                continue
            L.append("### Sesi %s\n" % grup)
            L.append("| Sesi | Jam | Ruang | Kelas | Dosen yang hadir |")
            L.append("|---|---|---|---|---|")
            for j in sorted(gs, key=lambda x: (x["slot"], x["ruang"])):
                L.append("| %s | %s | Ruang %d | %s | %s |" % (j["sesi"], j["jam"], j["ruang"], j["kelas"],
                                                            "; ".join(tampil[d] for d in j["dosen"])))
            L.append("")

    L.append("## Pemeriksaan Dosen dengan Batasan Hari\n")
    L.append("| Dosen | Status | Hari di kampus (jadwal dosen) | Kelas dan jadwal demo |")
    L.append("|---|---|---|---|")
    urut_hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
    for d, (hari, status, hal) in sorted(HARI_HADIR.items(), key=lambda x: (x[1][1], x[0])):
        js = sorted(peta.get(d, []), key=lambda x: x["slot"])
        isi = "; ".join("%s: %s %s %s" % (j["kelas"], j["hari"], j["grup"], j["jam"]) for j in js) or "(tidak mengampu PBL)"
        L.append("| %s | %s | %s | %s |" % (tampil.get(d, d.title()), status, ", ".join(h for h in urut_hari if h in hari), isi))
    L.append("")

    L.append("## Jadwal per Dosen (pemeriksaan tidak ada sesi ganda)\n")
    L.append("| Dosen | Jumlah sesi | Sesi yang dihadiri |")
    L.append("|---|---|---|")
    for d in sorted(peta, key=lambda x: tampil[x]):
        js = sorted(peta[d], key=lambda x: x["slot"])
        L.append("| %s | %d | %s |" % (tampil[d], len(js),
                                      "; ".join("%s %s %s (%s)" % (j["hari"][:3], j["sesi"], j["jam"], j["kelas"]) for j in js)))
    L.append("")
    L.append("**Pemeriksaan otomatis:** %d dosen diperiksa; 0 dosen tercatat pada dua sesi di slot yang sama; "
             "seluruh sesi dosen dengan batasan hari jatuh pada hari hadirnya; %d kelas masing-masing tepat satu sesi.\n" % (len(peta), len(jadwal)))
    with open(os.path.join(OUT, "Jadwal-Demo-Day-PBL.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("kelas:", len(jadwal), "| slot:", K, "(terakhir:", slots[K - 1]["hari"], slots[K - 1]["sesi"] + ")",
          "| ruang paralel minimum:", ruang_min, "| paralel terpakai:", paralel, "| dosen dengan sesi ganda: 0")


if __name__ == "__main__":
    main()
