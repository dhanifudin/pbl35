"""Ubah jadwal-demo-day.csv menjadi Jadwal-Demo-Day-PBL.xlsx (sheet Jadwal, Ringkasan, Per Dosen).

Jalankan dari folder skrip ini setelah buat_jadwal_demo.py:
    uv run --with openpyxl python -I buat_xlsx.py jadwal-demo-day.csv Jadwal-Demo-Day-PBL.xlsx
"""
import csv, sys, collections
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.table import Table, TableStyleInfo

src, out = sys.argv[1], sys.argv[2]
rows = list(csv.DictReader(open(src, encoding="utf-8-sig")))
head = Font(bold=True, color="FFFFFF"); fill = PatternFill("solid", fgColor="0F5F4C")
wrap = Alignment(wrap_text=True, vertical="top"); thin = Side(style="thin", color="C3D8CF")
box = Border(left=thin, right=thin, top=thin, bottom=thin)

def sheet(ws, header, data, widths):
    ws.append(header)
    for d in data: ws.append(d)
    for c in ws[1]:
        c.font = head; c.fill = fill; c.alignment = wrap
    for r in ws.iter_rows():
        for c in r:
            c.border = box
            if c.row > 1: c.alignment = wrap
    for i, w in enumerate(widths): ws.column_dimensions[chr(65 + i)].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = "1:1"

wb = Workbook()
ws = wb.active; ws.title = "Jadwal"
sheet(ws, ["Hari", "Tanggal", "Sesi", "Jam", "Kelas", "Dosen yang hadir"],
      [[r["Hari"], r["Tanggal"], r["Sesi"], r["Jam"], r["Kelas"], r["Dosen"]] for r in rows],
      [10, 20, 9, 14, 10, 100])

days = []; grid = collections.defaultdict(list)
for r in rows:
    k = (r["Hari"], r["Tanggal"])
    if k not in days: days.append(k)
    grid[(k, r["Sesi"])].append(r["Kelas"])
sheet(wb.create_sheet("Ringkasan"), ["Hari", "Tanggal", "Sesi Pagi", "Sesi Siang"],
      [[h, t, ", ".join(grid[((h, t), "Pagi")]) or "-", ", ".join(grid[((h, t), "Siang")]) or "-"] for h, t in days],
      [10, 20, 45, 45])

per = collections.defaultdict(list)
for r in rows:
    for n in (x.strip() for x in r["Dosen"].split(";")):
        if n: per[n].append(r)
data = []
for n in sorted(per, key=str.lower):
    for r in per[n]:
        data.append([n, r["Hari"], r["Tanggal"], r["Sesi"], r["Jam"], r["Kelas"]])
sheet(wb.create_sheet("Per Dosen"), ["Dosen", "Hari", "Tanggal", "Sesi", "Jam", "Kelas"], data, [34, 10, 20, 9, 14, 10])
wb.save(out)

chk = load_workbook(out)
print("sheets", chk.sheetnames, "| baris jadwal", chk["Jadwal"].max_row - 1,
      "| kelas unik", len({r["Kelas"] for r in rows}), "| dosen", len(per), "| baris per dosen", len(data))
