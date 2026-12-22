import sys, os, json
XLSX_SKILL_DIR = "/home/z/my-project/skills/xlsx"
for sub in [XLSX_SKILL_DIR, os.path.join(XLSX_SKILL_DIR, "templates")]:
    if sub not in sys.path:
        sys.path.insert(0, sub)

from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from templates.base import (PRIMARY, PRIMARY_LIGHT, FONT_NAME,
                            PatternFill, Font, Border, Side, Alignment)

univ = json.load(open('/home/z/my-project/geo-research/data/universities.json'))
cur = json.load(open('/home/z/my-project/geo-research/data/curricula.json'))

header_fill = PatternFill("solid", fgColor=PRIMARY)
header_font = Font(name=FONT_NAME, bold=True, color="FFFFFF", size=10)
body_font = Font(name=FONT_NAME, size=10)
small_font = Font(name=FONT_NAME, size=9, color="444444")
alt_fill = PatternFill("solid", fgColor="F4F6F8")
band_fill = PatternFill("solid", fgColor=PRIMARY_LIGHT)
ok_fill = PatternFill("solid", fgColor="E3F2E1")
warn_fill = PatternFill("solid", fgColor="FFF3DC")
thin = Side(style="thin", color="C9CFD6")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

def style_header(ws, row=1):
    for cell in ws[row]:
        cell.fill = header_fill; cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = border

def style_body(ws, start=2, alt=True):
    for i, row in enumerate(ws.iter_rows(min_row=start)):
        for cell in row:
            cell.font = body_font; cell.border = border
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            if alt and (i % 2 == 1):
                cell.fill = alt_fill

def set_widths(ws, widths):
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

def title_block(ws, title, subtitle):
    ws["A1"] = title; ws["A1"].font = Font(name=FONT_NAME, bold=True, size=13, color=PRIMARY)
    ws["A2"] = subtitle; ws["A2"].font = small_font

wb = Workbook()
wb.properties.creator = "Z.ai"

# ---------- README ----------
ws = wb.active; ws.title = "README"
rows = [
    ["UNIVERSITY CURRICULUM COMPARISON"], 
    ["Indonesian Geography Higher Education - research database"],
    [""],
    ["Purpose", "Structured comparison of Indonesian universities offering geography and geography-related programs: faculties, program names, verification status, verified semester plans, and cross-university subject presence."],
    ["Universities researched", f"{len([u for u in univ['universities'] if u.get('programs')])} institutions with verified program information."],
    ["Verification statuses", "VERIFIED_FETCHED = official page retrieved and parsed; VERIFIED_SEARCH = confirmed via official-domain search results; PATTERN = synthesized national pattern, not an official syllabus."],
    ["Integrity rule", "Official curricula are never merged into a fictional national curriculum. Archetype plans are explicitly labeled PATTERN and describe typical structures only."],
    [""],
    ["Sheet", "Contents"],
    ["Universities & Programs", "Institution, faculty, program, degree, verification, source URLs."],
    ["UNP Verified Plan", "Full 8-semester course plan of S1 Geografi Universitas Negeri Padang (official page, parsed)."],
    ["UNNES Geografi Courses", "Official course list of S1 Geografi Universitas Negeri Semarang with SKS."],
    ["UNNES P.Geografi", "Official metadata of S1 Pendidikan Geografi UNNES (accreditation, graduate profiles, Semester 1 courses)."],
    ["UGM & ULM Verified", "UGM S1 Pembangunan Wilayah IGI-designated Semester 1 courses; ULM Semester 1 courses."],
    ["Archetype P.Geografi", "Synthesized semester-by-semester pattern for teacher-education track (PATTERN)."],
    ["Archetype Ilmu Geografi", "Synthesized semester-by-semester pattern for science track (PATTERN)."],
    ["Presence Matrix", "Subject presence and typical semester across programs and universities."],
    ["Not Verified", "Programs that could not be confirmed this round - listed for transparency."],
]
for r in rows: ws.append(r)
ws["A1"].font = Font(name=FONT_NAME, bold=True, size=14, color=PRIMARY)
ws["A2"].font = small_font
set_widths(ws, [26, 115])
style_body(ws, start=4)
for row in ws.iter_rows(min_row=4, max_row=ws.max_row):
    row[0].font = Font(name=FONT_NAME, bold=True, size=10, color=PRIMARY)
ws.freeze_panes = "A5"

# ---------- Universities & Programs ----------
ws = wb.create_sheet("Universities & Programs")
ws.append(["University", "City", "Faculty / Department", "Program", "Degree", "Notes", "Verification", "Source URL(s)"])
for u in univ["universities"]:
    if not u.get("programs"): continue
    for p in u["programs"]:
        ws.append([u["name"], u["city"], u["faculty"], p["name"], p.get("degree", ""),
                   p.get("notes", "")[:500], p.get("verification", ""),
                   "; ".join(u.get("sources", []))[:400]])
    if u.get("caveat"):
        ws.append([u["name"], u["city"], "", "CAVEAT", "", u["caveat"], "NOTE", ""])
style_header(ws); style_body(ws)
# color verification column
for row in ws.iter_rows(min_row=2):
    v = row[6].value or ""
    if "VERIFIED" in v: row[6].fill = ok_fill
    elif v in ("PATTERN",): row[6].fill = warn_fill
set_widths(ws, [26, 16, 32, 34, 18, 60, 16, 45])
ws.freeze_panes = "A2"; ws.auto_filter.ref = f"A1:H{ws.max_row}"

# ---------- UNP Verified Plan ----------
ws = wb.create_sheet("UNP Verified Plan")
title_block(ws, "S1 Geografi - Universitas Negeri Padang (FIS, Departemen Geografi)",
            "Official curriculum 2017/2019/2020 - source: geografi.fis.unp.ac.id (VERIFIED_FETCHED). Total SKS shown is the sum of listed courses; elective pools mean not all rows are taken simultaneously.")
hdr = ["Semester", "No", "Course Code", "Course Name", "SKS"]
ws.append(hdr); style_header(ws, 3)
plan = cur["unp_verified_plan"]["semesters"]
for sem in sorted(plan, key=int):
    for c in plan[sem]:
        ws.append([int(sem), c.get("no", ""), c["code"], c["name"], c["sks"]])
style_body(ws, start=4)
set_widths(ws, [10, 6, 16, 62, 8])
ws.freeze_panes = "A4"

# ---------- UNNES Geografi Courses ----------
ws = wb.create_sheet("UNNES Geografi Courses")
title_block(ws, "S1 Geografi - Universitas Negeri Semarang (FISIP, Jurusan Geografi)",
            "Official course list with SKS - source: unnes.ac.id/geografi-s1 (VERIFIED_FETCHED). Accreditation: UNGGUL (LAMSAMA 2023-2028) + AQAS international until 2027.")
ws.append(["No", "Course Name (official page)", "SKS"]); style_header(ws, 3)
for i, c in enumerate(cur["unnes_geografi_courses"], 1):
    ws.append([i, c["name"], c["sks"]])
style_body(ws, start=4)
set_widths(ws, [6, 64, 8])
ws.freeze_panes = "A4"

# ---------- UNNES P.Geografi ----------
ws = wb.create_sheet("UNNES P.Geografi")
meta = cur["unnes_pendidikan_geografi_meta"]
title_block(ws, "S1 Pendidikan Geografi - Universitas Negeri Semarang",
            meta["verification"] + " - " + meta["source"])
r = 3
ws[f"A{r}"] = "Field"; ws[f"B{r}"] = "Value"; style_header(ws, r); r += 1
for k, v in [("Degree", meta["degree"]), ("Accreditation", meta["accreditation"])]:
    ws[f"A{r}"] = k; ws[f"B{r}"] = v; r += 1
for gp in meta["graduate_profiles"]:
    ws[f"A{r}"] = "Graduate profile"; ws[f"B{r}"] = gp; r += 1
r += 1
ws[f"A{r}"] = "Semester 1 course"; ws[f"B{r}"] = "Code (official)"; style_header(ws, r); r += 1
for c in meta["semester_1_courses_from_search"]:
    ws[f"A{r}"] = c["name"]; ws[f"B{r}"] = c["code"]; r += 1
style_body(ws, start=4)
set_widths(ws, [30, 60])

# ---------- UGM & ULM Verified ----------
ws = wb.create_sheet("UGM & ULM Verified")
ugm = cur["ugm_pw_verified"]; ulm = cur["ulm_verified_s1"]
title_block(ws, "Additional verified structures",
            "UGM: pw.geo.ugm.ac.id (VERIFIED_FETCHED, Kurikulum 2022, 144 SKS). ULM: geografi.ulm.ac.id (VERIFIED_FETCHED, Kurikulum 2020).")
r = 3
ws[f"A{r}"] = "UGM S1 Pembangunan Wilayah - Semester 1 (IGI-designated)"; ws.merge_cells(f"A{r}:B{r}"); style_header(ws, r); r += 1
ws[f"A{r}"] = "Course"; ws[f"B{r}"] = "SKS / Status"; style_header(ws, r); r += 1
for c in ugm["semester_1_verified"]:
    ws[f"A{r}"] = c["name"]; ws[f"B{r}"] = f"{c['sks']} SKS - {c['status']}"; r += 1
r += 2
ws[f"A{r}"] = "ULM Geografi FISIP - Semester 1 (verified courses)"; ws.merge_cells(f"A{r}:B{r}"); style_header(ws, r); r += 1
ws[f"A{r}"] = "Course"; ws[f"B{r}"] = "Note"; style_header(ws, r); r += 1
for c in ulm["semester_1_verified"]:
    ws[f"A{r}"] = c; ws[f"B{r}"] = "Official kurikulum 2020"; r += 1
style_body(ws, start=3)
set_widths(ws, [55, 30])

# ---------- Archetypes ----------
for key, sheet_title in [("archetype_pendidikan_geografi", "Archetype P.Geografi"),
                          ("archetype_ilmu_geografi", "Archetype Ilmu Geografi")]:
    ws = wb.create_sheet(sheet_title)
    plan = cur[key]
    title_block(ws, plan["plan"], plan["verification"] + " | Total SKS: " + plan["total_sks"])
    ws.append(["Semester", "Course (typical)", "Typical SKS", "Category"]); style_header(ws, 3)
    for sem in sorted(plan["semesters"], key=int):
        for c in plan["semesters"][sem]:
            ws.append([int(sem), c["name"], c["sks"], c["type"]])
    style_body(ws, start=4)
    set_widths(ws, [10, 66, 12, 16])
    ws.freeze_panes = "A4"

# ---------- Presence Matrix ----------
ws = wb.create_sheet("Presence Matrix")
title_block(ws, "Subject presence and typical semester across plans",
            "Columns: PG-Archetype = Pendidikan Geografi pattern; IG-Archetype = Ilmu Geografi pattern; UNP = verified S1 Geografi UNP; UNNES = verified course list. '-' = not present in that plan.")
ws.append(["Subject", "PG-Archetype (sem)", "IG-Archetype (sem)", "UNP S1 Geografi (verified sem)",
           "UNNES S1 Geografi (verified)", "Notes"])
for row in cur["presence_matrix"]:
    ws.append(row)
style_header(ws, 3); style_body(ws, start=4)
for row in ws.iter_rows(min_row=4):
    for cell in row[1:5]:
        if cell.value not in ("-", None): cell.fill = ok_fill
set_widths(ws, [40, 18, 18, 22, 22, 34])
ws.freeze_panes = "A4"

# ---------- Not Verified ----------
ws = wb.create_sheet("Not Verified")
title_block(ws, "Programs not directly verified this round", "Listed transparently per Phase 8 quality-control requirements; do not treat as confirmed.")
ws.append(["Program", "Status / Reason"]); style_header(ws, 3)
for nv in univ["not_verified_this_round"]:
    ws.append([nv["name"], nv["note"]])
style_body(ws, start=4)
set_widths(ws, [50, 90])

out = "/home/z/my-project/geo-research/deliverables/University_Curriculum_Comparison.xlsx"
wb.save(out)
print("Saved:", out)
for s in wb.sheetnames:
    print(f"  {s}: {wb[s].max_row} rows")
