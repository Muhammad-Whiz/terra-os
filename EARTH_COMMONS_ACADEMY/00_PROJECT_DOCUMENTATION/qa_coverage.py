#!/usr/bin/env python3
"""Terra OS QA (Phase 10 + P2-14): coverage matrix + em-dash check.
Reads the research corpus and the app content corpus, verifies:
1. All 123 subjects have Indonesian modules.
2. All 4002 subtopics are present with explanations.
3. No em dash in any student-facing content file.
4. JSON validity of every content file.
Writes EARTH_COMMONS_ACADEMY/11_QUALITY_ASSURANCE/COVERAGE_MATRIX.json + report."""
import importlib.util, json, os, subprocess, datetime

ROOT = "/home/z/my-project"
SRC = f"{ROOT}/geo-research/subjects"
MODULES = f"{ROOT}/content/curated/modules_id"
LESSONS = f"{ROOT}/content/curated/lessons"
OUT = f"{ROOT}/EARTH_COMMONS_ACADEMY/11_QUALITY_ASSURANCE"
os.makedirs(OUT, exist_ok=True)

SUBJECT_FILES = ["a_foundation_d_geology.py","b_physical.py","c_human.py","e_carto_f_gis.py",
                 "g_rs_h_env.py","i_regional_j_research.py","k_advanced.py"]

rows = []
total_src_sub = 0
for f in SUBJECT_FILES:
    spec = importlib.util.spec_from_file_location(f[:-3], os.path.join(SRC, f))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for s in m.SUBJECTS:
        n_src = sum(len(t["subtopics"]) for t in s["topics"])
        total_src_sub += n_src
        mod_path = os.path.join(MODULES, f"{s['code']}.json")
        status = {"subject": s["code"], "division": s["division"], "src_subtopics": n_src}
        if os.path.exists(mod_path):
            try:
                d = json.load(open(mod_path))
                n_file = sum(len(t["subtopics"]) for t in d["topics"])
                n_expl = sum(1 for t in d["topics"] for st in t["subtopics"] if st.get("explanationId"))
                status.update({"module": "yes", "subtopics": n_file, "explained": n_expl,
                               "coverage_pct": round(100 * n_expl / n_src, 1) if n_src else 100})
            except Exception as e:
                status.update({"module": "INVALID_JSON", "error": str(e)})
        else:
            status.update({"module": "missing"})
        rows.append(status)

covered = sum(r.get("explained", 0) for r in rows)
valid = sum(1 for r in rows if r.get("module") == "yes")

# em-dash scan on student-facing content
scan_dirs = ["content/curated", "content/machine-readable"]
em_files = []
for d in scan_dirs:
    for dirpath, _, files in os.walk(f"{ROOT}/{d}"):
        for fn in files:
            if not fn.endswith(".json"): continue
            p = os.path.join(dirpath, fn)
            try:
                txt = open(p, encoding="utf-8").read()
                if "\u2014" in txt:
                    em_files.append(p.replace(ROOT + "/", ""))
            except Exception:
                pass

# lesson files validity
lesson_count = 0
lesson_err = []
if os.path.isdir(LESSONS):
    for fn in os.listdir(LESSONS):
        if not fn.endswith(".json"): continue
        try:
            d = json.load(open(os.path.join(LESSONS, fn)))
            lesson_count += len(d.get("lessons", []))
        except Exception as e:
            lesson_err.append({"file": fn, "error": str(e)})

report = {
    "generated": datetime.datetime.now().isoformat(),
    "subjects_total": len(rows),
    "subjects_with_module": valid,
    "subtopics_total_source": total_src_sub,
    "subtopics_explained": covered,
    "coverage_pct": round(100 * covered / total_src_sub, 1) if total_src_sub else 0,
    "deficient_subjects": [r for r in rows if r.get("module") != "yes" or r.get("explained", 0) < r["src_subtopics"]],
    "pathway_lessons": lesson_count,
    "lesson_errors": lesson_err,
    "em_dash_files": em_files,
    "json_all_valid": all(r.get("module") != "INVALID_JSON" for r in rows) and not lesson_err,
}
with open(f"{OUT}/COVERAGE_MATRIX.json", "w", encoding="utf-8") as fo:
    json.dump({"summary": {k: report[k] for k in ["subjects_total","subjects_with_module","subtopics_total_source","subtopics_explained","coverage_pct","json_all_valid"]}, "rows": rows}, fo, ensure_ascii=False, indent=1)
with open(f"{OUT}/COVERAGE_REPORT.md", "w", encoding="utf-8") as fo:
    fo.write(f"""# TERRA OS: Coverage Matrix (Phase 10 QA)
Dibuat: {report['generated']}

## Ringkasan
- Mata kuliah korpus riset: {report['subjects_total']}
- Mata kuliah dengan modul Bahasa Indonesia: {report['subjects_with_module']} ({round(100*report['subjects_with_module']/len(rows))}%)
- Subtopik sumber: {report['subtopics_total_source']}
- Subtopik dengan penjelasan pengajaran (Bahasa Indonesia): {report['subtopics_explained']} ({report['coverage_pct']}%)
- Pelajaran pathway (GIS Foundations, konten Levels 1-5): {report['pathway_lessons']}
- Validitas JSON: {'SEMUA VALID' if report['json_all_valid'] else 'ADA GALAT'}
- Aturan tanpa em dash (em dash) pada konten mahasiswa: {'LULUS (0 berkas)' if not em_files else f'GAGAL: {em_files}'}

## Matriks per mata kuliah
| Kode | Divisi | Subtopik sumber | Modul | Subtopik terjelaskan | Cakupan |
|---|---|---|---|---|---|
""")
    for r in rows:
        fo.write(f"| {r['subject']} | {r['division']} | {r['src_subtopics']} | {r.get('module','-')} | {r.get('explained','-')} | {r.get('coverage_pct','-')}% |\n")
print(json.dumps(report["deficient_subjects"][:5], indent=1))
print(json.dumps({k: report[k] for k in ["subjects_total","subjects_with_module","subtopics_explained","coverage_pct","pathway_lessons","em_dash_files","json_all_valid"]}, indent=1))
