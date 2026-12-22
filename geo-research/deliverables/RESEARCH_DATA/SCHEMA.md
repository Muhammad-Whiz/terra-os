# SUBJECT DATA SCHEMA — Python Module Contract

Each subject file is a **Python 3 module** (no imports needed) defining ONE list variable `SUBJECTS`.
Each element is a dict with EXACTLY these keys (all values in English; Indonesian course names may be added in parentheses):

```python
SUBJECTS = [
    {
        "code": "B-01",                      # division letter + number, e.g. B-01
        "division": "Physical Geography",     # full division name
        "title": "Geomorphology (Geomorfologi)",   # English title + Indonesian name
        "level": "S1 undergraduate core",     # e.g. "S1 undergraduate core", "S1-S2 bridging", "Postgraduate/advanced"
        "semester": "Typically Semester 2-3", # typical semester placement in Indonesian S1 programs
        "credits": "2-3 SKS",                 # typical SKS load in Indonesian curricula
        "description": "100-150 word academic description of the subject.",
        "objectives": ["Objective 1...", "Objective 2...", "Objective 3...", "Objective 4...", "Objective 5..."],  # 5-6 items
        "prerequisites": ["Basic Earth Science", "..."],   # 1-4 items
        "topics": [
            {
                "title": "Topic title",
                "subtopics": ["subtopic 1", "subtopic 2", "subtopic 3", "subtopic 4", "subtopic 5"]   # 4-8 subtopics
            },
            # 6-9 topics per subject (minimum 6)
        ],
        "concepts": ["Key concept 1", "Key concept 2", "..."],   # 8-12 important concepts and definitions
        "theories": ["Theory/model 1", "Theory/model 2", "..."], # 4-6 relevant theories and models
        "applications": ["Application 1", "..."],                # 4-5 practical applications
        "labs": ["Laboratory exercise 1", "..."],                # 3-5 lab exercises
        "fieldwork": ["Fieldwork activity 1", "..."],            # 2-4 fieldwork activities
        "software": ["Tool 1", "Tool 2", "..."],                 # 3-6 relevant software/tools
        "textbooks": ["Author, A. (Year). Title of Book. Publisher."],  # 4-5 REAL books only, no fabrication
        "competencies": ["Competency 1", "..."],                 # 5 expected student competencies
        "advanced": ["Advanced direction 1", "..."],             # 3 advanced learning directions
    },
]
```

RULES:
1. Output file must be valid Python 3. Use double quotes for strings. You may use trailing commas.
2. NEVER fabricate: page numbers, course codes, DOIs. Textbooks must be real, well-known publications.
3. All content must be genuine academic geography content at university level.
4. Topics must be COMPLETE (cover the whole subject) and detailed (concrete subtopics, not vague).
5. Keep each subject entry between 450 and 700 words total.
6. After writing, verify syntax: `python3 -c "import ast; ast.parse(open('FILE').read())"`
7. Indonesian geographic context should be woven in where natural (examples, case references).
