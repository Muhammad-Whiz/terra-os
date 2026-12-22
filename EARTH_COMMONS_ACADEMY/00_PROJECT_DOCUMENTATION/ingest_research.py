#!/usr/bin/env python3
"""Terra OS Ingestion: geo-research -> EARTH_COMMONS_ACADEMY/12_MACHINE_READABLE_DATABASE
Extracts 123 subjects, 4002 subtopics, universities, curricula, Indonesia sections,
case studies, glossary, bibliography into machine-readable JSON. Never modifies sources."""
import importlib.util, json, os, sys, datetime

SRC = "/home/z/my-project/geo-research/subjects"
DATA = "/home/z/my-project/geo-research/data"
OUT = "/home/z/my-project/EARTH_COMMONS_ACADEMY/12_MACHINE_READABLE_DATABASE"
APP_CONTENT = "/home/z/my-project/content/machine-readable"
os.makedirs(OUT, exist_ok=True)
os.makedirs(APP_CONTENT, exist_ok=True)

def load(f):
    spec = importlib.util.spec_from_file_location(f[:-3], os.path.join(SRC, f))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

report = {"generated": datetime.datetime.now().isoformat(), "files": [], "errors": []}

SUBJECT_FILES = ["a_foundation_d_geology.py","b_physical.py","c_human.py","e_carto_f_gis.py",
                 "g_rs_h_env.py","i_regional_j_research.py","k_advanced.py"]

subjects = []
for f in SUBJECT_FILES:
    try:
        m = load(f)
        subs = m.SUBJECTS
        for s in subs:
            s["_source_file"] = f
            # expand subtopics with ids
            for ti, t in enumerate(s["topics"]):
                t["topic_id"] = f"{s['code']}-T{ti+1:02d}"
                for si, st in enumerate(t["subtopics"]):
                    t["subtopic_ids"] = t.get("subtopic_ids", []) + [f"{t['topic_id']}-S{si+1:02d}"]
        subjects.extend(subs)
        report["files"].append({"path": f"geo-research/subjects/{f}", "status": "processed",
                                "subjects": len(subs)})
    except Exception as e:
        report["errors"].append({"file": f, "error": str(e)})

total_topics = sum(len(s["topics"]) for s in subjects)
total_subtopics = sum(len(t["subtopics"]) for s in subjects for t in s["topics"])
divisions = sorted({s["division"] for s in subjects})

with open(f"{OUT}/subjects_full.json", "w", encoding="utf-8") as f:
    json.dump({"generated": report["generated"], "counts": {
        "subjects": len(subjects), "topics": total_topics, "subtopics": total_subtopics,
        "divisions": divisions}, "subjects": subjects}, f, ensure_ascii=False, indent=1)

# Indonesia sections, case studies, glossary, bibliography
try:
    m = load("indonesia_glossary_biblio.py")
    with open(f"{OUT}/indonesia_sections.json", "w", encoding="utf-8") as f:
        json.dump(m.SECTIONS, f, ensure_ascii=False, indent=1)
    with open(f"{OUT}/case_studies.json", "w", encoding="utf-8") as f:
        json.dump(m.CASE_STUDIES, f, ensure_ascii=False, indent=1)
    with open(f"{OUT}/glossary.json", "w", encoding="utf-8") as f:
        json.dump(m.GLOSSARY, f, ensure_ascii=False, indent=1)
    with open(f"{OUT}/bibliography.json", "w", encoding="utf-8") as f:
        json.dump(m.BIBLIOGRAPHY, f, ensure_ascii=False, indent=1)
    report["files"].append({"path": "geo-research/subjects/indonesia_glossary_biblio.py",
        "status": "processed", "sections": len(m.SECTIONS), "cases": len(m.CASE_STUDIES),
        "glossary": len(m.GLOSSARY), "bibliography_categories": list(m.BIBLIOGRAPHY.keys())})
except Exception as e:
    report["errors"].append({"file": "indonesia_glossary_biblio.py", "error": str(e)})

# Universities and curricula
for jf in ["universities.json", "curricula.json", "unp_curriculum_parsed.json"]:
    try:
        with open(os.path.join(DATA, jf), encoding="utf-8") as f:
            d = json.load(f)
        with open(f"{OUT}/{jf}", "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
        report["files"].append({"path": f"geo-research/data/{jf}", "status": "processed"})
    except Exception as e:
        report["errors"].append({"file": jf, "error": str(e)})

# Software and textbooks flat registries
software, textbooks = [], []
for s in subjects:
    for sw in s.get("software", []):
        software.append({"subject": s["code"], "tool": sw})
    for tb in s.get("textbooks", []):
        textbooks.append({"subject": s["code"], "ref": tb})
with open(f"{OUT}/software_registry.json", "w", encoding="utf-8") as f:
    json.dump(software, f, ensure_ascii=False, indent=1)
with open(f"{OUT}/textbooks_registry.json", "w", encoding="utf-8") as f:
    json.dump(textbooks, f, ensure_ascii=False, indent=1)

# Subtopic registry: every subtopic accounted for
subreg = []
for s in subjects:
    for t in s["topics"]:
        for si, st in enumerate(t["subtopics"]):
            subreg.append({"id": f"{t['topic_id']}-S{si+1:02d}", "subject": s["code"],
                           "subject_title": s["title"], "division": s["division"],
                           "topic": t["title"], "topic_id": t["topic_id"],
                           "subtopic": st, "content_status": "pending"})
with open(f"{OUT}/subtopic_registry.json", "w", encoding="utf-8") as f:
    json.dump(subreg, f, ensure_ascii=False, indent=1)

# Original syllabus documents inventory
inv = {"root": "/home/z/my-project/geo-research/deliverables/Original_Syllabus_Documents", "universities": {}}
for d in sorted(os.listdir(inv["root"])):
    p = os.path.join(inv["root"], d)
    if os.path.isdir(p):
        n = sum(len(fs) for _, _, fs in os.walk(p))
        inv["universities"][d] = {"files": n}
with open(f"{OUT}/original_documents_inventory.json", "w", encoding="utf-8") as f:
    json.dump(inv, f, ensure_ascii=False, indent=1)

report["counts"] = {"subjects": len(subjects), "topics": total_topics, "subtopics": total_subtopics,
                    "divisions": len(divisions), "software_rows": len(software), "textbook_rows": len(textbooks)}
with open(f"{OUT}/ingestion_report.json", "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=1)

# Copy machine-readable files into app content dir
import shutil
for fn in os.listdir(OUT):
    shutil.copy(os.path.join(OUT, fn), os.path.join(APP_CONTENT, fn))

print(json.dumps(report["counts"], indent=1))
print("ERRORS:", report["errors"] if report["errors"] else "none")
