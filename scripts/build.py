"""Build data/*.csv from the spreadsheets in archive/ (needs openpyxl)."""
import csv, glob, os, re
import openpyxl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")


def rows(path, sheet):
    wb = openpyxl.load_workbook(os.path.join(A, path), read_only=True, data_only=True)
    return [r for r in wb[sheet].iter_rows(values_only=True)]


def val(v):
    return "" if v in ("NA", "X", None) else int(v)


def write(name, header, data):
    with open(os.path.join(D, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(data)
    print(name, len(data))


# 1. Annual repatriations by type: Yearbook Table 39 (FY1892-2023) plus KHSM for FY2024
annual = []
for r in rows("yearbook-enforcement-fy2023.xlsx", "Table 39"):
    if isinstance(r[0], int):
        adm, enf, rem, exp, tot_rr, _tot_enf, tot = r[1:8]
        ret = (val(adm) or 0) + (val(enf) or 0) if r[0] >= 1927 else ""
        annual.append([r[0], val(adm), val(enf), ret, val(rem), val(exp), val(tot_rr), val(tot), "DHS Yearbook of Immigration Statistics 2023, Table 39"])
khsm = {}
for r in rows("khsm-repatriations-fy25m11.xlsx", "Annual Repatriation Type"):
    if isinstance(r[0], int):
        khsm.setdefault(r[0], {})[r[1]] = r[2]
k = khsm[2024]
adm, enf, rem, exp = k["Administrative Returns"], k["Enforcement Returns"], k["Removals"], k.get("Title 42 Expulsions", 0)
khsm_total = {r[0]: r[1] for r in rows("khsm-repatriations-fy25m11.xlsx", "Annual Repatriations") if isinstance(r[0], int)}
# KHSM rounds each cell to the nearest ten, so its own total is used (the parts may not sum)
annual.append([2024, adm, enf, adm + enf, rem, exp or "", khsm_total[2024] - exp, khsm_total[2024], "OHSS Key Homeland Security Metrics: Repatriations"])
write("repatriations-by-year.csv",
      ["fiscal_year", "administrative_returns", "enforcement_returns", "returns", "removals", "title42_expulsions", "removals_and_returns", "total_repatriations", "source"], annual)

# 2. Monthly repatriations by type, Oct 2009 - Nov 2024
MONTHS = {"October": 10, "November": 11, "December": 12, "January": 1, "February": 2, "March": 3, "April": 4,
          "May": 5, "June": 6, "July": 7, "August": 8, "September": 9}
monthly = {}
for r in rows("khsm-repatriations-fy25m11.xlsx", "Monthly Repatriation Type"):
    if isinstance(r[0], int):
        fy, mname = r[0], r[1].split()[1]
        m = MONTHS[mname]
        y = fy - 1 if m >= 10 else fy
        monthly.setdefault((f"{y}-{m:02d}-01", fy), {})[r[2]] = r[3]
# DHS's published monthly total (cells are rounded to ten, so the parts may not sum)
mtotal = {}
for r in rows("khsm-repatriations-fy25m11.xlsx", "Monthly Repatriations"):
    if isinstance(r[0], int):
        m = MONTHS[r[1].split()[1]]
        mtotal[f"{r[0] - 1 if m >= 10 else r[0]}-{m:02d}-01"] = r[2]
out = []
for (d, fy), v in sorted(monthly.items()):
    adm, enf, rem, exp = (v.get(t, 0) for t in ("Administrative Returns", "Enforcement Returns", "Removals", "Title 42 Expulsions"))
    out.append([d, fy, adm, enf, rem, exp, mtotal[d]])
write("repatriations-by-month.csv", ["date", "fiscal_year", "administrative_returns", "enforcement_returns", "removals", "title42_expulsions", "total_repatriations"], out)

# 3. ICE removals by fiscal year (ICE detention statistics)
ice = []
for path in sorted(glob.glob(os.path.join(A, "FY2*detentionStats*.xlsx"))):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    det = [r for r in wb[[n for n in wb.sheetnames if n.startswith("Detention")][0]].iter_rows(values_only=True)]
    for i, r in enumerate(det):
        cells = [c for c in r if c is not None]
        hit = [c for c in cells if isinstance(c, str) and re.match(r"ICE Removals: (EO)?FY(\d{4})", c)]
        if hit:
            fy = int(re.search(r"FY(\d{4})", hit[0]).group(1))
            total = [c for c in det[i + 2] if c is not None][-1]
            break
    through = ""
    for r in wb["Footnotes"].iter_rows(values_only=True):
        t = " ".join(str(c) for c in r if c)
        m = re.search(r"Removals data are updated through (\d\d)/(\d\d)/(\d{4})", t)
        if m:
            through = f"{m.group(3)}-{m.group(1)}-{m.group(2)}"
            break
    ice.append([fy, int(total), through, os.path.basename(path)])
write("ice-removals-by-year.csv", ["fiscal_year", "ice_removals", "data_through", "source_file"], sorted(ice))
