import importlib.util, json, os, sys

SPEC = importlib.util.spec_from_file_location('x','/home/z/my-project/geo-research/subjects/i_regional_j_research.py')
MOD = importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(MOD)
OUTDIR = '/home/z/my-project/content/curated/modules_id'

def build(code, m, extra=None):
    """Merge authored Indonesian content (m) with exact source fields."""
    s = next(x for x in MOD.SUBJECTS if x['code'] == code)
    title_src = s['title']
    en_part = title_src.split(' (')[0].strip()
    id_part = title_src[title_src.find('(')+1:title_src.rfind(')')].strip() if '(' in title_src else ''
    div = 'Research Methods' if code.startswith('J') else 'Regional Geography and Development'
    div_id = 'Metode Penelitian' if code.startswith('J') else 'Geografi Regional dan Pembangunan'
    d = {
        "code": code,
        "title": en_part,
        "nameId": id_part,
        "division": div,
        "divisionId": div_id,
        "level": s['level'],
        "semester": s['semester'],
        "credits": s['credits'],
        "descriptionId": m['descriptionId'],
        "deepIntroduction": m['deepIntroduction'],
        "objectivesId": m['objectivesId'],
        "prerequisitesId": m['prerequisitesId'],
        "conceptsId": m['conceptsId'],
        "theoriesId": m['theoriesId'],
        "applicationsId": m['applicationsId'],
        "indonesiaExamples": m['indonesiaExamples'],
        "internationalExample": m['internationalExample'],
        "topics": m['topics'],
        "practicalExercises": m['practicalExercises'],
        "evaluationQuestions": m['evaluationQuestions'],
        "commonMistakes": m['commonMistakes'],
        "conceptualSummary": m['conceptualSummary'],
        "textbooks": s['textbooks'],
        "software": s['software'],
        "competenciesId": m['competenciesId'],
        "finalCompetency": m['finalCompetency'],
    }
    if extra:
        d.update(extra)
    # safety: no em dash
    blob = json.dumps(d, ensure_ascii=False)
    assert '—' not in blob, 'EM DASH FOUND in ' + code
    path = os.path.join(OUTDIR, code + '.json')
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    # validate round-trip
    json.load(open(path, encoding='utf-8'))
    print('WROTE', path, 'topics:', len(d['topics']), 'subtopics:', sum(len(t['subtopics']) for t in d['topics']))

if __name__ == '__main__':
    code = sys.argv[1]
    modpath = '/home/z/my-project/content_build/%s.py' % code
    spec = importlib.util.spec_from_file_location('m_' + code.replace('-', '_'), modpath)
    mm = importlib.util.module_from_spec(spec); spec.loader.exec_module(mm)
    build(code, mm.MODULE)
