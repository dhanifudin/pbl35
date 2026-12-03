"""Susun jadwal Demo Day PBL (sesi per kelas) tanpa bentrok dosen.

Jalankan dari akar repo:
    uv run --with openpyxl --with ortools python -I milestone-2/demo-day/buat_jadwal_demo.py [--ruang N]

Sesi hanya dua per hari: Pagi dan Siang. Satu sesi adalah satu blok setengah hari; kelas-kelas pada sesi yang
sama berjalan paralel di ruang berbeda, dan jumlah ruang tidak dibatasi (skrip mencari jumlah ruang paralel
paling sedikit). Opsi --ruang N memasang batas ruang bila diperlukan.

Masukan:
- docs/Plotting Dosen Gasal 2026-2027.xlsx (kelas, mata kuliah, dosen).
- HARI_HADIR: hari kehadiran dosen tertentu yang dibaca dari docs/jadwal-per-dosen.pdf
  (4 Dosen LB, Usman Nurhasan, Luqman Affandi, Rudy Ariyanto, Ahmadi Yuli Ananta, Yan Watequlis Syaifudin, dan Budi Harijanto).
  Dosen lain dianggap dapat hadir pada semua hari demo.
- PENGECUALIAN: izin khusus dari koordinator di luar hari hadir (Usman Nurhasan: satu sesi pada Senin).
- KELAS_INTERNASIONAL: kelas dengan jumlah grup paling sedikit; dijadwalkan pada hari Jumat.

Keluaran (di folder skrip ini):
- Jadwal-Demo-Day-PBL.md  : jadwal per hari dan sesi, tabel per dosen, dan pemeriksaan batasan.
- jadwal-demo-day.csv     : satu baris per kelas.

Aturan keras: satu sesi per kelas; seluruh dosen PBL kelas itu wajib hadir; satu dosen paling banyak satu
kelas per sesi (tidak ada sesi ganda); Rabu dimulai setelah makan siang (sesi Siang); kelas internasional
pada hari Jumat. Prioritas (dioptimalkan berurutan): hari Jumat dikosongkan dari kelas lain sejauh
memungkinkan, lalu jadwal diselesaikan secepat mungkin, lalu ruang paralel paling sedikit.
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

# Hanya dua sesi per hari. Rabu dimulai setelah makan siang. Jumat pagi selesai sebelum salat Jumat.
SESI_JAM = {"Pagi": "08:00–11:30", "Siang": "13:00–16:30"}
SESI_JAM_JUMAT = {"Pagi": "07:30–11:15", "Siang": "13:00–16:30"}
HARI = [
    ("Rabu", "16 Desember 2026", ["Siang"]),
    ("Kamis", "17 Desember 2026", ["Pagi", "Siang"]),
    ("Jumat", "18 Desember 2026", ["Pagi", "Siang"]),
    ("Senin", "21 Desember 2026", ["Pagi", "Siang"]),
    ("Selasa", "22 Desember 2026", ["Pagi", "Siang"]),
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
    "yan watequlis syaifudin": ({"Senin", "Selasa", "Kamis", "Jumat"}, "Dosen tetap (senior)", 57),
    "budi harijanto": ({"Senin", "Selasa", "Rabu", "Kamis"}, "Dosen tetap (senior)", 10),
}

# Izin khusus koordinator: dosen -> (hari di luar jadwal hadir, jumlah sesi maksimal pada hari itu).
# Usman Nurhasan punya 6 kelas tetapi hanya 5 sesi pada hari hadirnya (Rabu siang, Kamis pagi dan siang,
# Jumat pagi dan siang), sehingga satu sesi dijadwalkan pada hari Senin atas arahan koordinator.
PENGECUALIAN = {"usman nurhasan": ("Senin", 1)}

# Kelas dengan jumlah grup paling sedikit (kelas internasional): dijadwalkan pada hari Jumat.
KELAS_INTERNASIONAL = ["TI-2I", "TI-3I"]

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
            slots.append({"hari": hari, "tanggal": tgl, "sesi": s, "jam": jam[s], "grup": s})
    return slots


def selesaikan(kelas, slots, ruang_maks):
    """CP-SAT, tiga tahap berurutan.

    Aturan keras: tiap kelas tepat satu slot (sesi); seorang dosen paling banyak satu kelas per sesi (tidak
    ada sesi ganda); kelas hanya pada hari yang cocok dengan hari hadir dosen yang dibatasi (kecuali izin
    khusus); kelas internasional hanya pada hari Jumat.
    Tahap 1: kosongkan Jumat dari kelas lain sejauh mungkin. Tahap 2: selesai secepat mungkin (slot terakhir
    paling awal). Tahap 3: ruang paralel paling sedikit."""
    nama = sorted(kelas, key=urut_kelas)
    dosen = {k: set().union(*kelas[k].values()) for k in nama}
    semua_dosen = sorted(set().union(*dosen.values()))
    jumat = [i for i, sl in enumerate(slots) if sl["hari"] == "Jumat"]

    def boleh_slot(k, i):
        h = slots[i]["hari"]
        if k in KELAS_INTERNASIONAL:
            return h == "Jumat"
        for d in dosen[k]:
            if d in HARI_HADIR and h not in HARI_HADIR[d][0]:
                if not (d in PENGECUALIAN and PENGECUALIAN[d][0] == h):
                    return False
        return True

    def bangun(K, ruang, maks_jumat_lain=None):
        m = cp_model.CpModel()
        x = {(k, i): m.NewBoolVar("x_%s_%d" % (k, i)) for k in nama for i in range(K) if boleh_slot(k, i)}
        for k in nama:
            pil = [x[k, i] for i in range(K) if (k, i) in x]
            if not pil:
                return None, (None, None)
            m.AddExactlyOne(pil)
        for i in range(K):
            for d in semua_dosen:
                m.AddAtMostOne([x[k, i] for k in nama if d in dosen[k] and (k, i) in x])
            if ruang:
                m.Add(sum(x[k, i] for k in nama if (k, i) in x) <= ruang)
        # izin khusus: batas jumlah sesi pada hari pengecualian
        for d, (h, maks) in PENGECUALIAN.items():
            m.Add(sum(x[k, i] for k in nama if d in dosen[k] for i in range(K)
                      if (k, i) in x and slots[i]["hari"] == h) <= maks)
        jumat_lain = sum(x[k, i] for k in nama if k not in KELAS_INTERNASIONAL for i in jumat if (k, i) in x)
        if maks_jumat_lain is not None:
            m.Add(jumat_lain <= maks_jumat_lain)
        return m, (x, jumat_lain)

    def selesai(m, x, tujuan):
        m.Minimize(tujuan)
        sv = cp_model.CpSolver()
        sv.parameters.max_time_in_seconds = 30
        sv.parameters.num_workers = 8
        st = sv.Solve(m)
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            return None
        return sv

    def ambil(sv, x):
        return {k: i for (k, i), v in x.items() if sv.Value(v)}

    batas_ruang = ruang_maks or len(nama)
    K_semua = len(slots)
    # Tahap 1: minimalkan kelas non-internasional pada Jumat (semua slot tersedia)
    m, (x, jl) = bangun(K_semua, batas_ruang)
    if m is None:
        return None, None, None, None
    sv = selesai(m, x, jl)
    if sv is None:
        return None, None, None, None
    min_jumat_lain = int(round(sv.Value(jl)))
    # Tahap 2: slot terakhir paling awal dengan Jumat tetap seminimal itu
    for K in range(1, K_semua + 1):
        m, (x, jl) = bangun(K, batas_ruang, min_jumat_lain)
        if m is None:
            continue
        sv = selesai(m, x, sum(i * v for (k, i), v in x.items()))
        if sv is None:
            continue
        # Tahap 3: ruang paralel paling sedikit
        for ruang in range(math.ceil(len(nama) / K), batas_ruang + 1):
            m, (x, jl) = bangun(K, ruang, min_jumat_lain)
            if m is None:
                continue
            sv = selesai(m, x, sum(i * v for (k, i), v in x.items()))
            if sv is not None:
                return ambil(sv, x), K, ruang, min_jumat_lain
        return None, None, None, None
    return None, None, None, None


def main():
    kelas, tampil = baca_kelas()
    for k in KELAS_INTERNASIONAL:
        assert k in kelas, "Kelas internasional tidak ditemukan: " + k
    slots = slot_list()
    hasil, K, ruang_min, jumat_lain = selesaikan(kelas, slots, RUANG_MAKS)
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
    pengecualian_dipakai = {}
    for d, js in peta.items():
        s = [x["slot"] for x in js]
        assert len(s) == len(set(s)), "Sesi ganda dosen: " + d
        if d in HARI_HADIR:
            luar = [x for x in js if x["hari"] not in HARI_HADIR[d][0]]
            if luar:
                assert d in PENGECUALIAN and all(x["hari"] == PENGECUALIAN[d][0] for x in luar) \
                    and len(luar) <= PENGECUALIAN[d][1], "Hari tidak cocok: " + d
                pengecualian_dipakai[d] = luar
    assert all(j["grup"] == "Siang" for j in jadwal if j["hari"] == "Rabu"), "Rabu hanya sesi siang"
    assert all(j["hari"] == "Jumat" for j in jadwal if j["kelas"] in KELAS_INTERNASIONAL), "Kelas internasional pada Jumat"
    paralel = max(len(v) for v in per_slot.values())

    with open(os.path.join(OUT, "jadwal-demo-day.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Hari", "Tanggal", "Sesi", "Jam", "Ruang", "Kelas", "Dosen"])
        for j in jadwal:
            w.writerow([j["hari"], j["tanggal"], j["sesi"], j["jam"], "Ruang %d" % j["ruang"], j["kelas"],
                        "; ".join(tampil[d] for d in j["dosen"])])

    terakhir = slots[K - 1]
    L = []
    L.append("# Jadwal Demo Day PBL (Final, Minggu 16)\n")
    L.append("Jadwal ini disusun per kelas: satu sesi per kelas, dihadiri seluruh dosen pengampu PBL kelas itu. "
             "**Tidak ada dosen yang berada di dua kelas pada sesi yang sama**, dan hari sesi sudah dicocokkan dengan "
             "jadwal kehadiran 4 Dosen LB, Usman Nurhasan, Luqman Affandi, Rudy Ariyanto, Ahmadi Yuli Ananta, Yan Watequlis Syaifudin, dan Budi Harijanto pada "
             "`jadwal-per-dosen.pdf`.\n")
    L.append("## Ketentuan dan Asumsi\n")
    L.append("- Demo dimulai **Rabu 16 Desember 2026 sesi Siang**, lalu Kamis Pagi dan Siang, Jumat Pagi dan Siang, dan seterusnya (Senin 21 dan Selasa 22 Desember sebagai cadangan). Hanya ada **dua sesi per hari: Pagi dan Siang**.")
    L.append("- Sesi Pagi pukul 08.00–11.30 (Jumat 07.30–11.15, selesai sebelum salat Jumat) dan sesi Siang pukul 13.00–16.30. Dalam satu sesi, kelas-kelas berjalan paralel di ruang berbeda; urutan tim di dalam kelas diatur dosen rujukan kelas.")
    L.append("- **Hari Jumat diprioritaskan untuk kelas dengan jumlah grup paling sedikit (kelas internasional): %s.** Kelas lain baru diisi pada Jumat bila terpaksa (%d kelas lain pada Jumat, jumlah paling sedikit yang mungkin)." % (", ".join(KELAS_INTERNASIONAL), jumat_lain))
    L.append("- **Jumlah ruang tidak dibatasi.** Skrip mencari jadwal paling cepat (%d sesi, sampai %s %s), lalu jumlah ruang paralel paling sedikit (**%d ruang paralel**). Nama ruang masih generik." % (K, terakhir["hari"], terakhir["sesi"], ruang_min))
    L.append("- Dosen yang hadir pada sesi kelas = seluruh dosen pengampu mata kuliah PBL kelas itu menurut file plotting dosen (teori dan praktikum).")
    L.append("- Kehadiran 4 Dosen LB, Usman Nurhasan, Luqman Affandi, Rudy Ariyanto, Ahmadi Yuli Ananta, Yan Watequlis Syaifudin, dan Budi Harijanto dibatasi pada hari mereka berada di kampus menurut jadwal dosen; dosen lain dianggap dapat hadir pada semua hari demo.")
    for d, js in pengecualian_dipakai.items():
        L.append("- **Pengecualian:** %s memiliki %d kelas tetapi hanya %d sesi pada hari hadirnya, sehingga %s dijadwalkan pada %s %s atas arahan koordinator (di luar hari hadir menurut jadwal dosen); mohon dikonfirmasi kepada beliau." % (
            tampil[d], len(peta[d]), len(peta[d]) - len(js), ", ".join(x["kelas"] for x in js), js[0]["hari"], js[0]["sesi"]))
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
            L.append("### Sesi %s (%s)\n" % (grup, gs[0]["jam"]))
            L.append("| Ruang | Kelas | Dosen yang hadir |")
            L.append("|---|---|---|")
            for j in sorted(gs, key=lambda x: x["ruang"]):
                L.append("| Ruang %d | %s | %s |" % (j["ruang"], j["kelas"], "; ".join(tampil[d] for d in j["dosen"])))
            L.append("")

    L.append("## Pemeriksaan Dosen dengan Batasan Hari\n")
    L.append("| Dosen | Status | Hari di kampus (jadwal dosen) | Kelas dan jadwal demo |")
    L.append("|---|---|---|---|")
    urut_hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
    for d, (hari, status, hal) in sorted(HARI_HADIR.items(), key=lambda x: (x[1][1], x[0])):
        js = sorted(peta.get(d, []), key=lambda x: x["slot"])
        isi = "; ".join("%s: %s %s%s" % (j["kelas"], j["hari"], j["grup"], " (pengecualian)" if j["hari"] not in hari else "") for j in js) or "(tidak mengampu PBL)"
        L.append("| %s | %s | %s | %s |" % (tampil.get(d, d.title()), status, ", ".join(h for h in urut_hari if h in hari), isi))
    L.append("")

    L.append("## Jadwal per Dosen (pemeriksaan tidak ada sesi ganda)\n")
    L.append("| Dosen | Jumlah sesi | Sesi yang dihadiri |")
    L.append("|---|---|---|")
    for d in sorted(peta, key=lambda x: tampil[x]):
        js = sorted(peta[d], key=lambda x: x["slot"])
        L.append("| %s | %d | %s |" % (tampil[d], len(js),
                                      "; ".join("%s %s (%s)" % (j["hari"][:3], j["sesi"], j["kelas"]) for j in js)))
    L.append("")
    L.append("**Pemeriksaan otomatis:** %d dosen diperiksa; 0 dosen tercatat pada dua kelas di sesi yang sama; "
             "seluruh sesi dosen dengan batasan hari jatuh pada hari hadirnya (kecuali pengecualian di atas); "
             "kelas internasional pada Jumat; %d kelas masing-masing tepat satu sesi.\n" % (len(peta), len(jadwal)))
    with open(os.path.join(OUT, "Jadwal-Demo-Day-PBL.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("kelas:", len(jadwal), "| sesi:", K, "(terakhir:", terakhir["hari"], terakhir["sesi"] + ")",
          "| ruang paralel minimum:", ruang_min, "| kelas lain di Jumat:", jumat_lain, "| dosen dengan sesi ganda: 0")


if __name__ == "__main__":
    main()
