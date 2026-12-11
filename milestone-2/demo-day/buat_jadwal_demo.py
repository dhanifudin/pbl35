"""Susun jadwal Demo Day PBL (sesi per kelas) tanpa bentrok dosen.

Jalankan dari akar repo:
    uv run --with openpyxl --with ortools python -I milestone-2/demo-day/buat_jadwal_demo.py [--ruang N]

Sesi hanya dua per hari: Pagi dan Siang. Satu sesi adalah satu blok setengah hari; kelas-kelas pada sesi yang
sama berjalan paralel di ruang berbeda.

Pemesanan ruang sudah tetap per tanggal, sehingga jumlah kelas pada tiap sesi harus sama persis dengan
jadwal-sebelumnya.csv; hanya kelas yang boleh bertukar tempat.

Masukan:
- docs/Plotting Dosen Gasal 2026-2027.xlsx (kelas, mata kuliah, dosen).
- docs/Jadwal Per Dosen Ganjil 2026-2027 (6).pdf (hari mengajar tiap dosen; tidak disimpan di repositori).
- jadwal-sebelumnya.csv : jadwal yang sudah diumumkan beserta jumlah ruang per sesi.
- TIDAK_BISA  : hari ketika seorang dosen tidak dapat hadir.
- JAM_KULIAH  : hari dan sesi kuliah kelas PBL untuk dosen senior dan dosen yang minta disesuaikan.
- KELAS_INTERNASIONAL: dijadwalkan pada hari Jumat.

Keluaran (di folder skrip ini):
- Jadwal-Demo-Day-PBL.md  : jadwal per hari dan sesi.
- jadwal-demo-day.csv     : satu baris per kelas.

Aturan keras: satu sesi per kelas; satu dosen paling banyak satu kelas per sesi; jumlah kelas per sesi tetap;
kelas internasional pada Jumat; TIDAK_BISA; dosen senior hanya pada hari mengajar. Prioritas (berurutan):
(1) paling sedikit dosen pada HARI_KETAT yang dijadwalkan di hari tidak mengajar, (2) dosen senior: hari lalu
sesi sama dengan jam kuliah, (3) dosen lain di JAM_KULIAH: hari lalu sesi, (4) paling sedikit dosen lain di
hari tidak mengajar, (5) paling sedikit kelas yang pindah.
"""
import collections
import csv
import html
import os
import re
import subprocess
import sys
import unicodedata

import openpyxl
from ortools.sat.python import cp_model

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PLOT = os.path.join(ROOT, "docs", "Plotting Dosen Gasal 2026-2027.xlsx")
OUT = os.path.dirname(os.path.abspath(__file__))
PDF_JADWAL = os.path.join(ROOT, "docs", "Jadwal Per Dosen Ganjil 2026-2027 (6).pdf")

# Hanya dua sesi per hari. Senin dan Selasa hanya siang. Jumat pagi selesai sebelum salat Jumat.
SESI_JAM = {"Pagi": "08:00–11:30", "Siang": "13:00–16:30"}
SESI_JAM_JUMAT = {"Pagi": "07:30–11:15", "Siang": "13:00–16:30"}
HARI = [
    ("Senin", "14 Desember 2026", ["Siang"]),
    ("Selasa", "15 Desember 2026", ["Siang"]),
    ("Rabu", "16 Desember 2026", ["Pagi", "Siang"]),
    ("Kamis", "17 Desember 2026", ["Pagi", "Siang"]),
    ("Jumat", "18 Desember 2026", ["Pagi", "Siang"]),
]

# Dosen yang tidak dapat hadir pada hari tertentu (nama dinormalkan, lihat norm()).
TIDAK_BISA = {"dimas wahyu wibowo": {"Rabu"}}

SENIOR = {"rudy ariyanto", "ahmadi yuli ananta", "yan watequlis syaifudin", "budi harijanto"}
# Dosen yang kehadirannya paling terbatas; pengecualian diusahakan sesedikit mungkin.
KETAT = SENIOR | {"dinny wahyu widarti", "mahmud yunus", "priska choirina", "rachmad imam tarecha",
                  "usman nurhasan", "luqman affandi"}

# Hari dan sesi kuliah kelas PBL menurut jadwal perkuliahan per dosen.
JAM_KULIAH = {
    "ahmadi yuli ananta": {"TI-2C": ("Jumat", "Siang"), "TI-2D": ("Jumat", "Pagi"), "TI-2E": ("Kamis", "Siang")},
    "budi harijanto": {"TI-2E": ("Kamis", "Siang"), "TI-2F": ("Senin", "Siang")},
    "rudy ariyanto": {"SIB-3B": ("Senin", "Siang"), "SIB-3F": ("Kamis", "Pagi")},
    "yan watequlis syaifudin": {"SIB-2E": ("Selasa", "Pagi"), "SIB-2F": ("Senin", "Siang"),
                                "SIB-2G": ("Jumat", "Pagi")},
    "dimas wahyu wibowo": {"SIB-2A": ("Rabu", "Siang"), "SIB-2B": ("Jumat", "Siang"), "TI-2D": ("Senin", "Siang"),
                           "TI-2F": ("Kamis", "Siang")},
    "pramana yoga saputra": {"SIB-3A": ("Kamis", "Pagi"), "SIB-3G": ("Rabu", "Pagi"), "TI-2A": ("Jumat", "Siang"),
                             "TI-2B": ("Jumat", "Siang"), "TI-2I": ("Selasa", "Pagi")},
}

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


HARI_KERJA = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]


def baca_hari_mengajar():
    """Hari mengajar tiap dosen dari jadwal perkuliahan (satu dosen per halaman, grid aSc Timetables).

    Sebuah hari dihitung mengajar bila baris harinya berisi teks apa pun (kode kelas, mata kuliah, ruang),
    sehingga kelas gabungan (SIB3E/SIB3F) dan kelas S2 ikut terhitung."""
    xml = subprocess.run(["pdftotext", "-bbox-layout", PDF_JADWAL, "-"], capture_output=True, text=True,
                         check=True).stdout
    hasil = {}
    for hal in re.findall(r"<page .*?</page>", xml, re.S):
        kata = [(float(x0), float(y0), float(x1), float(y1), html.unescape(t)) for x0, y0, x1, y1, t in
                re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', hal)]
        awal = next((i for i, w in enumerate(kata) if w[4] == "Dosen:"), None)
        if awal is None:
            continue
        y_nama = kata[awal][1]
        nama = " ".join(w[4] for w in sorted(kata) if abs(w[1] - y_nama) < 3 and w[0] > kata[awal][0]
                        and w[4] not in ("SEM.", "GANJIL", "TA.", "2026/2027"))
        label = {w[4]: w for w in kata if w[4] in HARI_KERJA}
        assert len(label) == 5, "Baris hari tidak lengkap: " + nama
        baris = {h: (w[1] + w[3]) / 2 for h, w in label.items()}
        tepi = max(w[2] for w in label.values()) + 2
        jarak = (baris["Jumat"] - baris["Senin"]) / 4
        hari = set()
        for x0, y0, x1, y1, t in kata:
            y = (y0 + y1) / 2
            if x0 > tepi and baris["Senin"] - jarak * 0.48 <= y <= baris["Jumat"] + jarak * 0.48:
                hari.add(min(baris, key=lambda h: abs(baris[h] - y)))
        hasil[norm(nama)] = hari
    return hasil


def cocokkan_nama(dosen, jadwal_pdf):
    """Nama di plotting -> hari mengajar; nama di PDF boleh membawa sisa gelar atau nama tengah."""
    hasil = {}
    for d in dosen:
        t = d.split()
        calon = [n for n in jadwal_pdf if (n + " ").startswith(d + " ") or (d + " ").startswith(n + " ")]
        if not calon:
            calon = [n for n in jadwal_pdf if n.split()[:2] == t[:2]]
        if len(calon) == 1:
            hasil[d] = jadwal_pdf[calon[0]]
    return hasil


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


def baca_sebelumnya(slots):
    idx = {(s["hari"], s["sesi"]): i for i, s in enumerate(slots)}
    with open(os.path.join(OUT, "jadwal-sebelumnya.csv"), encoding="utf-8-sig") as f:
        return {r["Kelas"]: idx[r["Hari"], r["Sesi"]] for r in csv.DictReader(f)}


def selesaikan(kelas, slots, hari_ajar, lama):
    """CP-SAT dengan tujuan berurutan (lihat docstring modul)."""
    nama = sorted(kelas, key=urut_kelas)
    dosen = {k: set().union(*kelas[k].values()) for k in nama}
    semua_dosen = sorted(set().union(*dosen.values()))
    kapasitas = collections.Counter(lama.values())
    m = cp_model.CpModel()
    x = {}
    for k in nama:
        for i, sl in enumerate(slots):
            if k in KELAS_INTERNASIONAL and sl["hari"] != "Jumat":
                continue
            if any(sl["hari"] in TIDAK_BISA.get(d, ()) for d in dosen[k]):
                continue
            if any(d in SENIOR and sl["hari"] not in hari_ajar[d] for d in dosen[k]):
                continue
            x[k, i] = m.NewBoolVar("x_%s_%d" % (k, i))
        m.AddExactlyOne([x[k, i] for i in range(len(slots)) if (k, i) in x])
    for i in range(len(slots)):
        for d in semua_dosen:
            m.AddAtMostOne([x[k, i] for k in nama if d in dosen[k] and (k, i) in x])
        m.Add(sum(x[k, i] for k in nama if (k, i) in x) == kapasitas[i])

    def beda_jam(senior, sesi_juga):
        def f(k, i):
            sesi = (slots[i]["hari"], slots[i]["sesi"])
            n = 0
            for d, jam in JAM_KULIAH.items():
                if (d in SENIOR) == senior and k in jam:
                    n += sesi != jam[k] if sesi_juga else sesi[0] != jam[k][0]
            return n
        return f

    def tak_mengajar(siapa):
        return lambda k, i: sum(d in siapa and slots[i]["hari"] not in hari_ajar[d] for d in dosen[k])

    tujuan = [tak_mengajar(KETAT), beda_jam(True, False), beda_jam(True, True), beda_jam(False, False),
              beda_jam(False, True), tak_mengajar(set(semua_dosen)), lambda k, i: i != lama[k]]
    for f in tujuan:
        t = sum(int(f(k, i)) * v for (k, i), v in x.items())
        m.Minimize(t)
        sv = cp_model.CpSolver()
        sv.parameters.max_time_in_seconds = 60
        sv.parameters.num_workers = 8
        if sv.Solve(m) != cp_model.OPTIMAL:
            return None
        m.Add(t <= int(sv.ObjectiveValue()))
    return {k: i for (k, i), v in x.items() if sv.Value(v)}


def main():
    kelas, tampil = baca_kelas()
    for k in KELAS_INTERNASIONAL:
        assert k in kelas, "Kelas internasional tidak ditemukan: " + k
    slots = slot_list()
    semua_dosen = sorted({d for v in kelas.values() for ds in v.values() for d in ds})
    hari_ajar = cocokkan_nama(semua_dosen, baca_hari_mengajar())
    hilang = [d for d in semua_dosen if d not in hari_ajar]
    assert not hilang, "Dosen tidak ditemukan di jadwal perkuliahan: " + ", ".join(hilang)
    lama = baca_sebelumnya(slots)
    hasil = selesaikan(kelas, slots, hari_ajar, lama)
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
        assert not any(x["hari"] in TIDAK_BISA.get(d, ()) for x in js), "Dosen tidak bisa hadir: " + d
    assert collections.Counter(hasil.values()) == collections.Counter(lama.values()), "Jumlah kelas per sesi berubah"
    assert not any(d in SENIOR and x["hari"] not in hari_ajar[d] for d, js in peta.items() for x in js), "Dosen senior"
    assert all(j["hari"] == "Jumat" for j in jadwal if j["kelas"] in KELAS_INTERNASIONAL), "Kelas internasional pada Jumat"
    paralel = max(len(v) for v in per_slot.values())

    def pendek(n):
        """Nama tanpa gelar agar jadwal mudah dibaca."""
        judul = {"skom", "st", "sst", "ssn", "spd", "ssi", "mt", "mkom", "mmt", "msc", "meng", "mcs", "mti", "mm",
                 "mpd", "mtrt", "phd", "dr", "ir", "mmsi", "mds", "mmkom", "ss", "se", "sh", "mh", "me"}
        t = tampil[n].split(",")[0].split()
        while t and re.sub(r"[.\s]", "", t[-1]).lower() in judul:
            t.pop()
        return " ".join(t).rstrip(".")

    with open(os.path.join(OUT, "jadwal-demo-day.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Hari", "Tanggal", "Sesi", "Jam", "Kelas", "Dosen"])
        for j in sorted(jadwal, key=lambda x: (x["slot"], urut_kelas(x["kelas"]))):
            w.writerow([j["hari"], j["tanggal"], j["sesi"], j["jam"], j["kelas"], "; ".join(pendek(d) for d in j["dosen"])])

    L = []
    L.append("# Jadwal Demo Day PBL\n")
    L.append("**Senin 14 Desember – Jumat 18 Desember 2026**\n")
    L.append("## Ringkasan\n")
    L.append("| Hari | Sesi Pagi | Sesi Siang |")
    L.append("|---|---|---|")
    for hari, tgl, _ in HARI:
        js = [j for j in jadwal if j["hari"] == hari]
        if not js:
            continue
        def sel(g):
            return ", ".join(j["kelas"] for j in sorted((x for x in js if x["grup"] == g), key=lambda x: urut_kelas(x["kelas"]))) or "–"
        L.append("| **%s**<br>%s | %s | %s |" % (hari, tgl.replace(" 2026", ""), sel("Pagi"), sel("Siang")))
    L.append("")
    for hari, tgl, _ in HARI:
        js = [j for j in jadwal if j["hari"] == hari]
        if not js:
            continue
        L.append("## %s, %s\n" % (hari, tgl))
        for grup in ("Pagi", "Siang"):
            gs = sorted((j for j in js if j["grup"] == grup), key=lambda x: urut_kelas(x["kelas"]))
            if not gs:
                continue
            L.append("### Sesi %s · %s\n" % (grup, gs[0]["jam"].replace("–", " – ")))
            L.append("| Kelas | Dosen yang hadir |")
            L.append("|---|---|")
            for j in gs:
                L.append("| **%s** | %s |" % (j["kelas"], "; ".join(pendek(d) for d in j["dosen"])))
            L.append("")
    with open(os.path.join(OUT, "Jadwal-Demo-Day-PBL.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    pindah = [j for j in jadwal if j["slot"] != lama[j["kelas"]]]
    print("kelas:", len(jadwal), "| ruang paralel:", paralel, "| pindah:", len(pindah))
    for j in sorted(pindah, key=lambda x: urut_kelas(x["kelas"])):
        a = slots[lama[j["kelas"]]]
        print("  pindah %-7s %s %s -> %s %s" % (j["kelas"], a["hari"], a["sesi"], j["hari"], j["sesi"]))
    for j in jadwal:
        for d in j["dosen"]:
            if j["hari"] not in hari_ajar[d]:
                print("  tidak mengajar hari itu: %s, %s (%s)" % (pendek(d), j["hari"], j["kelas"]))

if __name__ == "__main__":
    main()
