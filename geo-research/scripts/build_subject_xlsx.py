import sys, os
XLSX_SKILL_DIR = "/home/z/my-project/skills/xlsx"
for sub in [XLSX_SKILL_DIR, os.path.join(XLSX_SKILL_DIR, "templates")]:
    if sub not in sys.path:
        sys.path.insert(0, sub)

import importlib.util
from openpyxl import Workbook
from openpyxl.utils import get_column_letter
from templates.base import (PRIMARY, PRIMARY_LIGHT, FONT_NAME, HEADER_BOLD,
                            PatternFill, Font, Border, Side, Alignment)

# ---------- load subjects ----------
ORDER = ['a_foundation_d_geology.py', 'b_physical.py', 'c_human.py', 'e_carto_f_gis.py',
         'g_rs_h_env.py', 'i_regional_j_research.py', 'k_advanced.py']
SUBJECTS = []
for f in ORDER:
    spec = importlib.util.spec_from_file_location(f.replace('.py', ''), f'/home/z/my-project/geo-research/subjects/{f}')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    SUBJECTS += m.SUBJECTS

DIV_NAMES = {
    "A": "Foundations of Geography", "B": "Physical Geography", "C": "Human Geography",
    "D": "Geology and Earth Sciences", "E": "Cartography and Map Science",
    "F": "GIS and Geospatial Technology", "G": "Remote Sensing",
    "H": "Environmental Geography", "I": "Regional and Development Geography",
    "J": "Research and Professional Methods", "K": "Advanced Geography"}

# ---------- styles ----------
header_fill = PatternFill("solid", fgColor=PRIMARY)
header_font = Font(name=FONT_NAME, bold=True, color="FFFFFF", size=10)
body_font = Font(name=FONT_NAME, size=10)
small_font = Font(name=FONT_NAME, size=9, color="444444")
alt_fill = PatternFill("solid", fgColor="F4F6F8")
band_fill = PatternFill("solid", fgColor=PRIMARY_LIGHT)
thin = Side(style="thin", color="C9CFD6")
border = Border(left=thin, right=thin, top=thin, bottom=thin)
wrap = Alignment(wrap_text=True, vertical="top")
center = Alignment(horizontal="center", vertical="center")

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

wb = Workbook()
wb.properties.creator = "Z.ai"

# ---------- Sheet 1: README ----------
ws = wb.active; ws.title = "README"
rows = [
    ["GEOGRAPHY SUBJECT MASTER INDEX"],
    ["Companion database to: The Complete Geography Knowledge & University Curriculum"],
    [""],
    ["Purpose", "Master index of every subject, topic and subtopic in the unified Geography Master Curriculum, built for Indonesian geography education research."],
    ["Scope", f"{len(SUBJECTS)} subjects across 11 academic divisions (A-K), {sum(len(s['topics']) for s in SUBJECTS)} topics, {sum(len(t['subtopics']) for s in SUBJECTS for t in s['topics'])} subtopics."],
    ["Levels covered", "S1 undergraduate core (Semester 1-8), advanced S1 electives, S2/S3 postgraduate-level subjects (Division K)."],
    ["Data source", "Synthesized academic knowledge base aligned with Indonesian university curricula patterns (IGI core curriculum, KKNI/SN-Dikti framework) and international geography syllabi standards."],
    ["Verification note", "This file is a knowledge framework, not an official syllabus of any single university. University-specific verified plans are documented in University_Curriculum_Comparison.xlsx."],
    [""],
    ["Sheet", "Contents"],
    ["Master Index", "One row per subject: code, title (EN + ID), division, level, typical semester, typical SKS load."],
    ["Topics & Subtopics", "Long-format listing of every topic and subtopic per subject (sorting/filtering friendly)."],
    ["Software & Tools", "Software and technical tools mapped to each subject."],
    ["Textbooks", "Recommended textbooks and references per subject."],
    ["Competencies", "Expected student competencies per subject."],
    ["Practical & Field", "Laboratory exercises and fieldwork activities per subject."],
    ["Statistics", "Counts by division for quick orientation."],
]
for r in rows: ws.append(r)
ws["A1"].font = Font(name=FONT_NAME, bold=True, size=14, color=PRIMARY)
ws["A2"].font = small_font
set_widths(ws, [24, 110])
style_body(ws, start=4)
for row in ws.iter_rows(min_row=4, max_row=ws.max_row):
    row[0].font = Font(name=FONT_NAME, bold=True, size=10, color=PRIMARY)
ws.freeze_panes = "A5"

# ---------- Sheet 2: Master Index ----------
ws = wb.create_sheet("Master Index")
ws.append(["Code", "Subject Title", "Indonesian Course Name Context", "Division", "Academic Level",
           "Typical Semester", "Typical SKS", "Topics", "Subtopics"])
for s in SUBJECTS:
    code = s["code"]; div_letter = code.split("-")[0]
    # Indonesian name is inside parentheses in title
    title = s["title"]
    if "(" in title and title.endswith(")"):
        en = title[:title.rfind("(")].strip()
        idn = title[title.rfind("(")+1:-1].strip()
    else:
        en, idn = title, ""
    ws.append([code, en, idn, DIV_NAMES[div_letter], s["level"], s["semester"], s["credits"],
               len(s["topics"]), sum(len(t["subtopics"]) for t in s["topics"])])
style_header(ws)
style_body(ws)
set_widths(ws, [8, 38, 30, 30, 30, 18, 10, 9, 10])
ws.freeze_panes = "A2"
ws.auto_filter.ref = f"A1:I{ws.max_row}"

# ---------- Sheet 3: Topics & Subtopics ----------
ws = wb.create_sheet("Topics & Subtopics")
ws.append(["Code", "Subject", "Division", "Topic No", "Topic", "Subtopic No", "Subtopic"])
for s in SUBJECTS:
    en = s["title"][:s["title"].rfind("(")].strip() if "(" in s["title"] else s["title"]
    for ti, t in enumerate(s["topics"], 1):
        for si, st in enumerate(t["subtopics"], 1):
            ws.append([s["code"], en, DIV_NAMES[s["code"].split("-")[0]], ti, t["title"], si, st])
style_header(ws)
# performance: only font/border, light alt
for i, row in enumerate(ws.iter_rows(min_row=2)):
    for cell in row:
        cell.font = body_font; cell.border = border
        cell.alignment = Alignment(vertical="top")
        if i % 2 == 1: cell.fill = alt_fill
set_widths(ws, [8, 34, 26, 9, 32, 9, 62])
ws.freeze_panes = "A2"
ws.auto_filter.ref = f"A1:G{ws.max_row}"

# ---------- Sheet 4: Software & Tools ----------
ws = wb.create_sheet("Software & Tools")
ws.append(["Code", "Subject", "Software / Tool"])
for s in SUBJECTS:
    en = s["title"][:s["title"].rfind("(")].strip() if "(" in s["title"] else s["title"]
    for sw in s["software"]:
        ws.append([s["code"], en, sw])
style_header(ws); style_body(ws)
set_widths(ws, [8, 40, 70])
ws.freeze_panes = "A2"; ws.auto_filter.ref = f"A1:C{ws.max_row}"

# ---------- Sheet 5: Textbooks ----------
ws = wb.create_sheet("Textbooks")
ws.append(["Code", "Subject", "Recommended Textbook / Reference"])
for s in SUBJECTS:
    en = s["title"][:s["title"].rfind("(")].strip() if "(" in s["title"] else s["title"]
    for tb in s["textbooks"]:
        ws.append([s["code"], en, tb])
style_header(ws); style_body(ws)
set_widths(ws, [8, 38, 90])
ws.freeze_panes = "A2"; ws.auto_filter.ref = f"A1:C{ws.max_row}"

# ---------- Sheet 6: Competencies ----------
ws = wb.create_sheet("Competencies")
ws.append(["Code", "Subject", "Expected Student Competency", "Advanced Learning Directions"])
for s in SUBJECTS:
    en = s["title"][:s["title"].rfind("(")].strip() if "(" in s["title"] else s["title"]
    for c in s["competencies"]:
        ws.append([s["code"], en, c, ""])
    # advanced directions appended on last row of group
    ws.cell(row=ws.max_row, column=4).value = " | ".join(s["advanced"])
style_header(ws); style_body(ws)
set_widths(ws, [8, 36, 60, 60])
ws.freeze_panes = "A2"; ws.auto_filter.ref = f"A1:D{ws.max_row}"

# ---------- Sheet 7: Practical & Field ----------
ws = wb.create_sheet("Practical & Field")
ws.append(["Code", "Subject", "Laboratory Exercises", "Fieldwork Activities"])
for s in SUBJECTS:
    en = s["title"][:s["title"].rfind("(")].strip() if "(" in s["title"] else s["title"]
    labs = "\n".join(f"- {x}" for x in s["labs"])
    fw = "\n".join(f"- {x}" for x in s["fieldwork"])
    ws.append([s["code"], en, labs, fw])
style_header(ws); style_body(ws)
set_widths(ws, [8, 34, 62, 62])
ws.freeze_panes = "A2"; ws.auto_filter.ref = f"A1:D{ws.max_row}"

# ---------- Sheet 8: Statistics ----------
ws = wb.create_sheet("Statistics")
ws.append(["Division", "Subjects", "Topics", "Subtopics"])
from collections import OrderedDict
stats = OrderedDict()
for s in SUBJECTS:
    d = s["code"].split("-")[0]
    st = stats.setdefault(d, [0, 0, 0])
    st[0] += 1; st[1] += len(s["topics"]); st[2] += sum(len(t["subtopics"]) for t in s["topics"])
for d, (a, b, c) in stats.items():
    ws.append([f"{d} - {DIV_NAMES[d]}", a, b, c])
ws.append(["TOTAL", sum(x[0] for x in stats.values()), sum(x[1] for x in stats.values()), sum(x[2] for x in stats.values())])
style_header(ws); style_body(ws)
for cell in ws[ws.max_row]:
    cell.fill = band_fill; cell.font = Font(name=FONT_NAME, bold=True, size=10)
set_widths(ws, [42, 12, 12, 12])
ws.freeze_panes = "A2"

out = "/home/z/my-project/geo-research/deliverables/Geography_Subject_Master_Index.xlsx"
wb.save(out)
print("Saved:", out)
print("Rows: MasterIndex", wb["Master Index"].max_row, "| Topics", wb["Topics & Subtopics"].max_row,
      "| Software", wb["Software & Tools"].max_row, "| Textbooks", wb["Textbooks"].max_row)
